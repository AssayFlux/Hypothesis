# Theorem V — Deep audit and documentation reconciliation

**Author:** Md Safarujjaman  
**Audit date:** 2026-12-09  
**Repository:** `AssayFlux/Hypothesis`  
**Branch:** `Alpha` only  
**Pre-audit HEAD inspected:** `5750c70be3d70ba24c832b09548c3a3273b9bf24`  
**Purpose:** internal mathematical consistency review, repository-documentation audit, prior-art update, and publication-readiness planning.

## 1. Executive disposition

Theorem V has a substantial, connected internal proof dossier for the stated finite-schedule, globally (C^1), uniform-(C^0) hybrid support-contact path space. The chain is:

\[
mathrm{V1}Rightarrowmathrm{V3}Rightarrowmathrm{V4}Rightarrow
mathrm{V5}Rightarrowmathrm{V6},
\]
with V2 (the exact strict-chart rectangle identity) proved inside the V3 record and V0 fixing the model.

The internal re-read found **no fatal contradiction** in the current proof chain. That is a limited internal finding, not a certificate of correctness. No independent professor/referee has verified the proof. Accordingly, the controlling status is:

> **Internal proof dossier assembled; independent specialist verification, novelty review, and publication preparation remain open.**

The theorem must not be described as peer-reviewed, externally verified, publication-ready, or novel/first.

## 2. Repository state and scope inspected

- The repository metadata identifies `Alpha` as the default branch.
- The inspected pre-audit branch head was `5750c70be3d70ba24c832b09548c3a3273b9bf24`.
- The recursive Git tree was complete (not truncated) and contained the theorem series, proof records, status documents, manuscript drafts, bibliography, and two SVG figures.
- No release, tag, DOI deposit, or submission was created as part of this audit.
- The audit is limited to the visible repository tree and the files explicitly reviewed; it is not a byte-for-byte audit of every historical commit or every external source.

The canonical model remains the convex hull of the two perpendicular equal-radius circles, with one active support point on either strict side and the joining segment as support face on the tie set. This is a **hybrid support-contact path-space model**. It is not the classical simultaneous two-contact, one-degree-of-freedom oloid rolling model.

## 3. Mathematical proof-chain audit

### V0 — model and path-space identity

The unit-radius and (e_3)-normalizations are compatible with the radius-(r) model by dilation and a fixed world rotation. The declared path class remains finite-schedule, globally (C^1), prescribed-control, instantaneous-tie-compatible, fixed-complete-(SE(3))-endpoint paths with uniform (C^0) topology.

**Review disposition:** no mismatch identified in the V0 reconciliation record. The manuscript must repeat the complete path-space definition rather than rely on an informal phrase such as “no-slip paths”.

### V1 — polynomial tie stopping

The proof uses a degree-two sublevel estimate, uniform (L^{3/2}) control of (|P|^{-1/4}), Vitali convergence, uniform convergence of normalized cumulative maps and their inverses, and root-multiplicity asymptotics for (C^1) regularity at simple, double, and endpoint roots.

**Review disposition:** the displayed analytic chain is coherent on its stated domain of nonzero real polynomials of degree at most two. The constant-polynomial case (Pequiv0) is correctly excluded and must continue to be handled as a constant path. An independent analyst should check the measurable-set interpolation estimate and the uniform inverse-continuity step.

### V2 — exact rectangle displacement

The displacement identity is derived from the world contact point (X=p+Rb(q)), the spatial convention (dot R=widehatomega R), and the tilt/spin/reverse-tilt/inverse-spin loop. The final orientation returns to its starting value, and the net translation is ((I-Z(delta))W(a)).

**Review disposition:** the frame logic is internally consistent with the stated convention. A separate hand derivation is still a high-priority referee check; the manuscript should include the full sequence of four legs and identify which rotations are spatial and which are body-fixed.

### V3 — uniform small-translation steering

The record supplies compact strict-side domains, nonvanishing first-tilt derivative, a smooth analytic extension of each branch displacement formula, a cubic leading map, a uniform contraction/implicit-function argument, corrected parameter bounds (|ho|,|sigma|<1/2), strictness margins, and connector/retrace cutoff handling.

The source draft's weaker inference from (|ho|,|sigma|le1) to (|a_i|le m) was invalid; the controlling record replaces it with the stronger bound. The construction correctly retains a connector/retrace pair when its rectangle amplitude is zero.

