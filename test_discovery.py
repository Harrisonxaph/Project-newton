import unittest

import numpy as np

from build import sample, simulate
from discovery import candidates, lesson


class Discovery(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = lesson(simulate, sample)['cases']

    def test_grammar(self):
        for limit, count in [(2, 5), (3, 9)]:
            products = list(candidates(limit))
            self.assertEqual(len(set(products)), count)
            self.assertEqual(len(products), count)
            self.assertTrue(all(p.as_poly().total_degree() <= limit for p in products))

    def test_training_split_and_scores(self):
        for case in self.cases:
            t, g, d = np.array(case['training']).T
            self.assertEqual(len(t), 5*case['count'])
            self.assertEqual(max(t), 2)
            self.assertNotIn(1.62, g)
            np.testing.assert_allclose(d, g*t*t/2)
            for name, coefficient, score in case['rows']:
                powers = {'t': (1, 0), 'g': (0, 1), 't**2': (2, 0),
                          'g*t': (1, 1), 'g**2': (0, 2), 't**3': (3, 0),
                          'g*t**2': (2, 1), 'g**2*t': (1, 2), 'g**3': (0, 3)}
                a, b = powers[name]
                x = t**a*g**b
                c = np.linalg.lstsq(x[:, None], d, rcond=None)[0][0]
                self.assertAlmostEqual(c, coefficient)
                self.assertAlmostEqual(np.linalg.norm(x*c-d)/np.sqrt(len(t)), score)

    def test_tie_and_restricted_search(self):
        winners = [case['rows'][case['index']][0] for case in self.cases]
        self.assertEqual(winners, ['t**2', 't**2', 'g*t', 'g*t**2'])
        tied = [e for e, _, score in self.cases[1]['rows'] if score < 1e-10]
        self.assertEqual(tied, ['t**2', 'g*t**2'])

    def test_moon_transfer(self):
        for case, expected in zip(self.cases, [44.145, 44.145, 4.05, 7.29]):
            moon = case['tests'][2]
            self.assertAlmostEqual(moon['found'][-1], expected)
            self.assertAlmostEqual(moon['truth'][-1], 7.29)
            self.assertAlmostEqual(moon['supplied'][-1], 44.145 if case['count']==1 else 30.42)
        for test in self.cases[-1]['tests']:
            np.testing.assert_allclose(test['found'], test['truth'], atol=1e-10)

    def test_only_training_worlds_sampled(self):
        from unittest.mock import Mock
        sampler = Mock(wraps=sample)
        lesson(simulate, sampler)
        self.assertEqual(sampler.call_count, 2)
        gravity = [2*call.args[0](1.)[0] for call in sampler.call_args_list]
        np.testing.assert_allclose(gravity, [9.81, 3.71])
