import Lean

namespace PoincareResearch.PairwiseRestartEffects

theorem scaled_excess_increment (scale running before effect after : Int)
    (update : after * scale = (before + effect) * scale - before * effect) :
    ((running + effect - after) - (running - before)) * scale = before * effect := by
  rw [Int.sub_mul, Int.sub_mul (running + effect) after scale,
    Int.sub_mul running before scale, Int.add_mul, update, Int.add_mul]
  omega

def eligible (running : Int) : List (Int × Int) → Prop
  | [] => True
  | (effect, priorCombined) :: rest =>
    0 ≤ effect ∧ 0 ≤ priorCombined ∧ priorCombined ≤ running ∧
      eligible (running + effect) rest

def gapNumerator : List (Int × Int) → Int
  | [] => 0
  | (effect, priorCombined) :: rest => effect * priorCombined + gapNumerator rest

def pairNumerator (running : Int) : List (Int × Int) → Int
  | [] => 0
  | (effect, _) :: rest => effect * running + pairNumerator (running + effect) rest

theorem finite_pairwise_bound (rows : List (Int × Int)) (running : Int)
    (valid : eligible running rows) :
    0 ≤ gapNumerator rows ∧ gapNumerator rows ≤ pairNumerator running rows := by
  induction rows generalizing running with
  | nil => simp [gapNumerator, pairNumerator]
  | cons row rest inductionHypothesis =>
    obtain ⟨effect, priorCombined⟩ := row
    obtain ⟨effectNonnegative, combinedNonnegative, combinedBound, restValid⟩ := valid
    obtain ⟨restNonnegative, restBound⟩ := inductionHypothesis (running + effect) restValid
    simp only [gapNumerator, pairNumerator]
    exact ⟨Int.add_nonneg (Int.mul_nonneg effectNonnegative combinedNonnegative) restNonnegative,
      Int.add_le_add (Int.mul_le_mul_of_nonneg_left combinedBound effectNonnegative) restBound⟩

theorem two_effects (scale a b : Int) :
    (a + b) * scale - (scale * scale - (scale - a) * (scale - b)) = a * b := by
  simp only [Int.mul_sub, Int.sub_mul, Int.add_mul, Int.mul_add, Int.mul_comm]
  omega

theorem three_effects (scale a b c : Int) :
    (a + b + c) * scale * scale -
      (scale * scale * scale - (scale - a) * (scale - b) * (scale - c)) =
      (a * b + a * c + b * c) * scale - a * b * c := by
  simp only [Int.mul_sub, Int.sub_mul, Int.add_mul, Int.mul_add, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

private def combined (effects : List Lean.Rat) : Lean.Rat :=
  1 - effects.foldl (fun product effect => product * (1 - effect)) 1

private def total (effects : List Lean.Rat) : Lean.Rat :=
  effects.foldl (· + ·) 0

private def two : List Lean.Rat := [1/4, 1/5]
private def three : List Lean.Rat := [1/4, 1/5, 1/6]

theorem worked_examples :
    combined two = 2/5 ∧ total two - combined two = 1/20 ∧
    combined three = 1/2 ∧ total three - combined three = 7/60 ∧
    (1/4 : Lean.Rat) * (1/5) + (1/4) * (1/6) + (1/5) * (1/6) = 1/8 ∧
    (1/8 : Lean.Rat) - (total three - combined three) = 1/120 := by
  decide

theorem pairwise_equality_rejected : total three - combined three < (1/8 : Lean.Rat) := by
  fail_if_success
    have : total three - combined three = (1/8 : Lean.Rat) := by decide
  decide

#print axioms scaled_excess_increment
#print axioms finite_pairwise_bound
#print axioms two_effects
#print axioms three_effects
#print axioms worked_examples
#print axioms pairwise_equality_rejected

end PoincareResearch.PairwiseRestartEffects
