# Project Newton · AI Engineering Academy

Open index.html to start Python foundations and browse six experiments. For shared progress and offline installation use HTTPS or serve locally with `python -m http.server 8000 --bind 127.0.0.1` and open http://127.0.0.1:8000/. See M7 below.

## M10 / Teach before testing

Open **02 · Loops and sensors** and tap **Median**. Press **Step** to see x become 2 and then 3. Watch the list grow to [4, 9]. NumPy gets the same squares in one call. Compare the saved timings for 5 and 1,000 inputs. A tie is a possible result. A guess is optional.

[Phone](docs/m10-375.png) · [Tablet](docs/m10-820.png) · [Explained choices](docs/m10-choices.png) · [Review of all lessons](docs/beginner-review.md)

Look for M10 on the dashboard and lesson navigation. For an older cached version, open the dashboard online, close all Newton tabs and the Home Screen app, then reopen it online. From M10 onward, choose **Update and reload** on the dashboard when a newer release has finished downloading. Keep using the same browser to retain progress.

Edit beginner.py for the fixed examples and commentary, beginner.js for playback and guide.css for styling. Run the build and checks below.

## Start here

1. Open **00 · Read your first Python program** and choose **Show me the program**. Leave the prediction and note blank if you like.
2. Select 4. The output is `[1 4 16]`. Now select −1. Follow the indented lines to see why the last value disappears before NumPy squares anything.
3. Try the function call and the two code questions. Retry freely. Use **Jump to Python practice** in any lesson to bypass the experiment. Move to 01 to see how a programmer chooses an input and a model learns from it.

All lessons are open. Physics notes, numerical walkthroughs and written responses are optional. Two correct final answers earn completion. A correct Python choice adds mastery. These checks measure recognition. They do not run learner code. Existing progress for 01–06 keeps its original keys.

Edit foundations.py for the Python trace and foundations.html for the interface. Run `python -m unittest -q`, `python build.py`, `python browser_check.py` and `python academy_check.py`. The latter shuts down the local server before testing all seven lessons from the offline cache.

[Dashboard](docs/home-390.png) · [Phone trace](docs/python-375.png) · [Tablet trace](docs/python-820.png) · [Correct code with a wrong optional calculation](docs/m9-practice.png)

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

    python -m pip install torch==2.8.0 --index-url https://download.pytorch.org/whl/cpu
    python -m pip install -r requirements.txt
    python -m unittest -v
    python build.py

Edit lesson.html for the interface and build.py for calculations. Newton.html is generated. The page embeds traces and Python function bodies from the build. No live fitting occurs on the device. build.py imports NumPy as np, solve_ivp from scipy.integrate and LinearRegression from sklearn.linear_model.

## Scientific assumptions
Downward positive, constant gravity, zero initial velocity, vacuum, no ground impact. d = g t² / 2. Intercept is fitted in both models. Fit five samples at 0, 0.5, 1, 1.5, 2 s. Evaluate absolute error at 3 s. The straight-line baseline can predict negative distances. Squaring time is human feature engineering. No equation search is performed. A held-out point on an ideal curve does not establish real-world robustness.

Read AGENTS.md and CODEX.md for development rules and milestone scope.

## Roadmap

M1 merged. Predict on Earth, inspect synchronized drops and feature rows, practice Python, then explore the Moon with or without the tool checks. The journal stores free text and results locally when possible. Avoid personal information. Reset clears this lesson’s record. Playback uses larger jumps with reduced motion. Step always advances one saved sample up to the endpoint.

M2 (vectorisation and sensors) and M3 (drag and solvers) merged. M4 (gradient training) merged. M5 (symbolic regression) merged. M6 (orbital generalisation) merged. M7 (academy dashboard and installation) merged. M8 (guided learning) merged. M9 (Python and AI first) merged. M10 (teach before testing) is in review.

## M1 verification

