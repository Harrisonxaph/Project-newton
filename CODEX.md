# Project Newton milestones

## M1 • merged (historical scope)
Read README.md and AGENTS.md. Inspect the existing vertical slice before editing. Complete M1 only. Preserve offline operation and avoid a framework rewrite.

1. Add a side-by-side drop view synchronised to the chart with play, pause, single sample step, replay and speed. Keep actual and estimated distances labelled. Use the same physical ruler within a world. Represent negative estimates explicitly. Never silently clamp data.
2. Add a five-row before/after feature table. Highlight the one changed column. Show units, fixed assumptions and the held-out row separately. Make it clear that SciPy simulates, NumPy transforms, scikit-learn fits, Python computes the metric and JS renders.
3. Add a transfer question before showing the second world's result. Ask which coefficient changes and which library supplied the square. Save prediction, explanation and observed error locally, with reset and an in-memory fallback. Keep self-report separate from tested answers.
4. Add a small Python practice task to implement the feature transformation independently. Provide optional hints, a shape test and a worked solution hidden until requested. Do not execute arbitrary user code in the browser.
5. Verify both worlds, controls, reset, keyboard operation and no horizontal overflow at 375, 390 and 820 px. Run python -m unittest -v and python build.py. Test with network disabled. Report changed files, results, limitations and a 3-minute learner walkthrough. Stop before M2.

## M2 • merged
- M2. Python loops vs NumPy vectorisation. Check identical values, repeated timings and hardware labels. Add Pandas sensor errors and a clean holdout.
Keep the M1 calculations and add an offline lesson with prediction, inspection, explanation and transfer. Record raw trials separately so rebuilding does not change benchmark results.

## M3 • merged
- M3. SciPy projectile motion with drag. Change one physical assumption, compare solvers and investigate model failure.

## M4 • merged
- M4. PyTorch gradient steps, loss, activation and optimiser comparisons. Match initial weights, use repeated seeds and inspect a single update.

## M5 • merged
- M5. Symbolic regression and SymPy. Compare supplied features with discovered expressions and test unfamiliar conditions.

## M6 • merged
- M6. Orbital motion, numerical error, physical constraints and unseen worlds. Track experiments and demonstrate independent tool selection.

A future live Python backend is optional. Do not introduce it during M1.

## M7 • Academy dashboard and installation · merged
- Link the six lessons from a Pages-compatible homepage. Include browser-local progress, assessed completion, resume, install metadata and offline caching. Keep individual HTML lessons self-contained. No publishing or hosting changes.

## M8 • Interactive learning and visualisation · merged
- Strengthen the existing six lessons with animated experiments, a neuron diagram, worked calculations, guided Python practice and local mastery tracking. Assess readiness for a first learner.

## M9 • Python and AI first · merged
- Begin at 00 with a traceable Python example. Explain the tools before each experiment. Keep the six scientific experiments intact.
- A learner can complete and master every lesson offline without a prediction, reflection, numeric answer or prior physics knowledge. Allow retries without losing experiment settings. Keep existing earned marks.
- Check the complete beginner path in academy_check.py and the optional scientific path in browser_check.py.

## M10 • Teach before testing · in review

- Teach with everyday examples, explain alternatives, define terms and walk through saved Python execution before asking for a prediction.
- Keep every lesson usable offline. Show the release and offer an update when the next worker is ready.
- Review all seven lessons and record recommendations in docs/beginner-review.md.
