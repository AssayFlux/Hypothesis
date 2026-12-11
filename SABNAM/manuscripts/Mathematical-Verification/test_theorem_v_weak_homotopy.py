#!/usr/bin/env python3
"""Bookkeeping smoke test for standard homotopy groups used in Theorem V.

The values below are standard mathematical inputs, not derived by this script.
This does not verify the Serre-fibration property or the naturality argument.
"""
import json


def run():
    facts = {
        "pi2_SO3": 0,
        "pi3_SO3": "Z",
        "pi1_loop_SO3": 0,
        "pi2_loop_SO3": "Z",
    }
    assert facts["pi1_loop_SO3"] == facts["pi2_SO3"]
    assert facts["pi2_loop_SO3"] == facts["pi3_SO3"]
    print(json.dumps({
        "suite": "V standard homotopy-group bookkeeping",
        "facts": len(facts),
        "status": "PASS",
        "scope_warning": "Checks consistency of hard-coded standard homotopy-group inputs only; does not verify the endpoint Serre fibration or weak-equivalence proof."
    }))


if __name__ == "__main__":
    run()
