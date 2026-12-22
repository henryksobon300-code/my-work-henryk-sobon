import Mathlib

namespace Kemeny

theorem crossing_surplus (t : ℝ) (ht : 0 < t) (hu : t < 1) :
    0 < 1/4 - ((1-t)/2)^2 - (t/2)^2 := by
  have h := mul_pos ht (sub_pos.mpr hu)
  linarith only [h]

theorem signed_gap (c r L W H : ℝ) (hc : r ≤ c) (hz : 0 ≤ L)
    (hl : L ≤ W) (hh : W ≤ H) :
    (if 0 ≤ r then r*L else r*H) ≤ c*W := by
  have hw := mul_le_mul_of_nonneg_right hc (hz.trans hl)
  split
  · exact (mul_le_mul_of_nonneg_left hl (by assumption)).trans hw
  · exact (mul_le_mul_of_nonpos_left hh (le_of_not_ge (by assumption))).trans hw

theorem common_neighbor_cost (t z : ℝ) (h0 : 0 ≤ t) (h1 : t ≤ 1) :
    let a := (1 - t)^2 / 2
    let b := t^2 / 2
    let C := a + b + (if z ≤ t then a else 0) + (if t ≤ z then b else 0)
    let E := (1 - z)^2 + z^2
    C ≤ E ∧ (0 < t → t < 1 → z ≠ t → C < E) := by
  dsimp only
  rcases lt_trichotomy z t with h | h | h
  · rw [ite_eq_left h.le, ite_eq_right (not_le.mpr h)]
    have s := sq_nonneg (z - t / 2)
    constructor
    · linarith only [s, mul_nonneg (sub_nonneg.mpr h.le) (sub_nonneg.mpr h1)]
    · intro _ ht _
      linarith only [s, mul_pos (sub_pos.mpr h) (sub_pos.mpr ht)]
  · subst z
    simp only [ite_eq_left (le_refl t)]
    constructor
    · exact le_of_eq (by ring)
    · intro _ _ hn
      exact (hn rfl).elim
  · rw [ite_eq_right (not_le.mpr h), ite_eq_left h.le]
    have s := sq_nonneg (z - (1 + t) / 2)
    constructor
    · linarith only [s, mul_nonneg (sub_nonneg.mpr h.le) h0]
    · intro ht _ _
      linarith only [s, mul_pos (sub_pos.mpr h) ht]

theorem exclusive_cost (t x : ℝ) (ht : t ≤ 1) :
    (1-t)^2/2 + (if x ≤ t then (1-t)^2/2 else 0) ≤
      (1-x)^2 + (max (x-t) 0)^2 := by
  by_cases h : x ≤ t
  · rw [ite_eq_left h, max_eq_right (sub_nonpos.mpr h)]
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr ht)]
  · rw [ite_eq_right h, max_eq_left (sub_nonneg.mpr (le_of_not_ge h))]
    linarith only [sq_nonneg (2*x-1-t)]

theorem terminal_energy (A B t : ℝ) (ha : 0 < A) (hb : 0 < B) :
    A*B/(2*(A+B)) ≤ A*((1-t)^2/2) + B*(t^2/2) := by
  rw [div_le_iff₀ (by positivity : 0 < 2*(A+B))]
  linarith only [sq_nonneg ((A+B)*t-A)]

theorem resistance_from_energy (A B E t : ℝ) (ha : 0 < A) (hb : 0 < B)
    (he : A*((1-t)^2/2) + B*(t^2/2) ≤ E) :
    1/E ≤ 2/A + 2/B := by
  have h := (terminal_energy A B t ha hb).trans he
  calc
    _ ≤ 1/(A*B/(2*(A+B))) := one_div_le_one_div_of_le (by positivity) h
    _ = _ := by field_simp; ring

theorem spectral_filter (x : ℝ) (hx : 1 ≤ x) :
    1/x ≤ (2232-1177*x+267*x^2-27*x^3+x^4)/1296 := by
  rw [div_le_iff₀ (by linarith : 0 < x)]
  have h := mul_nonneg (sub_nonneg.mpr hx) (sq_nonneg ((1-x/4)*(1-x/9)))
  linarith only [h]

theorem interval_sign (a b L W H V Vmax n : ℝ) (hn : 0 < n)
    (hv : V ≤ Vmax) (hL : 0 ≤ L) (hl : L ≤ W) (hu : W ≤ H) :
    (let r := a+b-Vmax/n; if 0 ≤ r then r*L else r*H) ≤ (a+b-V/n)*W := by
  exact signed_gap _ _ _ _ _ (sub_le_sub_left (div_le_div_of_nonneg_right hv hn.le) _) hL hl hu

