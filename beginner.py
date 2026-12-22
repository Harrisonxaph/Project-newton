"""Record only these fixed examples at build time. Comments teach each line."""
import inspect
import sys


def shopping():
    price = 4  # Give the whole number 4 the name price.
    count = 3  # We want three identical items.
    total = price * count  # A single star multiplies two values.
    return total  # Send the total back to the caller.


def tiles():
    import numpy as np  # Load NumPy and use np as its short name.
    sides = [2, 3]  # Brackets hold two square tile widths in centimetres.
    areas = np.square(sides)  # Multiply each width by itself to get square centimetres.
    return areas  # Send back one area per tile, in the original order.


def squares():
    import numpy as np  # Load the tools for working with groups of numbers.
    values = [2, 3]  # Give both approaches exactly the same inputs.
    result = []  # Start with an empty list to collect answers.
    for x in values:  # Take the next number as x. Stop when none remain.
        result.append(x * x)  # Indentation makes this repeat. Append adds one square to the end.
    batch = np.square(values)  # One call asks NumPy to square every value.
    return result, batch  # Return both sets of answers for comparison.


def tank():
    from scipy.integrate import solve_ivp  # Load a tool that follows changes from a starting value.
    def rate(t, level): return [2]  # Given time and level, always return a flow of two litres per minute.
    path = solve_ivp(rate, [0, 3], [1])  # Start with one litre and follow the tap for three minutes.
    litres = round(path.y[0, -1], 2)  # Read the first quantity at the last time and round to two decimals.
    return litres  # Check with ordinary arithmetic for this constant rate.


def bananas():
    import torch  # Load PyTorch to track how changing a number affects an error.
    w = torch.tensor(2., requires_grad=True)  # Guess a price of 2 per banana. Ask PyTorch to track it.
    estimate = 3 * w  # Predict the bill for three bananas.
    loss = (estimate - 9) ** 2  # The actual bill is 9. Square the difference to measure the mistake.
    loss.backward()  # Work backwards to calculate how sensitive the loss is to w.
    grad = w.grad.item()  # Read that sensitivity as a Python number. A negative sign suggests increasing w.
    updated = w.item() - 0.05 * grad  # Take a small step opposite the gradient. An optimiser can do this for us.
    return updated  # Return the new price estimate after one step.


def tickets():
    import sympy as sp  # Load SymPy to work with formulas containing names.
    n = sp.Symbol("n")  # Keep the ticket count as a symbol until we know its value.
    bill = 5 * n + 2  # Build a rule with a price per ticket and a single booking fee.
    amount = bill.subs(n, 3)  # Substitute 3 for n to evaluate one order.
    return amount  # Return the price for three tickets including the fee.


def fares():
    from sklearn.linear_model import LinearRegression  # Load a tool that learns a straight line.
    X = [[1], [2], [3]]  # Each inner list is one trip with one input, distance in km.
    y = [5, 7, 9]  # Pair each distance with a known fare, in the same order.
    model = LinearRegression()  # Create an untrained model.
    model.fit(X, y)  # Learn how fares change with distance from the three pairs.
    fare = round(model.predict([[4]])[0], 2)  # Ask for a new trip. Read the first prediction and round it.
    return fare  # A different city may charge different prices even for the same distance.


EXAMPLES = (shopping, tiles, squares, tank, bananas, tickets, fares)


