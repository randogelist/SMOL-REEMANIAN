import SMOL.RadiusThreeConstantRoute

/-!
Exact-type regression surface for the radius-three constant route.
No witness, numerical constant, or RH proof is introduced here.
-/

set_option autoImplicit false
noncomputable section

namespace SMOL

open SmollReemanian

example {s : ℂ}
    (hs : s ∈ Metric.closedBall (3 / 2 : ℂ) (3 : ℝ)) :
    riemannZeta₁ s ≠ 0 :=
  radiusThreeZetaOneNonvanishing hs

example (C : ℝ) (hC : RadiusThreeBoundaryConstant C) (n : ℕ) :
    ‖iteratedDeriv n regularizedPrimeLogDerivative (3 / 2 : ℂ)‖ ≤
      n.factorial * C / (3 : ℝ) ^ n :=
  radiusThreeAnchorDerivativeBound C hC n

example :
    ∃ C : ℝ, 0 ≤ C ∧ RadiusThreeBoundaryConstant C :=
  existsRadiusThreeBoundaryConstant

example :
    ∃ C : ℝ, 0 ≤ C ∧
      ∀ n : ℕ,
        ‖iteratedDeriv n regularizedPrimeLogDerivative (3 / 2 : ℂ)‖ ≤
          n.factorial * C / (3 : ℝ) ^ n :=
  existsRadiusThreeAnchorDerivativeEnvelope

example {A δ : ℝ} (B : RadiusThreeModulusBounds A δ) :
    RadiusThreeBoundaryConstant (A / δ) :=
  radiusThreeBoundaryConstant_of_modulusBounds B

end SMOL
