"""M4: matched, full-batch PyTorch experiments on the M1 drop."""
import inspect

import torch
from torch import nn


def update(w, x, target, activation, loss_fn, optimiser):
    optimiser.zero_grad()
    prediction = activation(w * x)
    loss = loss_fn(prediction, target)
    loss.backward()
    gradient = w.grad.item()
    optimiser.step()
    return loss.item(), gradient


def train(start, x, target, change):
    w = nn.Parameter(start.clone())
    activation = nn.Tanh() if change == 'activation' else nn.Identity()
    loss_fn = nn.L1Loss() if change == 'loss' else nn.MSELoss()
    momentum = 0.8 if change == 'optimiser' else 0.
    optimiser = torch.optim.SGD([w], lr=0.3, momentum=momentum)
    steps = []
    for _ in range(30):
        before = w.item()
        loss, grad = update(w, x, target, activation, loss_fn, optimiser)
        with torch.no_grad():
            new_loss = loss_fn(activation(w * x), target).item()
        steps.append(dict(w=before, loss=loss, grad=grad, after=w.item(), new_loss=new_loss))
    return steps


def lesson(solution, sample):
    times, distances = sample(solution)
    x = torch.from_numpy((times / 2)**2)
    target = torch.from_numpy(distances / 20)
    runs = []
    for seed in (7, 19, 42):
        rng = torch.Generator().manual_seed(seed)
        start = torch.rand((), generator=rng, dtype=torch.float64)
        runs.append(dict(seed=seed, **{
            change: train(start, x, target, change)
            for change in ('baseline', 'loss', 'activation', 'optimiser')
        }))
    return dict(times=times.tolist(), distances=distances.tolist(),
                holdout=float(solution(3.)[0]), runs=runs, version=torch.__version__,
                code=[inspect.getsource(f) for f in (update, train)])