def record(function):
    """Capture locals after each executed line, including repeated loop steps."""
    source, start = inspect.getsourcelines(function)
    lines = [[source[0].strip(), 'Define the function. Its indented lines run when called.']]
    lines.extend(line.rstrip().split('  # ') for line in source[1:])
    lines.append([f'{function.__name__}()', 'Call the function to start its instructions.'])
    frames = [[0, 'Function defined'], [len(lines)-1, 'Starting the call']]
    previous = None

    def trace(frame, event, value):
        nonlocal previous
        if frame.f_code is not function.__code__:
            return None
        if event == 'call':
            return trace  # Function definition and call are already shown above.
        if previous is not None and event in ('line', 'return'):
            fields = []
            for name, obj in frame.f_locals.items():
                if inspect.ismodule(obj) or callable(obj):
                    continue
                if name == 'path':
                    obj = 'saved water levels'
                elif name == 'model':
                    obj = 'fitted line' if hasattr(obj, 'coef_') else 'untrained'
                elif hasattr(obj, 'tolist'):
                    obj = obj.tolist()
                fields.append(f'{name} = {obj}')
            if 'rate' in frame.f_locals and not fields:
                fields.append('Flow rule defined')
            if 'w' in frame.f_locals and frame.f_locals['w'].grad is not None and 'grad' not in frame.f_locals:
                fields.append(f"w.grad = {frame.f_locals['w'].grad.item()}")
            frames.append([previous, ' · '.join(fields) or 'Tool loaded'])
        previous = frame.f_lineno - start
        return trace

    old = sys.gettrace()
    try:
        sys.settrace(trace)
        output = function()
    finally:
        sys.settrace(old)
    frames[-1][1] = 'Returned ' + str(output)
    return dict(lines=lines, frames=frames)

