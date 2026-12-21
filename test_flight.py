import unittest

import numpy as np

from flight import exact, lesson, train


class Flight(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = lesson()

    def test_vacuum(self):
        for run in self.data['cases'][0]['runs']:
            t, x, y, vx, vy = run['path'][-1]
            np.testing.assert_allclose([t, x, y, vx, vy],
                                       [32/9.81, 384/9.81, 0, 12, -16], atol=1e-10)

    def test_flight_states_and_ground_event(self):
        for case in self.data['cases']:
            k = case['k']
            for run in case['runs']:
                t, x, y, vx, vy = np.array(run['path']).T
                self.assertTrue(np.all(np.diff(t) > 0))
                self.assertGreater(t[-1], 2)
                self.assertTrue(np.all(y[1:-1] > 0))
                self.assertAlmostEqual(y[-1], 0)
                self.assertLess(vy[-1], 0)
                np.testing.assert_allclose([x, y], exact(t, k), atol=3e-5, rtol=0)
                np.testing.assert_allclose(vx, 12*np.exp(-k*t), atol=2e-5)
                np.testing.assert_allclose(vy, 16-9.81*t-k*y, atol=1e-9)
                self.assertLess(run['error'], 1e-4)
                self.assertGreater(run['calls'], 0)

    def test_drag_dissipates_energy(self):
        ranges = []
        for case in self.data['cases']:
            _, x, y, vx, vy = np.array(case['runs'][0]['path']).T
            energy = (vx**2+vy**2)/2 + 9.81*y
            if case['k']:
                self.assertTrue(np.all(np.diff(energy) < 0))
            else:
                np.testing.assert_allclose(energy, 200)
            ranges.append(x[-1])
        self.assertTrue(np.all(np.diff(ranges) < 0))

    def test_frozen_model(self):
        np.testing.assert_allclose(train().coef_, [16, -4.905])
        self.assertAlmostEqual(self.data['prediction'], 12.38)
        np.testing.assert_allclose([c['height'] for c in self.data['cases']],
                                   [12.38, 9.128405, 5.792269], atol=1e-6)

    def test_same_time_height_comparison(self):
        for case in self.data['cases']:
            for run in case['runs']:
                t, _, height, _, _ = run['path'][40]
                self.assertEqual(t, 2.)
                self.assertAlmostEqual(height, run['height'])
                self.assertLessEqual(abs(height-case['height']), run['error']+1e-12)
