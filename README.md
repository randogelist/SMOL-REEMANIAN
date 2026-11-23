# SMOL-REEMANIAN

A compact `main`-only access point to the strongest externally verified
certificate-to-RH state of `randogelist/Smoll-Reemanian`.

## Exact source closure

The complete verified source tree is pinned as a Git submodule:

```text
path:   verified-source
repo:   randogelist/Smoll-Reemanian
commit: d8004021983f45e22c4f1cc45e0bee8e8e665780
run:    45016846802
```

The top-level Lean source directories are symlinks into that exact commit, so
the target package exposes the same 168 authenticated Lean sources without
rewriting them. `SMOL/ClosestToRH.lean` is the small target-specific facade.

## Closest verified theorem frontier

```text
W9 actual variation = 1 through degree 9
  -> cap-one actual moment-energy window through degree 9
  -> ActualMomentEnergyStepFromNine <=> RiemannHypothesis
```

Two strongest conditional callers are retained:

```text
StrongPNTBernsteinContraction D -> RiemannHypothesis
DiscreteSoundRationalMassPackets -> RiemannHypothesis
```

These are genuine verified theorem implications at the pinned source commit.
They do not construct the Strong-PNT contraction or the uniform sound packet
schedule.

## External verification

`.github/workflows/closest-to-rh.yml` checks out the pinned private submodule,
installs Lean 4.33.0, obtains the pinned Mathlib cache, compiles the exact source
root and the compact `SMOL` facade, enforces exact theorem types, and prints
transitive axioms. It requires repository secret `SMOLL_SOURCE_TOKEN` with read
access to `randogelist/Smoll-Reemanian`.

The GitHub runner is currently unavailable, so this target-side compilation is
not yet evidenced. No local Lean or Lake execution was performed.

```text
WITNESS_ADMISSION=OPEN
RH_PROVED=false
```
