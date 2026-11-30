import Lean

namespace PoincareResearch.RoundSphere

/-- The metric scale in the arithmetic model of the round three-sphere. -/
def scale (radius time : Lean.Rat) : Lean.Rat :=
  radius * radius - 4 * time

/-- The candidate time where the metric scale reaches zero. -/
def extinctionTime (radius : Lean.Rat) : Lean.Rat :=
  radius * radius / 4

/-- The denominator of the proposed extinction-time ratio, before reduction. -/
def extinctionDenominator (radius : Lean.Rat) : Int :=
  4 * ((radius.den : Int) * (radius.den : Int))

/-- The numerator of the metric scale after clearing the two denominators. -/
def scaleNumerator (radius : Lean.Rat) (timeNum timeDen : Int) : Int :=
  radius.num * radius.num * timeDen - timeNum * extinctionDenominator radius

theorem numerator_zero_at_extinction (radius : Lean.Rat) :
    scaleNumerator radius (radius.num * radius.num) (extinctionDenominator radius) = 0 := by
  unfold scaleNumerator
  exact Int.sub_self _

theorem numerator_zero_iff (radius time : Lean.Rat) :
    scaleNumerator radius time.num time.den = 0 ↔
      time.num * extinctionDenominator radius = radius.num * radius.num * time.den := by
  unfold scaleNumerator
  exact ⟨fun h => (Int.sub_eq_zero.mp h).symm, fun h => Int.sub_eq_zero.mpr h.symm⟩

theorem numerator_positive_iff_before (radius time : Lean.Rat) :
    0 < scaleNumerator radius time.num time.den ↔
      time.num * extinctionDenominator radius < radius.num * radius.num * time.den := by
  unfold scaleNumerator
  constructor
  · intro positive
    have comparison := Int.add_lt_of_lt_sub_right positive
    rwa [Int.zero_add] at comparison
  · intro before
    apply Int.lt_sub_right_of_add_lt
    rwa [Int.zero_add]

theorem exact_times :
    extinctionTime 1 = 1 / 4 ∧
    extinctionTime (3 / 2) = 9 / 16 ∧
    extinctionTime 2 = 1 := ⟨rfl, rfl, rfl⟩

theorem scales_at_extinction :
    scale 1 (extinctionTime 1) = 0 ∧
    scale (3 / 2) (extinctionTime (3 / 2)) = 0 ∧
    scale 2 (extinctionTime 2) = 0 := ⟨rfl, rfl, rfl⟩

theorem earlier_scales :
    scale 1 0 = 1 ∧ scale 1 (1 / 8) = 1 / 2 ∧ scale 1 (3 / 16) = 1 / 4 ∧
    scale (3 / 2) 0 = 9 / 4 ∧
    scale (3 / 2) (9 / 32) = 9 / 8 ∧ scale (3 / 2) (27 / 64) = 9 / 16 ∧
    scale 2 0 = 4 ∧ scale 2 (1 / 2) = 2 ∧ scale 2 (3 / 4) = 1 :=
  ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩

/-- A unit sphere has passed the zero-scale boundary by time one half. -/
theorem wrong_unit_time_rejected : scale 1 (1 / 2) ≠ 0 := by
  fail_if_success
    have : scale 1 (1 / 2) = 0 := by decide
  intro same
  nomatch (congrArg Lean.Rat.num same : (-1 : Int) = 0)

#print axioms numerator_zero_at_extinction
#print axioms numerator_zero_iff
#print axioms numerator_positive_iff_before
#print axioms exact_times
#print axioms scales_at_extinction
#print axioms earlier_scales
#print axioms wrong_unit_time_rejected

end PoincareResearch.RoundSphere
