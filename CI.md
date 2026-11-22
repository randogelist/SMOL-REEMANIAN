# Continuous Integration

`SMOL-REEMANIAN` has two deliberately separate CI layers.

## 1. Repository CI

Workflow: `.github/workflows/ci.yml`

Runs automatically on pushes to `main`, pull requests, and manual dispatches.
It is self-contained and validates:

- Python syntax for both repository tools;
- exact source repository, commit, tree, run, artifact, and toolchain pins;
- the sorted, unique 168-file Lean inventory;
- the exact stage split `108 / 56 / 4`;
- SHA-256 formatting and the pinned package digest;
- full action-SHA pinning in both workflows;
- fail-closed status markers (`WITNESS_ADMISSION=OPEN`, `RH_PROVED=false`).

It never invokes Lean or Lake.

## 2. Exact snapshot replay

Workflow: `.github/workflows/import-verified-snapshot.yml`

This is manual because it must read an artifact from the private source
repository. Configure an Actions repository secret named:

```text
SMOLL_SOURCE_TOKEN
```

The token needs read access to Actions artifacts in
`randogelist/Smoll-Reemanian`. The workflow is pinned to:

```text
source run:   45016846792
artifact:     smoll-native-cutout-d8004021983f45e22c4f1cc45e0bee8e8e665780-1
package hash: 90fa612666530287750bddbcbc4539182512f5648d8e563e98fd89275054ca7a
```

It downloads the exact artifact, reconstructs all 168 Lean sources, checks the
committed path inventory, and runs a trailing-byte tamper-rejection test.
This verifies transport integrity. It does not replace the successful upstream
Lean/kernel run and does not change proof status.

## Fail-closed status

```text
WITNESS_ADMISSION=OPEN
RH_PROVED=false
```
