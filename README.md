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
rewriting them. `SMOL/ClosestToRH.lean` is the compact certificate-to-RH
facade.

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

## Radius-three one-constant route

`SMOL/RadiusThreeConstantRoute.lean` isolates the analytic route based on one
boundary constant:

```text
RadiusThreeBoundaryConstant C :=
  ||-zetaOne'(s)/zetaOne(s)|| <= C on |s - 3/2| = 3
```

The W9 radius-three zero-free disk and its conditional Cauchy derivative bound
were externally verified in source run `45016823546`. The target facade also
records the non-effective compactness statement that some finite `C` exists.

For a terminating certificate, the useful numerical reduction is:

```text
||zetaOne'(s)|| <= A
0 < delta <= ||zetaOne(s)||
--------------------------------
C = A / delta
```

Existence of an unspecified `C` alone does not prove the post-W9 Bernstein
successor. It must still be transported through the theta coordinate and fitted
inside every actual moment-energy window.

## Frozen goals O1–O4

The authoritative remaining route is frozen in
[`FROZEN_GOALS_O1_O4.md`](FROZEN_GOALS_O1_O4.md):

```text
O1  explicit rational radius-three modulus certificate A, delta
O2  effective center transport plus finite Taylor remainder
O3  explicit actual normalized-moment interval enclosures
O4  uniform post-W9 Strong-PNT Bernstein contraction
```

The order is fixed:

```text
O1 -> O2 -> O3 -> O4 -> ActualMomentEnergyStepFromNine <=> RH
```

These goals may not be silently replaced, weakened, or reordered by later
experiments or refactoring. An amendment requires an explicit user instruction.
The active microscopic goal is O1.

See also `CONSTANT_ROUTE_B_TIER.md` for the analytic context.

## External verification

`.github/workflows/closest-to-rh.yml` checks out the pinned private submodule,
installs Lean 4.33.0, obtains the pinned Mathlib cache, compiles the exact source
root and the compact `SMOL` facade, enforces exact theorem types, and prints
transitive axioms. It requires repository secret `SMOLL_SOURCE_TOKEN` with read
access to `randogelist/Smoll-Reemanian`.

The GitHub runner is currently unavailable, so target-side compilation of the
new constant-route facade is not yet evidenced. No local Lean or Lake execution
was performed.

```text
O1=OPEN
O2=OPEN_B_TIER_CANDIDATE_EXISTS
O3=OPEN
O4=OPEN
WITNESS_ADMISSION=OPEN
RH_PROVED=false
```
