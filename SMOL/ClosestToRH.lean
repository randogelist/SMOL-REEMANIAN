import SmollReemanian.StrongTheorems

/-!
# Closest verified certificate-to-RH surface

This module exposes only theorem aliases whose source bodies belong to the
externally verified source commit pinned by the repository submodule.
Every global certificate, Strong-PNT contraction, and packet-soundness premise
remains explicit. Nothing here constructs an accepted witness or proves RH
without a premise.
-/

set_option autoImplicit false
noncomputable section

namespace SMOL

open RH_HilbertLimit

/-- W9 supplies variation one through the finite degree-nine cutoff. -/
theorem w9VariationSeed (N : ℕ) (hN : N ≤ 9) :
    actualVariation N = 1 :=
  W9Certificate.actualVariation_eq_one N hN

/-- W9 supplies the exact cap-one moment-energy windows through degree nine. -/
theorem w9EnergyWindowSeed (N : ℕ) (hN : N ≤ 9) :
    SmollReemanian.ActualMomentEnergyWindow N :=
  SmollReemanian.actualMomentEnergyWindow_through_nine N hN

/-- The single scalar successor after the W9 seed is exactly equivalent to the
literal Mathlib Riemann-hypothesis proposition. -/
theorem successorIffRH :
    SmollReemanian.ActualMomentEnergyStepFromNine ↔
      _root_.RiemannHypothesis :=
  SmollReemanian.ACTUAL_MOMENT_ENERGY_STEP_FROM_NINE_IFF_NATIVE_RH

/-- A semantic Strong-PNT Bernstein contraction closes literal RH. -/
theorem nativeRH_of_strongPNTContraction
    (D : SmollReemanian.StrongPNTMomentEnclosure)
    (hcontract : SmollReemanian.StrongPNTBernsteinContraction D) :
    _root_.RiemannHypothesis :=
  SmollReemanian.StrongTheorems.nativeRH_of_semanticStrongPNT D hcontract

/-- The finite/countable three-stage certificate target used by the native
transport. Its soundness fields are not constructed by this abbreviation. -/
abbrev NativeCertificate : Prop :=
  SmollReemanian.StrongTheorems.NativeThreeStageCertificate

/-- A semantically sound native three-stage certificate closes literal RH. -/
theorem nativeRH_of_certificate
    (h : NativeCertificate) :
    _root_.RiemannHypothesis :=
  SmollReemanian.StrongTheorems.nativeRH_of_threeStageCertificate h

/-- Equivalent direct name for the actual countable rational-packet premise. -/
theorem nativeRH_of_discretePackets
    (h : SmollReemanian.DiscreteSoundRationalMassPackets) :
    _root_.RiemannHypothesis :=
  SmollReemanian.nativeRH_of_discreteSoundRationalMassPackets h

end SMOL
