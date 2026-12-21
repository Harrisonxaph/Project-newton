# Newton • 01 / Free fall

A mobile-first experiment about feature engineering. Open Newton.html in a JavaScript-enabled browser. No account, external assets or Python installation needed for replay. If a file viewer disables scripts, serve this folder locally with python -m http.server 8000 --bind 127.0.0.1 and open http://127.0.0.1:8000/Newton.html on that computer.

## First 10 minutes
1. Predict whether time or time squared will extrapolate better. Explain why.
2. Scrub to 2 s and 3 s. Separate the five training points from the held-out prediction.
3. Inspect the two NumPy columns, then read the fit. Which part was supplied by the engineer?
4. Predict what happens to the coefficient on the Moon. Switch worlds and test.
5. Without prompts, explain why a new feature can help the same fitting algorithm.

## Reproduce the calculations
Use Python 3.12 in a virtual environment. Run from this directory.

    python -m pip install -r requirements.txt
    python -m unittest -v
    python build.py

Edit lesson.html for the interface and build.py for calculations. Newton.html is generated. The page embeds traces and Python function bodies from the build. No live fitting occurs on the device. build.py imports NumPy as np, solve_ivp from scipy.integrate and LinearRegression from sklearn.linear_model.

## Scientific assumptions
Downward positive, constant gravity, zero initial velocity, vacuum, no ground impact. d = g t² / 2. Intercept is fitted in both models. Fit five samples at 0, 0.5, 1, 1.5, 2 s. Evaluate absolute error at 3 s. The straight-line baseline can predict negative distances. Squaring time is human feature engineering. No equation search is performed. A held-out point on an ideal curve does not establish real-world robustness.

Read AGENTS.md and CODEX.md for development rules and milestone scope.

## Roadmap

M1 implemented for review. Predict on Earth, inspect synchronized drops and feature rows, practice Python, then answer both transfer questions to unlock the Moon. The journal stores free text and results locally when possible. Avoid personal information. Reset clears this lesson’s record. Playback uses larger jumps with reduced motion. Step always advances one saved sample up to the endpoint.

Next is M2 (loops, vectorisation, repeated timing and noisy sensors). M3 covers drag and solvers, M4 gradient training, M5 symbolic regression and M6 orbital generalisation. All remain future work.

## M1 verification

The original slice passed three tests and already supplied both simulations and fits. It lacked playback, a transfer gate, practice and persistence. The expanded five-test suite checks the physical curve, split, features, shapes, intercept and both complete prediction traces. For the equally spaced training times, the raw-time least-squares line has slope g and intercept −g/4 in SI units. At 3 s the absolute errors are 17.1675 m on Earth and 2.835 m on the Moon. Squared-time errors are zero within numerical tolerance.

After rebuilding, optionally run `python browser_check.py` with Python Playwright and local Chromium. The test intercepts the document request with Newton.html and disables networking. Widths 375, 390 and 820 passed including keyboard input, minimum target sizes, overflow, replay controls, transfer and reset. The smallest viewport also exercises denied storage and reduced motion. Screenshots go to /tmp. Direct file navigation was blocked by managed Chromium. Apple hardware, Safari and screen readers remain unverified.

[Earth at 390 px](docs/earth-390.png) · [Moon at 820 px](docs/moon-820.png)
