import Mathlib

namespace RarePulse
set_option maxRecDepth 20000
set_option maxHeartbeats 0

def budget : ℚ := 1/10000
def xmax : ℚ := 1/200000
def upperC (collision : Bool) : ℚ := if collision then 483425/10^12 else 474251/10^12
def upperG (collision : Bool) : ℚ := if collision then 254146/10^12 else 249336/10^12

/-- Ten-term atanh polynomial; the wider Mathlib tail omits the factor 21. -/
def logSeries (y : ℚ) : ℚ × ℚ :=
  let u := (y-1)/(y+1)
  let s := 2 * (∑ j ∈ Finset.range 10, u^((2*j+1):ℕ)/(2*(j:ℚ)+1))
  (s, s + 2*u^21/(1-u^2))

/-- Dyadic reduction, with explicit exhaustion sentinel; all checked
inputs have enough fuel (the sentinel is also tracked by the checker). -/
def reduced (fuel : ℕ) (x : ℚ) : ℕ × ℚ :=
  match fuel with
  | 0 => (0,x)
  | n+1 =>
    if x ≤ 2 then (0,x) else
      let (k,y) := reduced n (x/2)
      (k+1,y)

def logDomain (x : ℚ) : Prop :=
  0 < x ∧
  let t := if x < 1 then 1/x else x
  let (k,y) := reduced 64 t
  1 ≤ y ∧ y ≤ 2 ∧ t = 2^k*y

instance (x : ℚ) : Decidable (logDomain x) := by unfold logDomain; infer_instance

def logBounds (x : ℚ) : ℚ × ℚ :=
  let t := if x < 1 then 1/x else x
  let (k,y) := reduced 64 t
  let (l,h) := logSeries y
  let (a,b) := logSeries 2
  if x < 1 then (-(h+(k:ℚ)*b), -(l+(k:ℚ)*a)) else (l+(k:ℚ)*a,h+(k:ℚ)*b)

def cell (collision : Bool) (i : Fin 100) : ℚ × ℚ :=
  let l : ℚ := (i.val:ℚ)/100
  let h : ℚ := ((i.val:ℚ)+1)/100
  let t := max 1 (2*l/(xmax*(1-l*l)))
  let loglo := (logBounds t).1
  let psi := if collision then max 0 (loglo-1+1/t) else (1-1/t)*loglo
  let p := if l = 0 then 1/2 else min (1/2) (xmax*(1-l)/(2*l))
  let m := if l ≤ 1/2 ∧ 1/2 ≤ h then 1/4 else max (l*(1-l)) (h*(1-h))
  let d := 40+(1-h)*(logBounds ((1+l)/(1-l))).1/2+psi
  let c := min (xmax*h/(2*(1+xmax)*(1-p))) (budget*m/((1-p)*d))
  let ratio := 1/2+h*h/12+h^4/30+h^6*(694/1000-1/2-1/12-1/30)
  (c,c*ratio)

def cellOK (collision : Bool) (i : Fin 100) : Prop :=
  let l : ℚ := (i.val:ℚ)/100
  logDomain (max 1 (2*l/(xmax*(1-l*l)))) ∧ logDomain ((1+l)/(1-l)) ∧
  (cell collision i).1 < upperC collision ∧ (cell collision i).2 < upperG collision

instance (c : Bool) (i : Fin 100) : Decidable (cellOK c i) := by unfold cellOK; infer_instance

