import RarePulse.TwoLabelModel

namespace RarePulse
open Finset

/-- Appendix A source information loss `ℓ = -∑ (QᵀU)_{ym} log[U_{ym}/(π_y p_m)]`, in units
`r = 1`, for the fair source flipping at rate 1/2. Terms of an empty label vanish. -/
noncomputable def sourceLoss (U : Fin 2 → Fin 2 → ℝ) : ℝ :=
  -∑ y, ∑ m, (U (1-y) m-U y m)/2*Real.log (U y m/(1/2*mass U m))

section
variable {O : Type*} [Fintype O] {x : ℝ} {W : Fin 2 → Fin 2 → ℝ} {P : Fin 2 → O → ℝ}
  {K : O → Fin 2 → Fin 2 → ℝ} {U : Fin 2 → Fin 2 → ℝ}

/-- Both source states have positive probability on an occupied label. -/
theorem occupied_pos (h : TwoLabelModel x W P K U) (m : Fin 2) (hp : 0 < mass U m)
    (y : Fin 2) : 0 < U y m := by
  have key : ∀ s : Fin 2, 0 < U (1-s) m := by
    intro s
    have hb := bias_lt_one h s m hp
    have hm := mass_eq U s m
    unfold bias at hb
    rw [div_lt_one hp] at hb
    linarith
  have := key (1-y)
  rwa [sub_sub_cancel] at this

/-- Contribution of one label to the source loss. -/
noncomputable def labelLoss (U : Fin 2 → Fin 2 → ℝ) (m : Fin 2) : ℝ :=
  -∑ y, (U (1-y) m-U y m)/2*Real.log (U y m/(1/2*mass U m))

theorem sourceLoss_eq_sum (U : Fin 2 → Fin 2 → ℝ) :
    sourceLoss U = ∑ m, labelLoss U m := by
  unfold sourceLoss labelLoss; rw [sum_comm, sum_neg_distrib]

