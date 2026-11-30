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

/-- A model step together with a permitted upward change at a restart. -/
structure AllowanceStep where
  step : Step
  allowance : Int

def AllowanceStep.netChange (entry : AllowanceStep) : Step :=
  ⟨entry.step.advance, entry.step.widthChange - entry.allowance⟩

def totalAllowance : List AllowanceStep → Int
  | [] => 0
  | entry :: rest => entry.allowance + totalAllowance rest

/-- The coordinate moves forward or stays fixed. Allowances are nonnegative and
    can be positive only at a restart, where the coordinate stays fixed. -/
def AllowanceAdmissible : List AllowanceStep → Prop
  | [] => True
  | entry :: rest =>
      (0 ≤ entry.step.advance ∧ 0 ≤ entry.allowance ∧
        (entry.step.advance = 0 ∨ entry.allowance = 0)) ∧
      entry.step.widthChange ≤ -(4 * entry.step.advance) + entry.allowance ∧
      AllowanceAdmissible rest

private theorem net_local_bounds (steps : List AllowanceStep)
    (allowed : AllowanceAdmissible steps) : LocalBounds (steps.map AllowanceStep.netChange) := by
  induction steps with
  | nil => exact True.intro
  | cons _ _ inductionHypothesis =>
    exact ⟨Int.sub_right_le_of_le_add allowed.2.1, inductionHypothesis allowed.2.2⟩

private theorem allowance_totals (steps : List AllowanceStep) :
    totalAdvance (steps.map AllowanceStep.netChange) = totalAdvance (steps.map AllowanceStep.step) ∧
    totalWidthChange (steps.map AllowanceStep.netChange) + totalAllowance steps =
      totalWidthChange (steps.map AllowanceStep.step) := by
  induction steps with
  | nil => exact ⟨rfl, rfl⟩
  | cons entry rest inductionHypothesis =>
    constructor
    · change entry.step.advance + totalAdvance (rest.map AllowanceStep.netChange) =
        entry.step.advance + totalAdvance (rest.map AllowanceStep.step)
      rw [inductionHypothesis.1]
    · let netWidth := totalWidthChange (rest.map AllowanceStep.netChange)
      change (entry.step.widthChange - entry.allowance + netWidth) +
        (entry.allowance + totalAllowance rest) =
        entry.step.widthChange + totalWidthChange (rest.map AllowanceStep.step)
      rw [Int.add_assoc (entry.step.widthChange - entry.allowance),
        Int.add_left_comm netWidth entry.allowance,
        ← Int.add_assoc (entry.step.widthChange - entry.allowance) entry.allowance,
        Int.sub_add_cancel]
      exact congrArg (Int.add entry.step.widthChange) inductionHypothesis.2

theorem finite_width_bound_with_allowances (steps : List AllowanceStep) (initial : Int)
    (allowed : AllowanceAdmissible steps) :
    initial + totalWidthChange (steps.map AllowanceStep.step) ≤
      initial - 4 * totalAdvance (steps.map AllowanceStep.step) + totalAllowance steps := by
  have netBound := finite_change_bound_of_local_bounds _ (net_local_bounds steps allowed)
  have totals := allowance_totals steps
  calc
    initial + totalWidthChange (steps.map AllowanceStep.step) =
        initial + (totalWidthChange (steps.map AllowanceStep.netChange) + totalAllowance steps) := by
      rw [totals.2]
    _ ≤ initial + (-(4 * totalAdvance (steps.map AllowanceStep.netChange)) + totalAllowance steps) :=
      Int.add_le_add_left (Int.add_le_add_right netBound _) _
    _ = initial - 4 * totalAdvance (steps.map AllowanceStep.step) + totalAllowance steps := by
      rw [totals.1, Int.sub_eq_add_neg, Int.add_assoc]

/-- Cycle 14's worked example in units of one eighth. -/
private def allowanceExample : List AllowanceStep :=
  [⟨⟨1, -4⟩, 0⟩, ⟨⟨0, 2⟩, 2⟩, ⟨⟨1, -4⟩, 0⟩, ⟨⟨0, 1⟩, 1⟩, ⟨⟨1, -4⟩, 0⟩]

theorem allowance_example_admissible : AllowanceAdmissible allowanceExample := by
  simp only [allowanceExample, AllowanceAdmissible] <;> decide

theorem allowance_example_values :
    8 + totalAdvance (allowanceExample.map AllowanceStep.step) = 11 ∧
    totalAllowance allowanceExample = 3 ∧
    16 + totalWidthChange (allowanceExample.map AllowanceStep.step) = 7 ∧
    16 - 4 * totalAdvance (allowanceExample.map AllowanceStep.step) + totalAllowance allowanceExample = 7 :=
  ⟨rfl, rfl, rfl, rfl⟩

theorem allowance_example_bound : (7 : Int) ≤ 7 :=
  finite_width_bound_with_allowances allowanceExample 16 allowance_example_admissible

/-- Dropping the allowances leaves a false endpoint bound for the same sequence. -/
theorem zero_allowance_variant_rejected :
    ¬ (16 + totalWidthChange (allowanceExample.map AllowanceStep.step) ≤
      16 - 4 * totalAdvance (allowanceExample.map AllowanceStep.step)) := by
  change ¬ ((7 : Int) ≤ 4)
  fail_if_success
    have : (7 : Int) ≤ 4 := by decide
  decide

#print axioms finite_width_bound_with_allowances
#print axioms allowance_example_admissible
#print axioms allowance_example_values
#print axioms allowance_example_bound
#print axioms zero_allowance_variant_rejected

end PoincareResearch.FiniteRestarts
