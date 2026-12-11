# Formal path-space applicability audit — 9 December 2026

> **Historical checkpoint notice (9 December 2026).** This applicability audit was drafted before the Gate 5.4–5.6 completion and records Theorem IV as open at that earlier checkpoint. Theorem IV is now proved at the exact finite-schedule, globally C1, prescribed-control, fixed-complete-endpoint, uniform-C0 scope in the canonical proof record. The applicability and prior-art analysis below remains relevant; it does not itself certify novelty or refute the proved theorem. See [the integrated proof](theorem/THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md) and [RESEARCH_INDEX](../RESEARCH_INDEX.md).

**Repository:** `AssayFlux/Hypothesis`  
**Canonical branch:** `Alpha`  
**Author:** Md Safarujjaman  
**Purpose:** Resolve the exact mathematical comparison between SABNAM Theorem III and Lawson–Kizil (2017) and Boarotto–Lerario (2017).  
**Review class:** primary-text theorem/hypothesis comparison; not an external referee report.

## 1. Executive conclusion

The two cited papers are material prior art, but neither inspected theorem can presently be invoked as a direct proof of SABNAM Theorem III or as a direct contradiction of its pairwise claim.

- **Lawson–Kizil (2017)** provide an axiomatic theory of admissible path families. Definition 2.2 requires closure under concatenation, proper affine reparameterization and restriction. Theorem 3.5 additionally requires a continuous global selection of admissible paths from a fixed base point to every reachable point. Proposition 3.7 is a partial-selection version on a specified subspace. Theorem 6.15 applies to trajectories of a completely nonholonomic smooth differential system, using piecewise-smooth trajectories.
- **Boarotto–Lerario (2017)** treat absolutely continuous trajectories of smooth affine control systems, with a bracket-generating condition on the control vector fields and a (W^{1,p}) topology in the stated range. Their endpoint-map and horizontal-path-space results are powerful, but the current SABNAM model has a tie-stratified, mode-dependent admissible velocity rule and its stated homotopy is continuous in uniform (C^0) topology with globally (C^1) slices.
- Theorem III proves one explicitly constructed homotopy for one specified pair. It does not assert that all admissible paths with common endpoints are homotopic, nor does it assert a complete classification of the path space. Thus the global-selection conclusion of Lawson–Kizil Theorem 3.5 is not the same statement as Theorem III.

**Disposition:** direct applicability has not been established; non-applicability has also not been established by a complete reduction theorem. The correct status is **MATERIAL COMPARATOR — NO DIRECT REDUCTION CURRENTLY SHOWN**. Novelty and priority remain unresolved.

## 2. Lawson–Kizil (2017): exact hypotheses and comparison

