# SMOL-REEMANIAN

Compact, provenance-pinned transport of the most advanced externally verified `Smoll-Reemanian` source snapshot.

## Imported verification head

- Source repository: `randogelist/Smoll-Reemanian`
- Source commit: `d8004021983f45e22c4f1cc45e0bee8e8e665780`
- External Lean run: `45016846802`
- Native source-cutout run: `45016846792`
- Pinned Lean: `4.33.0`
- Pinned Mathlib: `db584cd6d46c92f209a44c0f1c829460d327499d`

The Lean run reported:

```text
SOURCE_INVENTORY=PASS|MODULES=164
FOUNDATION_PASS|COMPILED=0|REUSED=108|RH_PROVED=false
SUPPORT_PASS|COMPILED=9|REUSED=155|RH_PROVED=false
STRONG_THEOREMS_AUDIT=PASS|TARGETS=53|STANDARD_ONLY=true|RH_PROVED=false
WITNESS_ADMISSION=OPEN|RH_PROVED=false
```

The native cutout contains **168 byte-preserved Lean sources** split into three authenticated stages:

```text
STAGE1=108  spectral/foundation sources
STAGE2=56   project/root theorem sources
STAGE3=4    audit/admission sources
```

## Scope

This repository verifies transport integrity and preserves exact provenance. It does **not** turn the source package into a new mathematical proof, does not erase any theorem premise, and does not claim the Riemann hypothesis.

```text
WITNESS_ADMISSION=OPEN
RH_PROVED=false
```

`verified/lean-cutout.smoll3.xz` is a deterministic compressed transport of the exact package emitted by the successful native C source-cutout run. The repository workflow checks both compressed and uncompressed SHA-256 values, independently verifies the nested package framing and every source digest, reconstructs all 168 sources, checks the complete path inventory, and rejects tampering. It does not execute Lean or Lake.