# Everyday task, tool choice, vocabulary, prediction, practice support.
LESSONS = [
    ('What will three items cost?',
     'Python follows instructions from top to bottom. A variable gives a value a name so you can reuse it. Use a calculator for a single bill or a Python function to repeat the same steps for many baskets.',
     {'Function': 'A named set of instructions. Calling it runs the instructions.',
      'Argument': 'A value passed into a function. In double(3), the argument is 3.',
      'Operator': 'A symbol that tells Python what to do. * multiplies and ** raises to a power.'},
     'Watch the stars. 4 * 2 means two lots of 4. With ** the second number tells you how many copies of the first to multiply together.',
     'double alone names a function. Parentheses call it. count reads the stored number, while "count" passes the letters as text.'),
    ('Which tile needs more paint?',
     'For a square tile, the width alone hides how much surface you need to cover. A new input such as area can make the pattern easier for a model to learn. NumPy calculates the areas. A model can then learn how much paint goes with each area.',
     {'Feature': 'One input a model uses, such as the area of a tile.',
      'Training': 'Use examples with known answers to adjust a model. scikit-learn calls this fit.',
      'Holdout': 'An example kept out of training so we can check a prediction against a known answer.'},
     'A uses seconds as recorded. B squares each time first. Both fit a straight line to the same five examples. Compare the distance each prediction misses by at 3 seconds. Equal error means a tie in the size of those misses.',
     'SciPy simulates motion, NumPy transforms the times and scikit-learn fits the line. The training times end at 2 seconds. In Python * multiplies, ** raises to a power and / divides.'),
    ('Two ways to square a list',
     'Imagine squaring the widths of 1,000 tiles. A Python loop takes one width at a time. Use it when you want to make a different decision for each tile or stop early. NumPy is a Python library that can apply one operation to an entire group of numbers in fast compiled code. Use it for repeated arithmetic on large arrays. For a few values, starting the operation can take longer than the work itself.',
     {'List and array': 'A list collects values in order. A NumPy array also lets you do arithmetic on the group. Both approaches here use the same two numbers. The returned array([4, 9]) holds the same numbers as the list [4, 9].',
      'Median': 'A median is the middle of a sorted group. Sort the times from shortest to longest. For 2, 3 and 10 the median is 3. For six trials average the middle two. A very slow outlier usually shifts the mean (the sum divided by the count) more than the median.',
      'Benchmark': 'A timed test of the same work. Here both methods receive an existing array and create a new array. The short list below only illustrates the idea.'},
     'There are two methods and three possible results. Choose Python loop if you expect its middle time to be shorter, NumPy if you expect the array operation to take less time, or Equal medians for a tie. Both should return the same squares. Speed and accuracy are separate questions.',
     'len counts entries, sum adds them and square multiplies each by itself. A pandas Series is a column of values. For errors −2 and 2, mean gives 0 because the signs cancel. abs converts both to 2. mean averages the results, while max picks the largest.'),
    ('How full will a tank be?',
     'If the tap always adds two litres per minute, just multiply by minutes and add the starting level. If the flow changes as the tank fills, SciPy can follow the changing rate in small steps. Use regression instead when you have examples but lack a reliable rule.',
     {'Solver': 'A program that estimates the result of a mathematical rule. solve_ivp starts from a known value and follows rates of change.',
      'Drag': 'Air slowing a moving object. A vacuum removes that effect.',
      'Frozen model': 'A model used without changing what it learned. It cannot learn a new input by replaying the same prediction.'},
     'Compare where the ball lands with and without air. Closer means a shorter horizontal trip, same place means equal range, and farther means a longer trip. Only air resistance changes.',
     'In the practice code, vy is a speed and k sets the strength of drag. Use * for a product and + or − for the direction of the change. A chart displays results. A solver follows a rule. A model learns from training rows.'),
    ('Can a program learn a price?',
     'A weight is an adjustable number. Think of guessing a unit price from a receipt. If you know the quantity and the bill exactly, division is enough. PyTorch helps when many weights jointly affect the answer. It can calculate how to adjust them.',
     {'Loss': 'A score for how badly the prediction missed. Squaring the miss makes larger errors count more.',
      'Gradient': 'How loss changes as a weight increases a little. A negative value suggests raising the weight to reduce loss.',
      'Optimiser': 'A tool that uses gradients to adjust weights. The learning rate controls the step size. loss.backward() computes gradients and optimiser.step() applies the update.'},
     'The weight w scales a prediction. Increase makes a positive prediction larger, decrease makes it smaller and stay still leaves it alone. Compare the starting prediction with the target before guessing.',
     'The update subtracts rate times grad from w. Changing the sign reverses the step. Leaving out rate loses control of its size. To test momentum alone keep the examples, starting weight and other settings fixed.'),
    ('How much for three tickets?',
     'If you only need one bill, use ordinary arithmetic. To keep a formula you can inspect and reuse, SymPy lets you work with letters before inserting numbers. Here we supply the ticket rule. In the experiment Python also searches several possible rules.',
     {'Symbol': 'A name that stands for an unknown or changing value.',
      'Factor': 'One part of a product. In t × t × g there are three factors.',
      'Coefficient': 'A number multiplying an expression. The search fits this number to the examples.'},
     'Yes means the Earth measurements identify one unique rule. No means different rules could match them equally well. Imagine never changing the ticket count. Several pricing rules could give that one total.',
     'The @ operator between two one-dimensional arrays takes a dot product. A dot product multiplies matching entries and adds the results. With x = [2, 4], x @ x gives 2 × 2 + 4 × 4. d @ d uses the other column. len counts entries. Changing an input on which two rules disagree helps distinguish them.'),
    ('Will a taxi fare travel well?',
     'With a published price list you can calculate the fare directly. If all you have is a few receipts, scikit-learn can fit a line to estimate the next fare. A second city might charge a different rate. A model that only sees distance cannot tell the cities apart.',
     {'Fit': 'Learn from paired inputs X and known answers y.',
      'Predict': 'Use the learned rule to estimate answers for new inputs. print only displays information.',
      'Generalisation': 'How well a learned rule works on examples outside training. Check it against new known answers.'},
     'Imagine leaving a round track in a straight line. Inside means closer to the centre, on means the same distance and outside means farther away. Euler uses the current direction for its first step. This optional guess concerns the simulation. The model check is about new data.',
     'In the optional orbit example mu describes gravity and r is a radius. In Python / divides, * multiplies, and ** 0.5 takes a square root. Parentheses decide which result gets that power.')
]
