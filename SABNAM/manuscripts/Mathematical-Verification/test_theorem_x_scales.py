import json
import math
import random


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def norm(a):
    return math.sqrt(dot(a, a))


def cross(a, b):
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def matvec(A, x):
    return [dot(row, x) for row in A]


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def transpose(A):
    return [[A[j][i] for j in range(3)] for i in range(3)]


def rotation(ax, ay, az):
    cx, sx = math.cos(ax), math.sin(ax)
    cy, sy = math.cos(ay), math.sin(ay)
    cz, sz = math.cos(az), math.sin(az)
    Rx = [[1, 0, 0], [0, cx, -sx], [0, sx, cx]]
    Ry = [[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]
    Rz = [[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]
    return matmul(matmul(Rz, Ry), Rx)


def support_minima(q):
    x, y, z = q
    A = math.hypot(x, y)
    B = math.hypot(y, z)
    return -0.5 * y - A, 0.5 * y - B


def maxdiff(a, b):
    return max(abs(x - y) for x, y in zip(a, b))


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
        checks += 1

        p = [rng.uniform(-10.0, 10.0) for _ in range(3)]
        h = rng.uniform(-2.0, 2.0)
        scaled_height = dot(q, [r * x for x in p]) + r * h
        expected_height = r * (dot(q, p) + h)
        err = abs(scaled_height - expected_height)
        max_error = max(max_error, err)
        assert err <= 2e-12 * max(1.0, abs(expected_height))
        checks += 1

        omega = [rng.uniform(-3.0, 3.0) for _ in range(3)]
        Rb = [rng.uniform(-2.0, 2.0) for _ in range(3)]
        point_scaled = [-x for x in cross(omega, [r * x for x in Rb])]
        point_expected = [r * x for x in [-v for v in cross(omega, Rb)]]
        err = maxdiff(point_scaled, point_expected)
        max_error = max(max_error, err)
        assert err <= 2e-12 * max(1.0, norm(point_expected))
        checks += 1

        d = [rng.uniform(-1.0, 1.0) for _ in range(3)]
        segment_scaled = norm(cross(omega, [r * x for x in d]))
        segment_expected = r * norm(cross(omega, d))
        err = abs(segment_scaled - segment_expected)
        max_error = max(max_error, err)
        assert err <= 2e-12 * max(1.0, segment_expected)
        checks += 1

    for _ in range(1000):
        Q = rotation(*(rng.uniform(-math.pi, math.pi) for _ in range(3)))
        R = rotation(*(rng.uniform(-math.pi, math.pi) for _ in range(3)))
        n = [rng.uniform(-1.0, 1.0) for _ in range(3)]
        p = [rng.uniform(-5.0, 5.0) for _ in range(3)]
        a = [rng.uniform(-5.0, 5.0) for _ in range(3)]
        omega = [rng.uniform(-3.0, 3.0) for _ in range(3)]
        rb = [rng.uniform(-2.0, 2.0) for _ in range(3)]
        d = [rng.uniform(-1.0, 1.0) for _ in range(3)]

        n_prime = matvec(Q, n)
        p_prime = [x + y for x, y in zip(matvec(Q, p), a)]
        omega_prime = matvec(Q, omega)
        rb_prime = matvec(Q, rb)

        err = maxdiff(matvec(Q, cross(omega, rb)), cross(omega_prime, rb_prime))
        max_error = max(max_error, err)
        assert err < 2e-12

        h = rng.uniform(-2.0, 2.0)
        c_prime = dot(n, p) + h + dot(n_prime, a)
        transformed_height = dot(n_prime, p_prime) + h
        err = abs(transformed_height - c_prime)
        max_error = max(max_error, err)
        assert err < 2e-12 * max(1.0, abs(c_prime))

        R_prime = matmul(Q, R)
        q = matvec(transpose(R), n)
        q_prime = matvec(transpose(R_prime), n_prime)
        err = maxdiff(q, q_prime)
        max_error = max(max_error, err)
        assert err < 2e-12

        err = maxdiff(
            cross(omega_prime, matvec(Q, d)),
            matvec(Q, cross(omega, d)),
        )
        max_error = max(max_error, err)
        assert err < 2e-12
        checks += 4

    print(json.dumps({
        "suite": "X scale and frame covariance",
        "checks": checks,
        "radius_range": [1e-6, 1e6],
        "max_absolute_error": max_error,
        "status": "PASS",
        "scope": "numerical regression only; not a proof",
    }, sort_keys=True))


if __name__ == "__main__":
    run()
