#!/usr/bin/env python3
"""Verify and optionally reconstruct the pinned SMOLL3/SMOLLSRC snapshot.

This verifier checks transport integrity only. It does not invoke Lean and does
not make a mathematical soundness claim.
"""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path, PurePosixPath
import shutil
import struct
import sys
import tempfile
from typing import BinaryIO

OUTER_MAGIC = b"SMOLL3PKG1" + b"\0" * 6
SOURCE_MAGIC = b"SMOLLSRC1" + b"\0" * 7
STAGES = (
    (1, "stage1.spectral-prefix"),
    (2, "stage2.row-mass"),
    (3, "stage3.cofinal-link"),
)
EXPECTED_COUNTS = (108, 56, 4)
EXPECTED_TOTAL = sum(EXPECTED_COUNTS)
EXPECTED_PACKAGE_SHA256 = "90fa612666530287750bddbcbc4539182512f5648d8e563e98fd89275054ca7a"
MAX_FILE_SIZE = 128 * 1024 * 1024
MAX_STAGE_SIZE = 1024 * 1024 * 1024
MAX_OUTER_STAGE_SIZE = 256 * 1024 * 1024
MAX_TOTAL_SIZE = 512 * 1024 * 1024
MAX_FILES = 2048


class Rejected(RuntimeError):
    pass


def reject(message: str) -> "None":
    raise Rejected(message)


def read_exact(stream: BinaryIO, count: int, label: str) -> bytes:
    data = stream.read(count)
    if len(data) != count:
        reject(f"truncated {label}")
    return data


def u16(data: bytes) -> int:
    return struct.unpack("<H", data)[0]


def u32(data: bytes) -> int:
    return struct.unpack("<I", data)[0]


def u64(data: bytes) -> int:
    return struct.unpack("<Q", data)[0]


def valid_path(path: str) -> bool:
    if not path or path.startswith("/") or "\\" in path or "\n" in path or "\r" in path:
        return False
    pure = PurePosixPath(path)
    return all(part not in ("", ".", "..") for part in pure.parts) and path.endswith(".lean")


def classify(path: str) -> int:
    if path == "OriginTrace.lean" or path.startswith(
        ("AWPIRH/", "AngularMaster/", "RH_HilbertLimit/", "RiemannHypothesis/", "W9Certificate/")
    ):
        return 1
    if path == "SmollReemanian.lean" or path.startswith("SmollReemanian/"):
        return 2
    if path.startswith(("ci/", "candidates/")):
        return 3
    return 0


def safe_destination(root: Path, relative: str) -> Path:
    target = root.joinpath(*PurePosixPath(relative).parts)
    resolved_root = root.resolve()
    resolved_parent = target.parent.resolve()
    if resolved_root != resolved_parent and resolved_root not in resolved_parent.parents:
        reject("reconstruction escaped destination")
    return target


def parse_stage(payload: bytes, stage: int, destination: Path | None) -> tuple[list[str], int]:
    import io

    stream = io.BytesIO(payload)
    prefix = hashlib.sha256()

    def take(count: int, label: str) -> bytes:
        data = read_exact(stream, count, label)
        prefix.update(data)
        return data

    if take(16, "source magic") != SOURCE_MAGIC:
        reject("invalid source-stage magic")
    if u32(take(4, "source version")) != 1:
        reject("unsupported source-stage version")
    tag = take(4, "source stage tag")
    if tag != bytes((stage, 0, 0, 0)):
        reject("wrong source-stage tag")
    count = u32(take(4, "source count"))
    if not 0 < count <= MAX_FILES:
        reject("invalid source count")

    paths: list[str] = []
    previous = ""
    total = 0
    for _ in range(count):
        name_length = u16(take(2, "source path length"))
        size = u64(take(8, "source size"))
        expected = take(32, "source digest")
        if not 0 < name_length < 1024:
            reject("invalid source path length")
        if size > MAX_FILE_SIZE or total + size > MAX_STAGE_SIZE:
            reject("source or stage size exceeds bound")
        total += size
        raw_name = take(name_length, "source path")
        try:
            path = raw_name.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise Rejected("source path is not UTF-8") from exc
        if not valid_path(path) or classify(path) != stage:
            reject(f"invalid stage-{stage} source path: {path!r}")
        if previous and previous >= path:
            reject("source paths are duplicated or unsorted")
        previous = path
        content = take(size, f"source content {path}")
        if hashlib.sha256(content).digest() != expected:
            reject(f"source digest mismatch: {path}")
        paths.append(path)
        if destination is not None:
            target = safe_destination(destination, path)
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists():
                reject(f"duplicate reconstruction target: {path}")
            target.write_bytes(content)

    trailer = read_exact(stream, 32, "source-stage trailer")
    if trailer != prefix.digest():
        reject("source-stage prefix digest mismatch")
    if stream.read(1):
        reject("trailing source-stage bytes")
    return paths, count


