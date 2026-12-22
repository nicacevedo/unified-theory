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

noncomputable def psiR (t : ℝ) := (1-1/t)*Real.log t
noncomputable def psiC (t : ℝ) := Real.log t-1+1/t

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
    have h₁ := mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hab)
    have hm : (a/b-1)*(a*b) ≤ (1/b-1/a)*(a*b) := calc
      (a/b-1)*(a*b) = a*a-a*b := by field_simp <;> ring
      _ ≤ a-b := by nlinarith
      _ = (1/b-1/a)*(a*b) := by field_simp <;> ring
    by_contra! hbad
    have hp := mul_pos (sub_pos.mpr hbad) (mul_pos ha' hb')
    nlinarith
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

namespace RarePulse

/-- Eq. (env), with the left endpoint extended continuously by the mass cap. -/
noncomputable def pstar (x z : ℝ) : ℝ :=
  if z = 0 then 1/2 else min (1/2) (x*(1-z)/(2*z))

noncomputable def tzero (x z : ℝ) : ℝ := 2*z/(x*(1-z^2))

theorem pstar_anti (x a b : ℝ) (hx : 0 ≤ x) (ha : 0 ≤ a) (hab : a ≤ b) :
    pstar x b ≤ pstar x a := by
  by_cases hza : a = 0
  · rw [show pstar x a = 1/2 from if_pos hza]
    unfold pstar
    split
    · rfl
    · exact min_le_left _ _
  · have hap : 0 < a := lt_of_le_of_ne ha (Ne.symm hza)
    have hbp : 0 < b := hap.trans_le hab
    rw [pstar,if_neg hbp.ne',pstar,if_neg hza]
    apply min_le_min (le_refl _)
    apply (div_le_div_iff₀ (by positivity : 0 < 2*b) (by positivity : 0 < 2*a)).2
    nlinarith [mul_nonneg hx (sub_nonneg.mpr hab)]

theorem tzero_mono (x a b : ℝ) (hx : 0 < x) (ha : 0 ≤ a)
    (hab : a ≤ b) (hb : b < 1) : tzero x a ≤ tzero x b := by
  have hb₀ : 0 ≤ b := ha.trans hab
  have hden : 0 < x*(1-b^2) := mul_pos hx (by nlinarith)
  have hab₂ : a^2 ≤ b^2 := by nlinarith [mul_nonneg (sub_nonneg.mpr hab) (add_nonneg ha hb₀)]
  unfold tzero
  exact ratio_upper _ _ _ _ (by linarith) (by linarith) hden
    (mul_le_mul_of_nonneg_left (sub_le_sub_left hab₂ 1) hx.le)

/-- Maximum of the quadratic over a closed cell. -/
theorem quadratic_cell (l z h : ℝ) (hl : l ≤ z) (hh : z ≤ h) :
    z*(1-z) ≤ if l ≤ 1/2 ∧ 1/2 ≤ h then 1/4
      else max (l*(1-l)) (h*(1-h)) := by
  split
  · nlinarith [sq_nonneg (z-1/2)]
  · rename_i hv
    by_cases hleft : l ≤ 1/2
    · have hr : h < 1/2 := lt_of_not_ge (fun h₁ => hv ⟨hleft,h₁⟩)
      apply le_trans _ (le_max_right _ _)
      nlinarith [mul_nonneg (sub_nonneg.mpr hh) (show 0 ≤ 1-z-h by linarith)]
    · have hr : 1/2 < l := lt_of_not_ge hleft
      apply le_trans _ (le_max_left _ _)
      nlinarith [mul_nonneg (sub_nonneg.mpr hl) (show 0 ≤ z+l-1 by linarith)]

noncomputable def ratio0 (z : ℝ) : ℝ :=
  1/2+z^2/12+z^4/30+z^6*(694/1000-1/2-1/12-1/30)

theorem ratio0_mono (l h : ℝ) (hl : 0 ≤ l) (hh : l ≤ h) :
    ratio0 l ≤ ratio0 h := by
  unfold ratio0
  have h₂ : l^2 ≤ h^2 := pow_le_pow_left₀ hl hh 2
  have h₄ : l^4 ≤ h^4 := pow_le_pow_left₀ hl hh 4
  have h₆ : l^6 ≤ h^6 := pow_le_pow_left₀ hl hh 6
  linarith

/-- Combine both safe numerator/denominator bounds in Appendix D. The
hypotheses name the already-derived real-envelope premises, so this is
not a two-label CTMC converse by itself. -/
theorem two_branch_envelope (C n₁ n₂ d₁ d₂ N₁ N₂ D₁ D₂ : ℝ)
    (hC : C ≤ min (n₁/d₁) (n₂/d₂))
    (hn₁ : 0 ≤ n₁) (hn₂ : 0 ≤ n₂)
    (hN₁ : n₁ ≤ N₁) (hN₂ : n₂ ≤ N₂)
    (hD₁ : 0 < D₁) (hD₂ : 0 < D₂)
    (hd₁ : D₁ ≤ d₁) (hd₂ : D₂ ≤ d₂) :
    C ≤ min (N₁/D₁) (N₂/D₂) := by
  exact le_min ((hC.trans (min_le_left _ _)).trans (ratio_upper _ _ _ _ hn₁ hN₁ hD₁ hd₁))
    ((hC.trans (min_le_right _ _)).trans (ratio_upper _ _ _ _ hn₂ hN₂ hD₂ hd₂))

end RarePulse

#print axioms RarePulse.pstar_anti
#print axioms RarePulse.tzero_mono
#print axioms RarePulse.quadratic_cell
#print axioms RarePulse.ratio0_mono
#print axioms RarePulse.two_branch_envelope