**Review disposition:** the algebraic architecture is coherent as written. The highest-risk check is the quantitative uniform implicit-function estimate together with the full cutoff-family continuity and the claim that every physical rectangle remains in its strict chart. The smooth branch extension at auxiliary tie-boundary parameters must be described as analytic only; it is not itself an admissible physical path.

### V4 — tie-inclusive local endpoint section

The proof equips a tubular neighbourhood of the tie surface with a product metric, splits close pairs into a geodesic-entering and geodesic-avoiding case, constructs a quadratic comparison discriminator, applies V1 to stop every actual tie, lifts by the established translation-lift result, and corrects the remaining horizontal translation by V3.

**Review disposition:** the two-case geometry addresses the key issue that the quadratic formula is exact only inside the product tube. The external reviewer should verify the uniform constants in the tube dichotomy, the normal-flow bounds, and the joint continuity of the orientation/velocity family at coincident endpoints, especially when both endpoints lie on the tie surface.

### V5 — endpoint Serre fibration

The proof does not rely on the source draft's unverified Hurewicz-uniformization step. It proves the disk homotopy lifting property by compactness, finite subdivision, the local connector, and a pause-insertion reparameterization. Serre fibration strength is sufficient for the long exact homotopy sequence used in V6.

**Review disposition:** the compact-disk construction is the correct level of claim. The reviewer should check continuity at subdivision boundaries and at zero tail length, and verify that every lifted slice retains a finite schedule and global (C^1) regularity. No Hurewicz claim is authorized.

### V6 — fibre weak homotopy equivalence

The comparison is a map of endpoint Serre fibrations with contractible total path spaces and base map (Mcong SO(3)	imesmathbb R^2	o SO(3)). Positive homotopy groups are compared by naturality of the long exact sequences. The (pi_0) argument is separately expressed as a pointed torsor/bijection.

**Review disposition:** the argument has the required separate treatment of (pi_0). A specialist should verify the precise naturality/torsor statement for the chosen Serre-fibration convention and all basepoints.

### Overall mathematical finding

No fatal contradiction was identified in this internal review. This does not satisfy the independent-review requirement for publication. The critical review targets are V2 signs/frames, V3 quantitative steering, V4 uniform tie geometry and translation lifting, V5 compact-disk lifting, and V6 the (pi_0) comparison.

## 4. Documentation and organization findings

1. **Status vocabulary needs a single rule.** “Internally proved” is a repository-level proof disposition, not external verification. Every Theorem V summary must display both facts together.
2. **A stale V4 header existed.** Its opening status said V6 remained open, while its final section correctly said V5 and V6 were complete. The opening status must be corrected.
3. **Theorem IV's nonempty-path-space condition is discharged for this model.** V5 constructs a path between every pair of contact poses. Theorem IV's two-component conclusion can therefore be stated unconditionally for the same declared model, while retaining the historical conditional formulation in its original proof record.
4. **V2 is embedded in V3.** This is acceptable, but the index and manuscript plan must explicitly say that there is no separate V2 file and point to the exact section in the V3 proof.
5. **Historical manuscript drafts are not Theorem V submissions.** The older integrated Theorems I–IV article and earlier manuscript plan must be labelled as historical/earlier-scope material. The dedicated Theorem V manuscript plan is the only active paper plan for this submission.
6. **Bibliography needs a final citation pass.** The BibTeX file contained 30 entries and no duplicate keys, but the Markdown drafts use author-date prose rather than BibTeX citation macros. This is not itself an error; the eventual plain-text manuscript must have one consistent numbered or author-date citation system and a one-to-one reference list.
7. **A metadata correction is required.** Carbery–Christ–Wright (1999) is pages 981–1015, not 981–1005; its DOI is 10.1090/S0894-0347-99-00309-4. Relevant singular-curve and affine-control literature should be included with verified metadata.
8. **No manuscript is ready for Zenodo or a professor yet.** The current plan is a proof dossier and outline, not a final self-contained paper.

## 5. Prior-art update and model boundary

