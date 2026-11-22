# SMOL-REEMANIAN

Compact, provenance-pinned access point for the most advanced **externally verified** `Smoll-Reemanian` source state.

## Imported source of truth

- Source repository: `randogelist/Smoll-Reemanian`
- Source commit: `d8004021983f45e22c4f1cc45e0bee8e8e665780`
- Source tree: `10c1c769bf4f8cfc9d010fdfeb683b89616e1b52`
- External Lean run: `45016846802`
- Native source-cutout run: `45016846792`
- Pinned Lean: `4.33.0`
- Pinned Mathlib: `db584cd6d46c92f209a44c0f1c829460d327499d`

The successful Lean run reported:

```text
SOURCE_INVENTORY=PASS|MODULES=164
FOUNDATION_PASS|COMPILED=0|REUSED=108|RH_PROVED=false
SUPPORT_PASS|COMPILED=9|REUSED=155|RH_PROVED=false
STRONG_THEOREMS_AUDIT=PASS|TARGETS=53|STANDARD_ONLY=true|RH_PROVED=false
WITNESS_ADMISSION=OPEN|RH_PROVED=false
```

The successful native cutout authenticated **168 byte-preserved Lean sources** in three stages:

```text
STAGE1=108  spectral/foundation sources
STAGE2=56   project/root theorem sources
STAGE3=4    audit/admission sources
```

`PROVENANCE.json` pins the source commit, toolchain, successful runs, artifact identifiers, package digest, and theorem/audit counts. `verified/original-paths.txt` pins the complete 168-source inventory. `tools/verify_snapshot.py` independently checks the nested `SMOLL3PKG1` / `SMOLLSRC1` framing, source hashes, stage partition, reconstruction, and tamper rejection once the exact cutout artifact is available.

## Integrity result

The exact package was independently checked without Lean:

```text
SMOL_SNAPSHOT_VERIFY=PASS FILES=168 STAGE1=108 STAGE2=56 STAGE3=4
SHA256=90fa612666530287750bddbcbc4539182512f5648d8e563e98fd89275054ca7a
```

This confirms byte transport and framing only; it does not replace the source run's Lean/kernel evidence.

## Target-side external replay

- Run `45065114970`, attempts 1 and 2: failed before runner assignment, `steps=null`.
- Run `45065461952`: failed before runner assignment, `steps=null`.
- Run `45065579979`, using `ubuntu-latest`: failed before runner assignment, `steps=null`.

No target run reached checkout, artifact download, verification, or reconstruction. The workflow remains retryable and fail-closed. The repeated result identifies an external runner-allocation obstruction, not a rejected package or failed theorem.

## Scope boundary

This repository records and transports verified provenance. It does **not** erase theorem premises, does not manufacture a new Lean proof, and does not claim the Riemann hypothesis.

```text
TARGET_SNAPSHOT_VERIFICATION=EXTERNALLY_BLOCKED_BEFORE_EXECUTION
WITNESS_ADMISSION=OPEN
RH_PROVED=false
```
