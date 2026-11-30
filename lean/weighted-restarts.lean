import Lean

namespace PoincareResearch.WeightedRestarts

structure Step (α : Type) where
  multiplier : α
  decrease : α

def applyStep [Mul α] [Sub α] (width : α) (step : Step α) : α :=
  step.multiplier * width - step.decrease

def evolve [Mul α] [Sub α] : α → List (Step α) → α
  | width, [] => width
  | width, step :: rest => evolve (applyStep width step) rest

def multiplierProduct [Mul α] [OfNat α 1] : List (Step α) → α
  | [] => 1
  | step :: rest => step.multiplier * multiplierProduct rest

def weightedDecrease [Mul α] [Add α] [OfNat α 0] [OfNat α 1] : List (Step α) → α
  | [] => 0
  | step :: rest => step.decrease * multiplierProduct rest + weightedDecrease rest

theorem finite_endpoint (steps : List (Step Int)) (initial : Int) :
    evolve initial steps = initial * multiplierProduct steps - weightedDecrease steps := by
  induction steps generalizing initial with
  | nil => simp only [evolve, multiplierProduct, weightedDecrease, Int.mul_one, Int.sub_zero]
  | cons step rest inductionHypothesis =>
    simp only [evolve, inductionHypothesis, applyStep, multiplierProduct, weightedDecrease,
      Int.sub_mul, Int.sub_sub, Int.mul_assoc]
    rw [Int.mul_left_comm step.multiplier initial]

/-- Local update bounds, with a nonnegative multiplier on each step. -/
def FollowsBounds : Int → List (Step Int) → Int → Prop
  | start, [], finish => finish ≤ start
  | start, step :: rest, finish =>
    0 ≤ step.multiplier ∧ ∃ next, next ≤ applyStep start step ∧ FollowsBounds next rest finish

private theorem propagate_bounds (steps : List (Step Int)) {actual upper finish : Int}
    (startBound : actual ≤ upper) (follows : FollowsBounds actual steps finish) :
    finish ≤ evolve upper steps := by
  induction steps generalizing actual upper with
  | nil => exact Int.le_trans follows startBound
  | cons step rest inductionHypothesis =>
    rcases follows with ⟨nonnegative, next, localBound, remaining⟩
    have preservesOrder : applyStep actual step ≤ applyStep upper step :=
      Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left startBound nonnegative) step.decrease
    exact inductionHypothesis (Int.le_trans localBound preservesOrder) remaining

theorem weighted_upper_bound (steps : List (Step Int)) {initial finish : Int}
    (follows : FollowsBounds initial steps finish) :
    finish ≤ initial * multiplierProduct steps - weightedDecrease steps := by
  rw [← finite_endpoint]
  exact propagate_bounds steps (Int.le_refl initial) follows

private def workedSteps : List (Step Lean.Rat) :=
  [⟨1, 1 / 2⟩, ⟨5 / 4, 0⟩, ⟨1, 1 / 3⟩, ⟨3 / 2, 0⟩,
   ⟨1, 1 / 4⟩, ⟨4 / 3, 0⟩, ⟨1, 1 / 5⟩]

theorem worked_suffix_weights :
    multiplierProduct workedSteps = 5 / 2 ∧
    multiplierProduct (workedSteps.drop 1) = 5 / 2 ∧
    multiplierProduct (workedSteps.drop 3) = 2 ∧
    multiplierProduct (workedSteps.drop 5) = 4 / 3 ∧
    multiplierProduct (workedSteps.drop 7) = 1 :=
  ⟨rfl, rfl, rfl, rfl, rfl⟩

theorem worked_endpoint :
    weightedDecrease workedSteps = 49 / 20 ∧
    4 * multiplierProduct workedSteps - weightedDecrease workedSteps = 151 / 20 ∧
    evolve 4 workedSteps = 151 / 20 :=
  ⟨rfl, rfl, rfl⟩

private def unweightedEndpoint : Lean.Rat :=
  4 * multiplierProduct workedSteps - workedSteps.foldl (fun total step => total + step.decrease) 0

theorem worked_unweighted_gap :
    unweightedEndpoint = 523 / 60 ∧ unweightedEndpoint - evolve 4 workedSteps = 7 / 6 :=
  ⟨rfl, rfl⟩

/-- Assigning weight one to every decrease gives a different endpoint in the model. -/
theorem unweighted_formula_rejected : unweightedEndpoint ≠ evolve 4 workedSteps := by
  fail_if_success
    have : unweightedEndpoint = evolve 4 workedSteps := by decide
  decide

#print axioms finite_endpoint
#print axioms weighted_upper_bound
#print axioms worked_suffix_weights
#print axioms worked_endpoint
#print axioms worked_unweighted_gap
#print axioms unweighted_formula_rejected

end PoincareResearch.WeightedRestarts
