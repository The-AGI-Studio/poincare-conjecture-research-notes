import Lean

namespace PoincareResearch.CumulativeRestartEffects

theorem scaled_step_bound {scale before effect after : Int}
    (positiveScale : 0 < scale) (beforeNonneg : 0 ≤ before)
    (effectNonneg : 0 ≤ effect)
    (update : after * scale = (before + effect) * scale - before * effect) :
    after ≤ before + effect := by
  apply Int.le_of_mul_le_mul_right _ positiveScale
  rw [update]
  exact Int.sub_le_self _ (Int.mul_nonneg beforeNonneg effectNonneg)

def allowed (scale : Int) : Int → List (Int × Int) → Prop
  | _, [] => True
  | before, (effect, after) :: rest =>
    0 ≤ effect ∧ 0 ≤ after ∧
      after * scale = (before + effect) * scale - before * effect ∧
      allowed scale after rest

def endingEffect : Int → List (Int × Int) → Int
  | before, [] => before
  | _, (_, after) :: rest => endingEffect after rest

def sumEffects : List (Int × Int) → Int
  | [] => 0
  | (effect, _) :: rest => effect + sumEffects rest

theorem finite_sum_bound {scale before : Int} (steps : List (Int × Int))
    (positiveScale : 0 < scale) (beforeNonneg : 0 ≤ before)
    (valid : allowed scale before steps) :
    endingEffect before steps ≤ before + sumEffects steps := by
  induction steps generalizing before with
  | nil => simp [endingEffect, sumEffects]
  | cons step rest inductionHypothesis =>
    obtain ⟨effect, after⟩ := step
    obtain ⟨effectNonneg, afterNonneg, update, restAllowed⟩ := valid
    simp only [endingEffect, sumEffects, ← Int.add_assoc]
    calc
      endingEffect after rest ≤ after + sumEffects rest :=
        inductionHypothesis afterNonneg restAllowed
      _ ≤ before + effect + sumEffects rest :=
        Int.add_le_add_right (scaled_step_bound positiveScale beforeNonneg effectNonneg update) _

theorem bernoulli_cross_bound (n k : Nat) :
    (n + k) * n^k ≤ n * (n + 1)^k := by
  induction k with
  | zero => simp
  | succ k inductionHypothesis =>
    have coefficient : (n + k + 1) * n ≤ (n + k) * (n + 1) := by
      calc
        (n + k + 1) * n = (n + k) * n + n := by rw [Nat.add_mul, Nat.one_mul]
        _ ≤ (n + k) * n + (n + k) := Nat.add_le_add_left (Nat.le_add_right n k) _
        _ = (n + k) * (n + 1) := by rw [Nat.mul_add, Nat.mul_one]
    calc
      (n + (k + 1)) * n^(k + 1) = ((n + k + 1) * n) * n^k := by
        rw [Nat.pow_succ, ← Nat.add_assoc, Nat.mul_right_comm, Nat.mul_assoc]
      _ ≤ ((n + k) * (n + 1)) * n^k := Nat.mul_le_mul_right _ coefficient
      _ = ((n + k) * n^k) * (n + 1) := Nat.mul_right_comm _ _ _
      _ ≤ (n * (n + 1)^k) * (n + 1) := Nat.mul_le_mul_right _ inductionHypothesis
      _ = n * (n + 1)^(k + 1) := by rw [Nat.pow_succ, Nat.mul_assoc]

theorem family_product_at_least_two {n : Nat} (positive : 0 < n) :
    2 * n^n ≤ (n + 1)^n := by
  apply Nat.le_of_mul_le_mul_left _ positive
  rw [← Nat.mul_assoc, Nat.mul_comm n 2, Nat.two_mul]
  exact bernoulli_cross_bound n n

private def repeatRetained (retained : Lean.Rat) : Nat → Lean.Rat
  | 0 => 1
  | n + 1 => retained * repeatRetained retained n

private def modelGap (retained : Lean.Rat) (n : Nat) : Lean.Rat :=
  1 - repeatRetained retained n

theorem worked_gaps :
    [modelGap (1/2) 1, modelGap (2/3) 2, modelGap (4/5) 4, modelGap (8/9) 8] =
      [1/2, 5/9, 369/625, 26269505/43046721] := by
  decide

theorem worked_bounds :
    (1/2 : Lean.Rat) ≤ modelGap (8/9) 8 ∧ modelGap (8/9) 8 ≤ (8/9 : Lean.Rat) := by
  decide

theorem vanishing_bound_rejected : (1/8 : Lean.Rat) < modelGap (8/9) 8 := by
  fail_if_success
    have : modelGap (8/9) 8 ≤ (1/8 : Lean.Rat) := by decide
  decide

#print axioms scaled_step_bound
#print axioms finite_sum_bound
#print axioms bernoulli_cross_bound
#print axioms family_product_at_least_two
#print axioms worked_gaps
#print axioms worked_bounds
#print axioms vanishing_bound_rejected

end PoincareResearch.CumulativeRestartEffects
