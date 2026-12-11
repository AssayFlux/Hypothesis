# Theorem X — proof audit summary

**Status:** internally proved at the declared model scope; independent specialist review remains open.

## Claim

For every r>0, the dilation D_r(R,p)=(R,rp) induces a homeomorphism between the radius-one and radius-r contact-pose manifolds and their corresponding finite-schedule globally C1 hybrid fixed-endpoint path spaces. A proper rigid world-frame change induces the corresponding homeomorphism when the support plane and its offset are transformed simultaneously.

## Proof checkpoints

1. **Support scaling:** h^-_r(q)=r h^-_1(q), and F^-_r(q)=rF^-_1(q). The support discriminator scales by r, preserving strict modes and tie times.
2. **Contact height:** n·(rp)+h^-_r(q)=r(n·p+h^-_1(q)).
3. **Point no-slip:** scaling the active support point by r scales the required translation velocity by r.
4. **Segment no-slip:** d_r=rd_1, so omega×R d_r=0 iff omega×R d_1=0; the segment translation law scales by r.
5. **Path-space homeomorphism:** D_r and D_(1/r) are continuous in the uniform C0 topology and preserve global C1 regularity, finite schedules, tie compatibility and complete endpoints.
6. **Frame covariance:** for Q in SO(3), a in R3, n'=Qn, R'=QR and p'=Qp+a, the support direction is unchanged. The transformed support plane has offset c'=c+n'·a. Proper rotations preserve cross products, so point and segment no-slip are preserved. The inverse frame map is continuous.
7. **Topological consequence:** homeomorphic path spaces have corresponding path components and isomorphic homotopy groups.

## Regression

The deterministic test checks support-gap scaling, contact-height scaling, point/segment cross-product scaling, support-direction invariance, transformed plane offsets and cross-product covariance over seeded random cases and radii from 1e-6 to 1e6.

Passing the regression is supplementary evidence only. The proof is the argument in the Theorem X manuscript.

## Novelty boundary

Similarity and Euclidean-frame equivariance are standard structural principles. No general novelty or priority claim is made. The contribution is the explicit verification that the precise hybrid support-contact path space and its complete-endpoint topology are preserved.
