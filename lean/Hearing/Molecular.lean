module
public import Hearing

/-!
# From reversible binding to the scalar repair model

All concentrations are dimensionless ratios to the corresponding dissociation
constant. This layer assumes a shared binding site with no cooperativity.
The conditional link to the repair ODE is stated explicitly below.
-/

public noncomputable section
open Set
namespace Hearing.Molecular

/-- With mutually exclusive ligands, f, p and q are the free, agonist-bound
and competitor-bound fractions. x and y are free concentration / Kd. -/
def Balance (x y f p q : ℝ) : Prop := f + p + q = 1 ∧ p = x*f ∧ q = y*f

def occupancy (x y : ℝ) := x / (1+x+y)

variable {x y f p q a b g v : ℝ}

/-- Mass conservation and the two equilibrium relations have exactly this solution. -/
theorem binding_iff (hx : 0 ≤ x) (hy : 0 ≤ y) :
    Balance x y f p q ↔
      f = 1/(1+x+y) ∧ p = occupancy x y ∧ q = y/(1+x+y) := by
  have hd : 0 < 1+x+y := by positivity
  constructor
  · rintro ⟨total, hp, hq⟩
    have hf : f = 1/(1+x+y) := by
      rw [eq_div_iff hd.ne']
      linarith
    refine ⟨hf, ?_, ?_⟩
    · rw [hp,hf,occupancy,mul_one_div]
    · rw [hq,hf,mul_one_div]
  · rintro ⟨rfl,rfl,rfl⟩
    unfold Balance occupancy
    refine ⟨?_, by ring, by ring⟩
    rw [← add_div, ← add_div, div_self hd.ne']

theorem fraction (hx : 0 ≤ x) (hy : 0 ≤ y) : occupancy x y ∈ Icc (0:ℝ) 1 := by
  unfold occupancy
  exact ⟨by positivity, (div_le_one (by positivity)).mpr (by linarith)⟩

/-- A one-site saturation curve follows when no competitor is present. -/
theorem saturation {A K : ℝ} (hA : 0 ≤ A) (hK : 0 < K) :
    occupancy (A/K) 0 = A/(K+A) := by
  unfold occupancy
  have h : 0 < 1 + A/K := by positivity
  rw [add_zero]
  field_simp

theorem more_agonist {x' : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) (h : x < x') :
    occupancy x y < occupancy x' y := by
  have hx' := hx.trans h.le
  unfold occupancy
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  nlinarith [mul_pos (sub_pos.mpr h) (by positivity : 0 < 1+y)]

theorem more_competitor {y' : ℝ} (hx : 0 < x) (hy : 0 ≤ y) (h : y < y') :
    occupancy x y' < occupancy x y := by
  have hy' := hy.trans h.le
  unfold occupancy
  exact div_lt_div_of_pos_left hx (by positivity) (by linarith)

/-- Model assumption: only bound agonist signals, and drive is proportional
to its occupancy with efficacy e. No residue distance determines e. -/
def signal (e x y : ℝ) := e * occupancy x y

theorem admissible {e : ℝ} (he : e ∈ Icc (0:ℝ) 1) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    signal e x y ∈ Icc (0:ℝ) 1 := by
  have ho := fraction hx hy
  exact ⟨mul_nonneg he.1 ho.1, (mul_le_of_le_one_left ho.1 he.2).trans ho.2⟩

/-- A direct instantiation of the previously verified recovery solution.
Binding is equilibrated and the concentrations are held fixed. -/
theorem coupled_flow {e : ℝ} (ha : 0 < a) (hb : 0 < b)
    (he : e ∈ Icc (0:ℝ) 1) (hx : 0 ≤ x) (hy : 0 ≤ y)
    {d t : ℝ} (hd : d ∈ Icc (0:ℝ) 1) (ht : 0 ≤ t) :
    let u := signal e x y
    HasDerivAt (flow a b u d) (rate a b u (flow a b u d t)) t ∧
      flow a b u d t ∈ Icc (0:ℝ) 1 := by
  have hu := (admissible he hx hy).1
  exact ⟨flow_deriv ha hb hu d t, flow_bounds ha hb hu hd ht⟩

/-- u is injury drive and v is support. The assumed repair rate is a+g*v. -/
def equilibrium (a b g u v : ℝ) := b*u/(a+g*v+b*u)

theorem steady {u d : ℝ} (ha : 0 < a) (hb : 0 < b) (hg : 0 ≤ g)
    (hu : 0 ≤ u) (hv : 0 ≤ v) :
    rate (a+g*v) b u d = 0 ↔ d = equilibrium a b g u v := by
  unfold rate equilibrium
  rw [eq_div_iff (by positivity : 0 < a+g*v+b*u).ne']
  constructor <;> intro h <;> linarith

/-- Even if both drives fall, the sign of the change depends on their balance.
Index 0 denotes the initial setting, index 1 the new setting. -/
theorem lower_iff {u₀ u₁ v₀ v₁ : ℝ} (ha : 0 < a) (hb : 0 < b) (hg : 0 ≤ g)
    (hu₀ : 0 ≤ u₀) (hu₁ : 0 ≤ u₁) (hv₀ : 0 ≤ v₀) (hv₁ : 0 ≤ v₁) :
    equilibrium a b g u₁ v₁ < equilibrium a b g u₀ v₀ ↔
      u₁*(a+g*v₀) < u₀*(a+g*v₁) := by
  unfold equilibrium
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  conv_rhs => rw [← mul_lt_mul_iff_right₀ hb]
  constructor <;> intro h <;> linarith

/-- At fixed support, increasing a silent competitor lowers the predicted
steady deficit, assuming positive agonist and efficacy. -/
theorem fixed_support {e y' : ℝ} (ha : 0 < a) (hb : 0 < b) (hg : 0 ≤ g)
    (hv : 0 ≤ v) (he : 0 < e) (hx : 0 < x) (hy : 0 ≤ y) (h : y < y') :
    equilibrium a b g (signal e x y') v < equilibrium a b g (signal e x y) v := by
  apply (lower_iff ha hb hg (mul_nonneg he.le (fraction hx.le hy).1)
    (mul_nonneg he.le (fraction hx.le (hy.trans h.le)).1) hv hv).mpr
  exact mul_lt_mul_of_pos_right (mul_lt_mul_of_pos_left (more_competitor hx hy h) he)
    (by positivity)

/-- Same drop in injury drive, opposite net outcomes when support also changes.
All numbers are dimensionless examples. -/
theorem reversal :
    equilibrium 1 1 2 (1/2) 1 < equilibrium 1 1 2 1 1 ∧
    equilibrium 1 1 2 1 1 < equilibrium 1 1 2 (1/2) 0 := by
  norm_num [equilibrium]

end Hearing.Molecular
