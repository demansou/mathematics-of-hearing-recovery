module
public import Hearing.Molecular

/-!
Two conditional extensions. The first concerns normalized observation channels.
The second couples both arms of the equilibrium to one common input.
Neither assigns physiological values to the coefficients.
-/
public noncomputable section
namespace Hearing.Transfer
open Hearing.Molecular

variable {J S A L r : ℝ}

/-- With equal latency weights even the pair of readings can be ambiguous. -/
theorem ambiguous (h : 0 < A) :
    (A, (0:ℝ)) ≠ (0, A) ∧ A + 0 = 0 + A ∧ A + 1*0 = 0 + 1*A := by
  simp [h.ne']

/-- A and L are dimensionless, with a specified relative weight r. -/
theorem decode (hr : r < 1) :
    (A = J + S ∧ L = J + r*S) ↔
    (J = (L-r*A)/(1-r) ∧ S = (A-L)/(1-r)) := by
  have h := (sub_pos.mpr hr).ne'
  rw [eq_div_iff h, eq_div_iff h]
  constructor
  · rintro ⟨rfl,rfl⟩
    constructor <;> ring
  · rintro ⟨hj,hs⟩
    have hA : (1-r)*(A-(J+S)) = 0 := by linarith
    have e := sub_eq_zero.mp ((mul_eq_zero.mp hA).resolve_left h)
    exact ⟨e, by linarith⟩

theorem feasible (hr : r < 1) :
    (∃ j s : ℝ, 0 ≤ j ∧ 0 ≤ s ∧ A = j+s ∧ L = j+r*s) ↔ r*A ≤ L ∧ L ≤ A := by
  constructor
  · rintro ⟨j,s,hj,hs,rfl,rfl⟩
    constructor <;> nlinarith
  · rintro ⟨hl,hu⟩
    exact ⟨_, _, div_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hr.le),
      div_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr hr.le), (decode hr).mpr ⟨rfl,rfl⟩⟩

/-- At fixed A the absolute error amplification is exact. -/
theorem sensitivity (hr : r < 1) (δ : ℝ) :
    |((A-(L+δ))/(1-r)) - ((A-L)/(1-r))| = |δ|/(1-r) := by
  rw [← sub_div, show A-(L+δ)-(A-L) = -δ by ring, abs_div, abs_neg,
    abs_of_pos (sub_pos.mpr hr)]

variable {a b g k l x y : ℝ}

/-- Effective half-saturation scales k,l can differ between pathways. -/
def response (a b g k l x : ℝ) := equilibrium a b g (x/(k+x)) (x/(l+x))

theorem comparison (ha : 0 < a) (hb : 0 < b) (hg : 0 ≤ g) (hk : 0 < k)
    (hl : 0 < l) (hx : 0 ≤ x) (hxy : x < y) :
    response a b g k l x < response a b g k l y ↔
    0 < a*k*l*(l+x+y) + ((a+g)*k-g*l)*x*y := by
  have hy := hx.trans_lt hxy
  unfold response
  rw [lower_iff ha hb hg (by positivity) (by positivity) (by positivity) (by positivity)]
  have hd : 0 < (k+x)*(k+y)*(l+x)*(l+y) := by positivity
  have factor :
      (k+x)*(k+y)*(l+x)*(l+y) * (y/(k+y)*(a+g*(x/(l+x))) - x/(k+x)*(a+g*(y/(l+y)))) =
      (y-x) * (a*k*l*(l+x+y) + ((a+g)*k-g*l)*x*y) := by
    field_simp
    ring
  rw [← sub_pos, ← mul_pos_iff_of_pos_left hd, factor,
    mul_pos_iff_of_pos_left (sub_pos.mpr hxy)]

/-- Necessary as well as sufficient for a rise at every ordered pair. -/
theorem increasing_iff (ha : 0 < a) (hb : 0 < b) (hg : 0 ≤ g)
    (hk : 0 < k) (hl : 0 < l) :
    (∀ x y : ℝ, 0 ≤ x → x < y → response a b g k l x < response a b g k l y) ↔
    g*l ≤ (a+g)*k := by
  constructor
  · intro inc
    by_contra! h
    let c := g*l-(a+g)*k
    have hc : 0 < c := sub_pos.mpr h
    let t := 1 + a*k*l*(l+3)/c
    have ht : 1 < t := lt_add_of_pos_right _ (by positivity)
    have ht' : 0 < t := by linarith
    have e : c*t = c + a*k*l*(l+3) := by
      unfold t
      field_simp
    have small := mul_lt_mul_of_pos_left
      (show l+t+2*t < (l+3)*t by nlinarith) (show 0 < a*k*l by positivity)
    have big := mul_lt_mul_of_pos_right (show a*k*l*(l+3) < c*t by linarith) ht'
    have rise := (comparison ha hb hg hk hl ht'.le (show t < 2*t by linarith)).mp
      (inc t (2*t) ht'.le (by linarith))
    rw [show (a+g)*k-g*l = -c by unfold c; ring] at rise
    linarith [show 0 < c*t*t by positivity]
  · intro h x y hx hxy
    apply (comparison ha hb hg hk hl hx hxy).mpr
    have hy := hx.trans_lt hxy
    have h' := sub_nonneg.mpr h
    positivity

theorem turning_example :
    response 1 1 4 1 10 1 < response 1 1 4 1 10 2 ∧
    response 1 1 4 1 10 10 < response 1 1 4 1 10 2 := by
  constructor <;> apply (lower_iff (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)).mpr <;> norm_num

/-- A separate hypothetical marker model. z represents receptor activity,
t represents background mediator input. No parameters are shared across tissues. -/
def marker (p q h z t : ℝ) := p*z + q*t - h*z*t

variable {p q h z w t : ℝ}

/-- At fixed mediator input, a negative interaction can reverse a positive main effect. -/
theorem interaction (hz : z < w) :
    marker p q h w t < marker p q h z t ↔ p < h*t := by
  unfold marker
  rw [← sub_neg, show p*w + q*t - h*w*t - (p*z + q*t - h*z*t) =
    (w-z)*(p-h*t) by ring, ← mul_zero (w-z), mul_lt_mul_iff_right₀ (sub_pos.mpr hz), sub_neg]

/-- A mediator that itself responds to z changes the comparison criterion. -/
theorem mediation (hz : z < w) (s : ℝ) :
    marker p q h w (t+s*w) < marker p q h z (t+s*z) ↔
    p+q*s < h*(t+s*(z+w)) := by
  unfold marker
  rw [← sub_neg, show p*w + q*(t+s*w) - h*w*(t+s*w) -
    (p*z + q*(t+s*z) - h*z*(t+s*z)) =
    (w-z)*(p+q*s-h*(t+s*(z+w))) by ring,
    ← mul_zero (w-z), mul_lt_mul_iff_right₀ (sub_pos.mpr hz), sub_neg]

end Hearing.Transfer
