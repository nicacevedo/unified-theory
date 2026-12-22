import RarePulse.LogBridge
import RarePulse.CellBridge

namespace RarePulse

/-- `atanh z`, written with the logarithm used by the certificate. -/
noncomputable def atanhR (z : ℝ) : ℝ := Real.log ((1+z)/(1-z))/2

/-- The paper's cost function for either model, extended by zero for `t ≤ 1`. -/
noncomputable def psi (collision : Bool) (t : ℝ) : ℝ :=
  if collision then psiC (max 1 t) else psiR (max 1 t)

theorem psi_of_one_le (c : Bool) (t : ℝ) (ht : 1 ≤ t) :
    psi c t = if c then psiC t else psiR t := by
  unfold psi; rw [max_eq_right ht]

theorem psi_of_le_one (c : Bool) (t : ℝ) (ht : t ≤ 1) : psi c t = 0 := by
  unfold psi; rw [max_eq_left ht]; cases c <;> simp [psiC, psiR]

theorem psi_mono (c : Bool) (a b : ℝ) (hab : a ≤ b) : psi c a ≤ psi c b := by
  unfold psi
  have h := max_le_max (le_refl (1:ℝ)) hab
  cases c
  · simpa using psiR_mono _ _ (le_max_left 1 a) h
  · simpa using psiC_mono _ _ (le_max_left 1 a) h

theorem psi_nonneg (c : Bool) (t : ℝ) : 0 ≤ psi c t := by
  have h := psi_mono c (min 1 t) t (min_le_right _ _)
  rwa [psi_of_le_one c _ (min_le_left _ _)] at h

theorem atanhR_mono (a b : ℝ) (ha : 0 ≤ a) (hab : a ≤ b) (hb : b < 1) :
    atanhR a ≤ atanhR b := by
  unfold atanhR
  have h1 : 0 < 1-a := by linarith
  have h2 : 0 < 1-b := by linarith
  have h := Real.log_le_log (div_pos (by linarith : 0 < 1+a) h1)
    ((div_le_div_iff₀ h1 h2).2 (by nlinarith) : (1+a)/(1-a) ≤ (1+b)/(1-b))
  linarith

