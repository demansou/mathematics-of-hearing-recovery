module
public import Hearing.Snapshot

/-!
# Finite certificates for structural and literature neighbors

The data are parameters supplied by the extraction script. Lean checks facts
about these finite lists. It does not verify file parsing or the experiment.
-/
public section
namespace Hearing.Graph
open Hearing.Snapshot

def squared (p q : Point) : Nat :=
  (p.x - q.x).natAbs ^ 2 + (p.y - q.y).natAbs ^ 2 + (p.z - q.z).natAbs ^ 2

def od1 : Point := ⟨119338,97650,77048⟩
def n6 : Point := ⟨117712,95902,75934⟩

/-- Adenosine N6 and receptor Asn254 OD1 in PDB 8HDP, in milliångströms. -/
theorem atomic_contact :
    squared od1 n6 = 6940376 ∧ 2634^2 < squared od1 n6 ∧ squared od1 n6 < 2635^2 := by
  decide +kernel

/- A universal minimum over a finite table, computed by the kernel. -/
set_option maxHeartbeats 16000000 in
set_option maxRecDepth 8192 in
theorem nearest :
    receptor.flatten.length = 2166 ∧ ligand.length = 19 ∧
    receptor.any (fun rows => rows.any (fun p => squared p od1 == 0)) = true ∧
    ligand.any (fun q => squared q n6 == 0) = true ∧
    receptor.all (fun rows => rows.all (fun p => ligand.all (fun q => squared od1 n6 ≤ squared p q))) = true := by
  decide +kernel

def contacts (cutoff : Nat) (rows : List (Nat × Nat)) : List Nat :=
  (rows.filter (fun kv => kv.2 ≤ cutoff^2)).map Prod.fst

theorem contact_monotone {r s i : Nat} (h : r ≤ s) (rows : List (Nat × Nat))
    (hi : i ∈ contacts r rows) : i ∈ contacts s rows := by
  obtain ⟨x, hx, rfl⟩ := List.mem_map.mp hi
  obtain ⟨mem, near⟩ := List.mem_filter.mp hx
  exact List.mem_map.mpr ⟨x, List.mem_filter.mpr ⟨mem, decide_eq_true
    (Nat.le_trans (of_decide_eq_true near) (Nat.pow_le_pow_left h 2))⟩, rfl⟩

/-- Residue numbers shared by all four contact graphs at one cutoff. -/
def shared (r : Nat) := (contacts r r8HDP).filter fun i =>
  (contacts r r7XY7).contains i && (contacts r r8HDO).contains i &&
  (contacts r r7XY6).contains i

theorem common_contacts : shared 4000 = [254,182,251,173,276,89] := by decide +kernel

theorem serine_switch :
    279 ∈ contacts 4000 r8HDP ∧ 279 ∈ contacts 4000 r7XY7 ∧
    279 ∉ contacts 4000 r8HDO ∧ 279 ∉ contacts 4000 r7XY6 ∧
    279 ∉ contacts 3500 r8HDP := by decide +kernel

/- Manalo ← Cherchi → Thimm ← Cai. Arrows denote citations.
    No edge or common neighbor gives a shorter undirected connection. -/
set_option maxRecDepth 8192 in
theorem shortest_witness :
    3094766103 ∈ cherchiRefs ∧ 2008813940 ∈ cherchiRefs ∧ 2008813940 ∈ caiRefs ∧
    4312212530 ∉ manaloNeighbors ∧
    manaloNeighbors.all (fun j => !(caiNeighbors.contains j)) = true := by decide +kernel

/-- For a fixed seed the squared cosine score is proportional to common² / n.
    Cross multiplication avoids rounded scores. Zero-length lists score zero. -/
def best (winner overlap n : Nat) : Bool :=
  scores.contains (winner,overlap,n) && scores.all (fun (_,k,m) => k^2*n ≤ overlap^2*m)

theorem strongest_overlap :
    scores.map Prod.fst = manaloNeighbors ∧ scores.length = 78 ∧
    scores.all (fun (_,k,m) => k ≤ m) = true ∧
    best 2940542436 9 58 = true := by decide +kernel

end Hearing.Graph