The original slice passed three tests and already supplied both simulations and fits. It lacked playback, a transfer gate, practice and persistence. The expanded five-test suite checks the physical curve, split, features, shapes, intercept and both complete prediction traces. For the equally spaced training times, the raw-time least-squares line has slope g and intercept −g/4 in SI units. At 3 s the absolute errors are 17.1675 m on Earth and 2.835 m on the Moon. Squared-time errors are zero within numerical tolerance.

After rebuilding, optionally run `python browser_check.py` with Python Playwright and local Chromium. The test intercepts the document request with Newton.html and disables networking. Widths 375, 390 and 820 passed including keyboard input, minimum target sizes, overflow, replay controls, transfer and reset. The smallest viewport also exercises denied storage and reduced motion. Screenshots go to /tmp. Direct file navigation was blocked by managed Chromium. Apple hardware, Safari and screen readers remain unverified.

[Earth at 390 px](docs/earth-390.png) · [Moon at 820 px](docs/moon-820.png)

## 02 / Loops, arrays and sensor errors

Open Newton-02.html directly or keep both generated pages together for navigation. Each page contains its own assets. M2 responses last until reset or reload. Python and Pandas are build tools only.

### Three minutes in the lab

1. Predict which method squares 1,000 times faster. Explain whether the values should differ. Compare the six recorded trials, then switch to five inputs. What happens to the ratio?
2. Open the two functions. Trace one value from seconds to seconds squared. Return to five observations and add 0.5 m to every reading. Check whether the slope or intercept moves.
3. Move a single fault from the first to the last row. Both have mean absolute sensor error 0.100 m, yet the 3 s absolute prediction error changes from 0.417 to 0.962 m. Explain why, then answer the transfer questions.

### Reproduce M2

Edit vector.html and vector_lab.py. The regular build reads timings.json and regenerates both pages. To deliberately replace the machine-specific trace, run `python vector_lab.py` before the normal tests and build. The build rejects recordings from different benchmark source code. Review the changed machine label and samples before committing. The benchmark uses a Python loop over a NumPy float64 array versus np.square on the same input. It measures allocation and execution, excluding input creation. Six alternating batches per method yield a median per call. Array equality is checked before timing and again at build time. Other workloads, hardware and system load can change these ratios.

Pandas constructs simulated readings from the original SciPy solution. Only training times and readings enter the scikit-learn fit. The clean 3 s reference never trains the model. The faults are controlled illustrations, with no claim about real instrument accuracy.

Ten unit tests passed, including analytical regression, holdout isolation, array equality and timing checks. Both lessons passed offline Chromium checks at 375, 390 and 820 px. These checks cover keyboard input, 44 px controls, expanded details, overflow and reset. The same browser limitations as M1 apply.

[Timing comparison at 375 px](docs/timing-375.png) · [Sensor experiment at 390 px](docs/sensor-390.png)

## 03 / Projectile motion and linear drag

Open Newton-03.html alone or follow the link from lesson 02. Edit flight.py and flight.html, then use the same build and test commands. The page embeds Python calculations and works offline. Reset or reload clears the session.

### Three minutes in the flight lab

1. Predict where the ball lands. Play, pause around 1.4 seconds, then switch from vacuum to stronger drag. The markers show both balls at the same instant.
2. Open acceleration and step through the apex. Check which velocity changes sign. Switch RK45 to DOP853 and compare derivative calls and maximum sampled position errors.
3. Inspect the frozen height model at 2 seconds. Explain why training in a vacuum leads to a 6.588 m error at k = 0.5 per second. Answer both transfer questions.

The controlled variable is linear drag rate k. The fixed launch velocity is (12, 16) m/s with upward positive and g = 9.81 m/s². SciPy stops at the descending ground event. The exact solution for k > 0 uses F = (1 − exp(−kt))/k, x = 12F and y = 16F + g(F − t)/k. At k = 0 the vacuum parabola applies. The model omits wind, lift, bounce and nonlinear drag. It tests a physical assumption using simulations, without experimental measurements.

All 15 scientific tests passed. All three lessons passed offline Chromium checks at 375, 390 and 820 px, including keyboard controls, reset, target sizing and overflow. Physical devices, Safari and screen readers remain unverified.

