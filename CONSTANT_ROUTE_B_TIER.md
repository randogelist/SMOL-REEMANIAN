# B-tier continuation: the radius-three constant route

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

## Existence versus certificate data

Compactness gives

\[
\exists C\ge0,\quad \mathsf{RadiusThreeBoundaryConstant}(C).
\]

This is non-effective. It proves a finite bound exists but does not reveal a
number that a terminating checker can store or compare.

A concrete route is to certify two real constants `A` and `delta` such that
on the boundary sphere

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
certificate still needs:

1. a quantitative transport from `P_reg` to the literal theta logarithmic
   moments at `z=0`;
2. explicit archimedean and square-coordinate terms;
3. finite truncation errors;
4. a proof that the resulting moment interval fits every exact Bernstein
   window.

Therefore

```text
SOME_FINITE_C_EXISTS          established at B-tier candidate level
EXPLICIT_CHECKABLE_C          open
C_TO_ACTUAL_MOMENT_ENCLOSURE  open
ENCLOSURE_TO_ALL_WINDOWS      open
WITNESS_ADMISSION             open
RH_PROVED                     false
```

## Next microscopic target

Construct explicit rational bounds `A` and `delta` on the radius-three sphere.
This is the smallest quantitative endpoint on the constant route. Once those
are available, `C=A/delta` is finite certificate data and can feed the Cauchy,
Taylor, moment-enclosure, and Bernstein-window stages.
