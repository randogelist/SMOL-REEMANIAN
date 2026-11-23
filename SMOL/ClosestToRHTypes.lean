import SMOL.ClosestToRH

/-! Exact-type regression surface for the compact certificate-to-RH facade. -/

set_option autoImplicit false
noncomputable section

namespace SMOL

open RH_HilbertLimit

example (N : ℕ) (hN : N ≤ 9) : actualVariation N = 1 :=
  w9VariationSeed N hN

example (N : ℕ) (hN : N ≤ 9) :
    SmollReemanian.ActualMomentEnergyWindow N :=
  w9EnergyWindowSeed N hN

example :
    SmollReemanian.ActualMomentEnergyStepFromNine ↔
      _root_.RiemannHypothesis :=
  successorIffRH

example (D : SmollReemanian.StrongPNTMomentEnclosure)
    (hcontract : SmollReemanian.StrongPNTBernsteinContraction D) :
    _root_.RiemannHypothesis :=
  nativeRH_of_strongPNTContraction D hcontract

example (h : NativeCertificate) : _root_.RiemannHypothesis :=
  nativeRH_of_certificate h

example (h : SmollReemanian.DiscreteSoundRationalMassPackets) :
    _root_.RiemannHypothesis :=
  nativeRH_of_discretePackets h

end SMOL
