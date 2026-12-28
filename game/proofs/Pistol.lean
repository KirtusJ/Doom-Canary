/- Round two. The first raise is consumed by setup. Ninety more pixels
   at six per tic allow attack at tic 15. For an uninterrupted hold
   with ammunition, A_ReFire begins the next cycle after 4+6+4 tics. -/
namespace Deluge.Pistol

def beginAttack : Nat → Nat
  | 0 => 90 / 6
  | n + 1 => beginAttack n + (4 + 6 + 4)

def discharge (n : Nat) := beginAttack n + 4

theorem beginsAt (n : Nat) : beginAttack n = 15 + 14 * n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [beginAttack, ih]
    omega

theorem firesAt (n : Nat) : discharge n = 19 + 14 * n := by
  unfold discharge
  rw [beginsAt]
  omega

theorem consecutive (n : Nat) : discharge (n + 1) = discharge n + 14 := by
  rw [firesAt, firesAt]
  omega

theorem held140 (n : Nat) : beginAttack n ≤ 140 ↔ n < 9 := by
  rw [beginsAt]
  omega

theorem held50 (n : Nat) : beginAttack n ≤ 50 ↔ n < 3 := by
  rw [beginsAt]
  omega

def tap (t : Nat) : Option Nat :=
  if t < beginAttack 0 then none else some (t + 4)

theorem early : tap 1 = none := by decide
theorem afterRaise : tap 17 = some 21 ∧ tap 26 = some 30 := by decide

theorem frameIndex (w age : Nat) (weapon : w ≤ 10) (tic : age < 64) :
    64 * w + age < 704 := by omega

end Deluge.Pistol
