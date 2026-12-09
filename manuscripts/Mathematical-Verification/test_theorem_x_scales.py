import json
import math
import random


def norm(a):
    return math.sqrt(sum(x * x for x in a))


def cross(a, b):
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def support_minima(q):
    x, y, z = q
    A = math.hypot(x, y)
    B = math.hypot(y, z)
    return -0.5 * y - A, 0.5 * y - B


def run():
    rng = random.Random(20261209)
    checks = 0
    max_error = 0.0

    for _ in range(2000):
        q = [rng.uniform(-1.0, 1.0) for _ in range(3)]
        qn = norm(q)
        if qn < 1e-12:
            continue
        q = [v / qn for v in q]
        m1, m2 = support_minima(q)
        delta = m1 - m2
        r = 10.0 ** rng.uniform(-6.0, 6.0)

        scaled_delta = r * m1 - r * m2
        err = abs(scaled_delta - r * delta)
        max_error = max(max_error, err)
        assert err <= 2e-12 * max(1.0, abs(scaled_delta))
        assert (delta < 0) == (scaled_delta < 0)
        assert (delta > 0) == (scaled_delta > 0)
        assert (delta == 0) == (scaled_delta == 0)
        checks += 1

        omega = [rng.uniform(-3.0, 3.0) for _ in range(3)]
        Rb = [rng.uniform(-2.0, 2.0) for _ in range(3)]
        point_velocity = [-v for v in cross(omega, Rb)]
        scaled_point_velocity = [r * v for v in point_velocity]
        scaled_contact_velocity = [-v for v in cross(omega, [r * x for x in Rb])]
        e = max(abs(a - b) for a, b in zip(scaled_point_velocity, scaled_contact_velocity))
        max_error = max(max_error, e)
        assert e <= 2e-12 * max(1.0, r * norm(point_velocity))
        checks += 1

        d = [rng.uniform(-1.0, 1.0) for _ in range(3)]
        lhs = norm(cross(omega, [r * x for x in d]))
        rhs = r * norm(cross(omega, d))
        e = abs(lhs - rhs)
        max_error = max(max_error, e)
        assert e <= 2e-12 * max(1.0, rhs)
        checks += 1

        p = [rng.uniform(-10.0, 10.0) for _ in range(3)]
        rp = [r * v for v in p]
        recovered = [v / r for v in rp]
        e = max(abs(a - b) for a, b in zip(p, recovered))
        max_error = max(max_error, e)
        assert e <= 2e-12 * max(1.0, norm(p))
        checks += 1

    print(json.dumps({
        "suite": "X scale covariance",
        "checks": checks,
        "radius_range": [1e-6, 1e6],
        "max_absolute_error": max_error,
        "status": "PASS",
        "scope": "numerical regression only; not a proof",
    }, sort_keys=True))


if __name__ == "__main__":
    run()
