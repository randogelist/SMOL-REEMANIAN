# Frozen goals O1–O4

```text
FROZEN_GOALS_VERSION=1
STATUS=FROZEN
SCOPE=RADIUS_THREE_ONE_CONSTANT_ROUTE
PROJECT_GOAL=RIEMANN_HYPOTHESIS
ORDER=O1 -> O2 -> O3 -> O4 -> RH
ACTIVE_GOAL=O1
CHANGE_PROTOCOL=EXPLICIT_USER_INSTRUCTION_REQUIRED
```

These four statements are the authoritative remaining mathematical goals for
the radius-three constant route.  Initialization, compilation, refactoring,
new numerical experiments, and discovery of related lemmas do **not** alter,
replace, weaken, or reorder them.  A change requires an explicit user command
that identifies the replacement goal or amended statement.

Let

\[
P_{\mathrm{reg}}(s):=-\frac{\zeta_1'(s)}{\zeta_1(s)},
\qquad
S_3:=\left\{s\in\mathbb C:\left|s-\frac32\right|=3\right\}.
\]

Let `Window(N)` abbreviate
`SmollReemanian.ActualMomentEnergyWindow N`.

## O1 — Explicit radius-three modulus certificate

Construct explicit rational certificate data

\[
A\in\mathbb Q_{\ge0},
\qquad
\delta\in\mathbb Q_{>0},
\]

such that

\[
\boxed{
\forall s\in S_3,\qquad
\|\zeta_1'(s)\|\le A
\quad\land\quad
\delta\le\|\zeta_1(s)\|.
}
\tag{O1}
\]

Then define

\[
C:=\frac{A}{\delta},
\]

and obtain the checkable boundary estimate

\[
\forall s\in S_3,\qquad
\|P_{\mathrm{reg}}(s)\|\le C.
\]

Lean-facing target:

```lean
∃ A δ : ℚ,
  0 ≤ A ∧ 0 < δ ∧
  SMOL.RadiusThreeModulusBounds (A : ℝ) (δ : ℝ)
```

An abstract compactness proof that some real `C` exists does **not** close O1.
O1 requires explicit finite certificate data.

## O2 — Effective center transport and finite Taylor remainder

Assuming the explicit constant `C` supplied by O1, prove for every `n : ℕ`

\[
\boxed{
\left\|P_{\mathrm{reg}}^{(n)}\!\left(\frac12\right)\right\|
\le
\frac{n!\,C}{3^n}\left(\frac32\right)^{n+1}
=
\frac{3n!\,C}{2^{n+1}}.
}
\tag{O2a}
\]

Also construct an explicit, terminating remainder function
`R_{n,M}(C) ≥ 0` such that for all `n,M : ℕ`,

\[
\boxed{
\left\|
P_{\mathrm{reg}}^{(n)}\!\left(\frac12\right)
-
\sum_{m=0}^{M}
\frac{(-1)^m}{m!}
P_{\mathrm{reg}}^{(m+n)}\!\left(\frac32\right)
\right|
\le R_{n,M}(C),
}
\tag{O2b}
\]

where `R_{n,M}(C)` is explicitly bounded by rational data and tends to zero
as `M → ∞` for each fixed `n`.

O2 is not closed by a non-effective `HasSum` statement alone.  The finite
remainder bound O2b is required for the certificate route.

## O3 — Explicit actual normalized-moment enclosures

Using O1 and O2, construct for every `n : ℕ` finite rational data

\[
a_n\in\mathbb Q,
\qquad
\varepsilon_n\in\mathbb Q_{\ge0},
\]

such that

\[
\boxed{
\left|
\operatorname{actualNormalizedMoment}(n)-a_n
\right|
\le\varepsilon_n.
}
\tag{O3}
\]

The construction must visibly account for:

1. the regularized-prime term `P_reg`;
2. the exact `1/s` contribution;
3. the `Gamma_R'/Gamma_R` contribution;
4. the coordinate change `s = 1/2 + sqrt z`;
5. finite Taylor truncation and its O2 remainder;
6. normalization by `actualKappa`.

Lean-facing endpoint: construct an explicit
`SmollReemanian.StrongPNTMomentEnclosure` whose approximation and error fields
are justified by finite certificate data.

O3 is not closed by an exact symbolic identity without computable interval
radii.

## O4 — Uniform post-W9 Bernstein contraction

For the enclosure `D` constructed in O3, prove

\[
\boxed{
\forall N\ge9,\qquad
\operatorname{Window}(N)
\Longrightarrow
\mathsf{StrongPNTWindowFit}(D,N+1).
}
\tag{O4}
\]

Equivalently, establish

```lean
SmollReemanian.StrongPNTBernsteinContraction D
```

for the explicit enclosure `D` from O3.

The verified handoff then gives

\[
\mathsf{StrongPNTBernsteinContraction}(D)
\Longrightarrow
\mathsf{ActualMomentEnergyStepFromNine}
\Longleftrightarrow
\mathsf{RiemannHypothesis}.
\]

A degree-ten fit is a useful checkpoint but does not close O4.  O4 requires
the uniform statement for every `N ≥ 9`.

## Frozen dependency order

\[
\boxed{
\mathrm{O1}
\Longrightarrow
\mathrm{O2}
\Longrightarrow
\mathrm{O3}
\Longrightarrow
\mathrm{O4}
\Longrightarrow
\mathsf{ActualMomentEnergyStepFromNine}
\Longleftrightarrow
\mathsf{RiemannHypothesis}.
}
\]

## Current status

```text
O1=OPEN
O2=OPEN_B_TIER_CANDIDATE_EXISTS
O3=OPEN
O4=OPEN
WITNESS_ADMISSION=OPEN
RH_PROVED=false
```

Already established inputs, outside the open list:

```text
W9_RADIUS_THREE_ZERO_FREE_DISK=A_TIER_PASS
CONDITIONAL_RADIUS_THREE_CAUCHY_ANCHOR_BOUND=A_TIER_PASS
W9_MOMENT_ENERGY_WINDOWS_THROUGH_9=VERIFIED_SOURCE
SUCCESSOR_IFF_RH=VERIFIED_SOURCE
```
