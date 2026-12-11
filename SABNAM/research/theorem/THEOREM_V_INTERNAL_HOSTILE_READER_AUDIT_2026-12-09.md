# Theorem V — Internal hostile-reader consistency audit

**Author:** Md Safarujjaman  
**Date:** 2026-12-09  
**Canonical branch:** Alpha  
**Status:** **INTERNAL AUDIT COMPLETED; INDEPENDENT SPECIALIST REVIEW STILL REQUIRED.**

This audit re-reads the controlling V1–V6 proof records as a hostile referee would. It is not independent external verification. It records the main potential failure points, the repairs made, and the remaining matters that require a specialist.

## 1. Overall disposition

No fatal contradiction was identified in the current V0–V6 proof chain during this internal audit. The proof architecture is logically connected:
\[
\text{V1 tie stopping}
\Rightarrow
\text{V3 small translation steering}
\Rightarrow
\text{V4 local endpoint section}
\Rightarrow
\text{V5 endpoint Serre fibration}
\Rightarrow
\text{V6 fibre weak equivalence}.
\]
V2 is the exact strict-chart rectangle identity used in V3.

Theorem V is internally proved at its declared scope. This conclusion remains subject to independent specialist review, especially of the quantitative uniform IFT and the tie-inclusive local-section construction.

## 2. Adversarial checks by gate

### V0 — model identity

**Check:** Does the theorem silently replace the canonical Theorem IV path space with a larger or smaller class?

**Disposition:** No mismatch found after explicit normalization. Radius-one and \(e_3\) conventions are related to the canonical model by dilation and a fixed world rotation. The path class remains finite-schedule, globally \(C^1\), point/segment no-slip, instantaneous tie-compatible, exact complete-endpoint, and uniform \(C^0\).

**Critical model caveat:** This is the hybrid support-contact model of the oloid convex hull, not the classical simultaneous two-contact, one-degree-of-freedom rolling model of Kuleshov et al. (2011). This distinction is now explicit in the programme and prior-art audit.

### V1 — polynomial tie-stopping

**Check:** Are inverse maps actually \(C^1\) at multiple and endpoint roots, rather than merely having a continuous candidate derivative away from roots?

**Disposition:** The proof now includes the local root-multiplicity asymptotics. A root of multiplicity \(m=1\) or \(2\) gives inverse exponent \(1/(1-m/4)>1\), proving derivative zero at the root. Uniform degree-two sublevel estimates give the required \(L^{3/2}\) density bound and Vitali continuity.

**Specialist check requested:** Verify the Remez/Lagrange sublevel estimate and the uniform inverse convergence argument.

### V2 — exact rectangle displacement

**Check:** Are spatial and body-frame rotations mixed?

**Disposition:** The proof uses the world contact point \(X=p+Rb(q)\), the identity \(\dot X=R\dot b\), spatial spin \(Z(\delta)\), and the spatially rotated reverse tilt. The final orientation and body contact point agree with the initial ones, so net translation equals net contact-point displacement.

**Specialist check requested:** Re-derive the identity under the declared \(\dot R=\widehat\omega R\) convention.

### V3 — uniform small-translation steering

**Check:** Does the cubic leading term produce exact translations uniformly, and are the rectangles truly strict?

**Disposition:** The divided map extends smoothly through \(m=0\); the derivative matrix has columns \(2Jw_0,w_0\), with a uniform inverse bound on compact side regions. The quantitative contraction argument yields \(|\rho|,|\sigma|<1/2\), correcting the source draft's invalid inference from bounds by one. This gives \(|a_i|<m\). The \(3\)-Lipschitz discriminator estimate and margin \(K=5\) keep every rectangle in its strict chart.

**Cutoff check:** Connector/retrace pairs are retained even when their rectangle amplitude is zero. The degenerate side-2 connector at \(f=0\) shrinks geometrically to the constant path, so its normalized time-change parameter need not have a limit for uniform \(C^0\) continuity.

