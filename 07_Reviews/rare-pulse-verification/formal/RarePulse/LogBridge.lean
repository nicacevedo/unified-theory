import RarePulse.Bridges
import RarePulse.Arithmetic

namespace RarePulse

/-- The rational polynomial is the real polynomial evaluated on the same input. -/
theorem rational_series_sound (q : ℚ) (hq : 1 ≤ q) :
    ((logSeries q).1 : ℝ) ≤ Real.log (q:ℝ) ∧
    Real.log (q:ℝ) ≤ ((logSeries q).2 : ℝ) := by
  have hq' : 1 ≤ (q:ℝ) := by exact_mod_cast hq
  have h := logSeriesBounds (q:ℝ) hq' 10
  unfold logSeries
  dsimp only
  push_cast
  exact h

/-- Real soundness of the dyadic interval used by the arithmetic checker. -/
theorem dyadic_interval_sound (k : ℕ) (y t : ℚ)
    (hy : 1 ≤ y) (ht : t = 2^k*y) :
    (((logSeries y).1+(k:ℚ)*(logSeries 2).1 : ℚ):ℝ) ≤ Real.log (t:ℝ) ∧
      Real.log (t:ℝ) ≤ (((logSeries y).2+(k:ℚ)*(logSeries 2).2 : ℚ):ℝ) := by
  have hyv : 0 < (y:ℝ) := by
    have : (1:ℝ) ≤ (y:ℝ) := by exact_mod_cast hy
    linarith
  have htv : (t:ℝ) = (2:ℝ)^k*(y:ℝ) := by exact_mod_cast ht
  have h := rational_series_sound y hy
  have h₂ := rational_series_sound 2 (by norm_num)
  -- Identify the cast rational 2 with the real literal used by log_dyadic.
  rw [show ((2:ℚ):ℝ) = 2 by norm_num] at h₂
  have hk : 0 ≤ (k:ℝ) := Nat.cast_nonneg _
  have hl := mul_le_mul_of_nonneg_left h₂.1 hk
  have hh := mul_le_mul_of_nonneg_left h₂.2 hk
  rw [htv, log_dyadic _ hyv k]
  push_cast
  constructor <;> linarith [h.1,h.2]

/-- Real soundness for each certified rational logarithm input, including inverses. -/
theorem rational_log_sound (x : ℚ) (h : logDomain x) :
    ((logBounds x).1 : ℝ) ≤ Real.log (x:ℝ) ∧
      Real.log (x:ℝ) ≤ ((logBounds x).2 : ℝ) := by
  by_cases hin : x < 1
  · simp only [logDomain, hin, if_true] at h
    cases he : reduced 64 (1/x) with
    | mk k y =>
      simp only [he] at h
      obtain ⟨hx,hy,_,ht⟩ := h
      have hb := dyadic_interval_sound k y (1/x) hy ht
      have hlog : Real.log (((1/x : ℚ)):ℝ) = -Real.log (x:ℝ) := by
        push_cast
        rw [one_div,Real.log_inv]
      rw [hlog] at hb
      simp only [logBounds, hin, if_true, he]
      push_cast at hb ⊢
      constructor <;> linarith [hb.1,hb.2]
  · simp only [logDomain, hin, if_false] at h
    cases he : reduced 64 x with
    | mk k y =>
      simp only [he] at h
      obtain ⟨hx,hy,_,ht⟩ := h
      have hb := dyadic_interval_sound k y x hy ht
      simpa only [logBounds, hin, if_false, he] using hb

/-- Signed flux bound without assuming the direction of the flux. -/
theorem flux_bound (v r : ℚ) (hr : logDomain r) :
    (v:ℝ)*Real.log (r:ℝ) ≤ (fluxUpper v r : ℝ) := by
  have h := rational_log_sound r hr
  unfold fluxUpper
  push_cast
  by_cases hv : 0 ≤ (v:ℝ)
  · exact (mul_le_mul_of_nonneg_left h.2 hv).trans (le_max_right _ _)
  · exact (mul_le_mul_of_nonpos_left h.1 (le_of_not_ge hv)).trans (le_max_left _ _)

end RarePulse

#print axioms RarePulse.rational_series_sound
#print axioms RarePulse.dyadic_interval_sound
#print axioms RarePulse.rational_log_sound
#print axioms RarePulse.flux_bound
