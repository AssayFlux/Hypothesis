# Theorem VI — proof dossier: mode-itinerary rigidity in synchronized hybrid J1

**Author:** Md Safarujjaman  
**Repository / branch:** AssayFlux/Hypothesis / Alpha  
**Date:** 9 December 2026  
**Status:** Internal proof complete for the stated ambient finite-switch model; independent specialist review and model-specific priority assessment remain open.

## 1. Proof target

This dossier proves the exact convergence criterion, mode-itinerary rigidity, pose projection result, and dwell-time compactness criterion stated in the Theorem VI manuscript. It does not claim a complete component classification of the constrained SABNAM hybrid path space.

Let \(G=SE(3)\), let \(M=\{P_1,P_2,S\}\) carry the discrete metric, and let \(E=G\times M\) carry
\[
d_E((g,a),(\tilde g,b))=\max\{\min(1,d_0(g,\tilde g)),\mathbf1_{a\ne b}\},
\]
where \(d_0((R,p),(\tilde R,\tilde p))=\|R-\tilde R\|_F+\|p-\tilde p\|\). The state metric is bounded and separates states. A hybrid path is \(z=(g,m)\) with continuous \(g\) and finite-jump càdlàg \(m\). For the theorem's itinerary statement, impose the terminal convention \(m(1)=m(1-)\), excluding a jump at \(t=1\); right-continuity fixes the initial mode at \(t=0\). The synchronized J1 distance uses one \(\lambda\in\Lambda\) for the full state:
\[
d_{\mathrm{hJ1}}(z,\tilde z)=
\inf_{\lambda\in\Lambda}\left(
\|\lambda-\mathrm{id}\|_\infty\vee
\sup_t d_E(z(\lambda(t)),\tilde z(t))
\right).
\]

The mode itinerary is the finite word of successive distinct values of \(m\), including its initial value.

## 2. Lemma: distance below one forces exact mode matching

If \(d_{\mathrm{hJ1}}(z,\tilde z)<1\), choose \(\lambda\) with the maximum in the definition strictly below one. The discrete part of \(d_E\) is either zero or one. It must therefore be zero at every time:
\[
m(\lambda(t))=\tilde m(t)\quad\forall t.
\]
Since \(\lambda\) is an increasing homeomorphism, it preserves the order of all discontinuities and gives a bijection between their jump sets. The successive labels are identical. Thus the reduced itineraries agree.

This proves a useful stronger local statement: every open hJ1 ball of radius one (and in particular of radius one-half) is contained in one itinerary stratum.

## 3. Theorem: exact convergence criterion

Suppose \(z_n\to z\) in hJ1. For all sufficiently large n, \(d_{\mathrm{hJ1}}(z_n,z)<1\), so the lemma gives exact mode matching after a time change. The ordered jump sets are in bijection; their cardinalities and label words agree. If the j-th jump time of z is \(\tau_j\) and that of z_n is \(\tau_{n,j}\), a witnessing time change satisfies \(\lambda_n(\tau_j)=\tau_{n,j}\). Its uniform distance to identity tends to zero, so \(\tau_{n,j}\to\tau_j\). The pose discrepancy after the same time changes tends to zero by definition.

Conversely, suppose the words agree eventually, the switch times converge, and the pose discrepancy tends to zero under the switch-matching time changes. The piecewise-linear map through
\[
(0,0),\ (\tau_1,\tau_{n,1}),\ldots,(\tau_N,\tau_{n,N}),\ (1,1)
\]
is strictly increasing for sufficiently large n. It aligns each constant mode interval exactly. Its sup distance from identity is bounded by the largest switch-time error. Thus the hJ1 distance tends to zero. This establishes both directions without assuming differentiability of the time change.

## 4. Theorem: itinerary is invariant under hJ1 homotopy

The preceding lemma shows the itinerary map is locally constant. For a continuous homotopy \(H:[0,1]\to\mathcal H_{\mathrm{hJ1}}\), the itinerary-valued map \(\mathfrak I\circ H\) is continuous into a discrete space. The interval is connected, so the map is constant. Therefore a continuous hJ1 homotopy cannot change the ordered mode word, cannot create a nonempty interval in a different mode, and cannot delete such an interval.

The conclusion is stronger than the elementary lower bound for one shrinking excursion: it is a homotopy invariant for every finite-switch mode-labelled path in the specified state space.

## 5. Pose-only comparison

