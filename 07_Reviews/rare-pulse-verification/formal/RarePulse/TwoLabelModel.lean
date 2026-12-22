import RarePulse.SeparationBridge

namespace RarePulse
open Finset

/-- Law of (source, new memory label) just after an acquisition attempt. -/
noncomputable def postLaw {O : Type*} [Fintype O] (P : Fin 2 → O → ℝ)
    (K : O → Fin 2 → Fin 2 → ℝ) (U : Fin 2 → Fin 2 → ℝ) (y j : Fin 2) : ℝ :=
  ∑ i, ∑ o, U y i*P y o*K o i j

/-- A stationary two-label memory in the manuscript's model, in units `r = 1`: the source
flips at rate 1/2, attempts occur at rate `x`, a mark `o` is drawn from `P y`, and the
memory is updated by `K o`; between attempts it follows the source-independent generator
`W`. The mark alphabet, kernels and rates are arbitrary. `U` is the joint stationary law. -/
structure TwoLabelModel {O : Type*} [Fintype O] (x : ℝ) (W : Fin 2 → Fin 2 → ℝ)
    (P : Fin 2 → O → ℝ) (K : O → Fin 2 → Fin 2 → ℝ) (U : Fin 2 → Fin 2 → ℝ) : Prop where
  rate_pos : 0 < x
  gen_nonneg : ∀ i j, i ≠ j → 0 ≤ W i j
  gen_row : ∀ i, ∑ j, W i j = 0
  mark_nonneg : ∀ y o, 0 ≤ P y o
  mark_sum : ∀ y, ∑ o, P y o = 1
  ker_nonneg : ∀ o i j, 0 ≤ K o i j
  ker_sum : ∀ o i, ∑ j, K o i j = 1
  law_nonneg : ∀ y i, 0 ≤ U y i
  law_source : ∀ y, ∑ i, U y i = 1/2
  /-- `QᵀU + UW + x(J-U) = 0`. -/
  stationary : ∀ y j, (U (1-y) j-U y j)/2+∑ i, U y i*W i j+x*(postLaw P K U y j-U y j) = 0

section
variable {O : Type*} [Fintype O] {x : ℝ} {W : Fin 2 → Fin 2 → ℝ} {P : Fin 2 → O → ℝ}
  {K : O → Fin 2 → Fin 2 → ℝ} {U : Fin 2 → Fin 2 → ℝ}

theorem postLaw_nonneg (h : TwoLabelModel x W P K U) (y j : Fin 2) :
    0 ≤ postLaw P K U y j :=
  sum_nonneg fun i _ => sum_nonneg fun o _ =>
    mul_nonneg (mul_nonneg (h.law_nonneg y i) (h.mark_nonneg y o)) (h.ker_nonneg o i j)

/-- An attempt leaves the source marginal unchanged. -/
theorem postLaw_source (h : TwoLabelModel x W P K U) (y : Fin 2) :
    ∑ j, postLaw P K U y j = 1/2 := by
  unfold postLaw
  rw [sum_comm, ← h.law_source y]
  refine sum_congr rfl fun i _ => ?_
  rw [sum_comm]
  calc ∑ o, ∑ j, U y i*P y o*K o i j = ∑ o, U y i*P y o := by
        refine sum_congr rfl fun o _ => ?_
        rw [← mul_sum, h.ker_sum, mul_one]
    _ = U y i := by rw [← mul_sum, h.mark_sum, mul_one]

/-- Mass of a label, and its posterior bias towards source state `s`. -/
def mass (U : Fin 2 → Fin 2 → ℝ) (m : Fin 2) : ℝ := U 0 m+U 1 m
noncomputable def bias (U : Fin 2 → Fin 2 → ℝ) (s m : Fin 2) : ℝ :=
  (U s m-U (1-s) m)/mass U m

