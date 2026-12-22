import sys
import unittest

from beginner import EXAMPLES, LESSONS, record


class FirstSteps(unittest.TestCase):
    def test_saved_steps(self):
        expected = ['12', '[4 9]', '([4, 9], array([4, 9]))', '7.0', '2.9', '17', '11.0']
        self.assertEqual(len(EXAMPLES), len(expected))
        self.assertEqual(len(LESSONS), len(expected))
        old = sys.gettrace()
        for fn, result in zip(EXAMPLES, expected):
            with self.subTest(fn=fn.__name__):
                replay = record(fn)
                self.assertIs(sys.gettrace(), old)
                indices = [line for line, _ in replay['frames']]
                self.assertEqual(indices.count(0), 1)
                self.assertEqual(set(indices), set(range(len(replay['lines']))))
                for code, note in replay['lines']:
                    self.assertTrue(code and note)
                for index, state in replay['frames']:
                    self.assertIn(index, range(len(replay['lines'])))
                    self.assertTrue(state)
                self.assertEqual(replay['frames'][-1][1], 'Returned '+result)

    def test_loop_iterations(self):
        frames = record(EXAMPLES[2])['frames']
        self.assertEqual(sum(i == 5 for i, _ in frames), 2)
        self.assertTrue(any('result = [4]' in state for _, state in frames))
        self.assertTrue(any('result = [4, 9]' in state for _, state in frames))
