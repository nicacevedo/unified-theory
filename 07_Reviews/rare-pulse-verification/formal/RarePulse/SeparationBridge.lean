import RarePulse.EnvelopeBridge
import RarePulse.WitnessData

namespace RarePulse

/-- Information contribution of posterior bias `m` for a fair binary source, in nats. -/
noncomputable def phi (m : ℝ) : ℝ :=
  ((1+m)*Real.log (1+m)+(1-m)*Real.log (1-m))/2

theorem phi_neg (m : ℝ) : phi (-m) = phi m := by
  unfold phi; rw [sub_neg_eq_add, ← sub_eq_add_neg]; ring

theorem phi_hasDerivAt (m : ℝ) (h1 : -1 < m) (h2 : m < 1) :
    HasDerivAt phi (Real.log ((1+m)/(1-m))/2) m := by
  have p1 : 1+m ≠ 0 := by linarith
  have p2 : 1-m ≠ 0 := by linarith
  have d1 : HasDerivAt (fun x : ℝ => 1+x) 1 m := by
    simpa using (hasDerivAt_id m).const_add 1
  have d2 : HasDerivAt (fun x : ℝ => 1-x) (-1) m := by
    simpa using (hasDerivAt_id m).const_sub 1
  have h := ((d1.mul (d1.log p1)).add (d2.mul (d2.log p2))).div_const 2
  refine h.congr_deriv ?_
  rw [Real.log_div p1 p2]
  field_simp
  ring

