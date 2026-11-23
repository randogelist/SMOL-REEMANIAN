import SmollReemanian.CertificateToRH

/-!
Exact-type regression surface for the compact certificate-to-RH facade.
This file introduces no theorem, axiom, witness, or candidate.
-/

set_option autoImplicit false
noncomputable section

namespace SmollReemanian
namespace CertificateToRH

open RH_HilbertLimit

example (N : ℕ) (hN : N ≤ 9) :
    ActualMomentEnergyWindow N :=
  w9Seed N hN

example :
    ActualMomentEnergyStepFromNine ↔ _root_.RiemannHypothesis :=
  successorIffRH

example (D : StrongPNTMomentEnclosure)
    (hcontract : StrongPNTBernsteinContraction D) :
    _root_.RiemannHypothesis :=
  nativeRH_of_strongPNTContraction D hcontract

example (h : DiscreteSoundRationalMassPackets) :
    _root_.RiemannHypothesis :=
  nativeRH_of_discretePacketSchedule h

end CertificateToRH
end SmollReemanian
