#!/usr/bin/env python3
"""Arithmetic smoke test for the Z2 parity label used in Theorem IV.

This verifies only elementary Z2 identities. It does not test path-space
connectedness, the genericity gates, or completeness of the component proof.
"""
import json


def run():
    cases = 0
    for a in (0, 1):
        for b in (0, 1):
            assert (a + b) % 2 == (b + a) % 2
            assert (a + b) % 2 in (0, 1)
            assert (a + a) % 2 == 0
            assert (a + 0) % 2 == a
            cases += 1
    print(json.dumps({
        "suite": "IV Z2 arithmetic smoke test",
        "cases": cases,
        "status": "PASS",
        "scope_warning": "Checks Z2 arithmetic only; it is not a test or proof of the hybrid path-space component classification."
    }))


if __name__ == "__main__":
    run()
