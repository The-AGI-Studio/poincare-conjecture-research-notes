namespace PoincareResearch

/-- A type that retracts from a subsingleton is itself a subsingleton. -/
theorem subsingleton_of_retraction {A : Type u} {B : Type v}
    (include : A → B) (retract : B → A)
    (leftInverse : ∀ a : A, retract (include a) = a)
    [Subsingleton B] : Subsingleton A := by
  constructor
  intro a b
  calc
    a = retract (include a) := (leftInverse a).symm
    _ = retract (include b) := congrArg retract (Subsingleton.elim _ _)
    _ = b := leftInverse b

/-- Collapsing the two Boolean values to a point has no left inverse. -/
theorem no_left_inverse_for_boolean_collapse
    (retract : Unit → Bool) :
    ¬ (∀ b : Bool, retract () = b) := by
  intro leftInverse
  have same : false = true := (leftInverse false).symm.trans (leftInverse true)
  cases same

#print axioms subsingleton_of_retraction
#print axioms no_left_inverse_for_boolean_collapse

end PoincareResearch
