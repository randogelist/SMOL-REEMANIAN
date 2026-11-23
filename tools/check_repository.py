#!/usr/bin/env python3
"""Fail-closed static contract checks for the main-only SMOL repository.

This script validates source provenance, the pinned gitlink/symlink closure,
the compact certificate-to-RH facade, workflows, and proof-status markers.
It never invokes Lean, Lake, or a proof kernel.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE_REPOSITORY = "randogelist/Smoll-Reemanian"
SOURCE_COMMIT = "d8004021983f45e22c4f1cc45e0bee8e8e665780"
SOURCE_TREE = "10c1c769bf4f8cfc9d010fdfeb683b89616e1b52"
LEAN_RUN = 45016846802
NATIVE_RUN = 45016846792
PACKAGE_SHA256 = "90fa612666530287750bddbcbc4539182512f5648d8e563e98fd89275054ca7a"
MATHLIB_COMMIT = "db584cd6d46c92f209a44c0f1c829460d327499d"
STAGE_COUNTS = (108, 56, 4)
SOURCE_COUNT = sum(STAGE_COUNTS)
HEX64 = re.compile(r"^[0-9a-f]{64}$")
PINNED_ACTION = re.compile(r"uses:\s+[^\s@]+@[0-9a-f]{40}\s*$", re.MULTILINE)
SOURCE_LINKS = {
    "AWPIRH": "verified-source/AWPIRH",
    "AngularMaster": "verified-source/AngularMaster",
    "RH_HilbertLimit": "verified-source/RH_HilbertLimit",
    "RiemannHypothesis": "verified-source/RiemannHypothesis",
    "W9Certificate": "verified-source/W9Certificate",
    "SmollReemanian": "verified-source/SmollReemanian",
    "ci": "verified-source/ci",
    "candidates": "verified-source/candidates",
    "OriginTrace.lean": "verified-source/OriginTrace.lean",
    "SmollReemanian.lean": "verified-source/SmollReemanian.lean",
}


class ContractError(RuntimeError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ContractError(message)


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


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


def check_provenance() -> None:
    p = json.loads(read("PROVENANCE.json"))
    require(p.get("schema") == "smol-reemanian-verified-snapshot-v2", "schema drift")
    source = p.get("source", {})
    require(source.get("repository") == SOURCE_REPOSITORY, "source repo drift")
    require(source.get("commit") == SOURCE_COMMIT, "source commit drift")
    require(source.get("tree") == SOURCE_TREE, "source tree drift")
    lean = p.get("lean_verification", {})
    require(lean.get("run_id") == LEAN_RUN, "Lean run drift")
    require(lean.get("source_inventory_modules") == 164, "module count drift")
    require(lean.get("strong_theorem_targets") == 53, "audit count drift")
    require(lean.get("standard_only_axioms") is True, "source audit not standard-only")
    require(lean.get("witness_admission") == "OPEN", "witness status overstated")
    require(lean.get("rh_proved") is False, "RH status overstated")
    native = p.get("native_cutout", {})
    require(native.get("run_id") == NATIVE_RUN, "native run drift")
    require(native.get("package_sha256") == PACKAGE_SHA256, "package hash drift")
    require(native.get("source_files") == SOURCE_COUNT, "source count drift")
    require(tuple(native.get("stage_counts", ())) == STAGE_COUNTS, "stage count drift")
    closure = p.get("target_closure", {})
    require(closure.get("method") == "git-submodule-and-symlinks", "closure method drift")
    require(closure.get("submodule_commit") == SOURCE_COMMIT, "closure commit drift")
    toolchain = p.get("toolchain", {})
    require(toolchain.get("mathlib_commit") == MATHLIB_COMMIT, "Mathlib pin drift")
    require(bool(HEX64.fullmatch(str(toolchain.get("lean_binary_sha256", "")))), "Lean hash invalid")


def check_inventory() -> None:
    paths = [line for line in read("verified/original-paths.txt").splitlines() if line]
    require(paths == sorted(paths), "inventory not sorted")
    require(len(paths) == len(set(paths)) == SOURCE_COUNT, "inventory count/uniqueness drift")
    counts = tuple(sum(classify(path) == stage for path in paths) for stage in (1, 2, 3))
    require(counts == STAGE_COUNTS, f"stage classification drift: {counts}")
    hash_line = read("verified/lean-cutout.sha256").strip().split()
    require(hash_line and hash_line[0] == PACKAGE_SHA256, "package digest file drift")


def check_gitlink_and_links() -> None:
    modules = read(".gitmodules")
    require("path = verified-source" in modules, "submodule path missing")
    require("url = ../Smoll-Reemanian.git" in modules, "submodule URL drift")
    stage = subprocess.check_output(
        ["git", "ls-files", "--stage", "verified-source"], cwd=ROOT, text=True
    ).strip().split()
    require(len(stage) >= 2 and stage[0] == "160000", "verified-source is not a gitlink")
    require(stage[1] == SOURCE_COMMIT, "gitlink commit drift")
    for path, target in SOURCE_LINKS.items():
        p = ROOT / path
        require(p.is_symlink(), f"{path} is not a symlink")
        require(p.readlink().as_posix() == target, f"{path} target drift")


def check_facade() -> None:
    facade = read("SMOL/ClosestToRH.lean")
    for theorem in (
        "W9Certificate.actualVariation_eq_one",
        "SmollReemanian.ACTUAL_MOMENT_ENERGY_STEP_FROM_NINE_IFF_NATIVE_RH",
        "nativeRH_of_semanticStrongPNT",
        "nativeRH_of_threeStageCertificate",
        "nativeRH_of_discreteSoundRationalMassPackets",
    ):
        require(theorem in facade, f"missing facade endpoint: {theorem}")
    require("import SMOL.ClosestToRH" in read("SMOL.lean"), "SMOL root drift")
    require("name = \"SMOL\"" in read("lakefile.toml"), "SMOL library missing")
    require(read("lean-toolchain").strip() == "leanprover/lean4:v4.33.0", "toolchain drift")


def check_workflows() -> None:
    workflows = {
        "repository": read(".github/workflows/ci.yml"),
        "snapshot": read(".github/workflows/import-verified-snapshot.yml"),
        "closest": read(".github/workflows/closest-to-rh.yml"),
        "main-only": read(".github/workflows/main-only-branch-policy.yml"),
    }
    require("python3 tools/check_repository.py" in workflows["repository"], "checker not wired")
    require("SMOLL_SOURCE_TOKEN" in workflows["closest"], "source token missing")
    require(SOURCE_COMMIT in workflows["closest"], "submodule pin check missing")
    require("SMOL/ClosestToRHAudit.lean" in workflows["closest"], "target audit not compiled")
    require("Delete every non-main branch" in workflows["main-only"], "main-only policy drift")
    for name, workflow in workflows.items():
        action_lines = [line.strip() for line in workflow.splitlines() if "uses:" in line]
        require(all(PINNED_ACTION.fullmatch(line) for line in action_lines), f"{name} has unpinned action")


def check_scope() -> None:
    for path in ("README.md", "GPT.txt", "INDEX-WORTHY.txt"):
        text = read(path)
        require("WITNESS_ADMISSION=OPEN" in text, f"{path} witness marker missing")
        require("RH_PROVED=false" in text or "NATIVE_RH_PROVED=FALSE" in text, f"{path} RH marker missing")
        require("RH_PROVED=true" not in text, f"{path} overstates RH")


def main() -> int:
    try:
        check_provenance()
        check_inventory()
        check_gitlink_and_links()
        check_facade()
        check_workflows()
        check_scope()
    except (OSError, ValueError, subprocess.CalledProcessError, json.JSONDecodeError, ContractError) as exc:
        print(f"SMOL_REPOSITORY_CI=FAIL: {exc}", file=sys.stderr)
        return 1
    print(
        "SMOL_REPOSITORY_CI=PASS "
        f"SOURCE={SOURCE_COMMIT} FILES={SOURCE_COUNT} "
        f"STAGES={STAGE_COUNTS[0]},{STAGE_COUNTS[1]},{STAGE_COUNTS[2]}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
