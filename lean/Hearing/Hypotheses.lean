module
public import Hearing.Transfer

/-! Constraints on a shared calibration across aggregate observations.
The sample values used below are inputs. No sampling or causal assumptions
are axiomatised. -/
public noncomputable section
namespace Hearing.Hypotheses
open Hearing.Transfer

/-- A is control minus comparison amplitude, T is comparison minus control
latency. c converts a latency difference into the units used for A. -/
def Fits (r c A T : ℝ) : Prop :=
  ∃ j s : ℝ, 0 ≤ j ∧ 0 ≤ s ∧ A = j+s ∧ c*T = j+r*s

variable {r c A T : ℝ}

/-- No nonnegative decomposition can reproduce a negative loss. -/
theorem negative_loss (ha : A < 0) : ¬ Fits r c A T := by
  rintro ⟨j,s,hj,hs,e,_⟩
  linarith

/-- A single row, with no division by a zero or negative delay. -/
theorem row_interval (hr : r < 1) (ht : 0 < T) :
    Fits r c A T ↔ r*(A/T) ≤ c ∧ c ≤ A/T := by
  unfold Fits
  rw [feasible hr, ← mul_div_assoc, div_le_iff₀ ht, le_div_iff₀ ht]

/-- If lo and hi are attained extrema, one common scale fits all rows
precisely when it lies in this closed interval. -/
theorem common_interval {ι : Type} (a t : ι → ℝ) (lo hi : ι)
    (ht : ∀ i, 0 < t i) (hr : 0 ≤ r) (hr' : r < 1)
    (hlo : ∀ i, a lo / t lo ≤ a i / t i)
    (hhi : ∀ i, a i / t i ≤ a hi / t hi) :
    (∀ i, Fits r c (a i) (t i)) ↔
      r*(a hi/t hi) ≤ c ∧ c ≤ a lo/t lo := by
  constructor
  · intro h
    exact ⟨((row_interval hr' (ht hi)).mp (h hi)).1,
      ((row_interval hr' (ht lo)).mp (h lo)).2⟩
  · rintro ⟨h₁,h₂⟩ i
    exact (row_interval hr' (ht i)).mpr
      ⟨(mul_le_mul_of_nonneg_left (hhi i) hr).trans h₁,h₂.trans (hlo i)⟩

/-- Existence after eliminating the unknown positive calibration. -/
theorem calibration_exists {ι : Type} (a t : ι → ℝ) (lo hi : ι)
    (ht : ∀ i, 0 < t i) (ha : ∀ i, 0 < a i) (hr : 0 ≤ r) (hr' : r < 1)
    (hlo : ∀ i, a lo / t lo ≤ a i / t i)
    (hhi : ∀ i, a i / t i ≤ a hi / t hi) :
    (∃ k : ℝ, 0 < k ∧ ∀ i, Fits r k (a i) (t i)) ↔
      r ≤ (a lo/t lo)/(a hi/t hi) := by
  have hpos := div_pos (ha hi) (ht hi)
  rw [le_div_iff₀ hpos]
  constructor
  · rintro ⟨k,_,h⟩
    obtain ⟨h₁,h₂⟩ := (common_interval a t lo hi ht hr hr' hlo hhi).mp h
    exact h₁.trans h₂
  · intro h
    exact ⟨_, div_pos (ha lo) (ht lo),
      (common_interval a t lo hi ht hr hr' hlo hhi).mpr ⟨h,le_rfl⟩⟩

/-- At r = 1/4 even two CMT1A group-mean rows (5.6 and 11.3 kHz)
cannot share a calibration. The four rational inputs are workbook contrasts. -/
theorem example_excluded :
    ¬ ∃ k : ℝ, Fits (1/4) k (13/150) (17/72) ∧ Fits (1/4) k (86/225) (27/200) := by
  rintro ⟨k,h₁,h₂⟩
  rw [row_interval (by norm_num) (by norm_num)] at h₁ h₂
  linarith [h₁.2,h₂.1]

/-- If a delay-only offset is added, its minimum size is constrained.
Allow an arbitrary real offset d and assume the residual decomposition fits. -/
theorem offset_bound {d : ℝ} (hr : r < 1)
    (h : Fits r 1 A (c*T-d)) : c*T-A ≤ d ∧ d ≤ c*T-r*A := by
  obtain ⟨h₁,h₂⟩ := (feasible hr).mp h
  constructor <;> linarith

/-- If an independently bounded masking gain B can add at most B back to the
observed loss, when can an apparent amplitude increase coexist with delay?
The construction at g = c*T-A puts all the residual on the timing arm. -/
theorem masking_iff {B : ℝ} (hr : r < 1) (ha : A ≤ 0) (ht : 0 ≤ c*T) :
    (∃ g : ℝ, 0 ≤ g ∧ g ≤ B ∧ Fits r c (A+g) T) ↔ c*T-A ≤ B := by
  constructor
  · rintro ⟨g,_,hB,h⟩
    have h' := ((feasible hr).mp h).2
    linarith
  · intro h
    exact ⟨c*T-A,sub_nonneg.mpr (ha.trans ht),h,c*T,0,ht,le_rfl,by ring,by ring⟩

end Hearing.Hypotheses
