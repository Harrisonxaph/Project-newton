"""M3. Linear drag permits an independent exact check of both solvers."""
import inspect

import numpy as np
from scipy.integrate import solve_ivp
from sklearn.linear_model import LinearRegression

G = 9.81
VX, VY = 12., 16.


def exact(t, k):
    if k == 0:
        return VX*t, VY*t - G*t*t/2
    factor = -np.expm1(-k*t) / k
    return VX*factor, VY*factor + G*(factor-t)/k


def launch(k, method):
    def motion(t, state):
        x, y, vx, vy = state
        return vx, vy, -k*vx, -G-k*vy

    def ground(t, state):
        return state[1]

    ground.direction = -1
    ground.terminal = True
    result = solve_ivp(motion, (0, 5), (0, 0, VX, VY),
                       method=method, events=ground, dense_output=True,
                       rtol=1e-6, atol=1e-9)
    if result.status != 1:
        raise RuntimeError('No landing detected')
    return result


def train():
    times = np.linspace(0, 1, 5)
    features = np.column_stack((times, times**2))
    heights = exact(times, 0)[1]
    return LinearRegression(fit_intercept=False).fit(features, heights)


def check(result, k):
    times = np.linspace(0, 2, 101)
    xy = result.sol(times)[:2]
    errors = np.linalg.norm(xy - np.array(exact(times, k)), axis=0)
    return float(errors.max())


def replay(k, method):
    result = launch(k, method)
    end = float(result.t[-1])
    times = np.append(np.arange(0, end, .05), end)
    state = result.sol(times)
    return dict(method=method, height=float(result.sol(2.)[1]),
                calls=result.nfev, error=check(result, k),
                path=np.column_stack((times, state.T)).tolist())


def lesson():
    model = train()
    cases = []
    for k in (0., .2, .5):
        cases.append(dict(k=k, height=float(exact(2., k)[1]),
                          runs=[replay(k, m) for m in ('RK45', 'DOP853')]))
    return dict(cases=cases, coef=model.coef_.tolist(),
                prediction=float(model.predict([[2., 4.]])[0]),
                code=[inspect.getsource(f) for f in (launch, exact, check, train)])