Primary text inspected: J. Lawson and E. Kizil, “Homotopy Path Spaces for Families of Admissible Paths,” *Journal of Dynamical and Control Systems* 23 (2017), 635–654, DOI [10.1007/s10883-016-9346-3](https://doi.org/10.1007/s10883-016-9346-3). The institutional record confirms publication metadata; the author-provided proof text was inspected for definitions and theorem statements.

### 2.1 Definition 2.2 — admissible family

A nonempty family (A) of paths into (X) is admissible when it is closed under:
1. concatenation;
2. proper affine reparameterization;
3. restriction to subintervals.

Definition 2.3 defines admissible homotopy by a continuous map on a variable-width strip. Each slice must be a path in (A), and all slices must share the same terminal state. This is a path-family framework, not merely ordinary endpoint-fixed homotopy.

### 2.2 Why the current globally (C^1) family is not itself known to be admissible

The standard concatenation of two globally (C^1) paths with matching positions need not be globally (C^1): the one-sided derivatives at the join may differ. For example, on the real line let
\[
\alpha(t)=t,\quad 0\le t\le1,
\qquad
\beta(t)=1+t^2,\quad 0\le t\le1.
\]
The endpoints match at (1), but the left derivative of the concatenation at the join is (1) and the right derivative is (0). The concatenation is not (C^1). Thus the family of all globally (C^1) curves is not closed under the concatenation operation required by Definition 2.2.

This is a genuine closure obstruction, not an objection to the continuity of the specific SABNAM homotopy.

### 2.3 Endpoint-flat and piecewise-smooth reformulations

An endpoint-flat subclass (curves with zero endpoint derivative) can make a particular concatenation (C^1), but it is not automatically closed under restriction: restricting a curve to an interior subinterval generally produces nonzero derivatives at the new endpoints. Therefore endpoint-flatness alone does not satisfy all of Definition 2.2.

A finite-piece piecewise-(C^1) class is a plausible concatenation-closed alternative, provided its schedule, mode compatibility, topology, time reversal and restriction rules are defined precisely. But this is a different path family. To use it in a theorem comparison, one must prove:
- every SABNAM homotopy slice lies in the proposed family;
- the contact and tie rules are preserved at every piece boundary;
- the relevant topology on the family is specified;
- the inclusion or equivalence between the piecewise-(C^1) and globally-(C^1) fixed-endpoint path spaces has the exact properties claimed.

No such equivalence theorem is currently in the repository. It must not be assumed.

### 2.4 Theorem 3.5 — global selection

Theorem 3.5 assumes an admissible family (A) and a continuous selection
\[
\psi:R_A(x_0)\to A^\nu
\]
such that each selected path starts at (x_0), ends at its assigned reachable point, and the selected path depends continuously on that endpoint. Under this additional global-selection hypothesis, the admissible homotopy-class space maps homeomorphically to the reachable set. Consequently, all admissible paths from (x_0) to a common endpoint are admissibly homotopic.

SABNAM has not constructed such a continuous selection over its reachable set. Theorem III instead constructs a homotopy for one specified pair of loops. Theorem 3.5 therefore does not presently imply Theorem III, and Theorem III does not establish the global-selection hypothesis.

### 2.5 Proposition 3.7 and Theorem 3.8

Proposition 3.7 requires a continuous partial selection on a specified subspace (Y\subseteq X), with the associated path family and endpoint conditions. Theorem 3.8 requires a product decomposition and compatibility of projected and lifted admissible paths, plus a partial selection on one factor. No such (Y), product decomposition, projection, or path-lifting structure has been established for the SABNAM support-stratified pose space. These are concrete possible routes for future reduction, not current results.

### 2.6 Theorem 6.15 — completely nonholonomic smooth differential systems

The theorem uses a smooth differential system (G) on a connected Riemannian manifold. Its trajectories are piecewise-smooth curves whose velocity lies in (G_x) on each smooth piece. The piecewise-smooth convention ensures concatenation closure; the module structure gives affine reparameterization and time-reversal closure. Complete nonholonomicity is a bracket-generation condition on the smooth system.

SABNAM's instantaneous admissible twist set depends on whether the support face is a point or a segment. At a tie, the permitted velocity rule changes: the point-contact rule allows arbitrary angular velocity with translation fixed by no slip at the active point, while positive-duration segment contact imposes angular velocity parallel to the support segment and no slip at both endpoints. This rank/mode change is stratified. The repository has not represented it as one smooth (C^\infty)-module of vector fields on a smooth state manifold, nor proved a bracket-generation condition for such a module. Theorem 6.15 is therefore not directly applicable on the current record.

This does **not** prove that no suitable hybrid or stratified generalization exists. It means that a smooth-system reduction has not been supplied and cannot be silently assumed.

## 3. Boarotto–Lerario (2017): exact hypotheses and comparison

Primary text inspected: F. Boarotto and A. Lerario, “Homotopy properties of horizontal path spaces and a theorem of Serre in subriemannian geometry,” *Communications in Analysis and Geometry* 25(2) (2017), 269–301, DOI [10.4310/CAG.2017.v25.n2.a1](https://doi.org/10.4310/CAG.2017.v25.n2.a1).

Their introduction defines horizontal trajectories as absolutely continuous solutions of a smooth affine control system
\[
\dot\gamma=X_0(\gamma)+\sum_{i=1}^d u_iX_i(\gamma),
\]
with the control vector fields satisfying the stated bracket-generating/Hörmander condition. The trajectory-space topology is (W^{1,p}), with the range of (p) depending on the system (and all finite (p\ge1) in the drift-free subriemannian case described in the paper). Their endpoint-map fibration theorem and homotopy-type theorem concern this smooth affine-control setting.

The SABNAM path model currently differs in material ways:
- its admissible velocity law changes across the support-tie stratum;
- positive-duration segment contact has a different instantaneous constraint from strict point contact;
- the path schedule and tie compatibility are part of admissibility;
- the manuscript's family homotopy is continuous in uniform (C^0) topology, while each slice is globally (C^1);
- no theorem identifies the SABNAM constrained path space with a (W^{1,p}) horizontal path space of a smooth bracket-generating distribution.

A topology comparison alone would not establish equivalence. Uniform (C^0) continuity of a family does not imply continuity in (W^{1,p}), and the current record contains no such stronger estimate. Conversely, the weaker topology does not itself make the SABNAM homotopy invalid; it simply prevents importing the cited (W^{1,p}) theorem without a separate argument.

**Disposition:** this is a serious conceptual comparator, but its hypotheses have not been verified for the current hybrid path space. No direct theorem reduction is presently available.

## 4. Consequences for the exact SABNAM claims

| Claim | What the cited theory establishes | What SABNAM currently establishes | Remaining comparison obligation |
|---|---|---|---|
| Theorem III, winding-1/winding-3 pair | General admissible/horizontal path-space tools under their own hypotheses | One explicit endpoint-preserving homotopy in the declared finite-schedule globally (C^1) model, continuous in uniform (C^0) | Check the proof's regularity and all slices against a clearly defined admissible-family enlargement; do not infer global endpoint classification |
| All paths with common endpoints are homotopic | Lawson–Kizil Theorem 3.5 only under a continuous global selection; Theorem 6.15 under a completely nonholonomic smooth differential system | Not claimed | No selection or smooth bracket-generating reduction exists in the current record |
| Full component classification | General theories can constrain component structure under hypotheses | **Historical status at 9 Dec checkpoint:** Theorem IV open. **Superseded:** equal-parity injectivity is now proved at the declared finite-schedule, globally C1, uniform-C0 scope in the controlling Gate 5.4–5.6 proof record. | The applicability comparison remains useful; it is not itself a proof or a novelty verdict. |
| Topology equivalence | Boarotto–Lerario prove results in their (W^{1,p}) setting | Uniform (C^0)-continuous family of globally (C^1) slices | No (W^{1,p}) continuity or equivalence proof |

## 5. Required proof obligations before a novelty claim

1. **Define the candidate enlarged path family.** State whether it is finite-piece (C^1), piecewise smooth, or a hybrid trajectory family with explicit junction data.
2. **Prove closure.** Verify concatenation, proper affine reparameterization, restriction and (if used) time reversal while preserving contact-mode and tie rules.
3. **Place the constructed homotopy inside it.** Prove every slice is a member of the family and the homotopy is continuous in the topology required by the comparison theorem.
4. **Test global/partial selection hypotheses.** Either construct the required selection and identify what it implies, or prove that the relevant selection does not exist under the actual constraints.
5. **Test smooth-system reduction.** If claiming Theorem 6.15 applies, construct the smooth differential system and prove bracket generation. If the system is necessarily stratified, identify the exact obstruction and compare with a suitable hybrid theorem.
6. **Test the Boarotto–Lerario reduction.** Construct a smooth affine control representation and prove the required bracket-generating condition and topology compatibility, or document why the model falls outside those hypotheses.
7. **Reassess novelty.** If a general theorem implies the pairwise result after a valid reduction, state the result as an application/corollary and remove any independent novelty claim.

## 6. Stage 3 disposition

**Completed within a targeted, primary-source theorem-level assessment.** The exact definitions and hypotheses of the two most material path-space comparators have now been checked against the current SABNAM model. The result is a defensible bounded assessment, not an exhaustive global priority search. MathSciNet/zbMATH subscription searches, full citation-network closure, comprehensive non-English literature review and independent specialist novelty opinion have not been obtained.

**Novelty/priority:** UNRESOLVED.  
**Submission permission:** no “first,” “novel,” “original theorem,” or priority language is authorized.  
**Theorem III:** remains a pairwise construction only.  
**Theorem IV:** proved at the exact scope in the 9 December 2026 canonical proof record; the present applicability audit does not assess proof correctness or establish novelty.

## 7. Primary references

1. J. Lawson and E. Kizil, “Homotopy Path Spaces for Families of Admissible Paths,” *Journal of Dynamical and Control Systems* 23 (2017), 635–654. DOI: https://doi.org/10.1007/s10883-016-9346-3. Institutional record: https://repository.lsu.edu/mathematics_pubs/577/. Author-provided proof text: https://www.researchgate.net/publication/309622287_Homotopy_Path_Spaces_for_Families_of_Admissible_Paths.
2. F. Boarotto and A. Lerario, “Homotopy properties of horizontal path spaces and a theorem of Serre in subriemannian geometry,” *Communications in Analysis and Geometry* 25(2) (2017), 269–301. DOI: https://doi.org/10.4310/CAG.2017.v25.n2.a1. Primary PDF: https://intlpress.com/site/pub/files/_fulltext/journals/cag/2017/0025/0002/CAG-2017-0025-0002-a001.pdf.


## Current theorem-status supersession

Theorem IV's finite-schedule classification is recorded as proved in the later integrated proof. The present audit remains a targeted analysis of the cited general path-space results and their hypotheses. It should be read for the prior-art comparison, not as the current theorem status. Infinite-switch/Zeno classification remains open; convexity-alone transfer is refuted, while a positive second-body theorem remains open.