/-- Two terms of the positive even series bound the information from below. -/
theorem phi_lower (m : ℝ) (h1 : -1 < m) (h2 : m < 1) :
    m^2/2+m^4/12 ≤ phi m := by
  have key : ∀ t : ℝ, 0 ≤ t → t < 1 → t^2/2+t^4/12 ≤ phi t := by
    intro t ht ht1
    let g : ℝ → ℝ := fun x => phi x-(x^2/2+x^4/12)
    have hd : ∀ x ∈ Set.Ico (0:ℝ) 1,
        HasDerivAt g (Real.log ((1+x)/(1-x))/2-(x+x^3/3)) x := by
      intro x hx
      have hp : HasDerivAt (fun x : ℝ => x^2/2+x^4/12) (x+x^3/3) x := by
        refine (((hasDerivAt_pow 2 x).div_const 2).add
          ((hasDerivAt_pow 4 x).div_const 12)).congr_deriv ?_
        norm_num; ring
      exact (phi_hasDerivAt x (by linarith [hx.1]) hx.2).sub hp
    have hm : MonotoneOn g (Set.Ico (0:ℝ) 1) := by
      apply monotoneOn_of_deriv_nonneg (convex_Ico 0 1)
      · exact fun x hx => (hd x hx).continuousAt.continuousWithinAt
      · exact fun x hx => (hd x (interior_subset hx)).differentiableAt.differentiableWithinAt
      · intro x hx
        have hx' := interior_subset hx
        rw [(hd x hx').deriv]
        have h := Real.sum_range_le_log_div hx'.1 hx'.2 2
        norm_num [Finset.sum_range_succ] at h
        linarith
    have h := hm (Set.left_mem_Ico.mpr one_pos) ⟨ht, ht1⟩ ht
    have h0 : g 0 = 0 := by simp [g, phi]
    rw [h0] at h
    change 0 ≤ phi t-(t^2/2+t^4/12) at h
    linarith
  rcases le_total 0 m with h | h
  · exact key m h h2
  · have := key (-m) (by linarith) (by linarith)
    rw [phi_neg, neg_sq, show (-m)^4 = m^4 by ring] at this
    exact this

/-- The positive even series of `phi`. -/
theorem phi_hasSum (m : ℝ) (h : |m| < 1) :
    HasSum (fun k : ℕ => m^(2*k+2)/((2*(k:ℝ)+1)*(2*(k:ℝ)+2))) (phi m) := by
  have hm := abs_lt.mp h
  have p1 : 0 < 1+m := by linarith [hm.1]
  have p2 : 0 < 1-m := by linarith [hm.2]
  have s1 := (Real.hasSum_log_sub_log_of_abs_lt_one h).mul_left (m/2)
  have hsq : |m^2| < 1 := by
    rw [abs_pow]; exact pow_lt_one₀ (abs_nonneg m) h (by norm_num)
  have s2 := (Real.hasSum_pow_div_log_of_abs_lt_one hsq).mul_left (1/2)
  have h3 := s1.sub s2
  have e : m/2*(Real.log (1+m)-Real.log (1-m))-1/2*(-Real.log (1-m^2)) = phi m := by
    rw [show 1-m^2 = (1+m)*(1-m) by ring, Real.log_mul p1.ne' p2.ne']
    unfold phi; ring
  rw [e] at h3
  refine h3.congr_fun ?_
  intro k
  have k1 : (2*(k:ℝ)+1) ≠ 0 := by positivity
  have k2 : (2*(k:ℝ)+2) ≠ 0 := by positivity
  have k3 : ((k:ℝ)+1) ≠ 0 := by positivity
  field_simp
  ring

theorem phi_le_log_two (m : ℝ) (h0 : 0 ≤ m) (h1 : m < 1) : phi m ≤ Real.log 2 := by
  have a := Real.log_le_log (by linarith : 0 < 1+m) (by linarith : 1+m ≤ 2)
  have b := Real.log_nonpos (by linarith : 0 ≤ 1-m) (by linarith)
  have c := Real.log_nonneg (by norm_num : (1:ℝ) ≤ 2)
  unfold phi
  nlinarith [mul_le_mul_of_nonneg_left a (by linarith : 0 ≤ 1+m),
    mul_nonpos_of_nonneg_of_nonpos (by linarith : 0 ≤ 1-m) b]

/-- Every partial sum of the coefficients is at most `log 2`. -/
theorem coeff_sum_le (n : ℕ) :
    ∑ k ∈ Finset.range n, 1/((2*(k:ℝ)+1)*(2*(k:ℝ)+2)) ≤ Real.log 2 := by
  let f : ℝ → ℝ := fun m => ∑ k ∈ Finset.range n, m^(2*k+2)/((2*(k:ℝ)+1)*(2*(k:ℝ)+2))
  have hf : Continuous f := by
    refine continuous_finsetSum _ fun k _ => (continuous_pow _).div_const _
  have ht : Filter.Tendsto f (nhdsWithin 1 (Set.Iio 1)) (nhds (f 1)) :=
    hf.continuousAt.tendsto.mono_left nhdsWithin_le_nhds
  have h := le_of_tendsto ht (b := Real.log 2) (by
    filter_upwards [Ioo_mem_nhdsLT (show (0:ℝ) < 1 by norm_num)] with m hm
    have ha : |m| < 1 := by rw [abs_of_pos hm.1]; exact hm.2
    exact (sum_le_hasSum _ (fun k _ => div_nonneg (pow_nonneg hm.1.le _) (by positivity))
      (phi_hasSum m ha)).trans (phi_le_log_two m hm.1.le hm.2))
  simpa [f] using h

/-- `phi m ≤ m² R₀(z)` whenever `0 ≤ m ≤ z < 1`. -/
theorem phi_upper (m z : ℝ) (h0 : 0 ≤ m) (hmz : m ≤ z) (hz : z < 1) :
    phi m ≤ m^2*ratio0 z := by
  have hz0 := h0.trans hmz
  have hm1 : |m| < 1 := by rw [abs_of_nonneg h0]; linarith
  have hs := phi_hasSum m hm1
  refine le_of_tendsto (hs.tendsto_sum_nat.comp (Filter.tendsto_add_atTop_nat 3))
    (Filter.Eventually.of_forall fun n => ?_)
  have hc := coeff_sum_le (3+n)
  rw [Finset.sum_range_add] at hc
  have hl := Real.log_two_lt_d9
  simp only [Function.comp]
  rw [add_comm n 3, Finset.sum_range_add]
  have ht : ∑ k ∈ Finset.range n, m^(2*(3+k)+2)/((2*((3+k:ℕ):ℝ)+1)*(2*((3+k:ℕ):ℝ)+2)) ≤
      m^2*(z^6*∑ k ∈ Finset.range n, 1/((2*((3+k:ℕ):ℝ)+1)*(2*((3+k:ℕ):ℝ)+2))) := by
    rw [Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_le_sum fun k _ => ?_
    have hp : m^(2*(3+k)+2) ≤ m^2*z^6 := by
      rw [show 2*(3+k)+2 = 2+(6+2*k) by ring, pow_add]
      refine mul_le_mul_of_nonneg_left ?_ (by positivity)
      calc m^(6+2*k) ≤ m^6 := pow_le_pow_of_le_one h0 (by linarith) (by omega)
        _ ≤ z^6 := pow_le_pow_left₀ h0 hmz 6
    have hpos : (0:ℝ) < (2*((3+k:ℕ):ℝ)+1)*(2*((3+k:ℕ):ℝ)+2) := by positivity
    rw [← mul_assoc, mul_one_div]
    exact div_le_div_of_nonneg_right hp hpos.le
  have h2 := pow_le_pow_left₀ h0 hmz 2
  have h4 := pow_le_pow_left₀ h0 hmz 4
  generalize ∑ k ∈ Finset.range n, 1/((2*((3+k:ℕ):ℝ)+1)*(2*((3+k:ℕ):ℝ)+2)) = T at hc ht
  generalize ∑ k ∈ Finset.range n, m^(2*(3+k)+2)/((2*((3+k:ℕ):ℝ)+1)*(2*((3+k:ℕ):ℝ)+2)) = R at ht ⊢
  norm_num [Finset.sum_range_succ] at hc ⊢
  have hT := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
    (show T ≤ (694/1000-1/2-1/12-1/30:ℝ) by linarith) (pow_nonneg hz0 6)) (sq_nonneg m)
  have g2 := mul_le_mul_of_nonneg_left h2 (sq_nonneg m)
  have g4 := mul_le_mul_of_nonneg_left h4 (sq_nonneg m)
  refine (add_le_add le_rfl (ht.trans hT)).trans ?_
  unfold ratio0
  nlinarith [g2, g4]

/-- Information of a two-label memory with smaller mass `p` and its posterior bias `z`;
fairness of the source fixes the other bias at `p z/(1-p)` in magnitude. -/
noncomputable def twoLabelInfo (p z : ℝ) : ℝ := p*phi z+(1-p)*phi (p*z/(1-p))

theorem twoLabelInfo_le (p z : ℝ) (hp : 0 < p) (hp2 : p ≤ 1/2) (hz : 0 < z) (hz1 : z < 1) :
    twoLabelInfo p z ≤ p*z*z/(1-p)*ratio0 z := by
  have hq : 0 < 1-p := by linarith
  have h1 := mul_le_mul_of_nonneg_left (phi_upper z z hz.le le_rfl hz1) hp.le
  have h2 := mul_le_mul_of_nonneg_left (phi_upper (p*z/(1-p)) z (by positivity)
    (by rw [div_le_iff₀ hq]; nlinarith) hz1) hq.le
  unfold twoLabelInfo
  refine (add_le_add h1 h2).trans (le_of_eq ?_)
  field_simp
  ring

/-- Squared score `E[E(Y|M)²]` and `I(Y;M)` of an exact joint law, over the reals. -/
noncomputable def scoreC (u : Law) : ℝ := ∑ i : Fin 3, (signed u i:ℝ)^2/(marginal u i:ℝ)
noncomputable def infoG (u : Law) : ℝ :=
  ∑ i : Fin 3, (marginal u i:ℝ)*phi ((signed u i:ℝ)/(marginal u i:ℝ))

noncomputable def realBackground (q : Params) (u : Law) (i j : Fin 3) : ℝ :=
  ((marginal u i*W q i j-marginal u j*W q j i : ℚ):ℝ)*Real.log ((W q i j/W q j i : ℚ):ℝ)
noncomputable def realJump (q : Params) (u : Law) (y : Fin 2) (i j : Fin 3) : ℝ :=
  ((u y i*K q y j-u y j*K q y i : ℚ):ℝ)*Real.log ((K q y j/K q y i : ℚ):ℝ)

/-- Appendix D's charge formulas with genuine real logarithms (units r=θ=1, s=20).
That these formulas are the physical charges is a modelling premise, not proved here. -/
noncomputable def realCost (q : Params) (u : Law) : ℝ :=
  (q.x:ℝ)*(20+(q.extra:ℝ)) +
    if q.collision then (q.x:ℝ)/2 *
      ((∑ i : Fin 3, (K q 0 i:ℝ)*Real.log ((K q 0 i/mu q i : ℚ):ℝ)) +
       ∑ i : Fin 3, (K q 1 i:ℝ)*Real.log ((K q 1 i/mu q i : ℚ):ℝ))
    else realBackground q u 0 2 + realBackground q u 1 2 +
      (q.x:ℝ) * (realJump q u 0 0 1 + realJump q u 0 0 2 + realJump q u 0 1 2 +
        realJump q u 1 0 1 + realJump q u 1 0 2 + realJump q u 1 1 2)

theorem realCost_le (q : Params) (u : Law) (gap : ℚ) (h : witnessOK q u gap) :
    realCost q u ≤ (costUpper q u:ℝ) := by
  obtain ⟨hx,_,_,_,_,_,_,hK,_,_,_,hKK,hW1,hW2,hKm,_⟩ := h
  have hx' : (0:ℝ) < (q.x:ℝ) := by exact_mod_cast hx
  have hj : ∀ y i j, realJump q u y i j ≤ (jump q u y i j:ℝ) :=
    fun y i j => flux_bound _ _ (hKK y j i)
  have hk : ∀ y i, (K q y i:ℝ)*Real.log ((K q y i/mu q i : ℚ):ℝ) ≤
      (K q y i:ℝ)*((logBounds (K q y i/mu q i)).2:ℝ) := fun y i =>
    mul_le_mul_of_nonneg_left (rational_log_sound _ (hKm y i)).2
      (by exact_mod_cast (hK y i).1.le)
  unfold realCost costUpper
  cases q.collision
  · simp only [Bool.false_eq_true, if_false]
    push_cast
    have b1 : realBackground q u 0 2 ≤ (background q u 0 2:ℝ) := flux_bound _ _ hW1
    have b2 : realBackground q u 1 2 ≤ (background q u 1 2:ℝ) := flux_bound _ _ hW2
    have hs := mul_le_mul_of_nonneg_left
      (add_le_add (add_le_add (add_le_add (add_le_add (add_le_add (hj 0 0 1) (hj 0 0 2))
        (hj 0 1 2)) (hj 1 0 1)) (hj 1 0 2)) (hj 1 1 2)) hx'.le
    linarith
  · simp only [if_true, sum3, Fin.sum_univ_three]
    push_cast
    have hs := mul_le_mul_of_nonneg_left
      (add_le_add (add_le_add (add_le_add (hk 0 0) (hk 0 1)) (hk 0 2))
        (add_le_add (add_le_add (hk 1 0) (hk 1 1)) (hk 1 2)))
      (div_nonneg hx'.le (by norm_num : (0:ℝ) ≤ 2))
    push_cast at hs
    linarith

theorem scoreC_eq (u : Law) : scoreC u = 2*(a1 u:ℝ) := by
  unfold scoreC a1 sum3; rw [Fin.sum_univ_three]; push_cast; ring

theorem infoG_ge (u : Law) (hu : ∀ y i, 0 < u y i) : (a1 u:ℝ)+(a2 u:ℝ) ≤ infoG u := by
  have hi : ∀ i : Fin 3, (signed u i:ℝ)^2/(marginal u i:ℝ)/2 +
      (signed u i:ℝ)^4/(marginal u i:ℝ)^3/12 ≤
      (marginal u i:ℝ)*phi ((signed u i:ℝ)/(marginal u i:ℝ)) := by
    intro i
    have h0 : (0:ℝ) < (u 0 i:ℝ) := by exact_mod_cast hu 0 i
    have h1 : (0:ℝ) < (u 1 i:ℝ) := by exact_mod_cast hu 1 i
    have hm : (marginal u i:ℝ) = u 0 i+u 1 i := by unfold marginal; push_cast; rfl
    have hs : (signed u i:ℝ) = u 1 i-u 0 i := by unfold signed; push_cast; rfl
    have hp : (0:ℝ) < (marginal u i:ℝ) := by rw [hm]; linarith
    have hl := phi_lower ((signed u i:ℝ)/(marginal u i:ℝ))
      (by rw [lt_div_iff₀ hp, hm, hs]; linarith) (by rw [div_lt_iff₀ hp, hm, hs]; linarith)
    refine le_trans (le_of_eq ?_) (mul_le_mul_of_nonneg_left hl hp.le)
    field_simp
  have h := add_le_add (add_le_add (hi 0) (hi 1)) (hi 2)
  unfold infoG a1 a2 sum3
  rw [Fin.sum_univ_three]; push_cast
  linarith

/-- The finite-budget conclusion for one witness: it meets the power budget and exceeds
every competitor satisfying the two-label scalar inequalities in both figures of merit. -/
def Separates (q : Params) (u : Law) (gap : ℝ) : Prop :=
  0 < gap ∧ realCost q u < (budget:ℝ) ∧
  ∀ p z x : ℝ, TwoLabelScalars q.collision p z x →
    p*z*z/(1-p)+2*gap < scoreC u ∧ twoLabelInfo p z+gap < infoG u

/-- Conditional only on `TwoLabelScalars` for the competitor; the witness side holds
for the given exact law and the stated charge formulas. -/
theorem separation (q : Params) (u : Law) (gap : ℚ) (hw : witnessOK q u gap) :
    Separates q u gap := by
  have hcost := realCost_le q u gap hw
  obtain ⟨_,_,_,_,_,_,_,hK,_,_,_,_,_,_,_,_,hB,hg,hg1,hg2⟩ := hw
  have hB' : (costUpper q u:ℝ) < (budget:ℝ) := by exact_mod_cast hB
  have hg1' : (gap:ℝ) ≤ (a1 u:ℝ)-(upperC q.collision:ℝ)/2 := by exact_mod_cast hg1
  have hg2' : (gap:ℝ) ≤ (a1 u:ℝ)+(a2 u:ℝ)-(upperG q.collision:ℝ) := by exact_mod_cast hg2
  refine ⟨by exact_mod_cast hg, hcost.trans_lt hB', fun p z x h => ?_⟩
  obtain ⟨hC, hG⟩ := two_label_converse q.collision p z x h
  have hI := infoG_ge u (fun y i => (hK y i).2.1)
  have hG' := hG _ (twoLabelInfo_le p z h.p_pos h.p_half h.z_pos h.z_lt)
  constructor
  · rw [scoreC_eq]; linarith
  · linarith

theorem separation_reciprocal : Separates params0 u0 ((347/100000000000 : ℚ):ℝ) :=
  separation _ _ _ witness0_certificate
theorem separation_collision : Separates params1 u1 ((33/1250000000 : ℚ):ℝ) :=
  separation _ _ _ witness1_certificate
theorem separation_collision_noisy : Separates params2 u2 ((147/10000000000 : ℚ):ℝ) :=
  separation _ _ _ witness2_certificate

end RarePulse
#print axioms RarePulse.phi_lower
#print axioms RarePulse.phi_upper
#print axioms RarePulse.twoLabelInfo_le
#print axioms RarePulse.realCost_le
#print axioms RarePulse.infoG_ge
#print axioms RarePulse.separation
#print axioms RarePulse.separation_reciprocal
#print axioms RarePulse.separation_collision
#print axioms RarePulse.separation_collision_noisy