The IFT uses the smooth branch formula extended to a neighbourhood of each compact side set, even at auxiliary tie-boundary parameters. This is only an analytic extension; the later strictness estimate proves every rectangle actually used stays in the physical strict chart.

**Specialist check requested:** Verify the compact-parameter quantitative IFT and the uniform estimates for the full connector/rectangle family.

### V4 — tie-inclusive local endpoint section

**Check:** Does the quadratic tie discriminator hold for all nearby pairs, or only when the geodesic remains in the product tube?

**Disposition:** The proof now uses a two-case dichotomy. If the short geodesic enters the inner tie tube, its length bound keeps it in the product region, where the normal coordinate is affine and the discriminator is exactly quadratic. If it avoids the inner tube, it stays a fixed distance from the tie set and the small normal-flow perturbation cannot create a tie; the quadratic comparison polynomial also has no root. Thus every actual tie is captured by V1.

**Continuity check:** The normalized polynomial family is compact; V1 bounds its time-change derivative uniformly. As the orientation endpoints coalesce, the geodesic and normal-flow velocities are \(O(d)\), so the full orientation velocity tends jointly to zero. Theorem IV Gate 3a then supplies the continuous no-slip translation lift. V3 corrects the small horizontal endpoint error.

**Specialist check requested:** Verify the product tubular metric, the geodesic dichotomy, and the application of Gate 3a to the full parameter family.

### V5 — endpoint Serre fibration

**Check:** Does a local connector imply a Hurewicz fibration without a valid uniformization theorem?

**Disposition:** The proof does not claim Hurewicz. It proves the Serre covering homotopy property directly for compact disks. The image of a disk homotopy is compact, so a finite time subdivision keeps consecutive endpoint pairs in the local connector domain. The pause-insertion formula makes each concatenation globally \(C^1\) and continuous at zero tail length.

**Specialist check requested:** Verify the continuity of the lifted path family at subdivision boundaries and that each slice remains finite-schedule admissible.

### V6 — weak homotopy equivalence

**Check:** Is the \(\pi_0\) argument actually covered by the long exact sequence?

**Disposition:** Positive homotopy groups are identified by the long exact sequences because both total path spaces are contractible. The \(\pi_0\) step is separately handled: the fibre components are pointed torsors for the fundamental groups of the bases, and the base projection \(M\to SO(3)\) induces a group isomorphism. Nonempty fibres are supplied by V5.

**Specialist check requested:** Verify the pointed torsor/naturality formulation for \(\pi_0\) in the chosen Serre-fibration convention.

## 3. Literature and model audit

The 2011 Kuleshov–Hubbard–Peterson–Gede paper explicitly assumes two simultaneous contact points with zero velocity and derives a one-degree-of-freedom rolling system. It is not the same path space as Theorem V's all-orientation hybrid support-contact model. Boarotto–Lerario (2017), Lerario–Mondino (2019), and Caponio–Masiello–Suhr (2025) establish important general path-space precedents, but in different control/differential-inclusion classes and \(W^{1,p}\) settings.

The targeted search has not located the exact Theorem V statement. This is not exhaustive novelty confirmation. MathSciNet, zbMATH, citation networks, theses, patents, non-English sources and specialist opinion remain required.

## 4. V7 status and remaining publication gates

**Internal V7 audit:** PARTIAL/COMPLETED. The current proof records have been cross-read for scope consistency, sign/frame conventions, tie handling, topology and exact logical dependencies. No fatal contradiction was identified.

**Independent V7 review:** NOT COMPLETED. A specialist in geometric control, nonholonomic path spaces or hybrid differential inclusions should independently verify the proof, especially V3–V6.

Publication work still required:
- complete MathSciNet/zbMATH and citation-chain searches;
- independent specialist report;
- final bibliography reconciliation and citation-key audit;
- complete manuscript draft and typeset PDF;
- page-by-page inspection;
- author approval before any release, DOI deposit or submission.

No release, DOI, tag or submission is authorized by this audit.
