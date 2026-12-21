"""Circular two-body benchmarks in kilometres and seconds."""
import inspect

import numpy as np
from sklearn.linear_model import LinearRegression

EARTH = 398600.4418
MARS = 42828.375214
RADIUS = 10000.


def period(r, mu):
    return 2*np.pi*np.sqrt(r**3/mu)


def acceleration(p, mu):
    return -mu*p/np.linalg.norm(p)**3


def advance(p, v, mu, dt, method):
    a = acceleration(p, mu)
    if method == 'Euler':
        return p + dt*v, v + dt*a
    if method != 'Verlet':
        raise ValueError(method)
    q = p + dt*v + 0.5*dt**2*a
    return q, v + 0.5*dt*(a + acceleration(q, mu))


def diagnostics(p, v, mu):
    energy = v @ v / 2 - mu/np.linalg.norm(p)
    angular = p[0]*v[1] - p[1]*v[0]
    return float(energy), float(angular)


def integrate(mu, steps, method):
    dt = period(RADIUS, mu)/steps
    p = np.array([RADIUS, 0.])
    v = np.array([0., np.sqrt(mu/RADIUS)])
    rows = []
    for i in range(steps+1):
        angle = 2*np.pi*i/steps
        reference = RADIUS*np.array([np.cos(angle), np.sin(angle)])
        error = np.linalg.norm(p-reference)
        rows.append([*p, *v, *diagnostics(p, v, mu), error])
        if i < steps:
            p, v = advance(p, v, mu, dt, method)
    return rows


def train():
    radii = np.array([7000., 8000., 9000.])
    x = (radii**1.5).reshape(-1, 1)
    target = period(radii, EARTH)
    return LinearRegression(fit_intercept=False).fit(x, target)


def lesson():
    model = train()
    worlds = []
    for name, mu in [('Earth', EARTH), ('Mars', MARS)]:
        worlds.append(dict(name=name, mu=mu, period=period(RADIUS, mu),
                           runs=[dict(steps=n, method=m, path=integrate(mu, n, m))
                                 for n in (32, 128, 512) for m in ('Euler', 'Verlet')]))
    return dict(worlds=worlds, radius=RADIUS, coef=model.coef_[0],
                prediction=model.predict([[RADIUS**1.5]])[0],
                code=[inspect.getsource(f) for f in
                      (period, acceleration, advance, diagnostics, train)])
