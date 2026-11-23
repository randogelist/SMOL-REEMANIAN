import W9Certificate.Actual
import SmollReemanian.ActualMomentEnergyWindow
import SmollReemanian.StrongPNTWindowHarness
import SmollReemanian.StrongPNTRationalDiscreteSchedule

/-!
# Compact certificate-first route to the literal RH proposition

This facade exposes only the strongest load-bearing statements in the verified
certificate chain. Every all-order analytic or packet-soundness premise remains
explicit. The file is migrated from theorem bodies externally verified at source
commit `d8004021983f45e22c4f1cc45e0bee8e8e665780`, but this target-repository
facade still requires a successful source-matched external compilation.

No local Lean or Lake execution is authorized.
-/

set_option autoImplicit false
noncomputable section

namespace SmollReemanian
namespace CertificateToRH

open RH_HilbertLimit

/-- W9 supplies the literal cap-one moment-energy windows through degree nine. -/
theorem w9Seed (N : ℕ) (hN : N ≤ 9) :
    ActualMomentEnergyWindow N :=
  actualMomentEnergyWindow_through_nine N hN

/-- The single all-degree successor obligation after W9 is exactly RH. -/
theorem successorIffRH :
    ActualMomentEnergyStepFromNine ↔ _root_.RiemannHypothesis :=
  ACTUAL_MOMENT_ENERGY_STEP_FROM_NINE_IFF_NATIVE_RH

/-- A semantic Strong-PNT Bernstein contraction discharges the successor and
therefore reaches the literal Mathlib RH proposition. -/
theorem nativeRH_of_strongPNTContraction
    (D : StrongPNTMomentEnclosure)
    (hcontract : StrongPNTBernsteinContraction D) :
    _root_.RiemannHypothesis :=
  nativeRH_of_strongPNTBernsteinContraction D hcontract

/-- A separately sound checked rational mass packet at every positive integer
precision level reaches literal native RH. The universal packet generator is
not constructed here. -/
theorem nativeRH_of_discretePacketSchedule
    (h : DiscreteSoundRationalMassPackets) :
    _root_.RiemannHypothesis :=
  nativeRH_of_discreteSoundRationalMassPackets h

end CertificateToRH
end SmollReemanian
