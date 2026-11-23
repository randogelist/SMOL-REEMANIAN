# B-tier continuation: the radius-three constant route

## Frozen scope

The authoritative remaining statements are frozen in
`FROZEN_GOALS_O1_O4.md` and are referenced here by the fixed identifiers
O1, O2, O3, and O4.  This document supplies derivational context only; it does
not alter, weaken, replace, or reorder those goals.

```text
ORDER=O1 -> O2 -> O3 -> O4 -> RH
ACTIVE_GOAL=O1
CHANGE_PROTOCOL=EXPLICIT_USER_INSTRUCTION_REQUIRED
```

## The one-constant input

Let

\[
P_{\mathrm{reg}}(s)=-\frac{\zeta_1'(s)}{\zeta_1(s)}.
\]

The route uses one boundary-norm constant

\[
\boxed{
C\ge0,\qquad
\|P_{\mathrm{reg}}(s)\|\le C
\quad\text{for }|s-\tfrac32|=3.
}
\]

In Lean this is `SMOL.RadiusThreeBoundaryConstant C`.

## Verified source input

Source commit `bb8765e9457b87ffa45424aa5e8a364cd8d8c642` passed external run
`45016823546`. It establishes:

1. W9 excludes zeros of `riemannZeta₁` from the closed disk
   `|s-3/2| <= 3`.
2. The regularized prime logarithmic derivative is differentiable throughout
   that disk.
3. Any boundary constant `C` gives the Cauchy estimate

\[
\left\|P_{\mathrm{reg}}^{(n)}(\tfrac32)\right\|
\le \frac{n!\,C}{3^n}.
\]

The target file reproduces this theorem route for target-side replay, but the
new target commit is not A-tier until its own external compilation and axiom
audit pass.

## O1 — existence versus certificate data

Compactness gives

\[
\exists C\ge0,\quad \mathsf{RadiusThreeBoundaryConstant}(C).
\]

This is non-effective. It proves a finite bound exists but does not reveal a
number that a terminating checker can store or compare, so it does not close
O1.

O1 requires explicit rational `A` and `delta` such that on the boundary sphere

\[
\|\zeta_1'(s)\|\le A,
\qquad
0<\delta\le\|\zeta_1(s)\|.
\]

Then

\[
\boxed{C=A/\delta.}
\]

This finite reduction is encoded by `SMOL.RadiusThreeModulusBounds A delta`
and `SMOL.radiusThreeBoundaryConstant_of_modulusBounds`.

## O2 — effective center transport

The intended bound is

\[
\left\|P_{\mathrm{reg}}^{(n)}(\tfrac12)\right\|
\le
\frac{n!C}{3^n}\left(\frac32\right)^{n+1}
=
\frac{3n!C}{2^{n+1}}.
\]

O2 additionally requires a finite, rationally bounded Taylor remainder after
truncation.  Exact `HasSum` transport without that finite remainder is not O2.

## O3 — actual moment enclosure

O3 requires finite rational `a_n` and `epsilon_n >= 0` satisfying

\[
|\operatorname{actualNormalizedMoment}(n)-a_n|\le\varepsilon_n,
\]

with every regularized-prime, archimedean, square-coordinate, truncation, and
`actualKappa` normalization error accounted for explicitly.

## O4 — uniform Bernstein contraction

O4 requires the explicit enclosure `D` from O3 to satisfy

\[
\forall N\ge9,\quad
\mathsf{Window}(N)\Longrightarrow
\mathsf{StrongPNTWindowFit}(D,N+1).
\]

Equivalently, prove `StrongPNTBernsteinContraction D`.  The already verified
handoff gives the post-W9 successor and then the literal Riemann hypothesis.
A W10 fit is a checkpoint only and does not close O4.

## Why an unspecified C does not yet close RH

The scalar successor needed after W9 is

\[
\forall N\ge9,
\quad
\mathsf{ActualMomentEnergyWindow}(N)
\Longrightarrow
\mathsf{ActualMomentEnergyWindow}(N+1).
\]

Existence of some `C` controls derivatives at the shifted prime anchor, but a
certificate still needs O1, O2, O3, and O4 in their frozen order.

```text
O1_EXPLICIT_CHECKABLE_A_DELTA          OPEN
O2_EFFECTIVE_CENTER_AND_FINITE_TAIL    OPEN_B_TIER_CANDIDATE_EXISTS
O3_ACTUAL_MOMENT_ENCLOSURE             OPEN
O4_UNIFORM_BERNSTEIN_CONTRACTION       OPEN
WITNESS_ADMISSION                      OPEN
RH_PROVED                              false
```

## Active microscopic target

O1: construct explicit rational bounds `A` and `delta` on the radius-three
sphere. Once those are available, `C=A/delta` is finite certificate data and
feeds O2.
