# Certificate-first route to the Riemann hypothesis

The target repository pins the complete externally verified source closure at
`d8004021983f45e22c4f1cc45e0bee8e8e665780` and exposes a compact facade in
`SMOL/ClosestToRH.lean`.

## Exact chain

1. The finite W9 arithmetic certificate proves
   `actualVariation N = 1` for every `N <= 9`.
2. This gives `ActualMomentEnergyWindow N` through degree nine.
3. The remaining scalar successor proposition is
   `ActualMomentEnergyStepFromNine`.
4. The verified theorem
   `ACTUAL_MOMENT_ENERGY_STEP_FROM_NINE_IFF_NATIVE_RH` identifies that
   successor exactly with `_root_.RiemannHypothesis`.

## Two certificate interfaces closest to closure

### Strong-PNT interface

```lean
StrongPNTMomentEnclosure D
StrongPNTBernsteinContraction D
```

A proof of the contraction closes RH. The missing work is the actual
all-degree enclosure/window fit, not the already verified handoff.

### Native finite-packet interface

```lean
DiscreteSoundRationalMassPackets
```

This asks for one accepted rational mass packet at every positive integer
precision, together with explicit actual-mass and nominal-row soundness. A
proof of this proposition closes RH through the cofinal Bernstein-variation
criterion.

## Boundary

No uniform contraction, packet generator, or argument-free accepted witness is
constructed here. The source-side implications are externally verified; the
target-side submodule/facade compile awaits an available GitHub runner.
