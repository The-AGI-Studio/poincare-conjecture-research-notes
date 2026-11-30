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

/-- The additive comparison uses the local width inequalities alone. -/
def LocalBounds : List Step → Prop
  | [] => True
  | step :: rest => step.widthChange ≤ -(4 * step.advance) ∧ LocalBounds rest

theorem finite_change_bound_of_local_bounds (steps : List Step) (allowed : LocalBounds steps) :
    totalWidthChange steps ≤ -(4 * totalAdvance steps) := by
  induction steps with
  | nil => exact Int.le_refl 0
  | cons step rest inductionHypothesis =>
    have allowedHere : step.widthChange ≤ -(4 * step.advance) := allowed.1
    have allowedRest : LocalBounds rest := allowed.2
    calc
      totalWidthChange (step :: rest) = step.widthChange + totalWidthChange rest := rfl
      _ ≤ -(4 * step.advance) + -(4 * totalAdvance rest) :=
        Int.add_le_add allowedHere (inductionHypothesis allowedRest)
      _ = -(4 * totalAdvance (step :: rest)) := by
        rw [totalAdvance, Int.mul_add, Int.neg_add]

private theorem local_bounds_of_admissible (steps : List Step) (allowed : Admissible steps) :
    LocalBounds steps := by
  induction steps with
  | nil => exact True.intro
  | cons _ _ inductionHypothesis => exact ⟨allowed.2.1, inductionHypothesis allowed.2.2⟩

theorem finite_change_bound (steps : List Step) (allowed : Admissible steps) :
    totalWidthChange steps ≤ -(4 * totalAdvance steps) :=
  finite_change_bound_of_local_bounds steps (local_bounds_of_admissible steps allowed)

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

private theorem stretch_change_le {a b c : Int} (h : b ≤ a - c) : b - a ≤ -c := by
  apply Int.sub_right_le_of_le_add
  rw [Int.add_comm, ← Int.sub_eq_add_neg]
  exact h

private theorem restart_change_le {a b : Int} (h : b ≤ a) : b - a ≤ 0 := by
  simpa only [Int.sub_self] using Int.sub_le_sub_right h a

private theorem add_differences (a b c : Int) : (b - a) + (c - b) = c - a := by
  calc
    (b - a) + (c - b) = (c - b) + (b - a) := Int.add_comm _ _
    _ = (c - b + b) - a := (Int.add_sub_assoc (c - b) b a).symm
    _ = c - a := by rw [Int.sub_add_cancel]

/-- Recover the earlier two-restart bound by adding the five local inequalities. -/
theorem two_restart_bound_via_finite
    (x0 x1 x2 finish start before1 after1 before2 after2 last : Int)
    (stretch1 : before1 ≤ start - 4 * (x1 - x0))
    (restart1 : after1 ≤ before1)
    (stretch2 : before2 ≤ after1 - 4 * (x2 - x1))
    (restart2 : after2 ≤ before2)
    (stretch3 : last ≤ after2 - 4 * (finish - x2)) :
    last ≤ start - 4 * (finish - x0) := by
  let steps : List Step :=
    [⟨x1 - x0, before1 - start⟩, ⟨0, after1 - before1⟩,
     ⟨x2 - x1, before2 - after1⟩, ⟨0, after2 - before2⟩,
     ⟨finish - x2, last - after2⟩]
  have localBounds : LocalBounds steps :=
    ⟨stretch_change_le stretch1, restart_change_le restart1,
     stretch_change_le stretch2, restart_change_le restart2,
     stretch_change_le stretch3, True.intro⟩
  have result := finite_change_bound_of_local_bounds steps localBounds
  simp only [steps, totalWidthChange, totalAdvance, Int.add_zero, Int.zero_add,
    add_differences] at result
  rw [Int.sub_eq_add_neg]
  exact Int.le_add_of_sub_left_le result

/-- Cycle 12's worked example in units of one eighth. -/
theorem worked_two_restart_case : (0 : Int) ≤ 16 - 4 * (11 - 8) := by
  exact two_restart_bound_via_finite 8 9 10 11 16 12 10 6 4 0
    (by decide) (by decide) (by decide) (by decide) (by decide)

/-- An upward first restart gives width ten eighths, beyond the four-eighth bound. -/
theorem two_restart_false_variant_rejected :
    ¬ ((10 : Int) ≤ 16 - 4 * (11 - 8)) := by
  fail_if_success
    have : (10 : Int) ≤ 16 - 4 * (11 - 8) := by decide
  decide

#print axioms finite_change_bound
#print axioms finite_width_bound
#print axioms worked_sequence_admissible
#print axioms worked_sequence_values
#print axioms unchecked_bound_rejected

#print axioms finite_change_bound_of_local_bounds
#print axioms two_restart_bound_via_finite
#print axioms worked_two_restart_case
#print axioms two_restart_false_variant_rejected

end PoincareResearch.FiniteRestarts
