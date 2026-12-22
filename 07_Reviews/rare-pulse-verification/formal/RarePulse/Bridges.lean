import Mathlib

namespace RarePulse

/-- Appendix D, horizon: the affine difference is bounded by its smaller endpoint. -/
theorem endpoint_gap (a b c d y : ℝ) (hy : 0 ≤ y) (hy' : y ≤ 1) :
    min (a - c) (a + b - d) ≤ a + y * b - ((1 - y) * c + y * d) := by
  have h₀ := mul_le_mul_of_nonneg_left (min_le_left (a - c) (a + b - d))
    (sub_nonneg.mpr hy')
  have h₁ := mul_le_mul_of_nonneg_left (min_le_right (a - c) (a + b - d)) hy
  calc
    _ = (1 - y) * min (a - c) (a + b - d) + y * min (a - c) (a + b - d) := by ring
    _ ≤ (1 - y) * (a - c) + y * (a + b - d) := add_le_add h₀ h₁
    _ = _ := by ring

/-- The exponential is positive for every finite horizon. Conditional on the
two normalized series inequalities (not a proof of the CTMC model). -/
theorem horizon_gap (a b uc ug r τ witness competitor δ : ℝ)
    (hr : 0 ≤ r) (ht : 0 ≤ τ) (hδ : 0 < δ)
    (h₀ : δ ≤ a - uc / 2) (h₁ : δ ≤ a + b - ug)
    (hw : Real.exp (-2 * r * τ) * (a + Real.exp (-2 * r * τ) * b) ≤ witness)
    (hc : competitor ≤ Real.exp (-2 * r * τ) *
      ((1 - Real.exp (-2 * r * τ)) * (uc / 2) + Real.exp (-2 * r * τ) * ug)) :
    0 < Real.exp (-2 * r * τ) * δ ∧
      Real.exp (-2 * r * τ) * δ ≤ witness - competitor := by
  let y := Real.exp (-2 * r * τ)
  have hy : 0 < y := Real.exp_pos _
  have hy' : y ≤ 1 := by
    dsimp [y]
    rw [← Real.exp_zero]
    apply Real.exp_le_exp.mpr
    nlinarith [mul_nonneg hr ht]
  have hgap := (le_min h₀ h₁).trans (endpoint_gap a b (uc / 2) ug y hy.le hy')
  have hm := mul_le_mul_of_nonneg_left hgap hy.le
  change y * (a + y * b) ≤ witness at hw
  change competitor ≤ y * ((1 - y) * (uc / 2) + y * ug) at hc
  constructor
  · exact mul_pos hy hδ
  · change y * δ ≤ witness - competitor
    linarith [show y * δ ≤ y * (a + y * b) - y * ((1 - y) * (uc / 2) + y * ug) by
      simpa only [mul_sub] using hm]

/-- Appendix C partition deficit, represented by a chain of interval ends. -/
def lowerSum : ℝ → List ℝ → ℝ
  | _, [] => 0
  | a, b :: bs => (a - b) * b + lowerSum b bs

def squareSum : ℝ → List ℝ → ℝ
  | _, [] => 0
  | a, b :: bs => (a - b)^2 + squareSum b bs

def lastEnd : ℝ → List ℝ → ℝ
  | a, [] => a
  | _, b :: bs => lastEnd b bs

theorem partition_deficit (a : ℝ) (ends : List ℝ) :
    (a^2 - (lastEnd a ends)^2) / 2 - lowerSum a ends = squareSum a ends / 2 := by
  induction ends generalizing a with
  | nil => simp [lastEnd, lowerSum, squareSum]
  | cons b bs ih =>
    simp only [lastEnd, lowerSum, squareSum]
    linarith [ih b, show (a^2 - b^2) / 2 - (a - b)*b = (a - b)^2 / 2 by ring]

/-- Endpoint zero version of Appendix C. No monotonicity is needed for the identity. -/
theorem zero_end_deficit (a : ℝ) (ends : List ℝ) (h : lastEnd a ends = 0) :
    a^2 / 2 - lowerSum a ends = squareSum a ends / 2 := by
  simpa [h] using partition_deficit a ends

/-- Finite discrete Cauchy bound by induction: include the terminal endpoint in ends. -/
theorem partition_cauchy (a : ℝ) (ends : List ℝ) :
    (a - lastEnd a ends)^2 ≤ (ends.length : ℝ) * squareSum a ends := by
  induction ends generalizing a with
  | nil => simp [lastEnd, squareSum]
  | cons b bs ih =>
    simp only [lastEnd, squareSum, List.length_cons, Nat.cast_add, Nat.cast_one]
    have h := ih b
    have hn : 0 ≤ (bs.length : ℝ) := Nat.cast_nonneg _
    have hs : 0 ≤ squareSum b bs := by
      clear h ih
      induction bs generalizing b with
      | nil => simp [squareSum]
      | cons c cs hc => exact add_nonneg (sq_nonneg _) (hc c)
    -- For n=0 the remaining displacement is zero; for n>0 multiply
    -- the target by n, use n*S >= displacement² and a square.
    by_cases hz : bs.length = 0
    · have hn' : bs = [] := List.length_eq_zero.mp hz
      subst bs
      simp [lastEnd, squareSum]
    · have hp : 0 < (bs.length : ℝ) := by exact_mod_cast Nat.pos_of_ne_zero hz
      apply (mul_le_mul_left₀ hp).mp
      have hmul := mul_le_mul_of_nonneg_left h (show 0 ≤ (bs.length : ℝ) + 1 by linarith)
      nlinarith [sq_nonneg ((bs.length : ℝ) * (a - b) - (b - lastEnd b bs))]

/-- Mathlib's existing Taylor bounds give a slightly wider (but still sufficient)
enclosure than the paper's sharper 1/(2n+1) tail. -/
theorem logSeriesBounds (y : ℝ) (hy : 1 ≤ y) (n : ℕ) :
    let u := (y - 1) / (y + 1)
    let s := 2 * ∑ i ∈ Finset.range n, u^(2*i+1) / (2*(i:ℝ)+1)
    s ≤ Real.log y ∧ Real.log y ≤ s + 2*u^(2*n+1)/(1-u^2) := by
  dsimp only
  let u := (y - 1) / (y + 1)
  have hpos : 0 < y + 1 := by linarith
  have hu : 0 ≤ u := div_nonneg (by linarith) hpos.le
  have hu' : u < 1 := (div_lt_iff₀ hpos).2 (by linarith)
  have he : (1 + u) / (1 - u) = y := by
    dsimp [u]
    field_simp
    <;> ring
  have hl := Real.sum_range_le_log_div hu hu' n
  have hh := Real.log_div_le_sum_range_add hu hu' n
  rw [he] at hl hh
  change 2 * (∑ i ∈ Finset.range n, u^(2*i+1) / (2*(i:ℝ)+1)) ≤ Real.log y ∧
    Real.log y ≤ 2 * (∑ i ∈ Finset.range n, u^(2*i+1) / (2*(i:ℝ)+1)) +
      2*u^(2*n+1)/(1-u^2)
  constructor
  · linarith
  · linarith [show 2*u^(2*n+1)/(1-u^2) = 2*(u^(2*n+1)/(1-u^2)) by ring]

/-- Dyadic range reduction for positive arguments. -/
theorem log_dyadic (y : ℝ) (hy : 0 < y) (k : ℕ) :
    Real.log (2^k * y) = (k : ℝ) * Real.log 2 + Real.log y := by
  rw [Real.log_mul (by positivity) hy.ne', Real.log_pow]

/-- Reciprocal extension for positive arguments, cf. Appendix D. -/
theorem log_reciprocal (x : ℝ) : Real.log x⁻¹ = -Real.log x := Real.log_inv x

end RarePulse

#print axioms RarePulse.endpoint_gap
#print axioms RarePulse.horizon_gap
#print axioms RarePulse.partition_deficit
#print axioms RarePulse.zero_end_deficit
#print axioms RarePulse.partition_cauchy
#print axioms RarePulse.logSeriesBounds
#print axioms RarePulse.log_dyadic
#print axioms RarePulse.log_reciprocal
