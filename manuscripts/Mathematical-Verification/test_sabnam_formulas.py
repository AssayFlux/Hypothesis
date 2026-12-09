#!/usr/bin/env python3
"""Numerical regression checks for explicitly stated SABNAM identities.

These checks are falsification aids, not proofs.  All formulae and conventions
are transcribed from mathematics/FOUNDATIONS_AND_CONVENTIONS.md and
mathematics/LOCAL_POINT_CONTACT_CONNECTION.md.
Only Python's standard library is required.
"""
from __future__ import annotations

import json
import math
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def circle_support_minima(q):
    x, y, z = q
    a = math.hypot(x, y)
    b = math.hypot(y, z)
    return -0.5 * y - a, 0.5 * y - b


def sampled_circle_minimum(q, circle, samples=4096):
    x, y, z = q
    best = float("inf")
    for j in range(samples):
        t = 2.0 * math.pi * j / samples
        if circle == 1:
            point = (math.cos(t), -0.5 + math.sin(t), 0.0)
        else:
            point = (0.0, 0.5 + math.cos(t), math.sin(t))
        value = x * point[0] + y * point[1] + z * point[2]
        best = min(best, value)
    return best


def rotation_chart(a, b, c):
    # Rz(c) Ry(b) Rx(a), returned as a 3x3 tuple.
    ca, sa = math.cos(a), math.sin(a)
    cb, sb = math.cos(b), math.sin(b)
    cc, sc = math.cos(c), math.sin(c)
    return (
        (cc * cb, cc * sb * sa - sc * ca, cc * sb * ca + sc * sa),
        (sc * cb, sc * sb * sa + cc * ca, sc * sb * ca - cc * sa),
        (-sb, cb * sa, cb * ca),
    )


def connection_coefficients(a, b, c):
    sa, ca = math.sin(a), math.cos(a)
    sb, cb = math.sin(b), math.cos(b)
    sc, cc = math.sin(c), math.cos(c)
    aa = (
        (1.0 - 0.5 * sa) * sc - 0.5 * sb * ca * cc,
        -(1.0 - 0.5 * sa) * cc - 0.5 * sb * ca * sc,
    )
    ab = (0.5 * (2.0 - sa) * cb * cc,
          0.5 * (2.0 - sa) * cb * sc)
    ac = (
        0.5 * sa * sb * sc - sb * sc + 0.5 * ca * cc,
        -0.5 * sa * sb * cc + sb * cc + 0.5 * ca * sc,
    )
    return aa, ab, ac


def gauge_potential(a, b, c):
    sa, ca = math.sin(a), math.cos(a)
    sb, cb = math.sin(b), math.cos(b)
    sc, cc = math.sin(c), math.cos(c)
    return (
        0.5 * ((2.0 - sa) * sb * cc + ca * sc),
        0.5 * ((2.0 - sa) * sb * sc - ca * cc),
    )


def simpson(function, left, right, intervals=2000):
    if intervals % 2:
        intervals += 1
    h = (right - left) / intervals
    total = function(left) + function(right)
    for k in range(1, intervals):
        total += (4.0 if k % 2 else 2.0) * function(left + k * h)
    return total * h / 3.0


def rectangle_line_integral(epsilon, delta):
    # Positively oriented (a,c)-rectangle at b=0.
    bottom = simpson(
        lambda a: connection_coefficients(a, 0.0, 0.0)[0][0],
        0.0, epsilon,
    )
    right = simpson(
        lambda c: connection_coefficients(epsilon, 0.0, c)[2][1],
        0.0, delta,
    )
    top = simpson(
        lambda a: connection_coefficients(a, 0.0, delta)[0][0],
        epsilon, 0.0,
    )
    left = simpson(
        lambda c: connection_coefficients(0.0, 0.0, c)[2][1],
        delta, 0.0,
    )
    # Integrate both horizontal and vertical components independently.
    def component(index):
        bottom_i = simpson(lambda a: connection_coefficients(a, 0, 0)[0][index], 0, epsilon)
        right_i = simpson(lambda c: connection_coefficients(epsilon, 0, c)[2][index], 0, delta)
        top_i = simpson(lambda a: connection_coefficients(a, 0, delta)[0][index], epsilon, 0)
        left_i = simpson(lambda c: connection_coefficients(0, 0, c)[2][index], delta, 0)
        return bottom_i + right_i + top_i + left_i
    del bottom, right, top, left
    return component(0), component(1)


def tie_direction_and_segment(y, sx, sz):
    total = math.sqrt(2.0 + y*y)
    a = 0.5*(total-y)
    b = 0.5*(total+y)
    x = sx*math.sqrt(max(0.0,a*a-y*y))
    z = sz*math.sqrt(max(0.0,b*b-y*y))
    q = (x,y,z)
    b1 = (-x/a,-0.5-y/a,0.0)
    b2 = (0.0,0.5-y/b,-z/b)
    return q, tuple(b2[i]-b1[i] for i in range(3))


