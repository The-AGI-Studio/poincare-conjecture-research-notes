import Lean

namespace PoincareResearch.Width

/-- Convert the model coordinate back to the original time. -/
def timeAt (x : Lean.Rat) : Lean.Rat :=
  x * x * x * x - 1

/-- The adjusted width before any jumps in the Cycle 6 model. -/
def adjustedWidth (x : Lean.Rat) : Lean.Rat :=
  6 - 4 * x

/-- Continue a smooth model stretch from a given adjusted width. -/
def continueStretch (width startX endX : Lean.Rat) : Lean.Rat :=
  width - 4 * (endX - startX)

theorem model_zero_time :
    adjustedWidth (3 / 2) = 0 ∧ timeAt (3 / 2) = 65 / 16 :=
  ⟨rfl, rfl⟩

theorem model_other_samples :
    adjustedWidth 1 = 2 ∧ adjustedWidth (5 / 4) = 1 ∧ adjustedWidth (7 / 4) = -1 :=
  ⟨rfl, rfl, rfl⟩

/-- For a positive denominator this is the zero condition after clearing it. -/
theorem adjusted_width_numerator_zero_iff (x : Lean.Rat) :
    6 * (x.den : Int) - 4 * x.num = 0 ↔ 2 * x.num = 3 * (x.den : Int) := by
  have factored :
      6 * (x.den : Int) - 4 * x.num = 2 * (3 * (x.den : Int) - 2 * x.num) := by
    simp only [Int.mul_sub, ← Int.mul_assoc]
    rfl
  rw [factored, Int.mul_eq_zero]
  constructor
  · intro productZero
    rcases productZero with impossible | differenceZero
    · nomatch impossible
    · exact (Int.sub_eq_zero.mp differenceZero).symm
  · intro same
    exact Or.inr (Int.sub_eq_zero.mpr same.symm)

theorem model_restart_time :
    timeAt (5 / 4) = 369 / 256 ∧ adjustedWidth (5 / 4) = 1 :=
  ⟨rfl, rfl⟩

theorem unchanged_restart_accepted : (1 : Lean.Rat) ≤ adjustedWidth (5 / 4) := by
  decide

theorem upward_restart_rejected : ¬ ((2 : Lean.Rat) ≤ adjustedWidth (5 / 4)) := by
  fail_if_success
    have : (2 : Lean.Rat) ≤ adjustedWidth (5 / 4) := by decide
  decide

theorem width_at_old_deadline_after_upward_restart :
    continueStretch 2 (5 / 4) (3 / 2) = 1 :=
  rfl

/-- Use integer numerators after putting every coordinate and width over one
    positive denominator. Each interval drops by at least four times its length. -/
theorem bound_across_two_restarts
    (x0 x1 x2 finish start before1 after1 before2 after2 last : Int)
    (stretch1 : before1 ≤ start - 4 * (x1 - x0))
    (restart1 : after1 ≤ before1)
    (stretch2 : before2 ≤ after1 - 4 * (x2 - x1))
    (restart2 : after2 ≤ before2)
    (stretch3 : last ≤ after2 - 4 * (finish - x2)) :
    last ≤ start - 4 * (finish - x0) := by
  omega

#print axioms model_zero_time
#print axioms model_other_samples
#print axioms adjusted_width_numerator_zero_iff
#print axioms model_restart_time
#print axioms unchanged_restart_accepted
#print axioms upward_restart_rejected
#print axioms width_at_old_deadline_after_upward_restart
#print axioms bound_across_two_restarts

end PoincareResearch.Width
