namespace PoincareResearch

/-- An inclusion with a left inverse is injective. -/
theorem include_injective_of_retraction {A : Type u} {B : Type v}
    (include : A → B) (retract : B → A)
    (leftInverse : ∀ a : A, retract (include a) = a) :
    ∀ {a b : A}, include a = include b → a = b := by
  intro a b equalImages
  calc
    a = retract (include a) := (leftInverse a).symm
    _ = retract (include b) := congrArg retract equalImages
    _ = b := leftInverse b

/-- A type that retracts from a subsingleton is itself a subsingleton. -/
theorem subsingleton_of_retraction {A : Type u} {B : Type v}
    (include : A → B) (retract : B → A)
    (leftInverse : ∀ a : A, retract (include a) = a)
    [Subsingleton B] : Subsingleton A := by
  constructor
  intro a b
  exact include_injective_of_retraction include retract leftInverse (Subsingleton.elim _ _)

/-- Collapsing the two Boolean values to a point has no left inverse. -/
theorem no_left_inverse_for_boolean_collapse
    (retract : Unit → Bool) :
    ¬ (∀ b : Bool, retract () = b) := by
  intro leftInverse
  have same : false = true := (leftInverse false).symm.trans (leftInverse true)
  cases same

/-- Two labelled cap incidences stay distinct even if they have the same component. -/
theorem cap_incidences_are_distinct {Component : Type u}
    (component : Bool → Component) :
    (false, component false) ≠ (true, component true) := by
  intro equalIncidences
  have equalSides : false = true :=
    include_injective_of_retraction (fun side : Bool => (side, component side))
      Prod.fst (fun _ => rfl) equalIncidences
  cases equalSides

#print axioms include_injective_of_retraction
#print axioms cap_incidences_are_distinct
#print axioms subsingleton_of_retraction
#print axioms no_left_inverse_for_boolean_collapse

end PoincareResearch
