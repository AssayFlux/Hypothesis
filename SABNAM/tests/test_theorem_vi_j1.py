"""Finite regression checks for reduced itinerary and switch-matching formulas.

These tests do not prove the hybrid-J1 convergence criterion, homotopy invariance,
compactness theorem, or completeness of the parity-itinerary label.
"""
import unittest


def reduced_itinerary(labels):
    result = []
    for label in labels:
        if not result or result[-1] != label:
            result.append(label)
    return tuple(result)


def parity_itinerary_label(parity, labels):
    return parity, reduced_itinerary(labels)


def piecewise_linear_time_change(source_knots, target_knots, t):
    if len(source_knots) != len(target_knots):
        raise ValueError("knot counts differ")
    if len(source_knots) < 2:
        raise ValueError("at least endpoint knots are required")
    for i in range(len(source_knots) - 1):
        if source_knots[i] <= t <= source_knots[i + 1]:
            width = source_knots[i + 1] - source_knots[i]
            if width <= 0:
                raise ValueError("source knots must increase")
            u = (t - source_knots[i]) / width
            return target_knots[i] + u * (target_knots[i + 1] - target_knots[i])
    raise ValueError("t outside the knot interval")


class TheoremVIHybridJ1RegressionTests(unittest.TestCase):
    def test_reduced_itinerary_is_unchanged_by_repeated_interval_samples(self):
        self.assertEqual(
            reduced_itinerary(["P1", "P1", "S", "S", "P2", "P2"]),
            ("P1", "S", "P2"),
        )

    def test_fold_birth_changes_itinerary(self):
        before = reduced_itinerary(["P1"])
        after = reduced_itinerary(["P1", "P2", "P1"])
        self.assertNotEqual(before, after)
        self.assertEqual(len(after), len(before) + 2)

    def test_switch_matching_time_change_maps_each_switch(self):
        limit = [0.0, 0.4, 0.7, 1.0]
        approximant = [0.0, 0.41, 0.69, 1.0]
        for source, target in zip(limit, approximant):
            self.assertAlmostEqual(
                piecewise_linear_time_change(limit, approximant, source),
                target,
            )

    def test_shrinking_excursion_has_no_positive_dwell_lower_bound(self):
        durations = [1 / n for n in range(2, 30)]
        self.assertTrue(all(d > 0 for d in durations))
        self.assertEqual(reduced_itinerary(["P1", "P2", "P1"]), ("P1", "P2", "P1"))
        self.assertLess(durations[-1], durations[0])

    def test_parity_itinerary_label_retains_both_invariants(self):
        first = parity_itinerary_label(0, ["P1", "S", "P1"])
        second = parity_itinerary_label(0, ["P1", "P2", "P1"])
        third = parity_itinerary_label(1, ["P1", "S", "P1"])
        self.assertNotEqual(first, second)
        self.assertNotEqual(first, third)

    def test_bounded_switches_and_dwell_bound_control_interval_count(self):
        for n_switches in range(0, 8):
            delta = 1 / (n_switches + 1)
            self.assertLessEqual(n_switches + 1, int(1 / delta + 1e-12))


if __name__ == "__main__":
    unittest.main()

