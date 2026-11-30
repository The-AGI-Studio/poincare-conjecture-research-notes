import Lean

namespace PoincareResearch.SurgeryArithmetic

abbrev Rat := Lean.Rat

theorem cubic_rescaling (h factor : Int) :
    24 * ((h * factor) * (h * factor) * (h * factor)) =
      (factor * factor * factor) * (24 * (h * h * h)) := by
  ac_rfl

def volumeOverPi (h : Rat) : Rat :=
  8 * h * h * (3 * h)

theorem worked_volumes :
    volumeOverPi (1/2) = 3 ∧ volumeOverPi (1/4) = 3/8 ∧
      volumeOverPi (1/4) / volumeOverPi (1/2) = 1/8 := by
  decide

theorem linear_cutoff_rejected :
    volumeOverPi (1/4) ≠ volumeOverPi (1/2) / 2 := by
  fail_if_success
    have : volumeOverPi (1/4) = volumeOverPi (1/2) / 2 := by decide
  decide

def adjustedWidth (width elapsed : Rat) : Rat :=
  width - 4 * elapsed

def clockTime (x : Rat) : Rat :=
  x * x * x * x - 1

def beforeCut : Rat := adjustedWidth 6 (2 - 1)
def afterCut : Rat := beforeCut - 1/2
def zeroPoint : Rat := 2 + afterCut / 4

theorem two_intervals :
    clockTime 2 = 15 ∧ beforeCut = 2 ∧ afterCut = 3/2 ∧
      zeroPoint = 19/8 ∧ adjustedWidth afterCut (zeroPoint - 2) = 0 := by
  decide

theorem worked_clock_and_later_bound :
    clockTime zeroPoint = 126225/4096 ∧
      adjustedWidth afterCut ((5/2 : Rat) - 2) = -1/2 := by
  decide

theorem upward_restart_rejected :
    adjustedWidth (beforeCut + 1/2) (zeroPoint - 2) = 1 ∧
      adjustedWidth (beforeCut + 1/2) (zeroPoint - 2) ≠ 0 := by
  fail_if_success
    have : adjustedWidth (beforeCut + 1/2) (zeroPoint - 2) = 0 := by decide
  decide

#print axioms cubic_rescaling
#print axioms worked_volumes
#print axioms linear_cutoff_rejected
#print axioms two_intervals
#print axioms worked_clock_and_later_bound
#print axioms upward_restart_rejected

end PoincareResearch.SurgeryArithmetic
