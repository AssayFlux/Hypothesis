# Theorem IV — Deep audit and reassigned proof-gate architecture

**Date:** 2026-12-09  
**Author:** Md Safarujjaman  
**Canonical repository:** \`AssayFlux/Hypothesis\`  
**Canonical branch:** \`Alpha\`  
**Disposition:** **GATE ARCHITECTURE REASSIGNED; THEOREM IV REMAINS OPEN**

## 1. Purpose

This audit reviews the canonical Theorem IV path-space/proof-gate record, the 9 December path-space specification audit, the theorem series, status board, results/open-questions document, and claim/proof register. It separates (i) the definition of the object, (ii) established necessary and auxiliary lemmas, (iii) the unresolved completeness argument, and (iv) optional comparisons with other topologies.

No theorem is upgraded merely by changing a gate label. All proof statuses remain scoped to the exact finite-schedule, globally \(C^1\), prescribed-control path space with fixed complete \(SE(3)\) endpoints and uniform \(C^0\) topology.

## 2. Findings from the review

### 2.1 Duplicate meaning of Gate A

The 9 December specification note called path-space definition “Gate A,” while the canonical Theorem IV proof document and status board already used Gate A for removal of positive-duration segment intervals. This was a status-management collision, not a mathematical contradiction. The definition is now assigned **Gate 0**; theorem-proof gates are numbered 1–6.

### 2.2 Theorem IV has a fixed topology already

The theorem's target is explicitly the path-component set in the uniform \(C^0\) topology on pose paths, with every individual slice globally \(C^1\) and finite-schedule. Comparing the result with \(C^1\), \(W^{1,p}\), or a hybrid Skorohod topology is useful future work, but is not a prerequisite to proving the theorem as currently stated. The old topology-sensitivity Gate F is therefore moved outside the core theorem proof as **Gate 6 — optional topology-extension audit**.

### 2.3 Translation-lift lemma is conditional, not universal

The translation-lift continuity result applies when \((s,t)\mapsto(R_s(t),\omega_s(t))\) is jointly continuous and every tie-time twist is segment-compatible. Uniform \(C^0\) continuity of pose paths alone does not provide this. The result is retained as **Gate 3a**, with its condition visible in the gate title and status. It is not a blanket theorem about arbitrary homotopies in the chosen path-space topology.

### 2.4 Arbitrary-base correction needs a parametric boundary collar

The strict-chart rectangle calculation gives exact translation vectors and coefficients that tend continuously to zero. At an arbitrary base orientation, the connector-conjugation construction uses a fixed connector \(\gamma\) to a strict chart. For correction vector \(v\to0\), the rectangle widths vanish but the connector followed by its reverse does not converge to the constant loop; it converges to the fixed connector retrace.

This does **not** invalidate pointwise arbitrary-base correction. It means the parametric use must be stated correctly:

1. Fix one endpoint-paused, tie-stopped connector \(\gamma\) for the whole bounded correction family.
2. Define \(L(v)=\gamma * \mathrm{Rect}(v) * \gamma^{-1}\). Its dependence on \(v\) is continuous, and \(L(0)=\gamma*\gamma^{-1}\), not the constant loop.
3. Insert the zero-translation connector retrace into the original path through the explicit contraction \(\gamma_\lambda * \gamma_\lambda^{-1}\), with \(\lambda\) increasing from 0 to 1. This is the first collar homotopy.
4. Only after reaching the full retrace collar, perform the normal push-off and append \(L(-D(s))\). At the initial parameter \(D(0)=0\), this is exactly the same retrace collar, so the two homotopies glue continuously.
5. The local rectangle widths tend to zero with \(D(s)\), and the fixed connector portions match the collar exactly.

The canonical Gate 2 proof is retained as **proved with this explicit two-stage collar gluing made part of the proof record**. The audit does not treat pointwise existence alone as sufficient parametric evidence.

### 2.5 Stale Theorem III inclusion sentence

The canonical proof document had a sentence saying a separate check was still required for Theorem III's inclusion in the declared class, while its disposition table and theorem series already recorded that inclusion as verified. The stale sentence is removed and replaced with the actual scope of the recorded verification: the specified winding-1/winding-3 homotopy has finite tie sets under the simple/fold hypotheses, tie-stopped globally \(C^1\) slices, and exact complete endpoints. This is not a verification for arbitrary boundary paths.

### 2.6 The unresolved task must be split

The remaining equal-parity problem is not just “find an orientation homotopy.” In \(SO(3)\), equal relative parity gives the ordinary continuous relative orientation homotopy. The unresolved work is to turn that topological homotopy into a family whose every slice satisfies the hybrid finite-schedule, global-\(C^1\), instantaneous tie rule, and whose translation lift and endpoint correction vary continuously with the homotopy parameter while preserving exact boundary paths.

In particular, arbitrary admissible boundary paths can have isolated tie contacts whose order of vanishing is not restricted by the current path-space definition to simple or fold zeros. The inverse-singular-density construction audited for Theorem III still assumes simple/fold tie-zero behavior for the interior family. However, the boundary-path issue has now been resolved at the level required for tie-stopping: Gate 5.1 proves that every finite-schedule admissible boundary path can be monotonically reparameterized, through admissible fixed-endpoint paths, so its pose velocity vanishes at every isolated tie and every segment-interval junction, without any restriction on the order of vanishing of the scalar tie function. This does not by itself provide relative genericity or a parameterized interior tie-stopping construction.

## 3. Reassigned gates

| Gate | Exact task | Status | Dependency / meaning |
|---|---|---|---|
| **0** | Freeze the exact path-space definition, model, contact law, tie rule, schedule, endpoints and topology | **COMPLETE** | Definition only; not a classification result |
| **1** | Prove relative orientation parity is invariant under fixed-endpoint homotopy | **PROVED** | Necessary obstruction; does not establish completeness |
| **2** | Remove every positive-duration segment interval by a fixed-complete-endpoint admissible homotopy | **PROVED — explicit two-stage connector-retrace collar recorded** | Reduces arbitrary hybrid paths to paths with only isolated ties |
| **3a** | Translation-lift continuity for jointly continuous, tie-compatible \((R,\omega)\) families | **PROVED CONDITIONALLY** | Requires joint velocity continuity; uniform \(C^0\) alone is insufficient |
| **3b** | Exact arbitrary-base translation correction using strict-chart rectangles and a tie-stopped connector | **PROVED POINTWISE; PARAMETRIC USE RELATIVE TO THE RETRACE COLLAR** | A correction family tends to the connector retrace, not the constant loop |
| **4** | Represent both relative orientation parities whenever the path space is nonempty | **PROVED** | Uses a zero-translation odd point-mode loop and admissible insertion |
| **5** | Prove equal-parity injectivity: any two admissible paths with the same parity are fixed-endpoint hybrid homotopic | **OPEN — split below** | The only remaining core classification gate |
| **6** | Compare the result with \(C^1\), \(W^{1,p}\), or hybrid trajectory topologies | **DEFERRED / OPTIONAL** | Not required for Theorem IV in its already-declared uniform \(C^0\) topology |

### Gate 5 sub-gates

| Sub-gate | Required result | Status |
|---|---|---|
| **5.1 Boundary regularization** | Reduce arbitrary finite-schedule \(C^1\) boundary paths with isolated tie contacts to a controlled tie-zero class, preserving complete endpoints and admissibility | **OPEN** |
| **5.2 Relative orientation homotopy** | Choose an exact-boundary orientation homotopy for equal-parity reduced boundary paths, with jointly continuous t-velocity | **PROVED — S³ lift and relative smoothing; orientation-only** |
| **5.3 Relative tie genericity** | Control the zero set of \(f(s,t)=\Delta(R_s(t)^Tn)\), including boundary collars, finite slice zeros, and simple/fold interior events | **OPEN** |
| **5.4 Parameterized tie-stopping** | Construct a continuous family of endpoint-fixing reparameterizations that makes every tie-time twist segment-compatible, including degeneracies beyond the simple/fold case if they remain in scope | **OPEN** |
| **5.5 Joint velocity and translation lift** | Prove sufficient joint regularity for the chosen family and apply Gate 3a without assuming it from \(C^0\) continuity | **OPEN** |
| **5.6 Exact endpoint and boundary gluing** | Apply Gate 3b continuously, include its connector-retrace collar, and preserve the exact original boundary paths and complete \(SE(3)\) endpoints | **OPEN as part of the general Gate 5 construction** |

## 4. Exact classification logic

Let \(\mathcal P=\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1)\).

- Gate 1 gives a well-defined parity map on path components.
- Gate 4 shows that, if \(\mathcal P\ne\varnothing\), both parity values occur.
- Therefore, when \(\mathcal P\ne\varnothing\), there are **at least two** path components.
- Gate 5 would show that equal-parity paths lie in the same component. Combined with Gates 1 and 4, this would give exactly two components and a bijection \(\pi_0(\mathcal P)\cong\mathbb Z_2\).
- If Gate 5 fails, a counterexample may reveal additional components; the theorem statement must then be revised rather than forcing a two-component answer.

Gate 6 is not part of this implication. The theorem is a classification in the uniform \(C^0\) topology, and no result is claimed for other topologies.

## 5. Audit conclusion

The previous A–F numbering is superseded by Gates 0–6 above. The mathematical work already established is preserved; only its organization and the precision of the remaining obligations have changed.

**Current reliable status:** Gate 0 complete; Gates 1, 2, and 4 proved; Gate 3a proved conditionally; Gate 3b proved pointwise with its parametric retrace-collar limitation made explicit; Gates 5.1–5.3 proved at their documented scopes (5.2–5.3 orientation-only); Gates 5.4–5.6 remain open; Gate 6 deferred. Theorem IV remains **OPEN**. The candidate exactly-two-component statement remains a conjecture.

No claim of external specialist verification, publication readiness, novelty, or priority is made by this audit.


## 6. 9 December 2026 — Gate 5.2–5.3 proof record

The exact proof and limitations are now recorded in [THEOREM_IV_GATES_5_2_5_3_RELATIVE_GENERICITY_2026-12-09.md](THEOREM_IV_GATES_5_2_5_3_RELATIVE_GENERICITY_2026-12-09.md). Gate 5.2 uses the S³ double cover to obtain a relative homotopy for equal-parity paths and relative smoothing to obtain jointly continuous t-velocity. Gate 5.3 first uses Gate 2 and Gate 5.1 on the boundary paths, then uses sign-controlled boundary collars and relative transversality/Morse projection in the interior. This does not establish the instantaneous hybrid tie rule or translation endpoint correction. Gates 5.4–5.6 remain open.


## 7. 9 December 2026 — Superseding final proof disposition

The earlier OPEN disposition in §§3–5 is superseded by the completed proof record [THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md](THEOREM_IV_GATES_5_4_5_6_AND_CLASSIFICATION_PROOF_2026-12-09.md).

- **Gate 5.4 — PROVED:** boundary-damped singular-density time changes stop all simple/fold interior ties and converge to the identity at arbitrary-order tie-stopped boundary paths.
- **Gate 5.5 — PROVED:** the reparameterized angular velocity is jointly continuous; the translation lift is jointly continuous by Gate 3a.
- **Gate 5.6 — PROVED:** fixed-connector correction loops, endpoint pauses, and retrace insertion/removal collars preserve exact boundary paths and complete endpoints.
- **Gate 5 — PROVED:** equal-parity paths in the declared hybrid path space are fixed-endpoint homotopic.
- **Theorem IV — PROVED:** if the path space is nonempty, its path-component set is in bijection with \\(\\mathbb Z_2\\), distinguished by relative orientation parity.

This status is a mathematical proof claim at the exact scope of the frozen path-space definition. It is not an external specialist certification, novelty/priority opinion, or publication-readiness claim.