[Phone replay](docs/flight-375.png) · [Solver comparison](docs/solver-390.png) · [Height errors](docs/model-820.png)

M4 covers PyTorch gradient steps and controlled optimisation experiments.

## 04 / Gradient steps

Open Newton-04.html directly or use the link from lesson 03. PyTorch is needed only for development. The CPU wheel was tested on Linux x86-64 with Python 3.12. On macOS use the standard PyPI torch package. Edit learning.py and learning.html, then rebuild. The browser replays saved traces offline and reset clears the session.

### Three minutes with one neuron

1. Predict the first weight change. Inspect A at update 1. For seed 7 the gradient is −0.388083, so 0.279380 − 0.3 × (−0.388083) gives about 0.395805.
2. Select momentum for B. Compare updates 1 and 2, then inspect B. The first update matches A because there is no previous direction. Switch to MAE and observe the late oscillations.
3. Select tanh and jump to update 30. Compare all three seeds. Even an arbitrarily large positive weight cannot make 20 × tanh(wx) exceed 20 m. Explain the resulting miss at 3 s and answer the transfer questions.

Each variant trains a scalar CPU float64 parameter on the five M1 observations at 0–2 s. The scale factors are 2 s and 20 m. Each of three seeds starts four independent runs at the same weight. We compare one change at a time against full-batch SGD with MSE, identity activation and rate 0.3. The displayed holdout is for illustration and should not be used to select a production model. This small, idealised experiment cannot rank optimisers generally.

19 tests passed, including independent NumPy verification of 360 updates. All four lessons passed offline Chromium checks at 375, 390 and 820 px. Safari, physical devices and screen readers remain unverified.

[Error curves](docs/learn-375.png) · [One momentum update](docs/update-375.png)

M5 compares supplied features with discovered expressions.

## 05 / Symbolic regression

Open Newton-05.html alone or follow the lesson 04 link. Edit discovery.py and discovery.html. Use the same tests and build commands. SymPy is a build dependency only.

### Three minutes with the search

1. Predict whether one gravity distinguishes t² from gt². Compare their Earth training scores and inspect the fitted multipliers.
2. Keep the three-factor limit and add Mars. Then restrict the search to two factors. Inspect the new winner and explain why it cannot reproduce the curvature across both worlds.
3. Restore three factors and predict the Moon result. At 3 s the supplied model gives 30.420 m and the searched expression gives 7.290 m. Compare against the simulated reference, then answer the transfer questions.

The learner controls training coverage and the grammar independently. The exhaustive search generates products with repetition of t and g, fits one scalar by least squares through zero, and ranks by training RMSE. The supplied t² baseline uses the identical fit on the same rows. The simpler product wins ties within 1e-10 m. Multiplication and the input variables were supplied by the engineer. A successful match on ideal data is not evidence that the search discovered a unique physical law. The Moon and all times beyond 2 s are excluded from selection.

24 tests passed, including independent least-squares checks of every candidate. Offline Chromium checks covered all five lessons at 375, 390 and 820 px, keyboard input, reset, minimum target sizes and overflow. Hardware iOS devices, Safari and screen readers remain unverified.

[Search results](docs/search-375.png) · [Moon transfer](docs/moon-test-390.png)

M6 covers orbits, numerical error and independent tool selection.

## 06 / Orbital motion

Open Newton-06.html directly or use the link from lesson 05. Edit orbit.py and orbit.html, then use the same test and build instructions. No new dependencies. The journal saves each planet and resolution separately, synchronises tabs sharing the same browser storage, and reads older summaries. Blocked storage falls back to this tab. The simulation starts at step zero on launch and reset. Reset clears this lesson's records.

### Three minutes in orbit

1. Predict where the first Euler step lands. Replay and pause the traces. Compare the tangent step with the inward correction in velocity Verlet.
2. Record 32 and 512 steps for Earth. Compare the endpoint miss after one exact period. Check energy and angular momentum along the orbit. Explain why conserving a quantity alone cannot verify position.
3. Predict the period change on Mars and justify a tool choice. Compare the frozen Earth model with the exact formula. Explore Mars and explain why a similar plot spans a different time.

