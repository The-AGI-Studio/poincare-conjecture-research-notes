import Lean

namespace PoincareResearch.RestartEffectBounds

theorem scaled_excess_bound {scale excess effect : Nat} (scalePositive : 0 < scale)
    (effectEquation : effect * (scale + excess) = excess * scale) :
    effect ≤ excess := by
  have denominatorPositive := Nat.lt_of_lt_of_le scalePositive (Nat.le_add_right scale excess)
  apply Nat.le_of_mul_le_mul_left _ denominatorPositive
  rw [Nat.mul_comm (scale + excess) effect, effectEquation, Nat.mul_comm excess scale]
  exact Nat.mul_le_mul_right excess (Nat.le_add_right scale excess)

def validEffects (scale : Nat) : List (Nat × Nat) → Prop
  | [] => True
  | (excess, effect) :: rest =>
    effect * (scale + excess) = excess * scale ∧ validEffects scale rest

def sumEffects : List (Nat × Nat) → Nat
  | [] => 0
  | (_, effect) :: rest => effect + sumEffects rest

def productNumerator (scale : Nat) : List (Nat × Nat) → Nat
  | [] => 1
  | (excess, _) :: rest => (scale + excess) * productNumerator scale rest

theorem scaled_product_lower (scale : Nat) (terms : List (Nat × Nat))
    (scalePositive : 0 < scale) (valid : validEffects scale terms) :
    (scale + sumEffects terms) * scale^terms.length ≤ scale * productNumerator scale terms := by
  induction terms with
  | nil => simp [sumEffects, productNumerator]
  | cons term rest inductionHypothesis =>
    obtain ⟨excess, effect⟩ := term
    obtain ⟨effectEquation, restValid⟩ := valid
    have effectBound := scaled_excess_bound scalePositive effectEquation
    have additional : effect * scale ≤ (scale + sumEffects rest) * excess :=
      Nat.le_trans (Nat.mul_le_mul_right scale effectBound)
        (by simpa only [Nat.mul_comm excess scale] using
          Nat.mul_le_mul_right excess (Nat.le_add_right scale (sumEffects rest)))
    have coefficient :
        (scale + sumEffects rest + effect) * scale ≤
          (scale + sumEffects rest) * (scale + excess) := by
      rw [Nat.add_mul, Nat.mul_add]
      exact Nat.add_le_add_left additional _
    calc
      (scale + sumEffects ((excess, effect) :: rest)) * scale^((excess, effect) :: rest).length =
          ((scale + sumEffects rest + effect) * scale) * scale^rest.length := by
        simp only [sumEffects, List.length_cons, Nat.pow_succ]
        ac_rfl
      _ ≤ ((scale + sumEffects rest) * (scale + excess)) * scale^rest.length :=
        Nat.mul_le_mul_right _ coefficient
      _ = ((scale + sumEffects rest) * scale^rest.length) * (scale + excess) :=
        Nat.mul_right_comm _ _ _
      _ ≤ (scale * productNumerator scale rest) * (scale + excess) :=
        Nat.mul_le_mul_right _ (inductionHypothesis restValid)
      _ = scale * productNumerator scale ((excess, effect) :: rest) := by
        simp only [productNumerator]
        ac_rfl

theorem lower_effect_cross_bound {scale total numerator denominator : Int}
    (productLower : (scale + total) * denominator ≤ scale * numerator) :
    total * numerator ≤ (numerator - denominator) * (scale + total) := by
  rw [Int.sub_mul, Int.mul_add, Int.mul_comm numerator scale, Int.mul_comm numerator total,
    Int.mul_comm denominator (scale + total), Int.add_comm (scale * numerator) (total * numerator)]
  exact Int.le_sub_right_of_add_le (Int.add_le_add_left productLower (total * numerator))

private def repeatedProduct (value : Lean.Rat) : Nat → Lean.Rat
  | 0 => 1
  | n + 1 => value * repeatedProduct value n

private def modelEffect (retained : Lean.Rat) (n : Nat) : Lean.Rat :=
  1 - repeatedProduct retained n

private def rows : List (Lean.Rat × Lean.Rat) :=
  [(1/2, modelEffect (1/2) 1), (2/5, modelEffect (4/5) 2),
    (4/17, modelEffect (16/17) 4), (8/65, modelEffect (64/65) 8)]

theorem worked_rows :
    rows = [(1/2, 1/2), (2/5, 9/25), (4/17, 17985/83521), (8/65, 37169836179969/318644812890625)] := by
  decide

theorem worked_bounds :
    rows.all (fun (total, effect) => decide (total / (1 + total) ≤ effect ∧ effect ≤ total)) = true := by
  decide

theorem sum_as_floor_rejected : modelEffect (64/65) 8 < (8/65 : Lean.Rat) := by
  fail_if_success
    have : (8/65 : Lean.Rat) ≤ modelEffect (64/65) 8 := by decide
  decide

#print axioms scaled_excess_bound
#print axioms scaled_product_lower
#print axioms lower_effect_cross_bound
#print axioms worked_rows
#print axioms worked_bounds
#print axioms sum_as_floor_rejected

end PoincareResearch.RestartEffectBounds