/-- The four scalar equations/inequalities for one label `m` and source sign `s`. -/
theorem label_balance (h : TwoLabelModel x W P K U) (s m : Fin 2) :
    ∃ a k Jp Jn : ℝ, 0 ≤ a ∧ a ≤ k ∧ 0 ≤ Jp ∧ Jp ≤ 1/2 ∧ 0 ≤ Jn ∧
      (U (1-s) m-U s m)/2+a/2-k*U s m+x*(Jp-U s m) = 0 ∧
      (U s m-U (1-s) m)/2+a/2-k*U (1-s) m+x*(Jn-U (1-s) m) = 0 := by
  have hJ := postLaw_source h s
  have h0 := postLaw_nonneg h s (1-m)
  have g1 := h.gen_nonneg (1-m) m (by fin_cases m <;> decide)
  have g2 := h.gen_nonneg m (1-m) (by fin_cases m <;> decide)
  have r := h.gen_row m
  have e1 := h.stationary s m
  have e2 := h.stationary (1-s) m
  have s1 := h.law_source s
  have s2 := h.law_source (1-s)
  refine ⟨W (1-m) m, W (1-m) m+W m (1-m), postLaw P K U s m, postLaw P K U (1-s) m,
    g1, by linarith, postLaw_nonneg h s m, ?_, postLaw_nonneg h (1-s) m, ?_, ?_⟩
  · fin_cases m <;> simp [Fin.sum_univ_two] at hJ h0 ⊢ <;> linarith
  · fin_cases m <;> simp [Fin.sum_univ_two] at r e1 s1 ⊢
    · have hw : W 0 0 = -W 0 1 := by linarith
      have hu : U s 1 = 1/2-U s 0 := by linarith
      rw [hw, hu] at e1; linarith
    · have hw : W 1 1 = -W 1 0 := by linarith
      have hu : U s 0 = 1/2-U s 1 := by linarith
      rw [hw, hu] at e1; linarith
  · fin_cases m <;> simp [Fin.sum_univ_two] at r e2 s2 ⊢
    · have hw : W 0 0 = -W 0 1 := by linarith
      have hu : U (1-s) 1 = 1/2-U (1-s) 0 := by linarith
      rw [hw, hu] at e2; linarith
    · have hw : W 1 1 = -W 1 0 := by linarith
      have hu : U (1-s) 0 = 1/2-U (1-s) 1 := by linarith
      rw [hw, hu] at e2; linarith

theorem mass_eq (U : Fin 2 → Fin 2 → ℝ) (s m : Fin 2) : mass U m = U s m+U (1-s) m := by
  unfold mass; fin_cases s <;> simp [add_comm]

theorem mass_mul_bias (s m : Fin 2) (hp : 0 < mass U m) :
    mass U m*bias U s m = U s m-U (1-s) m := by
  unfold bias; field_simp

/-- Finite source flips exclude a perfectly informative occupied label. -/
theorem bias_lt_one (h : TwoLabelModel x W P K U) (s m : Fin 2) (hp : 0 < mass U m) :
    bias U s m < 1 := by
  obtain ⟨a,k,Jp,Jn,ha,-,-,-,hJn,-,e2⟩ := label_balance h s m
  have hm := mass_eq U s m
  have hn := h.law_nonneg (1-s) m
  have hpos : 0 < U (1-s) m := by
    rcases hn.lt_or_eq with h' | h'
    · exact h'
    · rw [← h'] at e2 hm
      have := mul_nonneg h.rate_pos.le hJn
      linarith
  unfold bias
  rw [div_lt_one hp]; linarith

/-- Entrance inequality, for every occupied label and either source sign. -/
theorem entrance_bound (h : TwoLabelModel x W P K U) (s m : Fin 2)
    (hp : 0 < mass U m) (hz : 0 ≤ bias U s m) :
    2*(mass U m*bias U s m)/(1-bias U s m) ≤ x := by
  obtain ⟨a,k,Jp,Jn,ha,hk,hJp,hJp',hJn,e1,e2⟩ := label_balance h s m
  have hz1 := bias_lt_one h s m hp
  have hw := mass_mul_bias s m hp
  have hm := mass_eq U s m
  have hx := h.rate_pos
  set p := mass U m
  set z := bias U s m
  rw [div_le_iff₀ (by linarith)]
  -- sum and difference of the two source equations
  have hsum : x*(Jp+Jn) = (k+x)*p-a := by rw [hm]; linarith
  have hdiff : x*(Jp-Jn) = (1+k+x)*(p*z) := by rw [hw]; linarith
  -- x (Jp+Jn) z + p z ≤ x (Jp-Jn)
  have h1 : x*(Jp+Jn)*z+p*z ≤ x*(Jp-Jn) := by
    rw [hsum, hdiff]; nlinarith [mul_nonneg ha hz]
  have h2 : x*(Jp-Jn)*z ≤ x*(Jp+Jn)*z :=
    mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (by linarith) hx.le) hz
  have h3 : x*(Jp-Jn)*(1-z) ≤ x*(1/2)*(1-z) :=
    mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (by linarith) hx.le) (by linarith)
  linarith