/-- Exact label contribution, for either source sign. -/
theorem labelLoss_eq (h : TwoLabelModel x W P K U) (s m : Fin 2) (hp : 0 < mass U m) :
    labelLoss U m = mass U m*bias U s m*atanhR (bias U s m) := by
  have h0 := occupied_pos h m hp 0
  have h1 := occupied_pos h m hp 1
  have hs := occupied_pos h m hp s
  have hs' := occupied_pos h m hp (1-s)
  have hq : 0 < 1/2*mass U m := by linarith
  have hm := mass_eq U s m
  have hr : (1+bias U s m)/(1-bias U s m) = U s m/U (1-s) m := by
    have hd : 1-bias U s m = 2*U (1-s) m/mass U m := by
      unfold bias; rw [eq_div_iff hp.ne', sub_mul, div_mul_cancel₀ _ hp.ne']; linarith
    have hn : 1+bias U s m = 2*U s m/mass U m := by
      unfold bias; rw [eq_div_iff hp.ne', add_mul, div_mul_cancel₀ _ hp.ne']; linarith
    rw [hd, hn]; field_simp
  unfold atanhR
  rw [hr, Real.log_div hs.ne' hs'.ne', mass_mul_bias s m hp]
  unfold labelLoss
  rw [Fin.sum_univ_two, Real.log_div h0.ne' hq.ne', Real.log_div h1.ne' hq.ne']
  fin_cases s <;> simp <;> ring

theorem labelLoss_nonneg (h : TwoLabelModel x W P K U) (m : Fin 2) : 0 ≤ labelLoss U m := by
  have hn : 0 ≤ mass U m := add_nonneg (h.law_nonneg 0 m) (h.law_nonneg 1 m)
  rcases hn.lt_or_eq with hp | hp
  · have hs : ∃ s, 0 ≤ bias U s m := by
      rcases le_total (U 0 m) (U 1 m) with hc | hc
      · exact ⟨1, div_nonneg (by simpa using hc) hn⟩
      · exact ⟨0, div_nonneg (by simpa using hc) hn⟩
    obtain ⟨s, hs⟩ := hs
    rw [labelLoss_eq h s m hp]
    exact mul_nonneg (mul_nonneg hn hs) (atanhR_nonneg _ hs (bias_lt_one h s m hp))
  · unfold labelLoss; simp [← hp]

theorem sourceLoss_nonneg (h : TwoLabelModel x W P K U) : 0 ≤ sourceLoss U := by
  rw [sourceLoss_eq_sum]; exact sum_nonneg fun m _ => labelLoss_nonneg h m

/-- `ℓ ≥ w atanh z` for every occupied label and either source sign. -/
theorem sourceLoss_ge (h : TwoLabelModel x W P K U) (s m : Fin 2) (hp : 0 < mass U m) :
    mass U m*bias U s m*atanhR (bias U s m) ≤ sourceLoss U := by
  rw [← labelLoss_eq h s m hp, sourceLoss_eq_sum]
  exact single_le_sum (fun m _ => labelLoss_nonneg h m) (mem_univ m)

/-- The closed form displayed in Appendix D, when both labels are occupied. -/
theorem sourceLoss_closed (h : TwoLabelModel x W P K U) (s m : Fin 2)
    (hp : 0 < mass U m) (hp1 : mass U m < 1) :
    let p := mass U m
    let w := p*bias U s m
    sourceLoss U = w/2*Real.log ((p+w)*(1-p+w)/((p-w)*(1-p-w))) := by
  have a := h.law_source s
  have b := h.law_source (1-s)
  rw [Fin.sum_univ_two] at a b
  have hm := mass_eq U s m
  have hm' := mass_eq U s (1-m)
  have hq : mass U (1-m) = 1-mass U m := by
    rw [hm, hm']; fin_cases m <;> simp at a b ⊢ <;> linarith
  have hqp : 0 < mass U (1-m) := by rw [hq]; linarith
  have e1 := occupied_pos h m hp s
  have e2 := occupied_pos h m hp (1-s)
  have e3 := occupied_pos h (1-m) hqp s
  have e4 := occupied_pos h (1-m) hqp (1-s)
  have hw := mass_mul_bias s m hp
  have hw' := mass_mul_bias s (1-m) hqp
  have hopp : U s (1-m)-U (1-s) (1-m) = -(U s m-U (1-s) m) := by
    fin_cases m <;> simp at a b ⊢ <;> linarith
  have hsum : sourceLoss U = labelLoss U m+labelLoss U (1-m) := by
    rw [sourceLoss_eq_sum, Fin.sum_univ_two]; fin_cases m <;> simp [add_comm]
  have conv : ∀ j, 0 < mass U j → labelLoss U j =
      (U s j-U (1-s) j)/2*(Real.log (U s j)-Real.log (U (1-s) j)) := by
    intro j hj
    have hq : 0 < 1/2*mass U j := by linarith
    unfold labelLoss
    rw [Fin.sum_univ_two, Real.log_div (occupied_pos h j hj 0).ne' hq.ne',
      Real.log_div (occupied_pos h j hj 1).ne' hq.ne']
    fin_cases s <;> simp <;> ring
  intro p w
  have n1 : p+w = 2*U s m := by simp only [p, w]; rw [hw]; linarith
  have n2 : p-w = 2*U (1-s) m := by simp only [p, w]; rw [hw]; linarith
  have n3 : 1-p+w = 2*U (1-s) (1-m) := by simp only [p, w]; rw [hw]; linarith
  have n4 : 1-p-w = 2*U s (1-m) := by simp only [p, w]; rw [hw]; linarith
  have hww : w = U s m-U (1-s) m := hw
  rw [hsum, conv m hp, conv (1-m) hqp, hopp, n1, n2, n3, n4, hww,
    show 2*U s m*(2*U (1-s) (1-m))/(2*U (1-s) m*(2*U s (1-m))) =
      U s m*U (1-s) (1-m)/(U (1-s) m*U s (1-m)) by field_simp,
    Real.log_div (mul_pos e1 e4).ne' (mul_pos e2 e3).ne',
    Real.log_mul e1.ne' e4.ne', Real.log_mul e2.ne' e3.ne']
  ring

/-- The pulse part of the power inequality, for a pulse charge `C` (per unit time, in
units `rθ`). This is the part not yet derived from the R or C charge definitions. -/
def PulseBound (c : Bool) (x C : ℝ) (U : Fin 2 → Fin 2 → ℝ) (s m : Fin 2) : Prop :=
  mass U m*bias U s m/(1-bias U s m)*psi c (tzero x (bias U s m)) ≤ C

/-- The source-loss term of `PowerBound` is discharged. What remains is the accounting
bound (acquisition + ℓ + pulse charge within budget) and the pulse lower bound. -/
theorem powerBound_of_pulse (c : Bool) (h : TwoLabelModel x W P K U) (C : ℝ)
    (hbudget : 20*x+sourceLoss U+C ≤ (budget:ℝ)) (s m : Fin 2) (hp : 0 < mass U m)
    (hpulse : PulseBound c x C U s m) : PowerBound c x U s m := by
  have := sourceLoss_ge h s m hp
  unfold PulseBound at hpulse
  unfold PowerBound
  linarith

theorem model_separation_of_pulse (q : Params) (u : Law) (gap : ℚ) (hw : witnessOK q u gap)
    (h : TwoLabelModel x W P K U) (C : ℝ) (hbudget : 20*x+sourceLoss U+C ≤ (budget:ℝ))
    (hpulse : ∀ s m, 0 < mass U m → mass U m ≤ 1/2 → 0 < bias U s m →
      PulseBound q.collision x C U s m) :
    modelScore U+2*(gap:ℝ) < scoreC u ∧ modelInfo U+(gap:ℝ) < infoG u :=
  model_separation q u gap hw h fun s m hp hp2 hz =>
    powerBound_of_pulse q.collision h C hbudget s m hp (hpulse s m hp hp2 hz)

end
end RarePulse
#print axioms RarePulse.occupied_pos
#print axioms RarePulse.labelLoss_eq
#print axioms RarePulse.sourceLoss_nonneg
#print axioms RarePulse.sourceLoss_ge
#print axioms RarePulse.sourceLoss_closed
#print axioms RarePulse.powerBound_of_pulse
#print axioms RarePulse.model_separation_of_pulse
