import Lean

namespace PoincareResearch.AreaDistortion

private theorem nonnegative_product_bound {a b m n : Int}
    (aNonneg : 0 ≤ a) (bNonneg : 0 ≤ b) (aBound : a ≤ m) (bBound : b ≤ n) :
    a * b ≤ m * n :=
  Int.le_trans (Int.mul_le_mul_of_nonneg_right aBound bNonneg)
    (Int.mul_le_mul_of_nonneg_left bBound (Int.le_trans aNonneg aBound))

/-- The rectangle area multiplier is at most the square of the common side bound. -/
theorem rectangle_area_bound {x y limit : Int}
    (xNonneg : 0 ≤ x) (yNonneg : 0 ≤ y) (xBound : x ≤ limit) (yBound : y ≤ limit) :
    x * y ≤ limit * limit :=
  nonnegative_product_bound xNonneg yNonneg xBound yBound

theorem square_factors_compose (m n : Int) : (m * m) * (n * n) = (m * n) * (m * n) := by
  calc
    (m * m) * (n * n) = m * (m * (n * n)) := Int.mul_assoc m m (n * n)
    _ = m * (n * (m * n)) := congrArg (Int.mul m) (Int.mul_left_comm m n n)
    _ = (m * n) * (m * n) := (Int.mul_assoc m n (m * n)).symm

theorem two_step_area_bound {x1 y1 x2 y2 limit1 limit2 : Int}
    (x1Nonneg : 0 ≤ x1) (y1Nonneg : 0 ≤ y1) (x2Nonneg : 0 ≤ x2) (y2Nonneg : 0 ≤ y2)
    (x1Bound : x1 ≤ limit1) (y1Bound : y1 ≤ limit1)
    (x2Bound : x2 ≤ limit2) (y2Bound : y2 ≤ limit2) :
    (x1 * y1) * (x2 * y2) ≤ (limit1 * limit2) * (limit1 * limit2) := by
  rw [← square_factors_compose]
  exact nonnegative_product_bound (Int.mul_nonneg x1Nonneg y1Nonneg) (Int.mul_nonneg x2Nonneg y2Nonneg)
    (rectangle_area_bound x1Nonneg y1Nonneg x1Bound y1Bound)
    (rectangle_area_bound x2Nonneg y2Nonneg x2Bound y2Bound)

private def square (x : Lean.Rat) : Lean.Rat := x * x

private def first : Lean.Rat := 5 / 4
private def second : Lean.Rat := 6 / 5

private def rectangleArea (firstX firstY secondX secondY : Lean.Rat) : Lean.Rat :=
  (firstX * secondX) * (firstY * secondY)

theorem uniform_area_values :
    first * second = 3 / 2 ∧ square first = 25 / 16 ∧
    rectangleArea first first second second = 9 / 4 ∧
    square first - 1 = 9 / 16 ∧ (square second - 1) * square first = 11 / 16 :=
  ⟨rfl, rfl, rfl, rfl, rfl⟩

theorem separate_axis_area_values :
    rectangleArea first 1 1 1 = 5 / 4 ∧ rectangleArea first 1 1 second = 3 / 2 ∧
    square (first * second) = 9 / 4 ∧
    rectangleArea first 1 1 second < square (first * second) :=
  ⟨rfl, rfl, rfl, by decide⟩

/-- The unsquared product of distance factors is too small in the uniform case. -/
theorem linear_area_bound_rejected :
    ¬ (rectangleArea first first second second ≤ first * second) := by
  fail_if_success
    have : rectangleArea first first second second ≤ first * second := by decide
  decide

#print axioms rectangle_area_bound
#print axioms square_factors_compose
#print axioms two_step_area_bound
#print axioms uniform_area_values
#print axioms separate_axis_area_values
#print axioms linear_area_bound_rejected

end PoincareResearch.AreaDistortion
