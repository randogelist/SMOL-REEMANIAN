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

`PROVENANCE.json` pins the source commit, toolchain, successful runs, artifact identifiers, package digest, and theorem/audit counts. `verified/original-paths.txt` pins the complete 168-source inventory. `tools/verify_snapshot.py` checks the nested `SMOLL3PKG1` / `SMOLLSRC1` framing, source hashes, stage partition, reconstruction, and tamper rejection once the exact cutout artifact is available.

## Certificate-first theorem migration

Branch `codex/certificate-to-rh-theorem-chain` begins the source migration from the verified snapshot with the load-bearing theorem spine rather than the full historical tree.

Exact source files already migrated:

```text
W9Certificate/Actual.lean
SmollReemanian/ActualMomentEnergyWindow.lean
SmollReemanian/StrongPNTWindowHarness.lean
SmollReemanian/StrongPNTRationalDiscreteSchedule.lean
```

Compact facade and future regression/audit entrypoints:

```text
SmollReemanian/CertificateToRH.lean
SmollReemanian/CertificateToRHTypes.lean
SmollReemanian/CertificateToRHAudit.lean
```

The theorem spine is:

```text
W9 actual variation = 1 through degree 9
  -> W9 moment-energy window at degree 9
  -> all-degree energy successor <=> RH
  -> Strong-PNT contraction gives the successor
  -> discrete sound rational packet schedule gives RH
```

See [`CERTIFICATE_TO_RH_CHAIN.md`](CERTIFICATE_TO_RH_CHAIN.md) and [`MIGRATION_MANIFEST.json`](MIGRATION_MANIFEST.json).

The migrated theorem bodies are exact copies from the externally verified source commit. Their complete transitive import closure has not yet been migrated, so the target branch is not yet independently compilable. No target-side A-tier status is claimed until exact source-matched external compilation and axiom auditing succeed.

## Continuous integration

Two fail-closed workflows are installed:

1. **Repository CI** — `.github/workflows/ci.yml`
   - runs on pushes to `main`, pull requests, and manual dispatches;
   - validates provenance, the 168-file inventory and `108 / 56 / 4` stage split;
   - checks Python syntax, action SHA pinning, package identity, and proof-status markers;
   - is self-contained and does not need source-repository access.

2. **Snapshot replay** — `.github/workflows/import-verified-snapshot.yml`
   - runs by manual dispatch;
   - downloads the exact successful artifact from the private source repository;
   - requires the repository secret `SMOLL_SOURCE_TOKEN` with Actions-artifact read access;
   - reconstructs all 168 sources and performs tamper rejection.

See [`CI.md`](CI.md) for the exact contract.

## Integrity result

The exact package was independently checked without Lean:

```text
SMOL_SNAPSHOT_VERIFY=PASS FILES=168 STAGE1=108 STAGE2=56 STAGE3=4
SHA256=90fa612666530287750bddbcbc4539182512f5648d8e563e98fd89275054ca7a
```

This confirms byte transport and framing only; it does not replace the source run's Lean/kernel evidence.

## Earlier target-side runner obstruction

Earlier import attempts never received a runner:

```text
45065114970 attempts 1 and 2: steps=null
45065461952: steps=null
45065579979: steps=null
```

No attempt reached checkout or package verification. The new self-contained repository CI separates basic repository health from the private cross-repository replay gate.

## Scope boundary

This repository records and transports verified provenance. It does **not** erase theorem premises, manufacture a new Lean proof, or claim the Riemann hypothesis.

```text
TARGET_IMPORT_CLOSURE=INCOMPLETE
TARGET_EXTERNAL_COMPILE=UNVERIFIED
WITNESS_ADMISSION=OPEN
RH_PROVED=false
```
