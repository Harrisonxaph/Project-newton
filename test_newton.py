import unittest
import numpy as np
from build import run


class Lesson(unittest.TestCase):
    def test_physics(self):
        for g in (9.81, 1.62):
            r = run(g)['runs'][0]
            np.testing.assert_allclose(r['truth'], g * np.linspace(0, 3, 61)**2 / 2, atol=1e-10)

    def test_split_and_features(self):
        d = run(9.81)
        self.assertEqual(d['times'], [0, .5, 1, 1.5, 2])
        a, b = d['runs']
        np.testing.assert_allclose(a['x'], d['times'])
        np.testing.assert_allclose(b['x'], np.square(a['x']))

    def test_fits(self):
        for g in (9.81, 1.62):
            a, b = run(g)['runs']
            self.assertAlmostEqual(b['slope'], g/2)
            self.assertAlmostEqual(b['error'], 0)
            self.assertAlmostEqual(a['error'], 1.75*g)
            self.assertAlmostEqual(b['pred'][-1], 4.5*g)

    def test_replay_and_negative_intercept(self):
        for g in (9.81, 1.62):
            a, b = run(g)['runs']
            times = np.linspace(0, 3, 61)
            np.testing.assert_allclose(a['pred'], g * (times - .25), atol=1e-10)
            np.testing.assert_allclose(b['pred'], g * times**2 / 2, atol=1e-10)
            self.assertLess(a['pred'][0], 0)

    def test_feature_shape(self):
        from build import feature
        for size in (2, 5, 61):
            self.assertEqual(feature(np.arange(size), 2).shape, (size, 1))