theorem atanhR_nonneg (z : ℝ) (hz : 0 ≤ z) (hz' : z < 1) : 0 ≤ atanhR z := by
  have h := atanhR_mono 0 z le_rfl hz hz'
  simpa [atanhR] using h

/-- Equation (env) of the manuscript at `b = 10⁻⁴`, `s = 20`. -/
noncomputable def env (c : Bool) (z : ℝ) : ℝ :=
  min ((xmax:ℝ)*z/(2*(1+(xmax:ℝ))*(1-pstar xmax z)))
    ((budget:ℝ)*(z*(1-z)) /
      ((1-pstar xmax z)*(40+(1-z)*atanhR z+psi c (tzero xmax z))))

theorem xmax_pos : (0:ℝ) < (xmax:ℝ) := by norm_num [xmax]
theorem budget_pos : (0:ℝ) < (budget:ℝ) := by norm_num [budget]

theorem pstar_le_half (x z : ℝ) : pstar x z ≤ 1/2 := by
  unfold pstar; split
  · exact le_rfl
  · exact min_le_left _ _

theorem ratio0_nonneg (z : ℝ) (hz : 0 ≤ z) : 0 ≤ ratio0 z := by
  unfold ratio0
  have : (0:ℝ) ≤ 694/1000-1/2-1/12-1/30 := by norm_num
  positivity

theorem logSeries_low_nonneg (y : ℚ) (hy : 1 ≤ y) : 0 ≤ (logSeries y).1 := by
  unfold logSeries
  have hu : 0 ≤ (y-1)/(y+1) := div_nonneg (by linarith) (by linarith)
  dsimp only
  exact mul_nonneg (by norm_num) (Finset.sum_nonneg fun j _ =>
    div_nonneg (pow_nonneg hu _) (by positivity))

theorem logBounds_low_nonneg (x : ℚ) (hx : 1 ≤ x) (h : logDomain x) :
    0 ≤ (logBounds x).1 := by
  have hn : ¬ x < 1 := not_lt.mpr hx
  simp only [logDomain, hn, if_false] at h
  cases he : reduced 64 x with
  | mk k y =>
    simp only [he] at h
    simp only [logBounds, hn, if_false, he]
    exact add_nonneg (logSeries_low_nonneg y h.2.1)
      (mul_nonneg (Nat.cast_nonneg k) (logSeries_low_nonneg 2 (by norm_num)))

/-- Rational lower bound on `psi`, exactly as it occurs in `cell`. -/
def psiLow (c : Bool) (t : ℚ) : ℚ :=
  if c then max 0 ((logBounds t).1-1+1/t) else (1-1/t)*(logBounds t).1

theorem psiLow_sound (c : Bool) (t : ℚ) (ht : 1 ≤ t) (h : logDomain t) :
    0 ≤ (psiLow c t : ℝ) ∧ (psiLow c t : ℝ) ≤ psi c t := by
  have htr : (1:ℝ) ≤ (t:ℝ) := by exact_mod_cast ht
  have hl := (rational_log_sound t h).1
  have h0 : (0:ℝ) ≤ ((logBounds t).1:ℝ) := by exact_mod_cast logBounds_low_nonneg t ht h
  have hr : (0:ℝ) ≤ 1-1/(t:ℝ) := by
    rw [sub_nonneg, div_le_iff₀ (by linarith)]; linarith
  have hp := psi_nonneg c t
  rw [psi_of_one_le c _ htr] at hp ⊢
  cases c
  · simp only [psiLow, Bool.false_eq_true, if_false] at hp ⊢
    push_cast
    exact ⟨mul_nonneg hr h0, mul_le_mul_of_nonneg_left hl hr⟩
  · simp only [psiLow, if_true] at hp ⊢
    push_cast
    refine ⟨le_max_left _ _, max_le hp ?_⟩
    unfold psiC; linarith

/-- Rational denominator factor in a cell, and its elementary parts. -/
def cellL (i : Fin 100) : ℚ := (i.val:ℚ)/100
def cellH (i : Fin 100) : ℚ := ((i.val:ℚ)+1)/100
def cellT (i : Fin 100) : ℚ := max 1 (2*cellL i/(xmax*(1-cellL i*cellL i)))
def cellP (i : Fin 100) : ℚ :=
  if cellL i = 0 then 1/2 else min (1/2) (xmax*(1-cellL i)/(2*cellL i))
def cellM (i : Fin 100) : ℚ := if cellL i ≤ 1/2 ∧ 1/2 ≤ cellH i then 1/4
  else max (cellL i*(1-cellL i)) (cellH i*(1-cellH i))
def cellD (c : Bool) (i : Fin 100) : ℚ :=
  40+(1-cellH i)*(logBounds ((1+cellL i)/(1-cellL i))).1/2+psiLow c (cellT i)

theorem cell_fst (c : Bool) (i : Fin 100) : (cell c i).1 =
    min (xmax*cellH i/(2*(1+xmax)*(1-cellP i))) (budget*cellM i/((1-cellP i)*cellD c i)) := rfl

theorem cell_snd (c : Bool) (i : Fin 100) : ((cell c i).2:ℝ) =
    ((cell c i).1:ℝ)*ratio0 (cellH i) := by
  have h : (cell c i).2 = (cell c i).1*(1/2+cellH i*cellH i/12+(cellH i)^4/30+
    (cellH i)^6*(694/1000-1/2-1/12-1/30)) := rfl
  rw [h]; unfold ratio0; push_cast; ring

/-- Every bias in a closed cell is bounded by that cell's rational value. -/
theorem env_le_cell (c : Bool) (i : Fin 100) (hc : cellOK c i) (z : ℝ)
    (hl : (cellL i:ℝ) ≤ z) (hh : z ≤ (cellH i:ℝ)) (hz : z < 1) :
    env c z ≤ ((cell c i).1:ℝ) ∧ 0 ≤ ((cell c i).1:ℝ) := by
  have hL0q : 0 ≤ cellL i := by unfold cellL; positivity
  have hL0 : (0:ℝ) ≤ (cellL i:ℝ) := by exact_mod_cast hL0q
  have hL1 : (cellL i:ℝ) < 1 := hl.trans_lt hz
  have hL1q : cellL i < 1 := by exact_mod_cast hL1
  have hz0 : 0 ≤ z := hL0.trans hl
  have hH1q : cellH i ≤ 1 := by
    have : (i.val:ℚ)+1 ≤ 100 := by exact_mod_cast i.isLt
    unfold cellH; linarith
  have hH1 : (cellH i:ℝ) ≤ 1 := by exact_mod_cast hH1q
  have hx := xmax_pos
  have hb := budget_pos
  obtain ⟨hdT, hdA, -, -⟩ := hc
  change logDomain (cellT i) at hdT
  change logDomain ((1+cellL i)/(1-cellL i)) at hdA
  -- mass cap
  have hP : (cellP i:ℝ) = pstar xmax (cellL i) := by
    unfold cellP pstar
    by_cases h0 : cellL i = 0
    · simp [h0]
    · have h0' : (cellL i:ℝ) ≠ 0 := by exact_mod_cast h0
      simp only [h0, h0', if_false]; push_cast; rfl
  have hPle : pstar xmax z ≤ (cellP i:ℝ) := hP ▸ pstar_anti _ _ _ hx.le hL0 hl
  have hPhalf : (cellP i:ℝ) ≤ 1/2 := hP ▸ pstar_le_half _ _
  have hq : (0:ℝ) < 1-(cellP i:ℝ) := by linarith
  -- atanh
  have hAge : 1 ≤ (1+cellL i)/(1-cellL i) := by
    rw [le_div_iff₀ (by linarith)]; linarith
  have hA0 : (0:ℝ) ≤ ((logBounds ((1+cellL i)/(1-cellL i))).1:ℝ) := by
    exact_mod_cast logBounds_low_nonneg _ hAge hdA
  have hA1 : ((logBounds ((1+cellL i)/(1-cellL i))).1:ℝ)/2 ≤ atanhR z := by
    have h := (rational_log_sound _ hdA).1
    have h' := atanhR_mono _ z hL0 hl hz
    push_cast at h
    unfold atanhR at h' ⊢
    linarith
  have hA : (1-(cellH i:ℝ))*(((logBounds ((1+cellL i)/(1-cellL i))).1:ℝ)/2)
      ≤ (1-z)*atanhR z :=
    mul_le_mul (by linarith) hA1 (by linarith) (by linarith)
  have hA2 := mul_nonneg (sub_nonneg.mpr hH1) (div_nonneg hA0 (by norm_num : (0:ℝ) ≤ 2))
  -- psi
  have hT1 : 1 ≤ cellT i := le_max_left _ _
  obtain ⟨hS0, hS1⟩ := psiLow_sound c (cellT i) hT1 hdT
  have hTcast : (cellT i:ℝ) = max 1 (tzero xmax (cellL i)) := by
    unfold cellT tzero; push_cast; rw [pow_two]
  have hS : (psiLow c (cellT i):ℝ) ≤ psi c (tzero xmax z) := by
    refine hS1.trans ?_
    rw [hTcast]
    have h : psi c (max 1 (tzero xmax (cellL i))) = psi c (tzero xmax (cellL i)) := by
      unfold psi; rw [← max_assoc, max_self]
    rw [h]
    exact psi_mono c _ _ (tzero_mono _ _ _ hx hL0 hl hz)
  -- denominator and numerator
  have hD : (cellD c i:ℝ) = 40+(1-(cellH i:ℝ))*
      (((logBounds ((1+cellL i)/(1-cellL i))).1:ℝ)/2)+(psiLow c (cellT i):ℝ) := by
    unfold cellD; push_cast; ring
  have hDpos : (0:ℝ) < (cellD c i:ℝ) := by rw [hD]; linarith
  have hDle : (cellD c i:ℝ) ≤ 40+(1-z)*atanhR z+psi c (tzero xmax z) := by rw [hD]; linarith
  have hM : z*(1-z) ≤ (cellM i:ℝ) := by
    refine (quadratic_cell _ z _ hl hh).trans (le_of_eq ?_)
    unfold cellM
    have e1 : ((cellL i:ℝ) ≤ 1/2) ↔ (cellL i ≤ 1/2) := by
      constructor <;> intro h
      · have : ((cellL i:ℚ):ℝ) ≤ ((1/2:ℚ):ℝ) := by push_cast; exact h
        exact_mod_cast this
      · have : ((cellL i:ℚ):ℝ) ≤ ((1/2:ℚ):ℝ) := by exact_mod_cast h
        push_cast at this; exact this
    have e2 : ((1/2:ℝ) ≤ (cellH i:ℝ)) ↔ (1/2 ≤ cellH i) := by
      constructor <;> intro h
      · have : ((1/2:ℚ):ℝ) ≤ ((cellH i:ℚ):ℝ) := by push_cast; exact h
        exact_mod_cast this
      · have : ((1/2:ℚ):ℝ) ≤ ((cellH i:ℚ):ℝ) := by exact_mod_cast h
        push_cast at this; exact this
    simp only [e1, e2]
    split <;> push_cast <;> rfl
  have hzz : 0 ≤ z*(1-z) := mul_nonneg hz0 (by linarith)
  have hfst : ((cell c i).1:ℝ) = min ((xmax:ℝ)*cellH i/(2*(1+xmax)*(1-cellP i)))
      ((budget:ℝ)*cellM i/((1-cellP i)*cellD c i)) := by
    rw [cell_fst]; push_cast; rfl
  rw [hfst]
  constructor
  · unfold env
    apply min_le_min
    · exact ratio_upper _ _ _ _ (mul_nonneg hx.le hz0)
        (mul_le_mul_of_nonneg_left hh hx.le) (by positivity)
        (mul_le_mul_of_nonneg_left (by linarith) (by positivity))
    · exact ratio_upper _ _ _ _ (mul_nonneg hb.le hzz)
        (mul_le_mul_of_nonneg_left hM hb.le) (mul_pos hq hDpos)
        (mul_le_mul (by linarith) hDle hDpos.le (by linarith))
  · have hH0 : (0:ℝ) ≤ cellH i := hz0.trans hh
    have hM0 := hzz.trans hM
    exact le_min (by positivity) (by positivity)

/-- The one-variable real envelope is below the certified constants on the whole
continuous domain, for both the squared score and the information bound. -/
theorem envelope_bounds (c : Bool) (z : ℝ) (hz0 : 0 ≤ z) (hz : z < 1) :
    env c z < (upperC c:ℝ) ∧ env c z*ratio0 z < (upperG c:ℝ) := by
  obtain ⟨i, hl, hh⟩ := closed_cells 100 (by norm_num) z hz0 hz.le
  have hl' : (cellL i:ℝ) ≤ z := by unfold cellL; push_cast at hl ⊢; exact hl
  have hh' : z ≤ (cellH i:ℝ) := by unfold cellH; push_cast at hh ⊢; exact hh
  have hc : cellOK c i := by cases c; exacts [cellsR i, cellsC i]
  obtain ⟨he, h0⟩ := env_le_cell c i hc z hl' hh' hz
  obtain ⟨-, -, h1, h2⟩ := hc
  have h1' : ((cell c i).1:ℝ) < (upperC c:ℝ) := by exact_mod_cast h1
  have h2' : ((cell c i).2:ℝ) < (upperG c:ℝ) := by exact_mod_cast h2
  rw [cell_snd] at h2'
  exact ⟨he.trans_lt h1', lt_of_le_of_lt
    (mul_le_mul he (ratio0_mono _ _ hz0 hh') (ratio0_nonneg z hz0) h0) h2'⟩

/-- Scalar consequences of the two-label model used by Appendix D at `b=10⁻⁴, s=20`.
These are HYPOTHESES about a competitor; they are not derived here from a CTMC. -/
structure TwoLabelScalars (c : Bool) (p z x : ℝ) : Prop where
  z_pos : 0 < z
  z_lt : z < 1
  p_pos : 0 < p
  p_half : p ≤ 1/2
  x_pos : 0 < x
  entrance : 2*(p*z)/(1-z) ≤ x
  resolvent : p*z ≤ x/(2*(1+x))
  power : 20*x+p*z*atanhR z+p*z/(1-z)*psi c (tzero x z) ≤ (budget:ℝ)

/-- The algebraic reduction from the scalar inequalities to equation (env). -/
theorem score_le_env (c : Bool) (p z x : ℝ) (h : TwoLabelScalars c p z x) :
    p*z*z/(1-p) ≤ env c z := by
  obtain ⟨hz, hz1, hp, hp2, hx, he, hr, hP⟩ := h
  have hX := xmax_pos
  have h1z : 0 < 1-z := by linarith
  have hw : 0 < p*z := mul_pos hp hz
  have hat := atanhR_nonneg z hz.le hz1
  have hpsi := psi_nonneg c (tzero x z)
  have hwz : 0 < p*z/(1-z) := div_pos hw h1z
  have hxX : x ≤ (xmax:ℝ) := by
    have h1 := mul_nonneg hw.le hat
    have h2 := mul_nonneg hwz.le hpsi
    have h3 : (budget:ℝ) = 20*(xmax:ℝ) := by norm_num [budget, xmax]
    linarith
  -- p ≤ p*(z)
  have hps : p ≤ pstar xmax z := by
    unfold pstar
    rw [if_neg hz.ne']
    refine le_min hp2 ?_
    rw [le_div_iff₀ (by positivity)]
    rw [div_le_iff₀ h1z] at he
    nlinarith [mul_le_mul_of_nonneg_right hxX h1z.le]
  have hq : 0 < 1-pstar xmax z := by linarith [pstar_le_half (xmax:ℝ) z]
  -- monotonicity in the attempt rate
  have ht : tzero xmax z ≤ tzero x z := by
    unfold tzero
    have h2 : 0 < 1-z^2 := by nlinarith
    exact ratio_upper _ _ _ _ (by linarith) le_rfl (mul_pos hx h2)
      (mul_le_mul_of_nonneg_right hxX h2.le)
  have hpt := psi_mono c _ _ ht
  have hp0 := psi_nonneg c (tzero xmax z)
  unfold env
  apply le_min
  · have hwX : p*z ≤ (xmax:ℝ)/(2*(1+xmax)) := by
      refine hr.trans ?_
      rw [div_le_div_iff₀ (by positivity) (by positivity)]
      nlinarith
    have e : (xmax:ℝ)*z/(2*(1+(xmax:ℝ))*(1-pstar xmax z)) =
        (xmax:ℝ)/(2*(1+xmax))*z/(1-pstar xmax z) := by
      field_simp
    rw [e]
    exact ratio_upper _ _ _ _ (by positivity) (mul_le_mul_of_nonneg_right hwX hz.le) hq
      (by linarith)
  · set D := 40+(1-z)*atanhR z+psi c (tzero xmax z) with hDdef
    have hD : 0 < D := by have := mul_nonneg h1z.le hat; linarith
    have hkey : p*z*D ≤ (budget:ℝ)*(1-z) := by
      have h1 : p*z/(1-z)*D ≤ (budget:ℝ) := by
        have a1 : p*z/(1-z)*40 ≤ 20*x := by
          have : 2*(p*z)/(1-z) = 2*(p*z/(1-z)) := by ring
          linarith
        have a2 : p*z/(1-z)*((1-z)*atanhR z) = p*z*atanhR z := by field_simp
        have a3 := mul_le_mul_of_nonneg_left hpt hwz.le
        calc p*z/(1-z)*D = p*z/(1-z)*40+p*z/(1-z)*((1-z)*atanhR z)
              +p*z/(1-z)*psi c (tzero xmax z) := by rw [hDdef]; ring
          _ ≤ _ := by rw [a2]; linarith
      have h2 := mul_le_mul_of_nonneg_right h1 h1z.le
      calc p*z*D = p*z/(1-z)*D*(1-z) := by field_simp
        _ ≤ _ := h2
    have hwD : p*z ≤ (budget:ℝ)*(1-z)/D := (le_div_iff₀ hD).2 hkey
    have e : (budget:ℝ)*(z*(1-z))/((1-pstar xmax z)*D) =
        (budget:ℝ)*(1-z)/D*z/(1-pstar xmax z) := by
      field_simp
    rw [e]
    exact ratio_upper _ _ _ _ (by positivity) (mul_le_mul_of_nonneg_right hwD hz.le) hq
      (by linarith)

/-- Appendix D's two-label converse, conditional only on `TwoLabelScalars` and,
for information, on the separately stated posterior-magnitude inequality. -/
theorem two_label_converse (c : Bool) (p z x : ℝ) (h : TwoLabelScalars c p z x) :
    p*z*z/(1-p) < (upperC c:ℝ) ∧
    ∀ G : ℝ, G ≤ p*z*z/(1-p)*ratio0 z → G < (upperG c:ℝ) := by
  have he := score_le_env c p z x h
  have hb := envelope_bounds c z h.z_pos.le h.z_lt
  exact ⟨he.trans_lt hb.1, fun G hG => (hG.trans
    (mul_le_mul_of_nonneg_right he (ratio0_nonneg z h.z_pos.le))).trans_lt hb.2⟩

end RarePulse
#print axioms RarePulse.envelope_bounds
#print axioms RarePulse.score_le_env
#print axioms RarePulse.two_label_converse