def parse_package(package: Path, destination: Path | None) -> tuple[list[str], tuple[int, int, int]]:
    observed_sha = hashlib.sha256(package.read_bytes()).hexdigest()
    if observed_sha != EXPECTED_PACKAGE_SHA256:
        reject(f"outer package SHA-256 mismatch: {observed_sha}")

    paths: list[str] = []
    counts: list[int] = []
    total = 0
    with package.open("rb") as stream:
        prefix = hashlib.sha256()

        def take(count: int, label: str) -> bytes:
            data = read_exact(stream, count, label)
            prefix.update(data)
            return data

        if take(16, "outer magic") != OUTER_MAGIC:
            reject("invalid outer package magic")
        if u32(take(4, "outer version")) != 1:
            reject("unsupported outer package version")
        if u32(take(4, "outer record count")) != 3:
            reject("outer package must contain three stages")

        if destination is not None:
            if destination.exists():
                reject("destination already exists")
            destination.mkdir(parents=True)

        for expected_stage, expected_name in STAGES:
            tag = take(4, "outer stage tag")
            if tag != bytes((expected_stage, 0, 0, 0)):
                reject("outer stage order or tag mismatch")
            name_length = u16(take(2, "outer stage name length"))
            payload_length = u64(take(8, "outer stage size"))
            expected_digest = take(32, "outer stage digest")
            if not 0 < name_length < 96:
                reject("invalid outer stage name length")
            if payload_length > MAX_OUTER_STAGE_SIZE or total + payload_length > MAX_TOTAL_SIZE:
                reject("outer payload exceeds bound")
            total += payload_length
            raw_name = take(name_length, "outer stage name")
            try:
                name = raw_name.decode("ascii")
            except UnicodeDecodeError as exc:
                raise Rejected("outer stage name is not ASCII") from exc
            if name != expected_name:
                reject("outer stage name mismatch")
            payload = take(payload_length, "outer stage payload")
            if hashlib.sha256(payload).digest() != expected_digest:
                reject("outer stage payload digest mismatch")
            stage_paths, count = parse_stage(payload, expected_stage, destination)
            paths.extend(stage_paths)
            counts.append(count)

        trailer = read_exact(stream, 32, "outer trailer")
        if trailer != prefix.digest():
            reject("outer prefix digest mismatch")
        if stream.read(1):
            reject("trailing outer package bytes")

    counts_tuple = tuple(counts)
    if counts_tuple != EXPECTED_COUNTS:
        reject(f"unexpected stage counts: {counts_tuple}")
    if len(paths) != EXPECTED_TOTAL or len(set(paths)) != EXPECTED_TOTAL:
        reject("unexpected or duplicated total path count")
    return paths, counts_tuple  # type: ignore[return-value]


def expected_paths(path_file: Path) -> list[str]:
    paths = [line.strip() for line in path_file.read_text(encoding="utf-8").splitlines() if line.strip()]
    if paths != sorted(set(paths)):
        reject("committed path inventory is not sorted and unique")
    return paths


def run(args: argparse.Namespace) -> int:
    destination = Path(args.output) if args.output else None
    paths, counts = parse_package(Path(args.package), destination)
    expected = expected_paths(Path(args.paths))
    if sorted(paths) != expected:
        reject("reconstructed path inventory differs from committed inventory")

    if args.tamper_test:
        with tempfile.TemporaryDirectory(prefix="smol-tamper-") as temp_dir:
            tampered = Path(temp_dir) / "tampered.smoll3"
            shutil.copyfile(args.package, tampered)
            with tampered.open("ab") as stream:
                stream.write(b"X")
            try:
                parse_package(tampered, None)
            except Rejected:
                pass
            else:
                reject("tampered package was accepted")

    print(
        "SMOL_SNAPSHOT_VERIFY=PASS "
        f"FILES={len(paths)} STAGE1={counts[0]} STAGE2={counts[1]} STAGE3={counts[2]} "
        f"SHA256={EXPECTED_PACKAGE_SHA256}"
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--package", default="verified/lean-cutout.smoll3")
    parser.add_argument("--paths", default="verified/original-paths.txt")
    parser.add_argument("--output")
    parser.add_argument("--tamper-test", action="store_true")
    args = parser.parse_args()
    try:
        return run(args)
    except (OSError, Rejected, ValueError, struct.error) as exc:
        print(f"SMOL_SNAPSHOT_REJECTED: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