theorem endpoint_tests :
    ((2*(181/60:ℝ)-68/12)*(1/13) = 11/390) ∧
    ((2*(181/60:ℝ)-76/12)*(1/3) = -1/10) ∧
    ((2*(181/60:ℝ)-76/12)*(1/13) > -1/10) := by norm_num

theorem path_three (x y : ℝ) :
    1/3 ≤ (1-x)^2 + (x-y)^2 + y^2 := by
  linarith only [sq_nonneg (1-x-1/3), sq_nonneg (x-y-1/3), sq_nonneg (y-1/3)]

theorem exterior_surplus (t x y : ℝ) :
    1/12 ≤ 2*(x-(1+t)/2)^2 + 2*(y-t/2)^2 + (x-y)^2/2 := by
  linarith only [sq_nonneg (x+y-t-1/2), sq_nonneg (x-y-1/3)]

theorem crossing_cost (t x y : ℝ) (hx : t ≤ x) (hy : y ≤ t) :
    (x-t)^2 + (y-t)^2 ≤ (x-y)^2 := by
  linarith only [mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr hy)]

noncomputable section
open scoped Classical

theorem threshold {X : Type} [Fintype X] [Nonempty X]
    (N : X → X → Prop) (meet : ∀ i j, ∃ k, N i k ∧ N j k)
    (v : X → ℝ) (box : ∀ i, 0 ≤ v i ∧ v i ≤ 1) :
    ∃ t : ℝ, 0 ≤ t ∧ t ≤ 1 ∧
      ∀ i, (∃ j, N i j ∧ v j ≤ t) ∧ (∃ j, N i j ∧ t ≤ v j) := by
  have mins : ∀ i, ∃ j, N i j ∧ ∀ k, N i k → v j ≤ v k := by
    intro i
    obtain ⟨k,hk,_⟩ := meet i i
    let s := Finset.univ.filter (N i)
    have h : s.Nonempty := ⟨k,Finset.mem_filter.mpr ⟨Finset.mem_univ k,hk⟩⟩
    obtain ⟨j,hj,hmin⟩ := Finset.exists_min_image s v h
    exact ⟨j,(Finset.mem_filter.mp hj).2,fun l hl =>
      hmin l (Finset.mem_filter.mpr ⟨Finset.mem_univ l,hl⟩)⟩
  choose m hm hm' using mins
  obtain ⟨p,_,hp⟩ := Finset.exists_max_image Finset.univ (fun i => v (m i))
    Finset.univ_nonempty
  refine ⟨v (m p),(box _).1,(box _).2,?_⟩
  intro i
  obtain ⟨k,hk,hk'⟩ := meet i p
  exact ⟨⟨m i,hm i,hp i (Finset.mem_univ i)⟩,⟨k,hk,hm' p k hk'⟩⟩

-- Each internal edge is charged only in the direction of falling voltage.
def charge (p : Prop) (x y t : ℝ) : ℝ :=
  if p ∧ y ≤ t then (max (x-t) 0)^2 else 0

theorem charge_nonneg (p : Prop) (x y t : ℝ) : 0 ≤ charge p x y t := by
  unfold charge
  split <;> positivity

theorem budget (p : Prop) (x y t : ℝ) :
    charge p x y t + charge p (1-y) (1-x) (1-t) ≤
      (if p then (max (x-y) 0)^2 else 0) := by
  by_cases hp : p
  · simp only [charge, hp, true_and, ite_true, sub_le_sub_iff_left]
    by_cases hx : t ≤ x
    · rw [ite_eq_left hx, show 1-y-(1-t) = t-y by ring]
      by_cases hy : y ≤ t
      · rw [ite_eq_left hy, max_eq_left (sub_nonneg.mpr hx),
          max_eq_left (sub_nonneg.mpr hy), max_eq_left (sub_nonneg.mpr (hy.trans hx))]
        linarith only [mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr hy)]
      · rw [ite_eq_right hy, max_eq_right (sub_nonpos.mpr (le_of_not_ge hy))]
        simp only [zero_pow, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_add]
        positivity
    · rw [ite_eq_right hx, max_eq_right (sub_nonpos.mpr (le_of_not_ge hx))]
      split <;> simp
  · simp [charge, hp]

variable {V : Type} [Fintype V]
def payments (g : V → V → Prop) (f : V → ℝ) (t : ℝ) (i : V) : ℝ :=
  ∑ j, charge (g i j) (f i) (f j) t

