/- DELUGE, specification-level obligations for sim_secret, sim_spend,
   sim_grant and sim_slot. Recheck with Lean 4.24.0, no packages.
   This model receives an edge mask after ignored bits have been removed.
   It concerns arithmetic and transition rules, not compilation or I/O. -/

namespace Deluge

def code : List Nat := [1, 1, 2, 2, 4, 8, 4, 8, 128, 64]

def want (n : Nat) : Nat :=
  if n < 2 then 1
  else if n < 4 then 2
  else if n = 8 then 128
  else if n = 9 then 64
  else if n % 2 = 0 then 4 else 8

def step (n edge : Nat) : Nat :=
  if edge = 0 ∨ n ≥ 10 then n
  else if edge = want n then n + 1
  else if edge = 1 then (if n = 2 then 2 else 1)
  else 0

theorem oneEdge (n e : Nat) : step n e ≤ n + 1 := by
  unfold step
  repeat' split
  all_goals omega

theorem bounded (n e : Nat) (h : n ≤ 10) : step n e ≤ 10 := by
  unfold step
  repeat' split
  all_goals omega

theorem noSkip (xs : List Nat) (n : Nat) :
    xs.foldl step n ≤ n + xs.length := by
  induction xs generalizing n with
  | nil => simp
  | cons x xs ih =>
    simp only [List.foldl_cons, List.length_cons]
    have a := ih (step n x)
    have b := oneEdge n x
    omega

theorem tooShort (xs : List Nat) (h : xs.length < 10) :
    xs.foldl step 0 < 10 := by
  have b := noSkip xs 0
  omega

theorem codeOpens : code.foldl step 0 = 10 := by decide

theorem finalEdge (n e : Nat) (h : n < 10) :
    step n e = 10 ↔ n = 9 ∧ e = 64 := by
  by_cases h9 : n = 9
  · subst n
    unfold step
    have h64 : want 9 = 64 := by decide
    rw [h64]
    repeat' split
    all_goals omega
  · have b := oneEdge n e
    omega

theorem absorbing (xs : List Nat) : xs.foldl step 10 = 10 := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simpa [step] using ih

def pump (q : Nat) : Nat := min 100 (q + 1)
def shoot (q : Nat) : Nat := if q ≥ 4 then q - 4 else q

theorem pressure (q : Nat) (bound : q ≤ 100) :
    pump q ≤ 100 ∧ shoot q ≤ 100 ∧
    (q ≥ 4 → shoot q + 4 = q) ∧ (q < 4 → shoot q = q) := by
  unfold pump shoot
  repeat' split
  all_goals omega

theorem burst : (List.replicate 25 ()).foldl (fun q _ => shoot q) 100 = 0 := by
  decide

theorem slotBound (base i field : Nat)
    (a : base ≤ 1187) (b : i < base + 128) (c : field < 16) :
    294912 + 16 * i + field < 327680 := by omega

end Deluge
namespace Deluge

def pattern (k : Nat) : Nat → List Nat
  | 0 => []
  | m + 1 => want k :: pattern (k + 1) m

theorem required (n e : Nat) (h : step n e = n + 1) : e = want n := by
  unfold step at h
  repeat' split at h
  all_goals first | omega | (have hn : n = 0 := by omega
                             subst n
                             simp [want]
                             omega)

theorem fullProgress (xs : List Nat) (n : Nat)
    (h : xs.foldl step n = n + xs.length) : xs = pattern n xs.length := by
  induction xs generalizing n with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.foldl_cons, List.length_cons] at h
    have tailBound := noSkip xs (step n x)
    have headBound := oneEdge n x
    have eq : step n x = n + 1 := by omega
    have first := required n x eq
    rw [eq] at h
    have tail := ih (n + 1) (by omega)
    simp only [List.length_cons, pattern]
    exact congr (congrArg List.cons first) tail

theorem uniqueTen (xs : List Nat) (size : xs.length = 10) :
    xs.foldl step 0 = 10 ↔ xs = code := by
  constructor
  · intro h
    have exactPattern := fullProgress xs 0 (by omega)
    rw [size] at exactPattern
    exact exactPattern.trans (by decide)
  · intro h
    rw [h]
    exact codeOpens

end Deluge
