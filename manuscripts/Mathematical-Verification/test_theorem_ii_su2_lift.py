#!/usr/bin/env python3
"""Reference RK4 integration of the Theorem II body-angular-velocity path lift."""
import json
import math


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def norm(a):
    return math.sqrt(dot(a, a))


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def normalize(a):
    n = norm(a)
    if n == 0:
        raise ValueError("cannot normalize zero vector")
    return tuple(x / n for x in a)


def quaternion_multiply(a, b):
    """Scalar-first quaternion product; Rdot=R hat(omega_body)."""
    aw, av = a[0], a[1:]
    bw, bv = b[0], b[1:]
    c = cross(av, bv)
    return (
        aw * bw - dot(av, bv),
        aw * bv[0] + bw * av[0] + c[0],
        aw * bv[1] + bw * av[1] + c[1],
        aw * bv[2] + bw * av[2] + c[2],
    )


def derivative(state):
    q = normalize(state[:3])
    u = state[3:]
    x, y, z = q
    A = math.hypot(x, y)
    B = math.hypot(y, z)
    if A == 0 or B == 0:
        raise AssertionError("tie path reached a zero projected radius")
    # Theorem II: d = -grad(Delta), and theta' = 2 sqrt(2+y^2).
    d = (x / A, 1.0 + y / A - y / B, -z / B)
    d_tau_d_theta = 1.0 / (2.0 * math.sqrt(2.0 + y * y))
    q_dot = tuple(v * d_tau_d_theta for v in cross(q, d))
    pure_d = (0.0, d[0], d[1], d[2])
    u_dot = tuple(
        0.5 * d_tau_d_theta * v
        for v in quaternion_multiply(u, pure_d)
    )
    return q_dot + u_dot


def integrate(steps=4096):
    q0 = (1.0 / math.sqrt(2.0), 0.0, 1.0 / math.sqrt(2.0))
    # R0 = Ry(-pi/4), scalar-first quaternion.
    u0 = (math.cos(-math.pi / 8.0), 0.0, math.sin(-math.pi / 8.0), 0.0)
    state = q0 + u0
    h = 4.0 * math.pi / steps
    max_tie_residual = 0.0

    for i in range(steps):
        k1 = derivative(state)
        k2 = derivative(tuple(a + h * b / 2.0 for a, b in zip(state, k1)))
        k3 = derivative(tuple(a + h * b / 2.0 for a, b in zip(state, k2)))
        k4 = derivative(tuple(a + h * b for a, b in zip(state, k3)))
        state = tuple(
            a + h * (b + 2.0 * c + 2.0 * d + e) / 6.0
            for a, b, c, d, e in zip(state, k1, k2, k3, k4)
        )
        q = normalize(state[:3])
        u = normalize(state[3:])
        state = q + u
        x, y, z = q
        A = math.hypot(x, y)
        B = math.hypot(y, z)
        max_tie_residual = max(max_tie_residual, abs(B - A - y))

    q_end, u_end = state[:3], state[3:]
    support_return_error = norm(tuple(a - b for a, b in zip(q_end, q0)))
    negative_lift_error = norm(tuple(a + b for a, b in zip(u_end, u0)))
    positive_lift_distance = norm(tuple(a - b for a, b in zip(u_end, u0)))
    result = {
        "status": "PASS",
        "steps": steps,
        "parameter_interval": "theta in [0,4*pi]",
        "support_return_error": support_return_error,
        "negative_SU2_lift_error": negative_lift_error,
        "distance_to_positive_lift": positive_lift_distance,
        "max_tie_residual": max_tie_residual,
        "tolerance": 1e-9,
        "scope_warning": "Reference numerical lift regression only; not a production rolling integrator or a proof of the holonomy theorem."
    }
    assert support_return_error < 1e-9, result
    assert negative_lift_error < 1e-9, result
    assert positive_lift_distance > 1.9, result
    assert max_tie_residual < 1e-9, result
    return result


if __name__ == "__main__":
    print(json.dumps(integrate(), indent=2, sort_keys=True))
