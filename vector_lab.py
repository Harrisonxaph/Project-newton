"""M2 saved experiments. Run directly only to collect a fresh benchmark."""
import inspect
import json
import platform
import statistics
import timeit
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).parent
TRACE = ROOT / 'timings.json'
BATCHES = {5: 10000, 1000: 100, 100000: 1}


def loop(times):
    result = np.empty_like(times)
    for i, t in enumerate(times):
        result[i] = t * t
    return result


def vector(times):
    return np.square(times)


def benchmark(size, calls):
    times = np.linspace(0, 2, size)
    if not np.array_equal(loop(times), vector(times)):
        raise ValueError('Squared values differ')
    samples = {'loop': [], 'vector': []}
    for trial in range(6):
        order = (loop, vector) if trial % 2 == 0 else (vector, loop)
        for method in order:
            elapsed = timeit.timeit(lambda: method(times), number=calls)
            samples[method.__name__].append(elapsed * 1e6 / calls)
    return dict(size=size, calls=calls, samples=samples)


def timed_source():
    return [inspect.getsource(f) for f in (loop, vector, benchmark)]


def collect():
    cpu = Path('/proc/cpuinfo')
    lines = cpu.read_text().splitlines() if cpu.exists() else []
    model = next((line.split(':', 1)[1].strip() for line in lines
                  if line.startswith('model name') and ':' in line), platform.processor())
    return dict(source=timed_source(), cpu=model or 'CPU model unavailable', arch=platform.machine(),
                system=platform.system(), python=platform.python_version(), numpy=np.__version__,
                batches=[benchmark(n, count) for n, count in BATCHES.items()])


def sensor(times, clean, offsets):
    frame = pd.DataFrame({'seconds': times, 'clean': clean, 'offset': offsets})
    frame['reading'] = frame['clean'] + frame['offset']
    frame['error'] = frame['reading'] - frame['clean']
    mae = frame['error'].abs().mean()
    return frame, float(mae)


def estimate(frame, target):
    from sklearn.linear_model import LinearRegression
    inputs = vector(frame['seconds'].to_numpy()).reshape(-1, 1)
    model = LinearRegression().fit(inputs, frame['reading'])
    prediction = model.predict([[3.0 ** 2]])[0]
    return dict(slope=float(model.coef_[0]), bias=float(model.intercept_),
                prediction=float(prediction), error=float(abs(prediction - target)))


def lesson(solution, sample, trace_path=TRACE):
    trace = json.loads(trace_path.read_text())
    if trace.pop('source', None) != timed_source():
        raise ValueError('Benchmark code changed. Run python vector_lab.py to remeasure.')
    for batch in trace['batches']:
        times = np.linspace(0, 2, batch['size'])
        slow, fast = loop(times), vector(times)
        np.testing.assert_array_equal(slow, fast)
        batch['median'] = {name: statistics.median(values)
                           for name, values in batch['samples'].items()}
        batch['examples'] = [[float(times[i]), float(slow[i]), float(fast[i])]
                             for i in (0, 1, -1)]
    times, clean = sample(solution)
    target = float(solution(3)[0])
    cases = []
    for offsets in ([0]*5, [0.5]*5, [0, 0, 0, 0, 0.5], [0.5, 0, 0, 0, 0]):
        frame, mae = sensor(times, clean, offsets)
        cases.append(dict(rows=frame.to_dict('records'), mae=mae, **estimate(frame, target)))
    return dict(trace=trace, target=target, cases=cases,
                code=[inspect.getsource(f) for f in (loop, vector, benchmark, sensor, estimate)])


if __name__ == '__main__':
    TRACE.write_text(json.dumps(collect(), indent=2) + '\n')
