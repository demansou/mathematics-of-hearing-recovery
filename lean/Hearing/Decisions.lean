module
public import Hearing.Hypotheses

/-! Decision rules for H3–H6. Theorems use exact real-valued observations.
They do not infer error distributions or validate biological pathways. -/
public noncomputable section
namespace Hearing.Decisions
open Hearing.Hypotheses Hearing.Transfer

/-- H3. Each frequency may need its own correction, all bounded by B. -/
theorem common_budget {ι : Type} {r c B : ℝ} (A T : ι → ℝ)
    (hr : r < 1) (ha : ∀ i, A i ≤ 0) (ht : ∀ i, 0 ≤ c*T i) :
    (∀ i, ∃ g : ℝ, 0 ≤ g ∧ g ≤ B ∧ Fits r c (A i+g) (T i)) ↔
      ∀ i, c*T i - A i ≤ B :=
  forall_congr' fun i => masking_iff hr (ha i) (ht i)

/-- Exact six-month group contrasts from contrasts.csv, in frequency order.
The first two constraints imply the other two for any nonnegative scale. -/
theorem six_month_budget {c B : ℝ} (hc : 0 ≤ c) :
    (c*(7/125) + 69831/500000 ≤ B ∧
     c*(31/500) + 5373/250000 ≤ B ∧
     c*(23/500) + 40763/500000 ≤ B ∧
     c*(23/500) + 1247/100000 ≤ B) ↔
    max (c*(7/125) + 69831/500000) (c*(31/500) + 5373/250000) ≤ B := by
  rw [max_le_iff]
  constructor
  · exact fun h => ⟨h.1,h.2.1⟩
  · rintro ⟨h₁,h₂⟩
    exact ⟨h₁,h₂,by linarith,by linarith⟩

theorem switch_scale (c : ℝ) :
    c*(31/500) + 5373/250000 ≤ c*(7/125) + 69831/500000 ↔ c ≤ 3939/200 := by
  constructor <;> intro h <;> linarith

/-- H4. Three ordered inputs in one fixed context. A non-rise cannot be
followed by a strict rise. In particular a strict interior trough is impossible. -/
theorem no_rebound {a b g k l x y z : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hg : 0 ≤ g) (hk : 0 < k) (hl : 0 < l)
    (hx : 0 ≤ x) (hxy : x < y) (hyz : y < z)
    (h : response a b g k l y ≤ response a b g k l x) :
    response a b g k l z ≤ response a b g k l y := by
  have hy := hx.trans_lt hxy
  have hz := hy.trans hyz
  have left := le_of_not_gt (mt (comparison ha hb hg hk hl hx hxy).mpr (not_lt.mpr h))
  by_contra! h'
  have right := (comparison ha hb hg hk hl hy.le hyz).mp h'
  have h₁ := mul_nonpos_of_nonneg_of_nonpos hz.le left
  have h₂ := mul_nonneg hx right.le
  have hzx := sub_pos.mpr (hxy.trans hyz)
  have h₃ : 0 < a*k*l*(z-x)*(l+y) := by positivity
  linarith only [h₁,h₂,h₃]

/-- H5. The fixed model is nondecreasing and the responsive model falls
on the same contrast exactly under these two simultaneous inequalities. -/
theorem discordance {p q h z w t s : ℝ} (hz : z < w) :
    (marker p q h z t ≤ marker p q h w t ∧
      marker p q h w (t+s*w) < marker p q h z (t+s*z)) ↔
      (h*t ≤ p ∧ p+q*s < h*(t+s*(z+w))) := by
  rw [← not_lt, interaction hz, not_lt, mediation hz]

/-- H6. Four readings with a common multiplier about any fixed floor
obey this out-of-sample prediction, assuming the first step decreases. -/
theorem fourth {y₀ y₁ y₂ y₃ m ρ : ℝ} (h : y₁ < y₀)
    (h₁ : y₁-m = ρ*(y₀-m)) (h₂ : y₂-m = ρ*(y₁-m))
    (h₃ : y₃-m = ρ*(y₂-m)) :
    y₃ = y₂ + ((y₁-y₂)/(y₀-y₁))*(y₂-y₁) := by
  have ratio : (y₁-y₂)/(y₀-y₁) = ρ := (div_eq_iff (sub_pos.mpr h).ne').mpr (by linarith)
  rw [ratio]
  linarith

end Hearing.Decisions
