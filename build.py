"""Generate offline lesson traces with the precise Python used for each step."""
import inspect
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from sklearn.linear_model import LinearRegression

ROOT = Path(__file__).parent


def simulate(g):
    # State is distance downwards and downward speed, starting at rest.
    def motion(t, state):
        return [state[1], g]

    return solve_ivp(motion, (0, 3), [0, 0], dense_output=True).sol


def sample(solution):
    times = np.linspace(0, 2, 5)
    distances = solution(times)[0]
    return times, distances


def feature(times, power):
    return np.power(times, power).reshape(-1, 1)


def fit(inputs, distances):
    return LinearRegression().fit(inputs, distances)


def evaluate(model, power, solution):
    seconds = np.linspace(0, 3, 61)
    prediction = model.predict(feature(seconds, power))
    truth = solution(seconds)[0]
    error = abs(prediction[-1] - truth[-1])
    return dict(pred=prediction.tolist(), truth=truth.tolist(), error=float(error))


def run(g):
    solution = simulate(g)
    times, distances = sample(solution)
    runs = []
    for power in (1, 2):
        inputs = feature(times, power)
        model = fit(inputs, distances)
        runs.append(dict(x=inputs.ravel().tolist(), slope=float(model.coef_[0]),
                         bias=float(model.intercept_), **evaluate(model, power, solution)))
    return dict(times=times.tolist(), distances=distances.tolist(), runs=runs)


if __name__ == '__main__':
    data = dict(worlds=[run(9.81), run(1.62)],
                code=[inspect.getsource(f) for f in (simulate, sample, feature, fit, evaluate)])
    page = (ROOT / 'lesson.html').read_text(encoding='utf8')
    (ROOT / 'Newton.html').write_text(page.replace('/*DATA*/', json.dumps(data, allow_nan=False)), encoding='utf8')

    from vector_lab import lesson
    lab = lesson(simulate(9.81), sample)
    template = (ROOT / 'vector.html').read_text(encoding='utf8')
    payload = json.dumps(lab, allow_nan=False).replace('<', r'\u003c')
    (ROOT / 'Newton-02.html').write_text(template.replace('/*DATA*/', payload), encoding='utf8')

    import flight
    template = (ROOT / 'flight.html').read_text(encoding='utf8')
    payload = json.dumps(flight.lesson(), allow_nan=False).replace('<', r'\u003c')
    (ROOT / 'Newton-03.html').write_text(template.replace('/*DATA*/', payload), encoding='utf8')

    import learning
    template = (ROOT / 'learning.html').read_text(encoding='utf8')
    lab = learning.lesson(simulate(9.81), sample)
    payload = json.dumps(lab, allow_nan=False).replace('<', r'\u003c')
    (ROOT / 'Newton-04.html').write_text(template.replace('/*DATA*/', payload), encoding='utf8')

    import discovery
    template = (ROOT / 'discovery.html').read_text(encoding='utf8')
    payload = json.dumps(discovery.lesson(simulate, sample), allow_nan=False)
    (ROOT / 'Newton-05.html').write_text(template.replace('/*DATA*/', payload.replace('<', r'\u003c')), encoding='utf8')

    import orbit
    template = (ROOT / 'orbit.html').read_text(encoding='utf8')
    payload = json.dumps(orbit.lesson(), allow_nan=False)
    (ROOT / 'Newton-06.html').write_text(template.replace('/*DATA*/', payload.replace('<', r'\u003c')), encoding='utf8')
