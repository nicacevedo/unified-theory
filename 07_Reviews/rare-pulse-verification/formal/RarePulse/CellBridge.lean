import RarePulse.Bridges

namespace RarePulse

/-- Closed unit cells cover the entire continuous bias domain, not a grid of devices. -/
theorem closed_cells (n : ℕ) (hn : 0 < n) (z : ℝ) (hz : 0 ≤ z) (hz' : z ≤ 1) :
    ∃ i : Fin n, (i.val:ℝ)/(n:ℝ) ≤ z ∧ z ≤ ((i.val:ℝ)+1)/(n:ℝ) := by
  have cover : ∀ m : ℕ, 0 < m → ∀ t : ℝ, 0 ≤ t → t ≤ (m:ℝ) →
      ∃ j : ℕ, j < m ∧ (j:ℝ) ≤ t ∧ t ≤ (j:ℝ)+1 := by
    intro m
    induction m with
    | zero => omega
    | succ m ih =>
      intro hm t ht ht'
      by_cases hm0 : m = 0
      · subst m
        refine ⟨0, by omega, ?_, ?_⟩
        · simpa using ht
        · simpa using ht'
      · by_cases htm : t ≤ (m:ℝ)
        · obtain ⟨j,hj,hj₁,hj₂⟩ := ih (by omega) t ht htm
          exact ⟨j, by omega, hj₁,hj₂⟩
        · exact ⟨m, by omega, le_of_lt (lt_of_not_ge htm), by simpa using ht'⟩
  have hn' : 0 < (n:ℝ) := by exact_mod_cast hn
  obtain ⟨j,hj,hj₁,hj₂⟩ := cover n hn (z*(n:ℝ))
    (mul_nonneg hz hn'.le) (by nlinarith [mul_nonneg (sub_nonneg.mpr hz') hn'.le])
  exact ⟨⟨j,hj⟩, (div_le_iff₀ hn').2 hj₁, (le_div_iff₀ hn').2 hj₂⟩

def psiR (t : ℝ) := (1-1/t)*Real.log t
def psiC (t : ℝ) := Real.log t-1+1/t

theorem psiR_mono (a b : ℝ) (ha : 1 ≤ a) (hab : a ≤ b) : psiR a ≤ psiR b := by
  have ha' : 0 < a := by linarith
  have hb' : 0 < b := by linarith
  have hrec : 1/b ≤ 1/a := by
    apply (div_le_div_iff₀ hb' ha').2
    linarith
  have hnon : 0 ≤ 1-1/a := by
    apply sub_nonneg.mpr
    apply (div_le_iff₀ ha').2
    simpa using ha
  exact mul_le_mul (sub_le_sub_left hrec 1) (Real.log_le_log ha' hab)
    (Real.log_nonneg ha) (hnon.trans (sub_le_sub_left hrec 1))

theorem psiC_mono (a b : ℝ) (ha : 1 ≤ a) (hab : a ≤ b) : psiC a ≤ psiC b := by
  have ha' : 0 < a := by linarith
  have hb' : 0 < b := by linarith
  have hlog := Real.log_le_sub_one_of_pos (div_pos ha' hb')
  rw [Real.log_div ha'.ne' hb'.ne'] at hlog
  have hrec : a/b - 1 ≤ 1/b - 1/a := by
    apply (mul_le_mul_right₀ (mul_pos ha' hb')).mp
    have h₁ := mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hab)
    calc
      (a/b-1)*(a*b) = a*a-a*b := by field_simp <;> ring
      _ ≤ a-b := by nlinarith
      _ = (1/b-1/a)*(a*b) := by field_simp <;> ring
  unfold psiC
  linarith

/-- A positive ratio is bounded when using an upper numerator and lower denominator.
Used at each endpoint in the continuous envelope; no device model assumed here. -/
theorem ratio_upper (a b c d : ℝ) (ha : 0 ≤ a) (hab : a ≤ b)
    (hd : 0 < d) (hdc : d ≤ c) : a/c ≤ b/d := by
  have hc : 0 < c := hd.trans_le hdc
  apply (div_le_div_iff₀ hc hd).2
  exact (mul_le_mul_of_nonneg_left hdc ha).trans
    (by
      -- a*d ≤ a*c ≤ b*c
      exact mul_le_mul_of_nonneg_right hab hc.le)

end RarePulse
#print axioms RarePulse.closed_cells
#print axioms RarePulse.psiR_mono
#print axioms RarePulse.psiC_mono
#print axioms RarePulse.ratio_upper