The point satellite starts at radius 10,000 km with circular speed √(μ/r). The two-body model uses fixed gravitational parameters of 398600.4418 and 42828.375214 km³/s² for Earth and Mars. The analytical circle provides a reference at every step. This ignores drag, oblateness and other bodies. The exact period formula is also the source of the Earth training labels. Neither Mars nor the 10,000 km test radius enters regression training.

27 tests passed, including analytic orbit checks, convergence, conserved quantities and the frozen model. Offline Chromium checks covered all six lessons at 375, 390 and 820 px including the prediction gate, keyboard, reset, storage fallback, target sizes and overflow. Physical iOS, Safari and screen readers remain unverified.

[Orbit replay](docs/orbit-375.png) · [Mars transfer](docs/transfer-390.png)

## M7 / Dashboard and installation

The repository root is ready for GitHub Pages with relative links and .nojekyll. No server build, API or account is required for learners. Hosting must be enabled separately. Only the generated Newton*.html pages are lessons. Keep the homepage, manifest, sw.js and icons alongside them.

On iPhone or iPad, open the hosted homepage in Safari, use Share → Add to Home Screen and launch the installed app online until Offline ready appears. Browsers can evict data. Safari and the installed app may use separate storage. File viewers may restrict scripts, storage or navigation. Direct file access cannot install the service worker.

### Three minutes in the academy

1. Open lesson 04. Predict the first update, select tanh and jump to update 30.
2. Return via Academy and choose Resume. Verify the step and activation. Compare the three seeds.
3. Answer both final questions correctly and return home. The completion indicator survives reloads. Lesson resets clear that lesson’s result. In lesson 01 reset to retry its transfer questions.

The app saves submitted opening predictions, including the explanation, and selected experiment controls in localStorage. Avoid personal information. Resume restores the main experiment, not every detail panel, scroll position or transfer answer. Completion records a successful final pair of answers, independent of ungraded explanations. M1 and M6 retain their own journals. Use the same browser and origin. With storage blocked, lessons still work but cross-page progress is unavailable.

Edit index.html, academy.js and worker.js directly. Run python build.py after changes to regenerate the lessons and versioned sw.js. Existing service workers update after older tabs close. Run python browser_check.py and python academy_check.py with Playwright and Chromium. The latter serves a temporary Pages-style subdirectory, stops the server and checks offline routing, resume, grading and reset. Actual Safari installation remains unverified.

[Phone dashboard](docs/home-375.png) · [Tablet dashboard](docs/home-820.png)

## M8 / Guided learning

Lesson 01 uses free fall as an example. Each lesson has a three-step worked example followed by a different calculation, a Python expression to complete and an optional hint. Answers are checked locally against fixed examples. No arbitrary Python runs in the browser.

Completion still requires both final questions correct. A mastery mark also requires a correct Python expression. The practice number is optional under M9. The two checks can be passed in either order. The mark represents these specific exercises, not independent programming proficiency. Older completions remain valid. Reset clears both marks for that lesson.

### First three minutes

1. Open lesson 01 and predict which feature will extrapolate better. A feature is an input to a model.
2. Scrub from the final training point at 2 s to 3 s. Compare the simulated and predicted distances. Inspect how the input changes.
3. Step through the worked calculation, then try the new gravity and complete the Python expression. Explain why the two models behave differently before attempting the Moon questions.

Lesson 02 replays the five sensor samples. Lesson 04 links the input, weight and activation of one neuron to the current recorded update. Select a different observation to see its prediction before the update. Lesson 05 animates the test curves. All six lessons allow manual inspection without playback.

Edit guides.py, guide.js and guide.css and rebuild with python build.py. The regular unit, browser and academy checks include M8. Chromium checks use phone and tablet viewports. Real iOS and assistive technology testing remain outstanding.

[Guided calculation](docs/guide-375.png) · [Interactive neuron](docs/update-820.png)
