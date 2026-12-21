import unittest

import numpy as np

from build import sample, simulate
from vector_lab import BATCHES, estimate, lesson, loop, vector


class VectorLesson(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lab = lesson(simulate(9.81), sample)

    def test_exact_features_and_unchanged_inputs(self):
        for size in BATCHES:
            times = np.linspace(0, 2, size)
            original = times.copy()
            for method in (loop, vector):
                output = method(times)
                np.testing.assert_array_equal(times, original)
                np.testing.assert_array_equal(output, original * original)
                self.assertEqual(output.dtype, times.dtype)
                self.assertFalse(np.shares_memory(output, times))

    def test_saved_timings(self):
        trace = self.lab['trace']
        for field in ('cpu', 'arch', 'system', 'python', 'numpy'):
            self.assertTrue(trace[field])
        self.assertEqual([b['size'] for b in trace['batches']], list(BATCHES))
        for batch in trace['batches']:
            self.assertEqual(batch['calls'], BATCHES[batch['size']])
            for method in ('loop', 'vector'):
                values = batch['samples'][method]
                self.assertEqual(len(values), 6)
                self.assertTrue(all(np.isfinite(v) and v > 0 for v in values))
                self.assertEqual(np.median(values), batch['median'][method])

    def test_clean_holdout_and_analytic_fit(self):
        self.assertAlmostEqual(self.lab['target'], 44.145)
        expected = [[0]*5, [.5]*5, [0, 0, 0, 0, .5], [.5, 0, 0, 0, 0]]
        self.assertEqual(len(self.lab['cases']), len(expected))
        for case, offsets in zip(self.lab['cases'], expected):
            t = np.array([r['seconds'] for r in case['rows']])
            np.testing.assert_array_equal(t, [0, .5, 1, 1.5, 2])
            x = t**2
            y = 4.905*x + offsets
            np.testing.assert_allclose([r['reading'] for r in case['rows']], y)
            self.assertAlmostEqual(case['mae'], np.mean(np.abs(offsets)))
            slope = np.sum((x-x.mean())*(y-y.mean())) / np.sum((x-x.mean())**2)
            predicted = y.mean() + slope*(9-x.mean())
            self.assertAlmostEqual(case['slope'], slope)
            self.assertAlmostEqual(case['prediction'], predicted)
            self.assertAlmostEqual(case['error'], abs(predicted-44.145))

    def test_target_cannot_change_fit(self):
        import pandas as pd
        frame = pd.DataFrame(self.lab['cases'][2]['rows'])
        a, b = estimate(frame, 0), estimate(frame, 100)
        for key in ('slope', 'bias', 'prediction'):
            self.assertEqual(a[key], b[key])
        self.assertNotEqual(a['error'], b['error'])

    def test_stale_benchmark_rejected(self):
        from unittest.mock import patch
        with patch('vector_lab.timed_source', return_value=['different code']):
            with self.assertRaisesRegex(ValueError, 'remeasure'):
                lesson(simulate(9.81), sample)