def run_checks():
    rng = random.Random(20261209)
    support_error = 0.0
    for _ in range(120):
        v = [rng.uniform(-1.0, 1.0) for _ in range(3)]
        norm = math.sqrt(sum(t * t for t in v))
        q = tuple(t / norm for t in v)
        exact = circle_support_minima(q)
        for index, circle in enumerate((1, 2)):
            sampled = sampled_circle_minimum(q, circle)
            support_error = max(support_error, abs(exact[index] - sampled))
    assert support_error < 2.0e-5, f"support-minimum sampling error {support_error}"

    tie_samples = 0
    tie_error = 0.0
    for j in range(21):
        y = -0.5 + j/20.0
        for sx in (-1.0,1.0):
            for sz in (-1.0,1.0):
                q,d = tie_direction_and_segment(y,sx,sz)
                qn = math.sqrt(sum(v*v for v in q))
                dot = sum(q[i]*d[i] for i in range(3))
                dn2 = sum(v*v for v in d)
                tie_error = max(tie_error,abs(qn-1.0),abs(dot),abs(dn2-3.0))
                tie_samples += 1
    assert tie_error < 2.0e-12, str(tie_error)

    quartic_error = 0.0
    for j in range(101):
        y = -0.5 + j/100.0
        rhs = (1.0-4.0*y*y)*(2.0+y*y)
        factored = 2.0-7.0*y*y-4.0*y**4
        quartic_error = max(quartic_error,abs(rhs-factored))
        assert rhs >= -1.0e-14
    elliptic_k = simpson(lambda t: 1.0/math.sqrt(1.0+math.sin(t)**2/8.0),0.0,math.pi/2.0,10000)
    period_k = 2.0*math.sqrt(2.0)*elliptic_k
    period_y = 4.0*simpson(lambda t: 1.0/(2.0*math.sqrt(2.0)*math.sqrt(1.0+math.sin(t)**2/8.0)),-math.pi/2.0,math.pi/2.0,10000)
    period_error = abs(period_k-period_y)
    assert period_error < 2.0e-12, str(period_error)

    # Strict support branch used by the local connection chart.
    for ia in range(-8, 9):
        for ib in range(-8, 9):
            a, b = ia * 0.012, ib * 0.012
            q = (-math.sin(b), math.sin(a) * math.cos(b), math.cos(a) * math.cos(b))
            m1, m2 = circle_support_minima(q)
            assert m2 < m1, f"claimed strict chart lost dominance at {(a, b)}"

    # Curvature F_ac = d_c A_a - d_a A_c in the documented coordinate order.
    h = 1.0e-6
    curvature_error = 0.0
    for a, b, c in ((0.02, 0.03, 0.04), (-0.05, 0.02, 0.07), (0.08, -0.04, -0.06)):
        aa_plus = connection_coefficients(a, b, c + h)[0]
        aa_minus = connection_coefficients(a, b, c - h)[0]
        ac_plus = connection_coefficients(a + h, b, c)[2]
        ac_minus = connection_coefficients(a - h, b, c)[2]
        numerical = tuple(
            (ac_plus[i] - ac_minus[i] - aa_plus[i] + aa_minus[i]) / (2.0 * h)
            for i in range(2)
        )
        expected = (-math.cos(c), -math.sin(c))
        curvature_error = max(
            curvature_error,
            *(abs(numerical[i] - expected[i]) for i in range(2)),
        )
    assert curvature_error < 2.0e-8, f"F_ac finite-difference error {curvature_error}"

    # Exact rectangular holonomy compared with independent numerical line integration.
    rectangle_error = 0.0
    for epsilon, delta in ((0.02, 0.03), (0.06, 0.04), (0.09, 0.08)):
        numerical = rectangle_line_integral(epsilon, delta)
        exact = (-epsilon * math.sin(delta), -epsilon * (1.0 - math.cos(delta)))
        rectangle_error = max(
            rectangle_error,
            *(abs(numerical[i] - exact[i]) for i in range(2)),
        )
    assert rectangle_error < 2.0e-10, f"rectangle holonomy error {rectangle_error}"

    # Gauge decomposition: A_a - d_a Phi = (sin c, -cos c), A_b=d_b Phi, A_c=d_c Phi.
    gauge_error = 0.0
    for a, b, c in ((0.03, 0.02, 0.04), (-0.04, 0.05, 0.08)):
        derivatives = []
        for coordinate in range(3):
            plus = [a, b, c]
            minus = [a, b, c]
            plus[coordinate] += h
            minus[coordinate] -= h
            p_plus = gauge_potential(*plus)
            p_minus = gauge_potential(*minus)
            derivatives.append(tuple((p_plus[i] - p_minus[i]) / (2 * h) for i in range(2)))
        aa, ab, ac = connection_coefficients(a, b, c)
        expected_a = (math.sin(c), -math.cos(c))
        for i in range(2):
            gauge_error = max(gauge_error, abs(ab[i] - derivatives[1][i]))
            gauge_error = max(gauge_error, abs(ac[i] - derivatives[2][i]))
            gauge_error = max(gauge_error, abs(aa[i] - derivatives[0][i] - expected_a[i]))
    assert gauge_error < 2.0e-8, f"gauge identity error {gauge_error}"

    return {
        "status": "PASS",
        "seed": 20261209,
        "checks": {
            "tie_segment_orthogonality_and_length": {"samples": tie_samples, "max_abs_error": tie_error, "tolerance": 2.0e-12},
            "segment_orbit_quartic_and_elliptic_period": {"quartic_samples": 101, "period_error": period_error, "tolerance": 2.0e-12},
            "support_minima_vs_dense_circle_sampling": {"cases": 240, "max_abs_error": support_error, "tolerance": 2.0e-5},
            "strict_chart_support_branch": {"grid_points": 289, "status": "PASS"},
            "local_curvature_F_ac": {"points": 3, "max_abs_error": curvature_error, "tolerance": 2.0e-8},
            "exact_rectangle_holonomy": {"rectangles": 3, "max_abs_error": rectangle_error, "tolerance": 2.0e-10},
            "gauge_decomposition": {"points": 2, "max_abs_error": gauge_error, "tolerance": 2.0e-8},
        },
        "scope_warning": "Numerical regression checks only; they do not prove theorems, establish novelty, or validate global path-space arguments.",
    }


if __name__ == "__main__":
    result = run_checks()
    print(json.dumps(result, indent=2, sort_keys=True))
