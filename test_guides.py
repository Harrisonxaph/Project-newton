import unittest

import numpy as np
import pandas as pd

from guides import exercises


class GuidedPractice(unittest.TestCase):
    def test_examples(self):
        # Independent implementations of the six transfer questions.
        expected = [36, pd.Series([-3, 1, 2]).abs().mean(), -12.81, .7,
                    np.linalg.lstsq([[2.], [4.]], [3., 6.], rcond=None)[0][0], 3]
        self.assertEqual(len(exercises()), len(expected))
        for task, result in zip(exercises(), expected):
            self.assertAlmostEqual(task['answer'], result)
            self.assertEqual(len(task['steps']), 3)
            self.assertEqual(len(set(task['options'])), 3)

    def test_code_choices(self):
        correct = ['t ** 2', 'abs().mean()', '- k * vy', 'w - rate * grad',
                   '(x @ x)', '(mu / r) ** 0.5']
        for task, expression in zip(exercises(), correct):
            self.assertEqual(task['options'][task['right']], expression)
            self.assertIn('____', task['code'])
