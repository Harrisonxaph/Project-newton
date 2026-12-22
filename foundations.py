"""Save traces from the same function learners read in lesson 00."""
import inspect

import numpy as np


def prepare(last):
    readings = [1, 2, last]
    kept = []
    for value in readings:
        if value > 0:
            kept.append(value)
    return np.square(kept)


def examples():
    return dict(source=inspect.getsource(prepare),
                cases=[dict(last=n, result=prepare(n).tolist()) for n in (3, 4, -1)])
