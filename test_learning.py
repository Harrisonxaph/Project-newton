import unittest

import numpy as np

from build import sample, simulate
from learning import lesson


class Learning(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lab = lesson(simulate(9.81), sample)

    def test_split_and_replay(self):
        self.assertEqual(self.lab['times'], [0, .5, 1, 1.5, 2])
        self.assertAlmostEqual(self.lab['holdout'], 44.145)
        self.assertEqual(self.lab, lesson(simulate(9.81), sample))

    def test_matched_weights(self):
        runs = self.lab['runs']
        self.assertEqual([r['seed'] for r in runs], [7, 19, 42])
        self.assertEqual(len({r['baseline'][0]['w'] for r in runs}), 3)
        for run in runs:
            self.assertEqual(run['baseline'][0], run['optimiser'][0])
            self.assertNotEqual(run['baseline'][1]['after'], run['optimiser'][1]['after'])
            for key in ('loss', 'activation', 'optimiser'):
                self.assertEqual(run[key][0]['w'], run['baseline'][0]['w'])

    def test_all_steps_against_closed_form_derivatives(self):
        x = np.linspace(0, 1, 5)**2
        y = .981*x
        for run in self.lab['runs']:
            for key in ('baseline', 'loss', 'activation', 'optimiser'):
                w = run['baseline'][0]['w']
                velocity = 0.
                self.assertEqual(len(run[key]), 30)
                for s in run[key]:
                    self.assertAlmostEqual(w, s['w'])
                    p = np.tanh(w*x) if key == 'activation' else w*x
                    r = p-y
                    loss = np.abs(r) if key == 'loss' else r**2
                    derivative = np.sign(r) if key == 'loss' else 2*r
                    grad = np.mean(derivative*x*(1-p*p if key == 'activation' else 1))
                    self.assertAlmostEqual(s['loss'], loss.mean())
                    self.assertAlmostEqual(s['grad'], grad)
                    velocity = grad + (.8*velocity if key == 'optimiser' else 0)
                    w -= .3*velocity
                    self.assertAlmostEqual(w, s['after'])
                    updated = (np.tanh(w*x) if key == 'activation' else w*x) - y
                    check = np.abs(updated) if key == 'loss' else updated**2
                    self.assertAlmostEqual(s['new_loss'], check.mean())

    def test_extrapolation(self):
        for run in self.lab['runs']:
            self.assertLess(abs(45*run['baseline'][-1]['after']-44.145), .2)
            self.assertLess(20*np.tanh(2.25*run['activation'][-1]['after']), 20)