/-- Resolvent inequality, for every occupied label and either source sign. -/
theorem resolvent_bound (h : TwoLabelModel x W P K U) (s m : Fin 2)
    (hp : 0 < mass U m) (hz : 0 ≤ bias U s m) :
    mass U m*bias U s m ≤ x/(2*(1+x)) := by
  obtain ⟨a,k,Jp,Jn,ha,hk,hJp,hJp',hJn,e1,e2⟩ := label_balance h s m
  have hw := mass_mul_bias s m hp
  have hx := h.rate_pos
  have hwn := mul_nonneg hp.le hz
  rw [le_div_iff₀ (by linarith)]
  have hdiff : x*(Jp-Jn) = (1+k+x)*(mass U m*bias U s m) := by rw [hw]; linarith
  have h1 := mul_nonneg (ha.trans hk) hwn
  have h2 : x*(Jp-Jn) ≤ x*(1/2) := mul_le_mul_of_nonneg_left (by linarith) hx.le
  linarith

/-- Squared score and mutual information of the joint law, over both labels. -/
noncomputable def modelScore (U : Fin 2 → Fin 2 → ℝ) : ℝ :=
  ∑ m, (U 1 m-U 0 m)^2/mass U m
noncomputable def modelInfo (U : Fin 2 → Fin 2 → ℝ) : ℝ :=
  ∑ m, mass U m*phi ((U 1 m-U 0 m)/mass U m)