The pose projection is 1-Lipschitz for the J1 metrics because \(d_G\le d_E\) and the same time change is admissible. If the limit pose g is continuous, a J1 time change \(\lambda_n\to\mathrm{id}\) and uniform continuity of g yield
\[
\|g_n-g\|_\infty
\le \sup_t d_G(g_n(\lambda_n(t)),g(t))
+\sup_t d_G(g(t),g(\lambda_n(t)))\to0.
\]
Uniform convergence implies J1 convergence by choosing identity time changes. Hence pose-only J1 and uniform convergence agree on the continuous pose subspace.

The converse from pose convergence to hJ1 is false: if the pose is fixed and the mode changes on any nonempty interval, every time change leaves a time at which the mode labels differ. The discrete discrepancy remains one.

## 6. Theorem: compactness with bounded switches and dwell time

Take a sequence from a family with at most N switches, a common finite alphabet, and every mode interval of length at least \(\delta>0\). There are only finitely many possible mode words of length at most N+1. Pass to a subsequence with one fixed word. The switch-time vectors lie in the compact separated simplex determined by \(\delta\); pass to a subsequence where they converge. Relative compactness of the pose family gives a further subsequence converging uniformly. The piecewise-linear time changes matching switch times tend to identity and align the modes exactly. The continuous limiting pose absorbs these small time changes uniformly. The exact convergence criterion therefore gives an hJ1-convergent subsequence.

A closed admissible subset of this ambient family is compact because the limit remains in the subset. This last closedness is a hypothesis, not a claim that the SABNAM globally-C1 no-slip subset has already been shown closed under hJ1.

## 7. Why a switch-count bound alone fails

For \(m_n=A\) before \(1/2\), \(B\) on \([1/2,1/2+1/n)\), and \(A\) thereafter, the number of switches is always two, but the dwell time in B tends to zero. Any hJ1-convergent subsequence would eventually have the same itinerary \((A,B,A)\) as its limit and convergent distinct switch times. Both switch times converge to \(1/2\), which is impossible for a finite-jump càdlàg limit with that reduced itinerary. Thus no subsequence converges in the finite-switch hJ1 space.

## 8. Application and boundary

The Gate 5.3–5.4 fold construction creates or removes a nonempty interval of a strict mode. Such a family cannot be continuous in hJ1 at the fold parameter. Therefore the uniform-pose proof of Theorem IV does not transfer to hJ1. The itinerary invariant is necessary but not sufficient to classify components inside a fixed parity–itinerary stratum. Infinite-switch/Zeno schedules, alternative event encodings, and other rolling models remain outside this theorem.

The ambient J1 mechanism is standard. The theorem's contribution is its explicit finite-mode consequence and its application to the SABNAM fold construction. The result must not be advertised as a new general Skorokhod topology.



## 9. Prior-art boundary — direct hybrid-topology antecedents

The mode-itinerary invariant is not claimed as new. Broucke and Arapostathis use a Skorokhod metric for the continuous part of hybrid trajectories and augment it with the discrete metric on the sequence of automaton locations visited. Their article appeared in Systems \\& Control Letters, volume 47, issue 2, in 2002, pages 149–157; its DOI is 10.1016/S0167-6911(02)00185-8. Their discussion of zero-duration intermediate steps on page 153 directly anticipates the no-collapse behaviour used here. Collins's 2005 CWI Report MAS-R0501 develops compact-open hybrid Skorokhod topology and compactness results. Davoren's 2009 treatment, DOI 10.1007/978-3-642-00602-9_10, develops generalized Skorokhod metrics for hybrid path spaces.

Accordingly, Theorem VI is a precise finite-mode specialization and SABNAM fold-event application of established hybrid-path topology. Its itinerary invariant and dwell-time compactness mechanism are not represented as novel general mathematics. The remaining value is the explicit consequence for the oloid support-contact mode schedule and the exact boundary on Theorem IV's topology transfer.


## 10. Corollary: parity–itinerary invariant for fixed endpoints

On the Theorem IV fixed-complete-endpoint admissible path space, every synchronized hybrid-J1 homotopy projects continuously to a uniform pose homotopy because the pose projection is continuous and the pose paths are continuous. Theorem IV's relative orientation parity is therefore invariant. Theorem VI(c) independently preserves the reduced mode itinerary. Hence
\[
[z]\longmapsto(\varepsilon(z),\mathfrak I(m))
\]
is a well-defined map from hybrid-J1 path components to \(\mathbb Z_2\times\mathcal W(M)\). This is only a necessary invariant: no injectivity, surjectivity, or full classification within a parity–itinerary stratum is proved.
