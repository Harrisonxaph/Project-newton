"""Small exhaustive symbolic regression over products of t and g."""
import inspect
from itertools import combinations_with_replacement

import numpy as np
import sympy as sp

t, g = sp.symbols('t g')


def candidates(limit):
    for size in range(1, limit + 1):
        for factors in combinations_with_replacement((t, g), size):
            yield sp.prod(factors)


def fit(expr, times, gravity, distances):
    evaluate = sp.lambdify((t, g), expr, 'numpy')
    x = evaluate(times, gravity)
    coefficient = (x @ distances) / (x @ x)
    residual = coefficient * x - distances
    rmse = np.sqrt(np.mean(residual**2))
    return float(coefficient), float(rmse)


def search(training, limit):
    rows = []
    for expr in candidates(limit):
        c, error = fit(expr, *training)
        rows.append((expr, c, error))
    best = min(row[2] for row in rows)
    winner = next(row for row in rows if row[2] <= best + 1e-10)
    return rows, winner


def lesson(simulate, sample):
    worlds = [('Earth', 9.81), ('Mars', 3.71), ('Moon', 1.62)]
    observations = []
    solutions = [simulate(gravity) for _, gravity in worlds]
    for (_, gravity), solution in zip(worlds[:2], solutions[:2]):
        times, distances = sample(solution)
        observations.append((times, np.full_like(times, gravity), distances))
    seconds = np.linspace(0, 3, 61)
    cases = []
    for count in (1, 2):
        training = tuple(np.concatenate(cols) for cols in zip(*observations[:count]))
        supplied = fit(t**2, *training)
        for limit in (2, 3):
            rows, winner = search(training, limit)
            expr, coefficient, _ = winner
            model = sp.lambdify((t, g), coefficient * expr, 'numpy')
            feature = sp.lambdify((t, g), expr, 'numpy')(*training[:2])
            tests = []
            for (name, gravity), solution in zip(worlds, solutions):
                tests.append(dict(name=name, gravity=gravity,
                                  truth=solution(seconds)[0].tolist(),
                                  supplied=(supplied[0]*seconds**2).tolist(),
                                  found=model(seconds, gravity).tolist()))
            cases.append(dict(count=count, limit=limit, tests=tests,
                              feature=feature.tolist(), supplied=supplied, index=rows.index(winner),
                              rows=[[str(e), c, err] for e, c, err in rows],
                              training=np.column_stack(training).tolist()))
    return dict(cases=cases, code=[inspect.getsource(f) for f in (candidates, fit, search)])