/-- The actual two-label figures of merit are the scalar expressions of Appendix D. -/
theorem model_figures (h : TwoLabelModel x W P K U) (s m : Fin 2) (hp : 0 < mass U m) :
    modelScore U = mass U m*bias U s m*bias U s m/(1-mass U m) ∨ mass U m = 1 := by
  by_cases h1 : mass U m = 1
  · exact Or.inr h1
  left
  have a0 := h.law_source 0
  have a1 := h.law_source 1
  have hq : 1-mass U m ≠ 0 := fun h' => h1 (by linarith)
  have hp' := hp.ne'
  unfold modelScore bias
  rw [Fin.sum_univ_two] at a0 a1 ⊢
  fin_cases m
  · have hq' : mass U 1 = 1-mass U 0 := by unfold mass; linarith
    have hs : U 1 1-U 0 1 = -(U 1 0-U 0 0) := by linarith
    simp only [Fin.zero_eta, Fin.mk_one] at hq hp' ⊢
    rw [hq', hs]
    fin_cases s <;> simp <;> field_simp <;> ring
  · have hq' : mass U 0 = 1-mass U 1 := by unfold mass; linarith
    have hs : U 1 0-U 0 0 = -(U 1 1-U 0 1) := by linarith
    simp only [Fin.zero_eta, Fin.mk_one] at hq hp' ⊢
    rw [hq', hs]
    fin_cases s <;> simp <;> field_simp <;> ring

theorem model_info (h : TwoLabelModel x W P K U) (s m : Fin 2) (hp : 0 < mass U m) :
    modelInfo U = twoLabelInfo (mass U m) (bias U s m) := by
  have a0 := h.law_source 0
  have a1 := h.law_source 1
  have hw := mass_mul_bias s m hp
  have hb : phi (bias U s m) = phi ((U 1 m-U 0 m)/mass U m) := by
    unfold bias
    fin_cases s
    · rw [← phi_neg]; congr 1; simp; ring
    · simp
  have ho : phi ((U s m-U (1-s) m)/(1-mass U m)) = phi ((U 1 m-U 0 m)/(1-mass U m)) := by
    fin_cases s
    · rw [← phi_neg]; congr 1; simp; ring
    · simp
  unfold twoLabelInfo
  rw [hw, hb, ho]
  unfold modelInfo
  rw [Fin.sum_univ_two] at a0 a1 ⊢
  fin_cases m
  · have hq' : mass U 1 = 1-mass U 0 := by unfold mass; linarith
    have hs : U 1 1-U 0 1 = -(U 1 0-U 0 0) := by linarith
    simp only [Fin.zero_eta, Fin.mk_one]
    rw [hq', hs, neg_div, phi_neg]
  · have hq' : mass U 0 = 1-mass U 1 := by unfold mass; linarith
    have hs : U 1 0-U 0 0 = -(U 1 1-U 0 1) := by linarith
    simp only [Fin.zero_eta, Fin.mk_one]
    rw [hq', hs, neg_div, phi_neg, add_comm]

/-- Choice of the smaller label and of the favourable source sign: this is the
manuscript's "after sign relabeling". -/
theorem exists_rare_label (h : TwoLabelModel x W P K U) :
    ∃ s m, mass U m ≤ 1/2 ∧ 0 ≤ bias U s m := by
  have a0 := h.law_source 0
  have a1 := h.law_source 1
  rw [Fin.sum_univ_two] at a0 a1
  have hm : ∃ m, mass U m ≤ 1/2 := by
    by_cases hc : mass U 0 ≤ 1/2
    · exact ⟨0, hc⟩
    · refine ⟨1, ?_⟩; unfold mass at hc ⊢; linarith
  obtain ⟨m, hm⟩ := hm
  have hn : 0 ≤ mass U m := add_nonneg (h.law_nonneg 0 m) (h.law_nonneg 1 m)
  rcases le_total (U 0 m) (U 1 m) with hc | hc
  · exact ⟨1, m, hm, div_nonneg (by simpa using hc) hn⟩
  · exact ⟨0, m, hm, div_nonneg (by simpa using hc) hn⟩

/-- The power inequality of Appendix D for a given label and sign. This remains a
HYPOTHESIS: it has not been derived from the R or C charge definitions. -/
def PowerBound (c : Bool) (x : ℝ) (U : Fin 2 → Fin 2 → ℝ) (s m : Fin 2) : Prop :=
  20*x+mass U m*bias U s m*atanhR (bias U s m)+
    mass U m*bias U s m/(1-bias U s m)*psi c (tzero x (bias U s m)) ≤ (budget:ℝ)

/-- All non-power fields of `TwoLabelScalars` now follow from the stationary model. -/
theorem scalars_of_model (c : Bool) (h : TwoLabelModel x W P K U) (s m : Fin 2)
    (hp : 0 < mass U m) (hp2 : mass U m ≤ 1/2) (hz : 0 < bias U s m)
    (hpow : PowerBound c x U s m) :
    TwoLabelScalars c (mass U m) (bias U s m) x :=
  ⟨hz, bias_lt_one h s m hp, hp, hp2, h.rate_pos, entrance_bound h s m hp hz.le,
    resolvent_bound h s m hp hz.le, hpow⟩

/-- Two-label converse for the stationary model, including empty labels and zero bias.
The only remaining premise is the power inequality, for occupied positively biased
labels of mass at most one half. -/
theorem model_converse (c : Bool) (h : TwoLabelModel x W P K U)
    (hpow : ∀ s m, 0 < mass U m → mass U m ≤ 1/2 → 0 < bias U s m → PowerBound c x U s m) :
    modelScore U < (upperC c:ℝ) ∧ modelInfo U < (upperG c:ℝ) := by
  have hC : (0:ℝ) < (upperC c:ℝ) := by cases c <;> norm_num [upperC]
  have hG : (0:ℝ) < (upperG c:ℝ) := by cases c <;> norm_num [upperG]
  obtain ⟨s, m, hp2, hz⟩ := exists_rare_label h
  have hn : 0 ≤ mass U m := add_nonneg (h.law_nonneg 0 m) (h.law_nonneg 1 m)
  have zero : (U 1 m-U 0 m = 0) → modelScore U = 0 ∧ modelInfo U = 0 := by
    intro hd
    have a0 := h.law_source 0
    have a1 := h.law_source 1
    rw [Fin.sum_univ_two] at a0 a1
    have hall : ∀ j, U 1 j-U 0 j = 0 := by
      intro j; fin_cases m <;> fin_cases j <;> simp at hd ⊢ <;> linarith
    constructor
    · unfold modelScore; simp [hall]
    · unfold modelInfo; simp [hall, phi]
  rcases hn.lt_or_eq with hp | hp
  · rcases hz.lt_or_eq with hz' | hz'
    · have hs := scalars_of_model c h s m hp hp2 hz' (hpow s m hp hp2 hz')
      have hconv := two_label_converse c _ _ _ hs
      rw [model_info h s m hp]
      refine ⟨?_, hconv.2 _ (twoLabelInfo_le _ _ hp hp2 hz' hs.z_lt)⟩
      rcases model_figures h s m hp with e | e
      · rw [e]; exact hconv.1
      · linarith
    · have hw := mass_mul_bias s m hp
      rw [← hz', mul_zero] at hw
      obtain ⟨e1, e2⟩ := zero (by fin_cases s <;> simp at hw ⊢ <;> linarith)
      rw [e1, e2]; exact ⟨hC, hG⟩
  · have h0 := h.law_nonneg 0 m
    have h1 := h.law_nonneg 1 m
    unfold mass at hp
    obtain ⟨e1, e2⟩ := zero (by linarith)
    rw [e1, e2]; exact ⟨hC, hG⟩

end

/-- Each certified witness beats every stationary two-label memory in the model whose
power inequality holds. -/
theorem model_separation (q : Params) (u : Law) (gap : ℚ) (hw : witnessOK q u gap)
    {O : Type*} [Fintype O] {x : ℝ} {W : Fin 2 → Fin 2 → ℝ} {P : Fin 2 → O → ℝ}
    {K : O → Fin 2 → Fin 2 → ℝ} {U : Fin 2 → Fin 2 → ℝ} (h : TwoLabelModel x W P K U)
    (hpow : ∀ s m, 0 < mass U m → mass U m ≤ 1/2 → 0 < bias U s m →
      PowerBound q.collision x U s m) :
    modelScore U+2*(gap:ℝ) < scoreC u ∧ modelInfo U+(gap:ℝ) < infoG u := by
  obtain ⟨hC, hG⟩ := model_converse q.collision h hpow
  obtain ⟨_,_,_,_,_,_,_,hK,_,_,_,_,_,_,_,_,_,_,hg1,hg2⟩ := hw
  have hg1' : (gap:ℝ) ≤ (a1 u:ℝ)-(upperC q.collision:ℝ)/2 := by exact_mod_cast hg1
  have hg2' : (gap:ℝ) ≤ (a1 u:ℝ)+(a2 u:ℝ)-(upperG q.collision:ℝ) := by exact_mod_cast hg2
  have hI := infoG_ge u (fun y i => (hK y i).2.1)
  exact ⟨by rw [scoreC_eq]; linarith, by linarith⟩

/-- Sanity check: perfect marks written directly to memory, with no background, satisfy
the model at every attempt rate and attain the resolvent bound. No power claim is made. -/
noncomputable def resetLaw (x : ℝ) (y i : Fin 2) : ℝ :=
  if y = i then 1/4+x/(4*(1+x)) else 1/4-x/(4*(1+x))

theorem reset_model (x : ℝ) (hx : 0 < x) :
    TwoLabelModel (O := Fin 2) x (fun _ _ => 0) (fun y o => if y = o then 1 else 0)
      (fun o _ j => if o = j then 1 else 0) (resetLaw x) where
  rate_pos := hx
  gen_nonneg := fun _ _ _ => le_rfl
  gen_row := by simp
  mark_nonneg := by intro y o; split <;> norm_num
  mark_sum := by simp
  ker_nonneg := by intro o i j; split <;> norm_num
  ker_sum := by simp
  law_nonneg := by
    have h1 : x/(4*(1+x)) ≤ 1/4 := by rw [div_le_iff₀ (by linarith)]; linarith
    have h2 : 0 ≤ x/(4*(1+x)) := by positivity
    intro y i; unfold resetLaw; split <;> linarith
  law_source := by
    intro y; fin_cases y <;> simp [resetLaw, Fin.sum_univ_two] <;> ring
  stationary := by
    have hx' : 1+x ≠ 0 := by linarith
    intro y j
    fin_cases y <;> fin_cases j <;>
      simp [resetLaw, postLaw, Fin.sum_univ_two] <;> field_simp <;> ring

theorem reset_attains (x : ℝ) (hx : 0 < x) :
    mass (resetLaw x) 0*bias (resetLaw x) 0 0 = x/(2*(1+x)) := by
  have hx' : 1+x ≠ 0 := by linarith
  have hm : mass (resetLaw x) 0 = 1/2 := by simp [mass, resetLaw]; ring
  rw [mass_mul_bias 0 0 (by rw [hm]; norm_num)]
  simp [resetLaw]; field_simp; ring

end RarePulse
#print axioms RarePulse.reset_model
#print axioms RarePulse.reset_attains
#print axioms RarePulse.postLaw_source
#print axioms RarePulse.bias_lt_one
#print axioms RarePulse.entrance_bound
#print axioms RarePulse.resolvent_bound
#print axioms RarePulse.model_figures
#print axioms RarePulse.model_info
#print axioms RarePulse.model_converse
#print axioms RarePulse.model_separation
