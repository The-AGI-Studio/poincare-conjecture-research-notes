import Lean

namespace PoincareResearch.CapComparison

abbrev Rat := Lean.Rat

theorem length_rescaling (radius h factor : Int) :
    radius * (h * factor) = factor * (radius * h) := by
  ac_rfl

theorem time_rescaling (duration h factor : Int) :
    duration * (h * factor) * (h * factor) =
      (factor * factor) * (duration * h * h) := by
  ac_rfl

def comparisonRadius (h : Rat) : Rat := 4 * h
def timeWindow (h : Rat) : Rat := (3/4 : Rat) * h * h
def normalizedTime (time h : Rat) : Rat := time / (h * h)

theorem worked_radii :
    comparisonRadius (1/4) = 1 ∧ comparisonRadius (1/8) = 1/2 := by
  decide

theorem worked_windows :
    timeWindow (1/4) = 3/64 ∧ timeWindow (1/8) = 3/256 ∧
      timeWindow (1/8) = timeWindow (1/4) / 4 := by
  decide

theorem normalization :
    normalizedTime (timeWindow (1/4)) (1/4) = 3/4 ∧
      normalizedTime (timeWindow (1/8)) (1/8) = 3/4 := by
  decide

theorem linear_time_rejected :
    timeWindow (1/4) / 2 = 3/128 ∧
      normalizedTime (timeWindow (1/4) / 2) (1/8) = 3/2 ∧
      timeWindow (1/8) ≠ timeWindow (1/4) / 2 := by
  fail_if_success
    have : timeWindow (1/8) = timeWindow (1/4) / 2 := by decide
  decide

#print axioms length_rescaling
#print axioms time_rescaling
#print axioms worked_radii
#print axioms worked_windows
#print axioms normalization
#print axioms linear_time_rejected

end PoincareResearch.CapComparison
