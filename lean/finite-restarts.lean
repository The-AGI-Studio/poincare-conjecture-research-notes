import Lean

namespace PoincareResearch.FiniteRestarts

/-- Changes in time coordinate and adjusted width, over a common denominator. -/
structure Step where
  advance : Int
  widthChange : Int

def totalAdvance : List Step → Int
  | [] => 0
  | step :: rest => step.advance + totalAdvance rest

def totalWidthChange : List Step → Int
  | [] => 0
  | step :: rest => step.widthChange + totalWidthChange rest

/-- Each step moves forward or restarts at the same coordinate, and obeys the bound. -/
def Admissible : List Step → Prop
  | [] => True
  | step :: rest =>
      0 ≤ step.advance ∧ step.widthChange ≤ -(4 * step.advance) ∧ Admissible rest

theorem finite_change_bound (steps : List Step) (allowed : Admissible steps) :
    totalWidthChange steps ≤ -(4 * totalAdvance steps) := by
  induction steps with
  | nil => exact Int.le_refl 0
  | cons step rest inductionHypothesis =>
    have allowedHere : step.widthChange ≤ -(4 * step.advance) := allowed.2.1
    have allowedRest : Admissible rest := allowed.2.2
    calc
      totalWidthChange (step :: rest) = step.widthChange + totalWidthChange rest := rfl
      _ ≤ -(4 * step.advance) + -(4 * totalAdvance rest) :=
        Int.add_le_add allowedHere (inductionHypothesis allowedRest)
      _ = -(4 * totalAdvance (step :: rest)) := by
        rw [totalAdvance, Int.mul_add, Int.neg_add]

theorem finite_width_bound (steps : List Step) (initial : Int) (allowed : Admissible steps) :
    initial + totalWidthChange steps ≤ initial - 4 * totalAdvance steps := by
  rw [Int.sub_eq_add_neg]
  exact Int.add_le_add_left (finite_change_bound steps allowed) initial

/-- The Cycle 10 input changes, all in units of one thirty-second. -/
def workedSequence : List Step :=
  [⟨2, -8⟩, ⟨0, -2⟩, ⟨2, -8⟩, ⟨0, -4⟩, ⟨2, -8⟩,
   ⟨0, -2⟩, ⟨2, -8⟩, ⟨0, -4⟩, ⟨5, -20⟩]

theorem worked_sequence_admissible : Admissible workedSequence := by
  simp only [workedSequence, Admissible] <;> decide

theorem worked_sequence_values :
    32 + totalAdvance workedSequence = 45 ∧
    64 + totalWidthChange workedSequence = 0 ∧
    64 - 4 * totalAdvance workedSequence = 12 :=
  ⟨rfl, rfl, rfl⟩

private def risingRestart : List Step := [⟨0, 1⟩]

/-- Dropping the local condition would incorrectly admit this single upward restart. -/
theorem unchecked_bound_rejected :
    ¬ (totalWidthChange risingRestart ≤ -(4 * totalAdvance risingRestart)) := by
  fail_if_success
    have : totalWidthChange risingRestart ≤ -(4 * totalAdvance risingRestart) := by decide
  decide

#print axioms finite_change_bound
#print axioms finite_width_bound
#print axioms worked_sequence_admissible
#print axioms worked_sequence_values
#print axioms unchecked_bound_rejected

end PoincareResearch.FiniteRestarts
