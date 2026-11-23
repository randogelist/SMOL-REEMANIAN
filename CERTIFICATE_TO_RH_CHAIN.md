# Certificate-first theorem spine toward RH

This branch begins the source migration from the exact externally verified
`Smoll-Reemanian` state:

```text
source commit: d8004021983f45e22c4f1cc45e0bee8e8e665780
source tree:   10c1c769bf4f8cfc9d010fdfeb683b89616e1b52
Lean run:      45016846802
axiom audit:   53 targets, standard-only
```

No theorem has been strengthened and no premise has been removed.

## Migrated load-bearing chain

### 1. Finite W9 certificate seed

`W9Certificate/Actual.lean` provides, for `N ≤ 9`,

```lean
W9Certificate.actualVariation_eq_one
W9Certificate.cancellation_eq_zero
```

Thus the literal actual Bernstein rows have variation one through degree nine.

### 2. W9-seeded scalar energy window

`SmollReemanian/ActualMomentEnergyWindow.lean` converts the W9 variation seed to

```lean
actualMomentEnergyWindow_through_nine
actualMomentEnergyWindow_nine
```

and isolates the sole successor proposition

```lean
ActualMomentEnergyStepFromNine
```

with the verified equivalence

```lean
ACTUAL_MOMENT_ENERGY_STEP_FROM_NINE_IFF_NATIVE_RH
```

Hence

```text
W9 seed + all-degree successor  <=>  literal Mathlib RiemannHypothesis.
```

### 3. Strong-PNT contraction caller

`SmollReemanian/StrongPNTWindowHarness.lean` preserves the explicit enclosure
and fit premises:

```lean
StrongPNTMomentEnclosure
StrongPNTWindowFit
StrongPNTBernsteinContraction
```

The strongest caller is

```lean
nativeRH_of_strongPNTBernsteinContraction
```

No strong-PNT enclosure or contraction is constructed by the migrated source.

### 4. Countable finite-packet caller

`SmollReemanian/StrongPNTRationalDiscreteSchedule.lean` isolates a future
terminating generator target:

```lean
DiscreteSoundRationalMassPackets
```

Its strongest caller is

```lean
nativeRH_of_discreteSoundRationalMassPackets
```

Every packet check, finite mass lower bound, nominal soundness proof, degree
cofinality condition, and target bound remains explicit.

### 5. Compact target facade

`SmollReemanian/CertificateToRH.lean` exposes four endpoints:

```lean
CertificateToRH.w9Seed
CertificateToRH.successorIffRH
CertificateToRH.nativeRH_of_strongPNTContraction
CertificateToRH.nativeRH_of_discretePacketSchedule
```

The accompanying `CertificateToRHTypes.lean` and
`CertificateToRHAudit.lean` are prepared for exact-type compilation and
transitive axiom inspection when an external runner is available.

## Current migration boundary

The theorem bodies copied from the source repository are byte-preserved, but
the target repository does not yet contain their complete transitive import
closure. The first missing direct modules are:

```text
W9Certificate.Arithmetic
W9Certificate.Imported.AnchorHeight
AngularMaster.LowHeightGeometry
RH_HilbertLimit.ZeroBudgetCandidate
SmollReemanian.BernsteinMomentBridge
SmollReemanian.BernsteinUniformEnergyCriterion
SmollReemanian.StrongPNTRationalMassPacket
```

Their own transitive dependencies remain to be migrated from the same pinned
source commit. Therefore:

```text
MIGRATED_THEOREM_SPINE=YES
TARGET_IMPORT_CLOSURE=INCOMPLETE
TARGET_EXTERNAL_COMPILE=UNVERIFIED
WITNESS_ADMISSION=OPEN
RH_PROVED=false
```

No local Lean, Lake, or kernel execution was performed.
