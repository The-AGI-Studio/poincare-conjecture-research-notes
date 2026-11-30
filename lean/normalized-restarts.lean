import Lean

namespace PoincareResearch.NormalizedRestarts

theorem step_cross_product (width product multiplier decrease : Int) :
    (multiplier * width - decrease) * product =
      width * (multiplier * product) - decrease * product := by
  rw [Int.sub_mul, Int.mul_assoc, Int.mul_left_comm multiplier width]

theorem step_cross_product_bound {width after product multiplier decrease : Int}
    (positive : 0 < product) (localBound : after ≤ multiplier * width - decrease) :
    after * product ≤ width * (multiplier * product) - decrease * product := by
  rw [← step_cross_product width product multiplier decrease]
  exact Int.mul_le_mul_of_nonneg_right localBound (Int.le_of_lt positive)

theorem next_product_positive {product multiplier : Int}
    (productPositive : 0 < product) (multiplierPositive : 0 < multiplier) :
    0 < multiplier * product :=
  Int.mul_pos multiplierPositive productPositive

private def trace : Lean.Rat → Lean.Rat → List (Lean.Rat × Lean.Rat) →
    List (Lean.Rat × Lean.Rat)
  | width, product, [] => [(width, product)]
  | width, product, (multiplier, decrease) :: rest =>
    (width, product) ::
      trace (multiplier * width - decrease) (multiplier * product) rest

private def normalize (width product : Lean.Rat) : Option Lean.Rat :=
  if 0 < product then some (width / product) else none

private def workedSteps : List (Lean.Rat × Lean.Rat) :=
  [(1, 1/2), (5/4, 0), (1, 1/3), (3/2, 0), (1, 1/4), (4/3, 0), (1, 1/5)]

private def workedTrace := trace 4 1 workedSteps

theorem worked_products :
    workedTrace.map Prod.snd = [1, 1, 5/4, 5/4, 15/8, 15/8, 5/2, 5/2] := by
  decide

theorem worked_normalized_widths :
    workedTrace.map (fun state => normalize state.1 state.2) =
      [some 4, some (7/2), some (7/2), some (97/30), some (97/30),
        some (31/10), some (31/10), some (151/50)] := by
  decide

theorem worked_reconstruction :
    workedTrace.getLast?.map Prod.fst = some ((151/50 : Lean.Rat) * (5/2)) ∧
      ((151/50 : Lean.Rat) * (5/2)) = 151/20 := by
  decide

theorem zero_restart_values :
    trace 4 1 [(1, 1/2), (0, 0)] = [(4, 1), (7/2, 1), (0, 0)] := by
  decide

theorem zero_normalization_rejected : normalize 0 0 = none := by
  fail_if_success
    have : normalize 0 0 = some (0 : Lean.Rat) := by decide
  decide

#print axioms step_cross_product
#print axioms step_cross_product_bound
#print axioms next_product_positive
#print axioms worked_products
#print axioms worked_normalized_widths
#print axioms worked_reconstruction
#print axioms zero_restart_values
#print axioms zero_normalization_rejected

end PoincareResearch.NormalizedRestarts