Primary-source checks reconfirm:
- Kuleshov, Hubbard, Peterson and Gede (2011), *Motion of the oloid on the horizontal plane*, explicitly formulate simultaneous two-point contact and no-slip at both points (see the article's “Contact at two points” discussion and the oloid model section). Their one-degree-of-freedom classical rolling system is not the same admissible path space as Theorem V.
- Boarotto–Lerario (2017) prove Hurewicz-fibration and horizontal-path homotopy results in specified (W^{1,p}) settings. This is a close general precedent for the fibration architecture, not an automatic theorem for the hybrid finite-schedule uniform-(C^0) class.
- Lerario–Mondino (2019) treat horizontal free-loop spaces in (W^{1,2}).
- Agrachev–Boarotto–Lerario (2017) study homotopically invisible singular curves, relevant to careful treatment of singular endpoint-map behaviour.
- Caponio–Masiello–Suhr (2025) study a class of differential inclusions in (W^{1,p}), with different hypotheses.
- Costa-Villegas–García-Naranjo (2025) study affine generalizations of convex-body rolling without slipping; this is relevant mechanics context, not the same path-space theorem.

A 2025 corrigendum exists for Caponio–Javaloyes–Masiello (2023), *Multiple connecting geodesics of a Randers–Kropina metric via homotopy theory for solutions of an affine control system*. If that 2023 article is retained as contextual literature, cite the corrigendum as well and do not repeat the corrected theorem without qualification.

**Safe novelty wording:** “The paper studies a specified hybrid support-contact path space for the oloid convex hull. The endpoint-fibration strategy has established precedents. A targeted search did not locate this exact theorem statement, but priority and novelty remain unresolved.”

The prior-art search remains targeted, not exhaustive. MathSciNet, zbMATH, complete citation chains, theses, dissertations, non-English literature, and specialist advice remain outstanding.

## 6. Required publication gates

| Gate | Required work | Status |
|---|---|---|
| P1 | Freeze one canonical theorem statement and exact path-space definition | Internal draft exists; final cross-file freeze required |
| P2 | Independent mathematical review of V1–V6 | OPEN |
| P3 | Resolve every reviewer objection and update all dependent records | OPEN |
| P4 | Complete database/citation-chain/thesis/non-English prior-art review | OPEN |
| P5 | Reconcile all bibliography entries and in-text citations | OPEN |
| P6 | Write a self-contained manuscript with complete proofs and limitations | NOT STARTED |
| P7 | Build the requested plain-text `.text` file and verify its contents | NOT STARTED |
| P8 | Obtain author approval for Zenodo metadata and professor-facing package | NOT STARTED |
| P9 | Deposit or send the paper | NOT AUTHORIZED YET |

## 7. Active document authority

For Theorem V, use this order:
1. [Theorem V proof programme](THEOREM_V_HOMOTOPY_TYPE_OF_NO_SLIP_OLOID_PATH_SPACE_PROGRAMME_2026-12-09.md) — theorem statement and dependency map.
2. [V1 proof](THEOREM_V_GATE_V1_CONTINUOUS_TIE_STOPPING_PROOF_2026-12-09.md).
3. [V3 proof, including V2](THEOREM_V_GATE_V3_UNIFORM_SMALL_TRANSLATION_STEERING_PROOF_2026-12-09.md).
4. [V4 proof](THEOREM_V_GATE_V4_TIE_INCLUSIVE_LOCAL_ENDPOINT_STEERING_PROOF_2026-12-09.md).
5. [V5 proof](THEOREM_V_GATE_V5_ENDPOINT_SERRE_FIBRATION_PROOF_2026-12-09.md).
6. [V6 proof](THEOREM_V_GATE_V6_WEAK_HOMOTOPY_EQUIVALENCE_PROOF_2026-12-09.md).
7. [Prior-art audit](../THEOREM_V_PRIOR_ART_AND_LITERATURE_AUDIT_2026-12-09.md).
8. [Active manuscript plan](../../paper/THEOREM_V_MANUSCRIPT_PLAN.md).
9. This audit — cross-file consistency and publication gates.

The initial adversarial audit is a historical checkpoint, not a controlling proof record. The older integrated Theorems I–IV draft is not the Theorem V submission manuscript.

## 8. Next action

The next mathematical action is an independent line-by-line review, beginning with V2 and V3, then V4, V5 and V6. The next editorial action is to freeze the canonical theorem statement and prepare a referee package. Only after the proof and reference gates are closed should the self-contained `.text` paper be authored.
