# Local Point-Contact Rolling Connection and Curvature

**Status:** DERIVED for the stated local chart; global continuation and novelty remain unresolved.  
**Model:** unit-radius oloid, fixed support plane with normal (n=e_3), prescribed smooth point-contact orientation path.  
**Purpose:** record the local translational connection, its gauge decomposition, curvature and exact rectangular holonomy.

## 1. Conventions

Let
[
R(a,b,c)=R_z(c)R_y(b)R_x(a),qquad
dot R=widehat{omega_s}R,qquad
omega_s=(dot R R^T)^ee.
]
The body-frame support direction is
[
q=R^Te_3=
egin{pmatrix}
-sin b\
sin acos b\
cos acos b
end{pmatrix}.
]
For the two generating circles, define
[
A=sqrt{q_x^2+q_y^2},qquad B=sqrt{q_y^2+q_z^2},
]
[
m_1=-rac12q_y-A,qquad m_2=rac12q_y-B.
]
The active support point is on circle 2 throughout the strict chart
[
|a|<0.1,qquad |b|<0.1,qquad cinmathbb R.
]
Indeed (B=cos b), while
[
m_2le-cos(0.1)left(1-rac12sin(0.1)ight)<-0.9453,
]
and
[
m_1ge-rac12sin(0.1)-sqrt2sin(0.1)>-0.1912.
]
Thus (m_2<m_1) on the entire chart. The active body support point is
[
b_*(a,b)=left(0,rac12-sin a,-cos aight).
]

These strict bounds are essential: the formulas below do not cover the tie set or another support branch.

## 2. Translational connection

For point no-slip,
[
dot p=-omega_s	imes Rb_*.
]
The horizontal displacement is obtained by projecting with
[
Pi_{e_3}=operatorname{diag}(1,1,0).
]
For coordinates (u_iin{a,b,c}), let
[
omega_i=(partial_iR,R^T)^ee,qquad
A_i=Pi_{e_3}(-omega_i	imes Rb_*).
]
The local (mathbb R^2)-valued one-form is
[
mathcal A=A_a,da+A_b,db+A_c,dc.
]
Direct differentiation of (R) gives
[
omega_a=(cos ccos b, sin ccos b, -sin b),
]
[
omega_b=(-sin c, cos c, 0),qquad
omega_c=(0,0,1).
]
Substitution yields
[
A_a=
egin{pmatrix}
(1-rac12sin a)sin c-rac12sin bcos acos c\
-(1-rac12sin a)cos c-rac12sin bcos asin c
end{pmatrix},
]
[
A_b=rac12(2-sin a)cos b
egin{pmatrix}cos c\sin cend{pmatrix},
]
[
A_c=
egin{pmatrix}
rac12sin asin bsin c-sin bsin c+rac12cos acos c\
-rac12sin asin bcos c+sin bcos c+rac12cos asin c
end{pmatrix}.
]

For generating-circle radius (r>0), the support point and these translational coefficients scale linearly by (r).

## 3. Gauge decomposition

Define
[
Phi(a,b,c)=rac12
egin{pmatrix}
(2-sin a)sin bcos c+cos asin c\
(2-sin a)sin bsin c-cos acos c
end{pmatrix}.
]
Differentiation gives
[
partial_bPhi=A_b,qquad
partial_cPhi=A_c,
]
and
[
A_a-partial_aPhi=
egin{pmatrix}sin c\-cos cend{pmatrix}.
]
Therefore
[
oxed{
mathcal A=dPhi+
egin{pmatrix}sin c\-cos cend{pmatrix}da.
}
]
This is an exact local identity in the declared chart.

## 4. Curvature

Use the coordinate-order convention
[
F_{ij}=partial_iA_j-partial_jA_i.
]
Direct differentiation gives
[
oxed{F_{ab}=0,qquad F_{bc}=0,qquad
F_{ac}=
egin{pmatrix}-cos c\-sin cend{pmatrix}.}
]
The sign of (F_{ac}) depends on the stated order (a,c) and the spatial-twist convention. Reversing the coordinate order reverses the sign.

The curvature is local to the strict point-support chart. It does not establish a global connection across support-mode transitions.

## 5. Exact rectangular holonomy

Take (b=0) and the positively ordered boundary
[
(0,0)	o(arepsilon,0)	o(arepsilon,delta)
	o(0,delta)	o(0,0),
qquad 0<arepsilon,delta<0.1,
]
in the ((a,c))-plane. Since (dPhi) integrates to zero around a closed loop, only the gauge remainder contributes:
[
Delta p=
arepsilon
egin{pmatrix}0\-1end{pmatrix}
-arepsilon
egin{pmatrix}sindelta\-cosdeltaend{pmatrix}.
]
Hence
[
oxed{
Delta p=
egin{pmatrix}
-arepsilonsindelta\
-arepsilon(1-cosdelta)
end{pmatrix}.
}
]
With (t=	an(delta/2)), this is equivalently
[
oxed{
Delta p=
egin{pmatrix}
-dfrac{2arepsilon t}{1+t^2}\[2mm]
-dfrac{2arepsilon t^2}{1+t^2}
end{pmatrix}.
}
]

## 6. Mathematical limits and status

1. The result is a prescribed-path point-contact kinematic calculation, not a force-driven rolling law.
2. The chart is strict and local; the tie set and segment-contact stratum are excluded.
3. The one-form coefficients, gauge potential, curvature and rectangle integral are exact identities under the stated conventions.
4. A local nonzero curvature does not establish a globally defined connection across mode changes.
5. Path dependence does not imply one-wayness, computational hardness or cryptographic security.
6. The calculation does not replace the separate exact segment-stratum orbit and one-cycle holonomy analysis.

The identities are mathematically derived for this model. Their novelty and relation to the broader literature remain unresolved.
