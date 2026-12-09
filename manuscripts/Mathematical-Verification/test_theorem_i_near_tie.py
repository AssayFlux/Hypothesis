#!/usr/bin/env python3
"""Deterministic regression checks for Theorem I's support-margin bound."""
import json
import math
import random


def unit(v):
    n = math.sqrt(sum(x * x for x in v))
    if n == 0:
        raise ValueError("zero vector")
    return tuple(x / n for x in v)


def support_gap(q, radius=1.0):
    x, y, z = q
    A = math.hypot(x, y)
    B = math.hypot(y, z)
    return radius * (B - A - y)


def main():
    rng = random.Random(20261209)
    max_ratio = 0.0
    max_excess = 0.0
    pair_count = 20000
    for _ in range(pair_count):
        q = unit(tuple(rng.uniform(-1, 1) for _ in range(3)))
        qp = unit(tuple(rng.uniform(-1, 1) for _ in range(3)))
        radius = rng.choice((0.5, 1.0, 2.5))
        distance = math.dist(q, qp)
        lhs = abs(support_gap(q, radius) - support_gap(qp, radius))
        bound = 3.0 * radius * distance
        max_excess = max(max_excess, lhs - bound)
        if distance:
            max_ratio = max(max_ratio, lhs / (radius * distance))
        assert lhs <= bound + 1e-12, (q, qp, lhs, bound)

    stability_rng = random.Random(20261210)
    stability_checks = 0
    for _ in range(20000):
        q = unit(tuple(stability_rng.uniform(-1, 1) for _ in range(3)))
        direction = unit(tuple(stability_rng.uniform(-1, 1) for _ in range(3)))
        step = stability_rng.uniform(0.0, 0.05)
        qp = unit(tuple(q[i] + step * direction[i] for i in range(3)))
        chord = math.dist(q, qp)
        initial = support_gap(q)
        if abs(initial) > 3.0 * chord + 1e-12:
            stability_checks += 1
            assert initial * support_gap(qp) > 0.0, (q, qp, initial, support_gap(qp))

    zero_A_gap = support_gap((0.0, 0.0, 1.0))
    zero_B_gap = support_gap((1.0, 0.0, 0.0))
    assert zero_A_gap > 0.0 and zero_B_gap < 0.0

    result = {
        "status": "PASS",
        "seed": 20261209,
        "random_pairs": pair_count,
        "max_lipschitz_ratio": max_ratio,
        "max_bound_excess": max_excess,
        "branch_stability_checks": stability_checks,
        "branch_sign_failures": 0,
        "zero_projection_gaps": {"A_zero": zero_A_gap, "B_zero": zero_B_gap},
        "bound": "|Delta_r(q)-Delta_r(q')| <= 3 r ||q-q'||_2",
        "scope_warning": "Finite regression checks only; the global Lipschitz estimate is proved analytically in Theorem I."
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
