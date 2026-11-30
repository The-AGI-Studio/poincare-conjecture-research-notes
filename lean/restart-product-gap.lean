import Lean

namespace PoincareResearch.RestartProductGap

theorem prefix_gap_cross_bound {prefixNum prefixDen finalNum finalDen : Int}
    (ordered : prefixNum * finalDen ≤ finalNum * prefixDen) :
    (prefixNum - prefixDen) * finalNum ≤ (finalNum - finalDen) * prefixNum := by
  rw [Int.sub_mul, Int.sub_mul, Int.mul_comm prefixNum finalNum]
  have lower : finalDen * prefixNum ≤ prefixDen * finalNum := by
    simpa only [Int.mul_comm finalDen prefixNum, Int.mul_comm prefixDen finalNum] using ordered
  exact Int.sub_le_sub_left lower _

def totalDecrease : List (Int × Int) → Int
  | [] => 0
  | (decrease, _) :: rest => decrease + totalDecrease rest

def scaledGap : List (Int × Int) → Int
  | [] => 0
  | (decrease, deficit) :: rest => decrease * deficit + scaledGap rest

def boundedTerms (cap : Int) : List (Int × Int) → Prop
  | [] => True
  | (decrease, deficit) :: rest =>
    0 ≤ decrease ∧ 0 ≤ deficit ∧ deficit ≤ cap ∧ boundedTerms cap rest

theorem finite_scaled_gap {cap : Int} (terms : List (Int × Int))
    (allowed : boundedTerms cap terms) :
    0 ≤ scaledGap terms ∧ scaledGap terms ≤ totalDecrease terms * cap := by
  induction terms with
  | nil => simp [scaledGap, totalDecrease]
  | cons term rest inductionHypothesis =>
    obtain ⟨decrease, deficit⟩ := term
    change 0 ≤ decrease ∧ 0 ≤ deficit ∧ deficit ≤ cap ∧ boundedTerms cap rest at allowed
    obtain ⟨nonnegative, deficitNonnegative, deficitBound, restAllowed⟩ := allowed
    obtain ⟨restNonnegative, restBound⟩ := inductionHypothesis restAllowed
    simp only [scaledGap, totalDecrease, Int.add_mul]
    exact ⟨Int.add_nonneg (Int.mul_nonneg nonnegative deficitNonnegative) restNonnegative,
      Int.add_le_add (Int.mul_le_mul_of_nonneg_left deficitBound nonnegative) restBound⟩

private def steps : List (Lean.Rat × Lean.Rat) :=
  [(11/10, 0), (1, 1/4), (11/10, 0), (1, 1/3), (11/10, 0), (1, 1/2)]

private def next (state step : Lean.Rat × Lean.Rat) : Lean.Rat × Lean.Rat :=
  let product := state.1 * step.1
  (product, state.2 - step.2 / product)

private def endpoint := steps.foldl next (1, 4)
private def unitEndpoint := steps.foldl (fun width step => width - step.2) (4 : Lean.Rat)
private def decreases := steps.foldl (fun total step => total + step.2) (0 : Lean.Rat)
private def gap := endpoint.2 - unitEndpoint
private def productBound := decreases * (1 - 1 / endpoint.1)
private def largestBound := decreases * (1 - 1 / (11/10 : Lean.Rat))

theorem worked_endpoints :
    endpoint = (1331/1000, 24929/7986) ∧ unitEndpoint = 35/12 ∧ decreases = 13/12 := by
  decide

theorem worked_gap : gap = 1091/5324 := by
  decide

theorem worked_product_bound :
    productBound = 4303/15972 ∧ 0 ≤ gap ∧ gap ≤ productBound := by
  decide

theorem largest_factor_rejected : largestBound = 13/132 ∧ largestBound < gap := by
  fail_if_success
    have : gap ≤ largestBound := by decide
  decide

#print axioms prefix_gap_cross_bound
#print axioms finite_scaled_gap
#print axioms worked_endpoints
#print axioms worked_gap
#print axioms worked_product_bound
#print axioms largest_factor_rejected

end PoincareResearch.RestartProductGap
