module

public import Mathlib.Analysis.SpecialFunctions.ExpDeriv
public import Mathlib.Analysis.SpecialFunctions.Log.Deriv
public import Mathlib.Tactic.LinearCombination
public import Mathlib.Analysis.Calculus.Deriv.MeanValue
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.NormNum

/-!
# Timing and recovery in a scalar repair model

All statements concern real-valued functions. No empirical observations are axioms.
The parameters a and b stand for the manuscript's repair and damage rates.
-/

public noncomputable section
open Real Set Filter
open scoped Topology

namespace Hearing

/-- The deficit equation's right-hand side. -/
@[expose] def rate (a b u d : ℝ) := b*u - (a + b*u)*d

/-- Constant-drive solution, with initial deficit d at time zero. -/
def flow (a b u d t : ℝ) : ℝ :=
  let q := b*u / (a + b*u)
  q + (d - q) * exp (-(a + b*u)*t)

variable {a b u d t s T : ℝ}

@[simp] theorem flow_zero (a b u d : ℝ) : flow a b u d 0 = d := by
  simp [flow]

/-- The proposed formula solves the differential equation at every real time. -/
theorem flow_deriv (ha : 0 < a) (hb : 0 < b) (hu : 0 ≤ u) (d t : ℝ) :
    HasDerivAt (flow a b u d) (rate a b u (flow a b u d t)) t := by
  have hk : 0 < a + b*u := by positivity
  let q := b*u / (a + b*u)
  have hq : (a + b*u)*q = b*u := mul_div_cancel₀ _ hk.ne'
  have h := ((((hasDerivAt_id' t).const_mul (-(a+b*u))).exp).const_mul (d-q)).const_add q
  convert h using 1
  · rfl
  change b*u - (a+b*u)*(q+(d-q)*exp (-(a+b*u)*t)) = _
  linear_combination -hq

/-- Differences decay by exactly the homogeneous factor. -/
theorem flow_difference (a b u d e t : ℝ) :
    flow a b u d t - flow a b u e t = (d-e)*exp (-(a+b*u)*t) := by
  unfold flow
  ring

theorem flow_bounds (ha : 0 < a) (hb : 0 < b) (hu : 0 ≤ u)
    (hd : d ∈ Icc (0:ℝ) 1) (ht : 0 ≤ t) : flow a b u d t ∈ Icc (0:ℝ) 1 := by
  have hk : 0 < a + b*u := by positivity
  let q := b*u / (a + b*u)
  have hq : 0 ≤ q := by unfold q; positivity
  have hq' : q ≤ 1 := (div_le_one hk).mpr (by linarith)
  let w := exp (-(a+b*u)*t)
  have hw : 0 < w := exp_pos _
  have hw' : w ≤ 1 := exp_le_one_iff.mpr (mul_nonpos_of_nonpos_of_nonneg
    (neg_nonpos.mpr hk.le) ht)
  change q + (d-q)*w ∈ Icc (0:ℝ) 1
  constructor
  · nlinarith [mul_nonneg hq (sub_nonneg.mpr hw'), mul_nonneg hd.1 hw.le]
  · nlinarith [mul_nonneg (sub_nonneg.mpr hq') (sub_nonneg.mpr hw'),
      mul_nonneg (sub_nonneg.mpr hd.2) hw.le]

/-- Zero drive gives exact exponential decay. -/
theorem repair (a b d t : ℝ) : flow a b 0 d t = d * exp (-(a*t)) := by
  simp [flow]

theorem recovery (ha : 0 < a) (b d : ℝ) :
    Tendsto (flow a b 0 d) atTop (𝓝 0) := by
  have h : Tendsto (fun t : ℝ => a*t) atTop atTop :=
    (tendsto_const_mul_atTop_of_pos ha).mpr tendsto_id
  simp only [show flow a b 0 d = fun t => d * exp (-(a*t)) from funext (repair a b d)]
  simpa only [mul_zero, Function.comp_def] using
    (tendsto_exp_neg_atTop_nhds_zero.comp h).const_mul d

/-- At finite times a strictly positive deficit remains positive. -/
theorem finite_repair (hd : 0 < d) (a b t : ℝ) : 0 < flow a b 0 d t := by
  rw [repair]
  positivity

/-- Theorem 2. The ratio identity also holds for a decreasing trajectory. -/
theorem successive_increments (a b u d t h : ℝ) :
    flow a b u d (t+2*h) - flow a b u d (t+h) =
    exp (-(a+b*u)*h) * (flow a b u d (t+h) - flow a b u d t) := by
  rw [show t+2*h = t+h+h by ring]
  simp only [flow, mul_add, exp_add]
  ring

/-- The shape constraint for three equally spaced affine observations. -/
theorem midpoint (ha : 0 < a) (hb : 0 < b) (hu : 0 ≤ u) {h : ℝ} (hh : 0 ≤ h)
    (g c : ℝ) (inc : g * (flow a b u d (t+h) - flow a b u d t) ≥ 0) :
    (c + g*flow a b u d t) + (c + g*flow a b u d (t+2*h)) ≤
      2*(c + g*flow a b u d (t+h)) := by
  have hw : exp (-(a+b*u)*h) ≤ 1 := exp_le_one_iff.mpr
    (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr (by positivity)) hh)
  have hle := mul_le_mul_of_nonneg_right hw inc
  linear_combination hle + g * successive_increments a b u d t h

/-- Equation (4), with errors bounded by δ at each observation. -/
theorem error_floor {y₀ y₁ y₂ Y₀ Y₁ Y₂ δ : ℝ} (hm : Y₀ + Y₂ ≤ 2*Y₁)
    (h₀ : |Y₀-y₀| ≤ δ) (h₁ : |Y₁-y₁| ≤ δ) (h₂ : |Y₂-y₂| ≤ δ) :
    max 0 (y₀ - 2*y₁ + y₂) / 4 ≤ δ := by
  rw [div_le_iff₀ (by norm_num : (0:ℝ) < 4)]
  exact max_le (by linarith [abs_nonneg (Y₀-y₀)]) (by
    linarith [(abs_le.mp h₀).1, (abs_le.mp h₁).2, (abs_le.mp h₂).1])

/-- The manuscript's illustrative triplet, not a statistical test. -/
theorem five_dB {x y z δ : ℝ} (hm : x+z ≤ 2*y)
    (hx : |x-40| ≤ δ) (hy : |y-55| ≤ δ) (hz : |z-90| ≤ δ) : 5 ≤ δ := by
  have h := error_floor hm hx hy hz
  norm_num at h
  exact h

/-! ## Sharp endpoint bounds (Theorem 3)

We allow any finite number of switches. On each open piece the accumulated
exposure E and deficit D satisfy their differential equations. They must be
continuous across switches. There is no derivative requirement at a switch.
-/

/-- A finite partition, specified without making the partition points data. -/
inductive Pieces (P : ℝ → Prop) : ℝ → ℝ → Prop where
  | single {l r} (lr : l ≤ r) (valid : ∀ x ∈ Ioo l r, P x) : Pieces P l r
  | join {l m r} (left : Pieces P l m) (right : Pieces P m r) : Pieces P l r

theorem Pieces.ordered {P : ℝ → Prop} {l r : ℝ} (h : Pieces P l r) : l ≤ r := by
  induction h with
  | single lr _ => exact lr
  | join _ _ ih jh => exact ih.trans jh

/-- Apply the mean value theorem separately on every piece. -/
theorem Pieces.increase {P : ℝ → Prop} {l r : ℝ} (h : Pieces P l r)
    {f : ℝ → ℝ} (hc : ContinuousOn f (Icc l r))
    (hd : ∀ x, P x → ∃ v, HasDerivAt f v x ∧ 0 ≤ v) : f l ≤ f r := by
  induction h with
  | @single l r lr valid =>
    have aux : ∀ x ∈ interior (Icc l r), HasDerivAt f (deriv f x) x ∧ 0 ≤ deriv f x := by
      intro x hx
      rw [interior_Icc] at hx
      obtain ⟨v, hv, hv'⟩ := hd x (valid x hx)
      rw [hv.deriv]
      exact ⟨hv,hv'⟩
    exact monotoneOn_of_deriv_nonneg (convex_Icc l r) hc
      (fun x hx => (aux x hx).1.differentiableAt.differentiableWithinAt)
      (fun x hx => (aux x hx).2) (left_mem_Icc.mpr lr) (right_mem_Icc.mpr lr) lr
  | join left right ih jh =>
    exact (ih (hc.mono (Icc_subset_Icc le_rfl right.ordered))).trans
      (jh (hc.mono (Icc_subset_Icc left.ordered le_rfl)))

/-- A witness for every smooth point. The rate u may vary with time. -/
def Dynamics (a b : ℝ) (E D : ℝ → ℝ) (x : ℝ) : Prop :=
  0 ≤ E x ∧ E x ≤ x ∧ ∃ u ∈ Icc (0:ℝ) 1,
    HasDerivAt E u x ∧ HasDerivAt D (rate a b u (D x)) x

/-- Deficit after full drive for e time units from zero. -/
def full (a b e : ℝ) : ℝ := flow a b 1 0 e

theorem full_formula (a b e : ℝ) :
    full a b e = b/(a+b) * (1-exp (-(a+b)*e)) := by
  simp only [full, flow, mul_one]
  ring

theorem full_nonneg (ha : 0 < a) (hb : 0 < b) (ht : 0 ≤ t) :
    0 ≤ full a b t :=
  (flow_bounds ha hb zero_le_one (by constructor <;> norm_num) ht).1

/-- An integrating factor converts a differential inequality into an order
    statement. The slack function G is the gap to the chosen barrier. -/
theorem compare_gap {E D G : ℝ → ℝ}
    (pieces : Pieces (Dynamics a b E D) 0 T)
    (ce : ContinuousOn E (Icc 0 T)) (cg : ContinuousOn G (Icc 0 T))
    (h0 : G 0 = 0)
    (step : ∀ x u, 0 ≤ E x → E x ≤ x → u ∈ Icc (0:ℝ) 1 →
      HasDerivAt E u x → HasDerivAt D (rate a b u (D x)) x →
      ∃ v, HasDerivAt G v x ∧ 0 ≤ v + (a+b*u)*G x) : 0 ≤ G T := by
  let w := fun x => exp (a*x + b*E x)
  have cw : ContinuousOn w (Icc 0 T) :=
    continuous_exp.comp_continuousOn (((continuousOn_const (c := a)).mul continuousOn_id).add ((continuousOn_const (c := b)).mul ce))
  have h : w 0 * G 0 ≤ w T * G T := by
    apply pieces.increase (f := fun x => w x * G x) (cw.mul cg)
    rintro x ⟨he, he', u, hu, de, dd⟩
    obtain ⟨v, dv, hv⟩ := step x u he he' hu de dd
    have dw := (((hasDerivAt_id' x).const_mul a).add (de.const_mul b)).exp
    refine ⟨_, dw.mul dv, ?_⟩
    dsimp
    nlinarith only [mul_nonneg (exp_pos (a*x+b*E x)).le hv]
  rw [h0, mul_zero] at h
  exact nonneg_of_mul_nonneg_right h (exp_pos _)

/-- For a piecewise differentiable history, early and late blocks bound the
    endpoint. The constraints 0 ≤ E(x) ≤ x are explicit in Dynamics. -/
theorem exposure_bounds {E D : ℝ → ℝ} (ha : 0 < a) (hb : 0 < b)
    (pieces : Pieces (Dynamics a b E D) 0 T)
    (ce : ContinuousOn E (Icc 0 T)) (cd : ContinuousOn D (Icc 0 T))
    (e0 : E 0 = 0) (d0 : D 0 = 0) :
    exp (-(a*(T-E T))) * full a b (E T) ≤ D T ∧ D T ≤ full a b (E T) := by
  have cf : ContinuousOn (fun x => full a b (E x)) (Icc 0 T) :=
    (continuous_iff_continuousAt.mpr fun x =>
      (flow_deriv ha hb zero_le_one 0 x).continuousAt).comp_continuousOn ce
  have df : ∀ x u, HasDerivAt E u x →
      HasDerivAt (fun t => full a b (E t)) (rate a b 1 (full a b (E x))*u) x :=
    fun x _ de => (flow_deriv ha hb zero_le_one 0 (E x)).comp x de
  have z : full a b (E 0) = 0 := by rw [e0, full, flow_zero]
  constructor
  · let w := fun x => exp (-(a*(x-E x)))
    have cw : ContinuousOn w (Icc 0 T) :=
      continuous_exp.comp_continuousOn ((continuousOn_const (c := a)).mul (continuousOn_id.sub ce)).neg
    apply sub_nonneg.mp
    apply compare_gap pieces ce (cd.sub (cw.mul cf)) (by simp [d0,z])
    intro x u _ hex hu de dd
    have dw := ((((hasDerivAt_id' x).sub de).const_mul a).neg).exp
    refine ⟨_, dd.sub (dw.mul (df x u de)), ?_⟩
    have hw : w x ≤ 1 := exp_le_one_iff.mpr (neg_nonpos.mpr
      (mul_nonneg ha.le (sub_nonneg.mpr hex)))
    have h := mul_nonneg (mul_nonneg hb.le hu.1) (sub_nonneg.mpr hw)
    dsimp [rate, w] at h ⊢
    linarith only [h]
  · apply sub_nonneg.mp
    apply compare_gap pieces ce (cf.sub cd) (by simp [d0,z])
    intro x u he _ hu de dd
    refine ⟨_, (df x u de).sub dd, ?_⟩
    have h := mul_nonneg (mul_nonneg ha.le (sub_nonneg.mpr hu.2)) (full_nonneg ha hb he)
    dsimp [rate]
    linarith only [h]

/-- At full drive the deficit increases strictly with elapsed time. -/
theorem full_increasing (ha : 0 < a) (hb : 0 < b) : StrictMono (full a b) := by
  intro x y hxy
  rw [full_formula, full_formula]
  exact mul_lt_mul_of_pos_left (sub_lt_sub_left
    (exp_lt_exp.mpr (mul_lt_mul_of_neg_left hxy (by linarith))) _) (by positivity)

/-- An initial full-drive block followed by zero drive gives the lower
    endpoint. Reversing the blocks gives the upper endpoint. -/
theorem endpoint_blocks (a b e rest : ℝ) :
    flow a b 0 (full a b e) rest = exp (-(a*rest))*full a b e ∧
    flow a b 1 (flow a b 0 0 rest) e = full a b e := by
  rw [repair, repair, mul_comm, zero_mul]
  exact ⟨rfl, rfl⟩

/-! ## A counterexample with no numerical approximation -/

/-- A two-unit experiment, with a switch at time one and a = b = 1.
    Exposure is the area of the two unit-width rectangles. -/
structure Schedule where
  first : ℝ
  second : ℝ
  first_ok : first ∈ Icc (0:ℝ) 1
  second_ok : second ∈ Icc (0:ℝ) 1

def Schedule.exposure (s : Schedule) := s.first + s.second

def Schedule.deficit (s : Schedule) (t : ℝ) :=
  if t ≤ 1 then flow 1 1 s.first 0 t
  else flow 1 1 s.second (flow 1 1 s.first 0 1) (t-1)

def Schedule.crosses (s : Schedule) (c : ℝ) :=
  ∃ t ∈ Icc (0:ℝ) 2, c < s.deficit t

def front : Schedule := ⟨1, 0, by constructor <;> norm_num, by constructor <;> norm_num⟩
def evenDrive : Schedule :=
  ⟨1/2, 1/2, by constructor <;> norm_num, by constructor <;> norm_num⟩

theorem front_crosses : front.crosses (1/3) := by
  refine ⟨1, by constructor <;> norm_num, ?_⟩
  have he : 3 < exp 2 := by linarith [Real.add_one_lt_exp (by norm_num : (2:ℝ) ≠ 0)]
  have hi : exp (-2) < 1/3 := by
    rw [exp_neg, ← one_div, div_lt_div_iff₀ (exp_pos _) (by norm_num)]
    linarith
  norm_num [Schedule.deficit, front, flow]
  linarith

private theorem half_below (hd : d < 1/3) (t : ℝ) : flow 1 1 (1/2) d t < 1/3 := by
  have hq : (1:ℝ)*(1/2)/(1+1*(1/2)) = 1/3 := by norm_num
  simp only [flow, hq]
  exact add_lt_of_neg_right _ (mul_neg_of_neg_of_pos (sub_neg.mpr hd) (exp_pos _))

theorem even_safe : ¬ evenDrive.crosses (1/3) := by
  rintro ⟨t, _, h⟩
  apply not_lt_of_ge _ h
  unfold Schedule.deficit
  split
  · exact (half_below (by norm_num : (0:ℝ) < 1/3) _).le
  · exact (half_below (half_below (by norm_num : (0:ℝ) < 1/3) 1) _).le

/-- Even for one fixed cutoff, no predicate of exposure alone works for all
    admissible two-block schedules. In particular no scalar threshold works. -/
theorem no_exposure_classifier :
    ¬ ∃ p : ℝ → Prop, ∀ s : Schedule, s.crosses (1/3) ↔ p s.exposure := by
  rintro ⟨p, hp⟩
  have eq : front.exposure = evenDrive.exposure := by
    norm_num [Schedule.exposure, front, evenDrive]
  have h := (hp front).mp front_crosses
  rw [eq] at h
  exact even_safe ((hp evenDrive).mpr h)

/-! ## The capped exposure budget (Theorem 4)

Parameterize the cap by h, the time needed to reach it at full drive.
The partition can include h even if the drive does not switch there.
-/

/-- Include interval membership in each piece's local hypotheses. -/
theorem Pieces.localize {P : ℝ → Prop} {l r : ℝ} (h : Pieces P l r)
    {Q : ℝ → Prop} (f : ∀ x ∈ Icc l r, P x → Q x) : Pieces Q l r := by
  induction h with
  | single lr valid =>
    exact .single lr (fun x hx => f x ⟨hx.1.le,hx.2.le⟩ (valid x hx))
  | join left right ih jh =>
    exact .join (ih fun x hx => f x ⟨hx.1, hx.2.trans right.ordered⟩)
      (jh fun x hx => f x ⟨left.ordered.trans hx.1, hx.2⟩)

def hold (a b c : ℝ) := a*c/(b*(1-c))

/-- A smaller drive early on can increase residual integrity, but by at most
    this factor. This accounts for exposure that was saved before the cap. -/
theorem integrity_bound {E D : ℝ → ℝ} (ha : 0 < a) (hb : 0 < b)
    (pieces : Pieces (Dynamics a b E D) 0 T)
    (ce : ContinuousOn E (Icc 0 T)) (cd : ContinuousOn D (Icc 0 T))
    (e0 : E 0 = 0) (d0 : D 0 = 0) :
    1-D T ≤ exp (b*(T-E T)) * (1-full a b T) := by
  have cf : Continuous (full a b) := continuous_iff_continuousAt.mpr fun x =>
    (flow_deriv ha hb zero_le_one 0 x).continuousAt
  have cw : ContinuousOn (fun x => exp (b*(x-E x))) (Icc 0 T) :=
    continuous_exp.comp_continuousOn ((continuousOn_const (c := b)).mul (continuousOn_id.sub ce))
  apply sub_nonneg.mp
  apply compare_gap pieces ce
    ((cw.mul ((continuousOn_const (c := (1:ℝ))).sub cf.continuousOn)).sub
      ((continuousOn_const (c := (1:ℝ))).sub cd)) (by simp [e0,d0,full])
  intro x u _ hex _ de dd
  have dw := (((hasDerivAt_id' x).sub de).const_mul b).exp
  have df : HasDerivAt (full a b) (rate a b 1 (full a b x)) x :=
    flow_deriv ha hb zero_le_one 0 x
  refine ⟨_, (dw.mul (df.const_sub 1)).sub (dd.const_sub 1), ?_⟩
  have h : 1 ≤ exp (b*(x-E x)) :=
    Real.one_le_exp_iff.mpr (mul_nonneg hb.le (sub_nonneg.mpr hex))
  dsimp [rate]
  linarith only [mul_nonneg ha.le (sub_nonneg.mpr h)]

/-- No trajectory staying below c = full a b h can spend more than this
    budget. Only the portion after h needs an explicit cap assumption. -/
theorem capped_budget {E D : ℝ → ℝ} {h c : ℝ} (ha : 0 < a) (hb : 0 < b)
    (pre : Pieces (Dynamics a b E D) 0 h) (post : Pieces (Dynamics a b E D) h T)
    (ce : ContinuousOn E (Icc 0 T)) (cd : ContinuousOn D (Icc 0 T))
    (e0 : E 0 = 0) (d0 : D 0 = 0)
    (hit : full a b h = c) (hc : c < 1) (cap : ∀ t ∈ Icc h T, D t ≤ c) :
    E T ≤ h + (T-h) * hold a b c := by
  have hh := pre.ordered
  have ht := post.ordered
  have sub₁ : Icc 0 h ⊆ Icc 0 T := Icc_subset_Icc le_rfl ht
  have sub₂ : Icc h T ⊆ Icc 0 T := Icc_subset_Icc hh le_rfl
  have hpos : ∀ t ∈ Icc h T, 0 < 1-D t := fun t tx =>
    sub_pos.mpr ((cap t tx).trans_lt hc)
  have hstart := integrity_bound ha hb pre (ce.mono sub₁) (cd.mono sub₁) e0 d0
  rw [hit] at hstart
  have hlog := Real.log_le_log (hpos h (left_mem_Icc.mpr ht)) hstart
  rw [Real.log_mul (exp_pos _).ne' (sub_pos.mpr hc).ne', Real.log_exp] at hlog
  have hend := Real.log_le_log (sub_pos.mpr hc)
    (sub_le_sub_left (cap T (right_mem_Icc.mpr ht)) 1)
  let G := fun x => b*hold a b c*x - (b*E x + log (1-D x))
  have cg : ContinuousOn G (Icc h T) :=
    ((continuousOn_const (c := b*hold a b c)).mul continuousOn_id).sub
      (((continuousOn_const (c := b)).mul (ce.mono sub₂)).add
        (((continuousOn_const (c := (1:ℝ))).sub (cd.mono sub₂)).log
          (fun x hx => (hpos x hx).ne')))
  have hlocal : Pieces (fun x => D x ≤ c ∧ Dynamics a b E D x) h T :=
    post.localize (fun x hx he => ⟨cap x hx, he⟩)
  have inc : G h ≤ G T := by
    apply hlocal.increase cg
    rintro x ⟨hx, _, _, u, _, de, dd⟩
    have hp := sub_pos.mpr (hx.trans_lt hc)
    refine ⟨_, ((hasDerivAt_id' x).const_mul (b*hold a b c)).sub
      ((de.const_mul b).add ((dd.const_sub 1).log hp.ne')), ?_⟩
    dsimp [hold, rate]
    have hc' := sub_pos.mpr hc
    field_simp
    linarith only [mul_nonneg ha.le (sub_nonneg.mpr hx)]
  unfold G at inc
  apply le_of_mul_le_mul_left _ hb
  linarith only [inc, hlog, hend]

/-- The two constant-drive stages attaining the budget in capped_budget.
    The second stage has admissible drive and keeps the deficit exactly at c. -/
theorem attaining_stages {h c : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hh : 0 ≤ h) (hit : full a b h = c) :
    (∀ t ∈ Icc (0:ℝ) h, full a b t ≤ c) ∧
      hold a b c ∈ Icc (0:ℝ) 1 ∧ ∀ s, flow a b (hold a b c) c s = c := by
  have hc : 0 ≤ c := hit ▸ full_nonneg ha hb hh
  have hc' : c < b/(a+b) := by
    rw [← hit, full_formula]
    exact mul_lt_of_lt_one_right (by positivity) (sub_lt_self _ (exp_pos _))
  have hlt : c < 1 := hc'.trans ((div_lt_one (by positivity : 0 < a+b)).mpr (by linarith))
  have pos := sub_pos.mpr hlt
  have hu : 0 ≤ hold a b c := div_nonneg (mul_nonneg ha.le hc) (mul_pos hb pos).le
  refine ⟨fun t ht => ((full_increasing ha hb).monotone ht.2).trans_eq hit, ⟨hu, ?_⟩, ?_⟩
  · unfold hold
    rw [div_le_one (mul_pos hb pos)]
    linarith [(lt_div_iff₀ (by positivity : 0 < a+b)).mp hc']
  · intro s
    have q : b*hold a b c / (a+b*hold a b c) = c := by
      rw [div_eq_iff (by positivity : 0 < a+b*hold a b c).ne']
      unfold hold
      field_simp
      ring
    simp [flow, q]

/-! ## Rate identification -/

/-- Proposition 5, in generic observation coordinates. -/
theorem identify {y₀ y₁ y₂ m k h : ℝ}
    (hh : 0 < h) (hy : y₁ < y₀) (hk : 0 < k)
    (p : y₁-m = exp (-(k*h))*(y₀-m)) (q : y₂-m = exp (-(k*h))*(y₁-m)) :
    let ρ := (y₁-y₂)/(y₀-y₁)
    0 < ρ ∧ ρ < 1 ∧ k = -log ρ / h ∧ m = (y₁-ρ*y₀)/(1-ρ) := by
  have hr : (y₁-y₂)/(y₀-y₁) = exp (-(k*h)) :=
    (div_eq_iff (sub_pos.mpr hy).ne').mpr (by linarith)
  have hlt : exp (-(k*h)) < 1 := exp_lt_one_iff.mpr (neg_neg_of_pos (mul_pos hk hh))
  dsimp only
  rw [hr]
  refine ⟨exp_pos _, hlt, ?_, ?_⟩
  · rw [log_exp, neg_neg, mul_div_cancel_right₀ _ hh.ne']
  · rw [eq_div_iff (sub_pos.mpr hlt).ne']
    linarith

end Hearing
