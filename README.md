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

Read AGENTS.md then CODEX.md for the next milestone.