theorem payments_nn (g : V → V → Prop) (f : V → ℝ) (t : ℝ) (i : V) :
    0 ≤ payments g f t i :=
  Finset.sum_nonneg fun _ _ => charge_nonneg _ _ _ _

theorem payment_lb (g : V → V → Prop) (f : V → ℝ) (t : ℝ) (i : V)
    (w : t < f i → ∃ j, g i j ∧ f j ≤ t) :
    (max (f i-t) 0)^2 ≤ payments g f t i := by
  by_cases hi : t < f i
  · obtain ⟨j,hj,hj'⟩ := w hi
    have h : charge (g i j) (f i) (f j) t ≤ payments g f t i :=
      Finset.single_le_sum (f := fun k => charge (g i k) (f i) (f k) t)
        (fun k _ => charge_nonneg _ _ _ _) (Finset.mem_univ j)
    simpa [charge,hj,hj'] using h
  · rw [max_eq_right (sub_nonpos.mpr (le_of_not_gt hi)),zero_pow (by decide : 2 ≠ 0)]
    exact payments_nn _ _ _ _

-- The two terminals are none and some none. Other vertices are some (some i).
abbrev Node (V : Type) := Option (Option V)

variable (A B : V → Prop) (g : V → V → Prop) (d : Prop)
def closed : Node V → Node V → Prop
  | none, none => True
  | some none, some none => True
  | none, some none => d
  | some none, none => d
  | none, some (some i) => A i
  | some (some i), none => A i
  | some none, some (some i) => B i
  | some (some i), some none => B i
  | some (some i), some (some j) => i = j ∨ g i j

def volt (f : V → ℝ) : Node V → ℝ
  | none => 1
  | some none => 0
  | some (some i) => f i

def unit (A : V → Prop) (f : V → ℝ) (t : ℝ) (i : V) : ℝ :=
  if A i then (1-t)^2/2 + (if f i ≤ t then (1-t)^2/2 else 0) else 0
def wire (A : V → Prop) (f : V → ℝ) (i : V) : ℝ :=
  if A i then (1-f i)^2 else 0
def flipV (f : V → ℝ) := fun i => 1-f i
def degree (A : V → Prop) (d : Prop) : ℝ :=
  (if d then 1 else 0) + ∑ i, if A i then (1:ℝ) else 0

theorem single_end (f : V → ℝ) (t : ℝ) (ht : t ≤ 1)
    (extra : ¬d → t < 1 → ∃ i, A i ∧ f i ≤ t) :
    (degree A d + 1)*((1-t)^2/2) ≤
      (if d then (1-t)^2 else 0) + ∑ i, unit A f t i := by
  let a := (1-t)^2/2
  let bonus := fun i => if A i ∧ f i ≤ t then a else 0
  have hn : ∀ i, 0 ≤ bonus i := by
    intro i
    unfold bonus a
    split <;> positivity
  have total : (∑ i,unit A f t i) =
      (∑ i, if A i then (1:ℝ) else 0)*a + ∑ i, bonus i := by
    rw [Finset.sum_mul, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    by_cases hi : A i <;> simp [unit, bonus, a, hi]
  rw [total]
  unfold degree
  have hb : 0 ≤ ∑ i,bonus i := Finset.sum_nonneg (fun i _ => hn i)
  change ((_ + _) + 1)*a ≤ _ + (_ * a + _)
  by_cases hd : d
  · rw [ite_eq_left hd, ite_eq_left hd]
    unfold a
    linarith only [hb]
  · rw [ite_eq_right hd, ite_eq_right hd]
    have h : a ≤ ∑ i,bonus i := by
      rcases ht.eq_or_lt with h|h
      · simpa [a,h] using hb
      · obtain ⟨i,hi,hf⟩ := extra hd h
        have h' := Finset.single_le_sum (f := bonus) (fun j _ => hn j) (Finset.mem_univ i)
        simpa only [show bonus i = a from ite_eq_left ⟨hi,hf⟩] using h'
    linarith only [h]

def energy (f : V → ℝ) : ℝ :=
  (if d then 1 else 0) + (∑ i, (wire A f i + wire B (flipV f) i)) +
    ∑ i, ∑ j, if g i j then (max (f i - f j) 0)^2 else 0

-- In a symmetric graph the descending drops count each edge once.
theorem dirichlet_energy (sym : ∀ i j, g i j → g j i) (f : V → ℝ) :
    energy A B g d f =
      (if d then 1 else 0) + (∑ i, ((if A i then (1-f i)^2 else 0) +
        (if B i then (f i)^2 else 0))) +
      (∑ i, ∑ j, if g i j then (f i - f j)^2 else 0)/2 := by
  unfold energy wire flipV
  simp only [sub_sub_cancel]
  congr 1
  let q := fun i j => if g i j then (max (f i-f j) 0)^2 else 0
  have pair (i j : V) : q i j + q j i = if g i j then (f i-f j)^2 else 0 := by
    unfold q
    rw [propext (show g j i ↔ g i j from ⟨sym j i,sym i j⟩)]
    by_cases h : g i j
    · simp only [ite_eq_left h]
      rcases le_total (f i) (f j) with h'|h'
      · rw [max_eq_right (sub_nonpos.mpr h'),max_eq_left (sub_nonneg.mpr h')]
        ring
      · rw [max_eq_left (sub_nonneg.mpr h'),max_eq_right (sub_nonpos.mpr h')]
        ring
    · simp [h]
  have h : (∑ i, ∑ j, if g i j then (f i-f j)^2 else 0) =
      (∑ i, ∑ j,q i j) + ∑ j, ∑ i, q i j := by
    simp_rw [← pair, Finset.sum_add_distrib]
  rw [h]
  conv_rhs => lhs; rhs; rw [Finset.sum_comm]
  exact (add_self_div_two _).symm

theorem energy_bound
    (sym : ∀ i j, g i j → g j i)
    (meet : ∀ i j, ∃ k, closed A B g d i k ∧ closed A B g d j k)
    (f : V → ℝ) (box : ∀ i, 0 ≤ f i ∧ f i ≤ 1) :
    (degree A d + 1)*(degree B d + 1)/(2*((degree A d + 1)+(degree B d + 1))) ≤
      energy A B g d f := by
  have hv : ∀ x, 0 ≤ volt f x ∧ volt f x ≤ 1 := by
    rintro (_|(_|i))
    · simp [volt]
    · simp [volt]
    · exact box i
  obtain ⟨t, ht, ht',h⟩ := threshold _ meet _ hv
  have pos (C : V → Prop) : 0 < degree C d + 1 := by
    have hz : 0 ≤ degree C d := by
      unfold degree
      apply add_nonneg
      · split <;> norm_num
      · apply Finset.sum_nonneg
        intro i _
        split <;> norm_num
    exact add_pos_of_nonneg_of_pos hz one_pos
  have ha := single_end A d f t ht' (by
    intro hd lt
    obtain ⟨(_|(_|i)),hi,hi'⟩ := (h none).1
    · exact (not_le.mpr lt hi').elim
    · exact (hd hi).elim
    · exact ⟨i,hi,hi'⟩)
  have hb := single_end B d (flipV f) (1-t) (by linarith) (by
    intro hd lt
    obtain ⟨(_|(_|i)),hi,hi'⟩ := (h (some none)).2
    · exact (hd hi).elim
    · change t ≤ 0 at hi'
      linarith
    · exact ⟨i,hi,sub_le_sub_left hi' 1⟩)
  rw [show 1-(1-t) = t by ring] at hb
  have hd : (if d then (1-t)^2 else 0) + (if d then t^2 else 0) ≤
      (if d then (1:ℝ) else 0) := by
    by_cases adj : d
    · simp only [ite_eq_left adj]
      linarith only [mul_nonneg ht (sub_nonneg.mpr ht')]
    · simp [adj]
  have cost : ∀ i, unit A f t i + unit B (flipV f) (1-t) i ≤
      wire A f i + wire B (flipV f) i + payments g f t i + payments g (flipV f) (1-t) i := by
    intro i
    have p := payments_nn g f t i
    have q := payments_nn g (flipV f) (1-t) i
    by_cases ax : A i <;> by_cases bx : B i
    · have cc := (common_neighbor_cost t (f i) ht ht').1
      simp only [unit, wire, flipV, ite_eq_left ax, ite_eq_left bx, sub_sub_cancel,
        sub_le_sub_iff_left]
      linarith only [cc,p,q]
    · have bnd := payment_lb g f t i (by
        intro lt
        obtain ⟨(_|(_|j)),hj,hj'⟩ := (h (some (some i))).1
        · change 1 ≤ t at hj'
          linarith [(box i).2]
        · exact (bx hj).elim
        · rcases (show i=j ∨ g i j from hj) with eq | edge
          · subst j
            exact (not_le.mpr lt hj').elim
          · exact ⟨j,edge,hj'⟩)
      simp only [unit, wire, ite_eq_left ax, ite_eq_right bx]
      linarith only [exclusive_cost t (f i) ht',bnd,q]
    · have bnd := payment_lb g (flipV f) (1-t) i (by
        intro lt
        change 1-t < 1-f i at lt
        obtain ⟨(_|(_|j)),hj,hj'⟩ := (h (some (some i))).2
        · exact (ax hj).elim
        · change t ≤ 0 at hj'
          linarith [(box i).1]
        · rcases (show i=j ∨ g i j from hj) with eq | edge
          · subst j
            change t ≤ f i at hj'
            linarith
          · exact ⟨j,edge,sub_le_sub_left hj' 1⟩)
      simp only [unit, wire, ite_eq_right ax, ite_eq_left bx]
      linarith only [exclusive_cost (1-t) (flipV f i) (by linarith),bnd,p]
    · simp only [unit,wire,ite_eq_right ax,ite_eq_right bx]
      linarith only [p,q]
  have edges : (∑ i,payments g f t i) + (∑ i,payments g (flipV f) (1-t) i) ≤
      ∑ i, ∑ j, if g i j then (max (f i - f j) 0)^2 else 0 := by
    unfold payments
    conv_lhs => rhs; rw [Finset.sum_comm]
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_le_sum
    intro i _
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_le_sum
    intro j _
    rw [propext (show g j i ↔ g i j from ⟨sym j i, sym i j⟩)]
    exact budget _ _ _ _
  have c := Finset.sum_le_sum (s := Finset.univ) (fun i _ => cost i)
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, Finset.sum_add_distrib] at c
  apply (terminal_energy _ _ t (pos A) (pos B)).trans
  unfold energy
  linarith only [ha,hb,hd,c,edges]

def capacity : ℝ :=
  sInf {z | ∃ f : V → ℝ, (∀ i, 0 ≤ f i ∧ f i ≤ 1) ∧ z = energy A B g d f}

theorem resistance_bound
    (sym : ∀ i j, g i j → g j i)
    (meet : ∀ i j, ∃ k, closed A B g d i k ∧ closed A B g d j k) :
    0 < capacity A B g d ∧ 1 / capacity A B g d ≤ 2/(degree A d+1) + 2/(degree B d+1) := by
  have pos (C : V → Prop) : 0 < degree C d + 1 := by
    have hz : 0 ≤ degree C d := by
      unfold degree
      apply add_nonneg
      · split <;> norm_num
      · apply Finset.sum_nonneg
        intro i _
        split <;> norm_num
    exact add_pos_of_nonneg_of_pos hz one_pos
  have h : (degree A d + 1)*(degree B d + 1)/(2*((degree A d + 1)+(degree B d + 1))) ≤
      capacity A B g d := by
    apply le_csInf
    · exact ⟨_, fun _ => 0, fun _ => ⟨le_rfl, zero_le_one⟩, rfl⟩
    · rintro z ⟨f,hf,rfl⟩
      exact energy_bound A B g d sym meet f hf
  have aux (x y E : ℝ) (hx : 0 < x) (hy : 0 < y) (he : x*y/(2*(x+y)) ≤ E) :
      1/E ≤ 2/x + 2/y := by
    calc
      _ ≤ 1/(x*y/(2*(x+y))) := one_div_le_one_div_of_le (by positivity) he
      _ = _ := by field_simp; ring
  have ha := pos A
  have hb := pos B
  exact ⟨lt_of_lt_of_le (by positivity) h, aux _ _ _ ha hb h⟩

end
end Kemeny

#eval Lean.versionString
#print axioms Kemeny.crossing_surplus
#print axioms Kemeny.signed_gap
#print axioms Kemeny.common_neighbor_cost
#print axioms Kemeny.exclusive_cost
#print axioms Kemeny.terminal_energy
#print axioms Kemeny.resistance_from_energy
#print axioms Kemeny.spectral_filter
#print axioms Kemeny.interval_sign
#print axioms Kemeny.endpoint_tests
#print axioms Kemeny.path_three
#print axioms Kemeny.exterior_surplus
#print axioms Kemeny.crossing_cost
#print axioms Kemeny.threshold
#print axioms Kemeny.charge_nonneg
#print axioms Kemeny.budget
#print axioms Kemeny.payments_nn
#print axioms Kemeny.payment_lb
#print axioms Kemeny.single_end
#print axioms Kemeny.dirichlet_energy
#print axioms Kemeny.energy_bound
#print axioms Kemeny.resistance_bound
