# Newton development rules
- Preserve the predict → observe → inspect → explain → transfer sequence. No forced waiting. A run alone never awards mastery.
- Every lesson must show the changed variable, fixed conditions, units, actual inputs and outputs, library and function, relevant source and one alternative. Distinguish physics, measurements, learned estimates and rendering.
- Use real calculations. Label saved traces, live results and illustrations separately. Keep deterministic offline replay. Never imply Python ran in the browser when it did not.
- Phone and iPad first. Use keyboard-accessible controls, 44 px targets, readable text and non-colour labels. No essential hover. Respect reduced motion.
- Use no paid APIs, accounts, remote assets or personal data. Do not deploy or touch other projects.
- Keep generated output in sync. Run physics, split and regression tests, then browser checks if available. State what was actually tested. Avoid new dependencies unless necessary.
- After opening each Project Newton pull request, self-review the full diff against its acceptance criteria. Fix relevant issues on the same branch, add regression coverage, rerun affected checks and review the final diff. Record findings, fixes, evidence and unresolved risks in the PR or handoff. Leave merging to the maintainer.
- After confirming a milestone PR merged into main, begin the next listed milestone from that merged revision without waiting for another prompt. Check for existing work first, keep one milestone per PR, and stop at the end of the roadmap or if the maintainer pauses development.
- M9 onward, teach Python and AI tools first. Predictions, physics, handwritten calculations and reflections are optional. Never use them to gate exploration, completion or mastery.

## Academy teaching standard — beginner Python and AI engineering

Apply this to every learning opportunity, including lessons, simulations, charts, tooltips, code examples, hints, feedback, challenges and reference material. Short surfaces can link directly to the relevant worked example. Preserve the project's exploration and assessment rules.

- Assume a beginner who may recognise syntax but struggle to write it. Start with one AI question and one Python action in plain English. Use a tiny familiar example. Teach before testing. Introduce one unfamiliar concept at a time and define terms before use.
- Put a short Python example or a clearly visible “Show the Python” action beside the result, including on a phone. Start with 3–10 lines where practical. Explain each line in execution order, including punctuation, indentation, types, variable changes, method calls, loop iterations, printed output, return values and mutation where relevant.
- Connect input → Python operation → visible result → AI consequence. Say what the programmer chose, what the model learned and what the example cannot prove. Label ordinary rules, preprocessing, training, inference and evaluation accurately. Name the library and function, why it helps and which runtime actually ran. Distinguish recorded Python, browser equivalents and illustrations.
- Let learners change one thing and compare before and after with other conditions fixed. Include a worked example before independent attempts. Offer prediction, tracing, one small edit, a bug repair and a fresh transfer task across each concept sequence. Fade hints gradually. Explain mistakes using the first step where the values diverge.
- Track Python ability separately from AI understanding. Viewing, guessing, multiple choice and guided work alone cannot establish independent coding. Keep exploration open. Never claim a learner wrote, ran or explained code without evidence.
- For every changed learning path, include a PR walkthrough showing the AI idea, exact Python, a variable trace, the changed input and its effect, and an independent task. Verify expected outputs against real Python, check the phone layout and report gaps. Apply this standard to existing content when touched. Flag older gaps explicitly.

Example — evaluating prediction error in minutes

```python
actual = 12
prediction = 9
error = abs(actual - prediction)
print(error)
```

The first two lines store numbers under names. Python evaluates the subtraction inside the brackets first. The built-in function abs turns the difference into its distance from zero. The equals sign stores 3 in error. print displays it. Change only prediction to 15. The difference becomes −3 but the error remains 3. This evaluates one prediction. No model learns here. Transfer task — calculate the error for a new pair and explain what information about direction was lost.
