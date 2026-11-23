import SmollReemanian.StrongPNTXiLogDerivative
import W9Certificate.Imported.AnchorHeight
import Mathlib.Analysis.Complex.Liouville
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
# Radius-three constant route

This file isolates the earlier "just one constant" route.

The source-verified part is the W9 zero-free disk of radius three around
`s = 3/2`, together with the conditional Cauchy derivative estimate from a
boundary constant `C`.

Compactness gives existence of some finite `C`, but this is non-effective.
For a terminating arithmetic certificate we still need a checkable value,
for example from explicit constants `A` and `delta` satisfying

* `||zetaOne'(s)|| <= A`, and
* `delta <= ||zetaOne(s)||`

on the boundary sphere.  Then `C = A / delta`.

No theorem in this file claims that existence of an unspecified constant alone
implies the Bernstein successor or the Riemann hypothesis.  Target-side Lean
verification remains external-only.
-/

set_option autoImplicit false
noncomputable section

namespace SMOL

open SmollReemanian

/-- W9 plus the trivial-zero classification excludes every zero of the entire
zeta-one factor from the closed radius-three disk centered at `3/2`. -/
theorem radiusThreeZetaOneNonvanishing
    {s : ℂ}
    (hs : s ∈ Metric.closedBall (3 / 2 : ℂ) (3 : ℝ)) :
    riemannZeta₁ s ≠ 0 := by
  intro hzeta1
  have hnorm :
      ‖s - (3 / 2 : ℂ)‖ ≤ (3 : ℝ) := by
    simpa only [Metric.mem_closedBall, dist_eq_norm] using hs
  have hreAbs :
      |s.re - (3 / 2 : ℝ)| ≤ (3 : ℝ) := by
    calc
      |s.re - (3 / 2 : ℝ)| =
          |(s - (3 / 2 : ℂ)).re| := by norm_num [Complex.sub_re]
      _ ≤ ‖s - (3 / 2 : ℂ)‖ := Complex.abs_re_le_norm _
      _ ≤ (3 : ℝ) := hnorm
  have himAbs :
      |s.im| ≤ (3 : ℝ) := by
    calc
      |s.im| = |(s - (3 / 2 : ℂ)).im| := by norm_num [Complex.sub_im]
      _ ≤ ‖s - (3 / 2 : ℂ)‖ := Complex.abs_im_le_norm _
      _ ≤ (3 : ℝ) := hnorm
  have hreLower : (-3 / 2 : ℝ) ≤ s.re := by
    have hleft := (abs_le.mp hreAbs).1
    linarith
  have hs1 : s ≠ 1 := by
    intro h
    subst s
    simpa using hzeta1
  have hzeta : riemannZeta s = 0 := by
    rw [riemannZeta_eq_inv_sub_mul hs1, hzeta1, mul_zero]
  have hnotTrivial :
      ¬ ∃ n : ℕ, s = -2 * ((n : ℂ) + 1) := by
    rintro ⟨n, hn⟩
    have hreEq : s.re = -2 * ((n : ℝ) + 1) := by
      simpa using congrArg Complex.re hn
    have hn0 : (0 : ℝ) ≤ (n : ℝ) := Nat.cast_nonneg n
    linarith
  have hnontrivial : AWPIRH.NontrivialZero s :=
    ⟨hzeta, hnotTrivial, hs1⟩
  have hxi : AWPIRH.xi s = 0 :=
    AWPIRH.xi_zero_of_nontrivialZero hnontrivial
  have hheight :=
    AngularMaster.actual_xi_zero_thirteen_halves_lt_abs_im hxi
  linarith

/-- The regularized prime logarithmic derivative is differentiable throughout
the closed radius-three disk. -/
theorem regularizedPrimeDifferentiableOnRadiusThree :
    DifferentiableOn ℂ regularizedPrimeLogDerivative
      (Metric.closedBall (3 / 2 : ℂ) (3 : ℝ)) := by
  intro s hs
  have hzeta1 : riemannZeta₁ s ≠ 0 :=
    radiusThreeZetaOneNonvanishing hs
  have hzeta1Analytic : AnalyticAt ℂ riemannZeta₁ s := by
    have hglobal : AnalyticOnNhd ℂ riemannZeta₁ Set.univ :=
      differentiable_riemannZeta₁.differentiableOn.analyticOnNhd isOpen_univ
    exact hglobal s (by simp)
  have hquot :
      AnalyticAt ℂ
        (fun w : ℂ => deriv riemannZeta₁ w / riemannZeta₁ w) s :=
    hzeta1Analytic.deriv.div hzeta1Analytic hzeta1
  have hreg : AnalyticAt ℂ regularizedPrimeLogDerivative s := by
    unfold regularizedPrimeLogDerivative
    apply AnalyticAt.congr hquot.neg
    filter_upwards with w
    rfl
  exact hreg.differentiableAt.differentiableWithinAt

/-- The single boundary-norm constant used by the radius-three route. -/
def RadiusThreeBoundaryConstant (C : ℝ) : Prop :=
  ∀ s ∈ Metric.sphere (3 / 2 : ℂ) (3 : ℝ),
    ‖regularizedPrimeLogDerivative s‖ ≤ C