macro "rat_cert" : tactic =>
  `(tactic| norm_num [logDomain, logBounds, reduced, logSeries, Finset.sum_range_succ,
    max_def, min_def, budget, xmax, upperC, upperG, cell, cellOK])

theorem log_two_bound : logDomain 2 ∧ (logBounds 2).2 < 694/1000 := by rat_cert

theorem cellsR : ∀ i : Fin 100, cellOK false i := by
  intro i
  fin_cases i <;> rat_cert

theorem cellsC : ∀ i : Fin 100, cellOK true i := by
  intro i
  fin_cases i <;> rat_cert

structure Params where
  x : ℚ
  d1 : ℚ
  d2 : ℚ
  delta : ℚ
  lam : ℚ
  eps : ℚ
  eta : ℚ
  extra : ℚ
  collision : Bool

def params0 : Params := ⟨3026/10^9,186/100,1047/1000,24/1000,24/1000,83/10000,1,0,false⟩
def params1 : Params := ⟨333/10^8,1858/1000,1053/1000,27/1000,264/10000,1/100000,1,0,true⟩
def params2 : Params := ⟨325/10^8,1858/1000,1053/1000,27/1000,264/10000,1/100000,99/100,7/10,true⟩

def W (q : Params) : Fin 3 → Fin 3 → ℚ :=
  ![![-q.x*q.lam,0,q.x*q.lam],![0,-q.d1,q.d1],![q.d2,q.delta*q.d1,-q.d2-q.delta*q.d1]]

def K (q : Params) (y : Fin 2) (i : Fin 3) : ℚ :=
  if i.val = y.val then 1-2*q.eps/3 else q.eps/3

def Arr (q : Params) (y : Fin 2) (i : Fin 3) : ℚ :=
  (1+q.eta)/2*K q y i+(1-q.eta)/2*K q (1-y) i

def sum3 (v : Fin 3 → ℚ) : ℚ := v 0 + v 1 + v 2
abbrev Law := Fin 2 → Fin 3 → ℚ

def marginal (u : Law) (i : Fin 3) : ℚ := u 0 i+u 1 i
def signed (u : Law) (i : Fin 3) : ℚ := u 1 i-u 0 i

def muRaw (q : Params) : Fin 3 → ℚ := ![1,q.delta*q.x*q.lam/q.d2,q.x*q.lam/q.d2]
def mu (q : Params) (i : Fin 3) : ℚ := muRaw q i / sum3 (muRaw q)

def fluxUpper (v r : ℚ) : ℚ := max (v*(logBounds r).1) (v*(logBounds r).2)
def background (q : Params) (u : Law) (i j : Fin 3) : ℚ :=
  fluxUpper (marginal u i*W q i j-marginal u j*W q j i) (W q i j/W q j i)

def jump (q : Params) (u : Law) (y : Fin 2) (i j : Fin 3) : ℚ :=
  fluxUpper (u y i*K q y j-u y j*K q y i) (K q y j/K q y i)

def costUpper (q : Params) (u : Law) : ℚ :=
  q.x*(20+q.extra) +
    if q.collision then q.x/2 *
      (sum3 (fun i => K q 0 i*(logBounds (K q 0 i/mu q i)).2) +
       sum3 (fun i => K q 1 i*(logBounds (K q 1 i/mu q i)).2))
    else background q u 0 2 + background q u 1 2 +
      q.x * (jump q u 0 0 1 + jump q u 0 0 2 + jump q u 0 1 2 +
             jump q u 1 0 1 + jump q u 1 0 2 + jump q u 1 1 2)

def a1 (u : Law) : ℚ := sum3 (fun i => (signed u i)^2/marginal u i)/2
def a2 (u : Law) : ℚ := sum3 (fun i => (signed u i)^4/(marginal u i)^3)/12

def witnessOK (q : Params) (u : Law) (gap : ℚ) : Prop :=
  0 < q.x ∧ 0 ≤ q.eta ∧ q.eta ≤ 1 ∧ 0 ≤ q.extra ∧
  (∀ i : Fin 3, sum3 (W q i) = 0 ∧ -W q i i+q.x < 2) ∧
  (∀ i j : Fin 3, i ≠ j → 0 ≤ W q i j ∧ (0 < W q i j ↔ 0 < W q j i)) ∧
  (∀ y : Fin 2, sum3 (K q y) = 1 ∧ sum3 (u y) = 1/2) ∧
  (∀ y : Fin 2, ∀ i : Fin 3, 0 < K q y i ∧ 0 < u y i ∧
    sum3 (fun j => u y j*W q j i)+q.x*(Arr q y i/2-u y i)+(u (1-y) i-u y i)/2 = 0) ∧
  (∀ i : Fin 3, 0 < mu q i) ∧ sum3 (mu q) = 1 ∧
  (∀ i j : Fin 3, mu q i*W q i j = mu q j*W q j i) ∧
  (∀ y : Fin 2, ∀ i j : Fin 3, logDomain (K q y i / K q y j)) ∧
  logDomain (W q 0 2/W q 2 0) ∧ logDomain (W q 1 2/W q 2 1) ∧
  (∀ y : Fin 2, ∀ i : Fin 3, logDomain (K q y i / mu q i)) ∧
  (q.collision = false → q.eta = 1) ∧
  costUpper q u < budget ∧ 0 < gap ∧
  gap ≤ a1 u - upperC q.collision/2 ∧
  gap ≤ a1 u+a2 u-upperG q.collision

instance (q : Params) (u : Law) (gap : ℚ) : Decidable (witnessOK q u gap) := by
  unfold witnessOK
  infer_instance

end RarePulse
#print axioms RarePulse.log_two_bound
#print axioms RarePulse.cellsR
#print axioms RarePulse.cellsC
