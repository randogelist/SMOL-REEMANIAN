#!/usr/bin/env python3
"""Fail-closed repository contract checks for SMOL-REEMANIAN.

This script validates provenance, the committed Lean-source inventory, workflow
configuration, and scope markers. It intentionally does not invoke Lean, Lake,
or any proof kernel.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_SOURCE_REPOSITORY = "randogelist/Smoll-Reemanian"
EXPECTED_SOURCE_COMMIT = "d8004021983f45e22c4f1cc45e0bee8e8e665780"
EXPECTED_SOURCE_TREE = "10c1c769bf4f8cfc9d010fdfeb683b89616e1b52"
EXPECTED_LEAN_RUN = 45016846802
EXPECTED_NATIVE_RUN = 45016846792
EXPECTED_ARTIFACT_NAME = (
    "smoll-native-cutout-d8004021983f45e22c4f1cc45e0bee8e8e665780-1"
)
EXPECTED_PACKAGE_SHA256 = (
    "90fa612666530287750bddbcbc4539182512f5648d8e563e98fd89275054ca7a"
)
EXPECTED_STAGE_COUNTS = (108, 56, 4)
EXPECTED_SOURCE_COUNT = sum(EXPECTED_STAGE_COUNTS)
HEX64 = re.compile(r"^[0-9a-f]{64}$")
PINNED_ACTION = re.compile(r"uses:\s+[^\s@]+@[0-9a-f]{40}\s*$", re.MULTILINE)


class ContractError(RuntimeError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ContractError(message)


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def classify(path: str) -> int:
    if path == "OriginTrace.lean" or path.startswith(
        (
            "AWPIRH/",
            "AngularMaster/",
            "RH_HilbertLimit/",
            "RiemannHypothesis/",
            "W9Certificate/",
        )
    ):
        return 1
    if path == "SmollReemanian.lean" or path.startswith("SmollReemanian/"):
        return 2
    if path.startswith(("ci/", "candidates/")):
        return 3
    return 0


def check_provenance() -> None:
    provenance = json.loads(read("PROVENANCE.json"))
    require(
        provenance.get("schema") == "smol-reemanian-verified-snapshot-v1",
        "unexpected provenance schema",
    )
    source = provenance.get("source", {})
    require(source.get("repository") == EXPECTED_SOURCE_REPOSITORY, "source repo drift")
    require(source.get("commit") == EXPECTED_SOURCE_COMMIT, "source commit drift")
    require(source.get("tree") == EXPECTED_SOURCE_TREE, "source tree drift")

    lean = provenance.get("lean_verification", {})
    require(lean.get("run_id") == EXPECTED_LEAN_RUN, "Lean run drift")
    require(lean.get("source_inventory_modules") == 164, "module count drift")
    require(lean.get("strong_theorem_targets") == 53, "audit target count drift")
    require(lean.get("standard_only_axioms") is True, "axiom audit is not standard-only")
    require(lean.get("witness_admission") == "OPEN", "witness admission was overstated")
    require(lean.get("rh_proved") is False, "RH status was overstated")

    native = provenance.get("native_cutout", {})
    require(native.get("run_id") == EXPECTED_NATIVE_RUN, "native run drift")
    require(native.get("package_sha256") == EXPECTED_PACKAGE_SHA256, "package hash drift")
    require(native.get("source_files") == EXPECTED_SOURCE_COUNT, "source count drift")
    require(tuple(native.get("stage_counts", ())) == EXPECTED_STAGE_COUNTS, "stage counts drift")
    require(native.get("result") == "SMOLL_NATIVE_LEAN_CUTOUT=PASS", "native result drift")

    toolchain = provenance.get("toolchain", {})
    for key in ("lean_binary_sha256",):
        require(bool(HEX64.fullmatch(str(toolchain.get(key, "")))), f"invalid {key}")
    require(
        toolchain.get("mathlib_commit")
        == "db584cd6d46c92f209a44c0f1c829460d327499d",
        "Mathlib pin drift",
    )


def check_inventory() -> None:
    paths = [line for line in read("verified/original-paths.txt").splitlines() if line]
    require(paths == sorted(paths), "source inventory is not sorted")
    require(len(paths) == len(set(paths)), "source inventory contains duplicates")
    require(len(paths) == EXPECTED_SOURCE_COUNT, "source inventory count mismatch")
    require(all(path.endswith(".lean") for path in paths), "non-Lean inventory entry")
    counts = tuple(sum(classify(path) == stage for path in paths) for stage in (1, 2, 3))
    require(counts == EXPECTED_STAGE_COUNTS, f"inventory stage mismatch: {counts}")
    require(all(classify(path) != 0 for path in paths), "unclassified inventory entry")

    hash_line = read("verified/lean-cutout.sha256").strip().split()
    require(len(hash_line) >= 1, "empty package hash file")
    require(hash_line[0] == EXPECTED_PACKAGE_SHA256, "committed package hash mismatch")


def check_workflows() -> None:
    ci = read(".github/workflows/ci.yml")
    replay = read(".github/workflows/import-verified-snapshot.yml")

    require("pull_request:" in ci and "push:" in ci, "CI triggers are incomplete")
    require("python3 tools/check_repository.py" in ci, "repository checker is not wired")
    require("python3 -m py_compile" in ci, "Python syntax check is not wired")
    require("workflow_dispatch:" in replay, "snapshot replay is not manually dispatchable")
    require("SMOLL_SOURCE_TOKEN" in replay, "cross-repository token contract is missing")
    require(str(EXPECTED_NATIVE_RUN) in replay, "native run pin missing from replay")
    require(EXPECTED_ARTIFACT_NAME in replay, "artifact name pin missing from replay")
    require(EXPECTED_PACKAGE_SHA256 in replay, "package digest pin missing from replay")

    for workflow_name, workflow in (("ci", ci), ("snapshot replay", replay)):
        action_lines = [line.strip() for line in workflow.splitlines() if "uses:" in line]
        require(action_lines, f"{workflow_name} has no actions")
        require(
            all(PINNED_ACTION.fullmatch(line) for line in action_lines),
            f"{workflow_name} contains an unpinned action",
        )


def check_scope_markers() -> None:
    documents = {
        "README.md": read("README.md"),
        "GPT.txt": read("GPT.txt"),
        "INDEX-WORTHY.txt": read("INDEX-WORTHY.txt"),
    }
    for name, text in documents.items():
        require("WITNESS_ADMISSION=OPEN" in text, f"{name} lacks witness status")
        require("RH_PROVED=false" in text or "NATIVE_RH_PROVED=FALSE" in text, f"{name} lacks RH status")
        require("RH_PROVED=true" not in text, f"{name} contains an unsupported RH claim")


def main() -> int:
    try:
        check_provenance()
        check_inventory()
        check_workflows()
        check_scope_markers()
    except (OSError, ValueError, json.JSONDecodeError, ContractError) as exc:
        print(f"SMOL_REPOSITORY_CI=FAIL: {exc}", file=sys.stderr)
        return 1
    print(
        "SMOL_REPOSITORY_CI=PASS "
        f"FILES={EXPECTED_SOURCE_COUNT} "
        f"STAGES={EXPECTED_STAGE_COUNTS[0]},{EXPECTED_STAGE_COUNTS[1]},{EXPECTED_STAGE_COUNTS[2]} "
        f"SOURCE={EXPECTED_SOURCE_COMMIT}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
