#!/usr/bin/env python3
"""Regression checks for the displayed Theorem III quaternion homotopy.

This checks the explicit based orientation homotopy and its boundary data on a
finite grid. It does not verify transversality, tie-stopping, translation lift,
or the complete endpoint-preserving hybrid path-space proof.
"""
import json
import math


def norm(q):
    return math.sqrt(sum(x * x for x in q))


def q_homotopy(s, t):
    q = (math.cos(2.0 * math.pi * t), 0.0, 0.0, math.sin(2.0 * math.pi * t))
    e0 = (1.0, 0.0, 0.0, 0.0)
    x = tuple((1.0 - s) * q[i] + s * e0[i] for i in range(4))
    x2 = sum(v * v for v in x)
    numerator = (2.0 * x[0], 2.0 * x[1] + x2 - 1.0, 2.0 * x[2], 2.0 * x[3])
    return tuple(v / (x2 + 1.0) for v in numerator)


def run():
    max_norm_error = 0.0
    grid = 0
    for i in range(41):
        s = i / 40.0
        for j in range(101):
            t = j / 100.0
            q = q_homotopy(s, t)
            error = abs(norm(q) - 1.0)
            max_norm_error = max(max_norm_error, error)
            assert error < 2e-15
            if t in (0.0, 1.0):
                assert max(abs(q[k] - (1.0 if k == 0 else 0.0)) for k in range(4)) < 2e-15
            grid += 1

    for j in range(1001):
        t = j / 1000.0
        for k in (1, 3):
            q = (math.cos(math.pi * k * t), 0.0, 0.0, math.sin(math.pi * k * t))
            assert abs(norm(q) - 1.0) < 2e-15
        assert abs(math.cos(math.pi) + 1.0) < 1e-14
        assert abs(math.sin(math.pi)) < 1e-14
        assert abs(math.cos(3.0 * math.pi) + 1.0) < 1e-14
        assert abs(math.sin(3.0 * math.pi)) < 1e-14

    print(json.dumps({
        "suite": "III based quaternion orientation homotopy regression",
        "grid_cases": grid,
        "max_norm_error": max_norm_error,
        "status": "PASS",
        "scope_warning": "Finite-grid check of the explicit S^3 homotopy only; does not prove the hybrid tie, translation-correction, or global C1 arguments."
    }))


if __name__ == "__main__":
    run()
