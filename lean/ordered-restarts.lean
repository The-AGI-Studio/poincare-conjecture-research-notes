import Lean

namespace PoincareResearch.OrderedRestarts

/-- Three decreases with two restart multipliers in between. -/
def interleaved (width firstDecrease secondDecrease thirdDecrease firstFactor secondFactor : Int) : Int :=
  secondFactor * (firstFactor * (width - firstDecrease) - secondDecrease) - thirdDecrease

theorem interleaved_endpoint (width d1 d2 d3 m1 m2 : Int) :
    interleaved width d1 d2 d3 m1 m2 =
      (m2 * m1) * width - (m2 * m1) * d1 - m2 * d2 - d3 := by
  simp only [interleaved, Int.mul_sub, Int.mul_assoc]

theorem adjacent_swap_gap (width decrease factor : Int) :
    (factor * width - decrease) - factor * (width - decrease) = (factor - 1) * decrease := by
  rw [Int.mul_sub]
  calc
    (factor * width - decrease) - (factor * width - factor * decrease) =
        (factor * width - decrease) + (factor * decrease - factor * width) := by
      rw [Int.sub_eq_add_neg, Int.neg_sub]
    _ = (factor * decrease - factor * width) + (factor * width - decrease) := Int.add_comm _ _
    _ = (factor * decrease - factor * width + factor * width) - decrease :=
      (Int.add_sub_assoc (factor * decrease - factor * width) (factor * width) decrease).symm
    _ = factor * decrease - decrease := by rw [Int.sub_add_cancel]
    _ = (factor - 1) * decrease := by rw [Int.sub_mul, Int.one_mul]

theorem later_restart_scales_swap_gap (width decrease firstFactor laterFactor : Int) :
    laterFactor * (firstFactor * width - decrease) -
      laterFactor * (firstFactor * (width - decrease)) =
    laterFactor * ((firstFactor - 1) * decrease) := by
  rw [← Int.mul_sub, adjacent_swap_gap]

/-- Each upper bound can be passed forward through the remaining updates. -/
theorem interleaved_upper_bound
    {width w1 w2 w3 w4 finish d1 d2 d3 m1 m2 : Int}
    (m1Nonneg : 0 ≤ m1) (m2Nonneg : 0 ≤ m2)
    (stretch1 : w1 ≤ width - d1) (restart1 : w2 ≤ m1 * w1)
    (stretch2 : w3 ≤ w2 - d2) (restart2 : w4 ≤ m2 * w3)
    (stretch3 : finish ≤ w4 - d3) :
    finish ≤ interleaved width d1 d2 d3 m1 m2 := by
  have throughFirstRestart := Int.le_trans restart1 (Int.mul_le_mul_of_nonneg_left stretch1 m1Nonneg)
  have throughSecondStretch := Int.le_trans stretch2 (Int.sub_le_sub_right throughFirstRestart d2)
  have throughSecondRestart := Int.le_trans restart2
    (Int.mul_le_mul_of_nonneg_left throughSecondStretch m2Nonneg)
  exact Int.le_trans stretch3 (Int.sub_le_sub_right throughSecondRestart d3)

private def applyStep (width : Lean.Rat) (step : Lean.Rat × Lean.Rat) : Lean.Rat :=
  step.1 * width - step.2

private def widthHistory : Lean.Rat → List (Lean.Rat × Lean.Rat) → List Lean.Rat
  | width, [] => [width]
  | width, step :: rest => width :: widthHistory (applyStep width step) rest

private def firstFactor : Lean.Rat := (5 / 4) * (5 / 4)
private def secondFactor : Lean.Rat := (6 / 5) * (6 / 5)
private def stretch : Lean.Rat × Lean.Rat := (1, 1 / 2)
private def restart1 : Lean.Rat × Lean.Rat := (firstFactor, 0)
private def restart2 : Lean.Rat × Lean.Rat := (secondFactor, 0)

private def prescribedSteps := [stretch, restart1, stretch, restart2, stretch]
private def swappedSteps := [restart1, stretch, stretch, restart2, stretch]

private def endpoint (steps : List (Lean.Rat × Lean.Rat)) : Lean.Rat := steps.foldl applyStep 2

theorem worked_histories :
    widthHistory 2 prescribedSteps = [2, 3 / 2, 75 / 32, 59 / 32, 531 / 200, 431 / 200] ∧
    widthHistory 2 swappedSteps = [2, 25 / 8, 21 / 8, 17 / 8, 153 / 50, 64 / 25] :=
  ⟨rfl, rfl⟩

theorem worked_endpoints :
    endpoint prescribedSteps = 431 / 200 ∧ endpoint swappedSteps = 64 / 25 :=
  ⟨rfl, rfl⟩

theorem worked_swap_gap :
    endpoint swappedSteps - endpoint prescribedSteps = 81 / 200 ∧
    secondFactor * (firstFactor - 1) * (1 / 2) = 81 / 200 :=
  ⟨rfl, rfl⟩

/-- The arithmetic model refutes the proposed invariance under the first swap. -/
theorem order_independence_rejected : endpoint prescribedSteps ≠ endpoint swappedSteps := by
  fail_if_success
    have : endpoint prescribedSteps = endpoint swappedSteps := by decide
  decide

#print axioms interleaved_endpoint
#print axioms adjacent_swap_gap
#print axioms later_restart_scales_swap_gap
#print axioms interleaved_upper_bound
#print axioms worked_histories
#print axioms worked_endpoints
#print axioms worked_swap_gap
#print axioms order_independence_rejected

end PoincareResearch.OrderedRestarts