/-- One boundary constant gives all derivative bounds at the shifted prime
anchor by Cauchy's estimate. -/
theorem radiusThreeAnchorDerivativeBound
    (C : ℝ) (hC : RadiusThreeBoundaryConstant C) (n : ℕ) :
    ‖iteratedDeriv n regularizedPrimeLogDerivative (3 / 2 : ℂ)‖ ≤
      n.factorial * C / (3 : ℝ) ^ n := by
  have hdiff :
      DiffContOnCl ℂ regularizedPrimeLogDerivative
        (Metric.ball (3 / 2 : ℂ) (3 : ℝ)) :=
    DifferentiableOn.diffContOnCl_ball
      regularizedPrimeDifferentiableOnRadiusThree
      (by exact subset_rfl)
  exact
    Complex.norm_iteratedDeriv_le_of_forall_mem_sphere_norm_le
      n (by norm_num : (0 : ℝ) < 3) hdiff hC

/-- Compactness gives some finite nonnegative boundary constant.  This is
mathematical existence, not an executable numerical certificate. -/
theorem existsRadiusThreeBoundaryConstant :
    ∃ C : ℝ, 0 ≤ C ∧ RadiusThreeBoundaryConstant C := by
  let S : Set ℂ := Metric.sphere (3 / 2 : ℂ) (3 : ℝ)
  have hScompact : IsCompact S := by
    unfold S
    exact isCompact_sphere (3 / 2 : ℂ) (3 : ℝ)
  have hSnonempty : S.Nonempty := by
    unfold S
    exact NormedSpace.sphere_nonempty.mpr
      (by norm_num : (0 : ℝ) ≤ 3)
  have hcont :
      ContinuousOn (fun s : ℂ => ‖regularizedPrimeLogDerivative s‖) S := by
    have hc :
        ContinuousOn regularizedPrimeLogDerivative
          (Metric.closedBall (3 / 2 : ℂ) (3 : ℝ)) :=
      regularizedPrimeDifferentiableOnRadiusThree.continuousOn
    have hsphere :
        S ⊆ Metric.closedBall (3 / 2 : ℂ) (3 : ℝ) := by
      intro s hs
      exact sphere_subset_closedBall (by simpa [S] using hs)
    exact continuous_norm.comp_continuousOn (hc.mono hsphere)
  obtain ⟨x, hxS, hxmax⟩ :=
    hScompact.exists_isMaxOn hSnonempty hcont
  refine ⟨‖regularizedPrimeLogDerivative x‖, norm_nonneg _, ?_⟩
  intro s hs
  exact hxmax (by simpa [S] using hs)

/-- A direct package of the non-effective all-order anchor envelope. -/
theorem existsRadiusThreeAnchorDerivativeEnvelope :
    ∃ C : ℝ, 0 ≤ C ∧
      ∀ n : ℕ,
        ‖iteratedDeriv n regularizedPrimeLogDerivative (3 / 2 : ℂ)‖ ≤
          n.factorial * C / (3 : ℝ) ^ n := by
  rcases existsRadiusThreeBoundaryConstant with ⟨C, hC0, hC⟩
  exact ⟨C, hC0, fun n => radiusThreeAnchorDerivativeBound C hC n⟩

/-- A finite numerical route to the one constant: upper-bound the derivative
and lower-bound the nonzero zeta-one modulus on the boundary sphere. -/
structure RadiusThreeModulusBounds (A δ : ℝ) : Prop where
  amplitude_nonneg : 0 ≤ A
  gap_pos : 0 < δ
  derivative_upper : ∀ s ∈ Metric.sphere (3 / 2 : ℂ) (3 : ℝ),
    ‖deriv riemannZeta₁ s‖ ≤ A
  value_lower : ∀ s ∈ Metric.sphere (3 / 2 : ℂ) (3 : ℝ),
    δ ≤ ‖riemannZeta₁ s‖

/-- Explicit modulus bounds produce the boundary constant `C = A / δ`. -/
theorem radiusThreeBoundaryConstant_of_modulusBounds
    {A δ : ℝ} (B : RadiusThreeModulusBounds A δ) :
    RadiusThreeBoundaryConstant (A / δ) := by
  intro s hs
  have hden0 : 0 < ‖riemannZeta₁ s‖ :=
    B.gap_pos.trans_le (B.value_lower s hs)
  unfold regularizedPrimeLogDerivative
  rw [norm_neg, logDeriv_apply, norm_div]
  apply (div_le_div_iff₀ hden0 B.gap_pos).2
  calc
    ‖deriv riemannZeta₁ s‖ * δ =
        δ * ‖deriv riemannZeta₁ s‖ := by ring
    _ ≤ δ * A :=
      mul_le_mul_of_nonneg_left (B.derivative_upper s hs) B.gap_pos.le
    _ ≤ ‖riemannZeta₁ s‖ * A :=
      mul_le_mul_of_nonneg_right (B.value_lower s hs) B.amplitude_nonneg
    _ = A * ‖riemannZeta₁ s‖ := by ring

end SMOL
