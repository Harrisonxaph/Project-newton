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


def render(source, number, data):
    from guides import exercises
    from beginner import EXAMPLES, LESSONS, record
    template = (ROOT / source).read_text(encoding='utf8')
    payload = json.dumps(data, allow_nan=False).replace('<', r'\u003c')
    script = (ROOT / 'academy.js').read_text().replace('/*LESSON*/', str(number))
    intro = record(EXAMPLES[number])
    intro['lesson'] = LESSONS[number]
    script += '\n' + (ROOT / 'beginner.js').read_text()
    script += '\nconst intro=' + json.dumps(intro).replace('<', r'\u003c') + ';'
    example = json.dumps(exercises()[number], allow_nan=False)
    script += '\n' + (ROOT / 'guide.js').read_text() + '\nconst exercise=' + example + ';'
    template = template.replace('</style>', (ROOT / 'guide.css').read_text() + '</style>')
    nav = """<nav aria-label="Academy" style="display:flex;align-items:center;justify-content:space-between">
<a style="display:block;padding:11px 0;color:#96efd3" href="index.html">← Academy</a>
<small>M10</small><span id="academyStatus" role="status"></span></nav>"""
    html = template.replace('</style>', '</style>\n'+nav, 1)
    html = html.replace('const data=/*DATA*/;', script+'\nconst data='+payload+';')
    html = html.replace('</script>', 'academy.start();teach(intro);\n</script>')
    name = 'Newton.html' if number == 1 else f'Newton-{number:02}.html'
    (ROOT / name).write_text(html, encoding='utf8')
    return name


def worker(lessons):
    import hashlib
    files = ['index.html', 'manifest.webmanifest', 'icon-180.png', 'icon-192.png',
             'icon-512.png', *lessons]
    template = (ROOT / 'worker.js').read_text()
    digest = hashlib.sha256(template.encode())
    for name in files:
        digest.update((ROOT / name).read_bytes())
    script = template.replace('/*VERSION*/', digest.hexdigest()[:20])
    (ROOT / 'sw.js').write_text(script.replace('/*FILES*/', json.dumps(files)))


if __name__ == '__main__':
    import discovery
    import flight
    import learning
    import orbit
    import vector_lab

    data = dict(worlds=[run(9.81), run(1.62)],
                code=[inspect.getsource(f) for f in (simulate, sample, feature, fit, evaluate)])
    from foundations import examples
    worker([
        render('foundations.html', 0, examples()),
        render('lesson.html', 1, data),
        render('vector.html', 2, vector_lab.lesson(simulate(9.81), sample)),
        render('flight.html', 3, flight.lesson()),
        render('learning.html', 4, learning.lesson(simulate(9.81), sample)),
        render('discovery.html', 5, discovery.lesson(simulate, sample)),
        render('orbit.html', 6, orbit.lesson()),
    ])
