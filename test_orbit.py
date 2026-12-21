import unittest

import numpy as np

from orbit import lesson, period, train, RADIUS, EARTH, MARS


class Orbit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = lesson()

    def test_exact_and_frozen(self):
        self.assertAlmostEqual(period(RADIUS, EARTH), 9952.01405049)
        self.assertAlmostEqual(period(RADIUS, MARS), 30360.85998252)
        self.assertAlmostEqual(train().coef_[0], 2*np.pi/np.sqrt(EARTH))
        self.assertAlmostEqual(self.data['prediction'], period(RADIUS, EARTH))
        self.assertGreater(period(RADIUS, MARS)-self.data['prediction'], 20000)

    def test_trace_and_constraints(self):
        for world in self.data['worlds']:
            mu = world['mu']
            for run in world['runs']:
                n = run['steps']
                self.assertEqual(len(run['path']), n+1)
                x, y, vx, vy, energy, angular, miss = np.array(run['path']).T
                np.testing.assert_allclose([x[0], y[0], vx[0], vy[0]],
                                           [RADIUS, 0, 0, np.sqrt(mu/RADIUS)])
                theta = np.linspace(0, 2*np.pi, n+1)
                np.testing.assert_allclose(miss, np.hypot(x-RADIUS*np.cos(theta),
                                           y-RADIUS*np.sin(theta)), atol=1e-8)
                np.testing.assert_allclose(energy, (vx**2+vy**2)/2-mu/np.hypot(x, y))
                np.testing.assert_allclose(angular, x*vy-y*vx)
                if run['method'] == 'Verlet':
                    np.testing.assert_allclose(angular, angular[0], rtol=1e-12)
                    self.assertLess(max(abs(energy/energy[0]-1)), .001)
                else:
                    self.assertGreater(np.hypot(x[1], y[1]), RADIUS)
                    self.assertGreater(energy[-1], energy[0])

    def test_convergence_and_similarity(self):
        earth, mars = self.data['worlds']
        for left, right in zip(earth['runs'], mars['runs']):
            np.testing.assert_allclose(np.array(left['path'])[:, :2],
                                       np.array(right['path'])[:, :2], atol=1e-8)
        for method in ('Euler', 'Verlet'):
            errors = [r['path'][-1][-1] for r in earth['runs'] if r['method']==method]
            self.assertTrue(np.all(np.diff(errors)<0))
            if method == 'Verlet':
                self.assertAlmostEqual(errors[1]/errors[2], 16, delta=.1)
