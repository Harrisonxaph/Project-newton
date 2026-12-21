"""Small worked examples, then independent transfer problems for each lesson."""


def exercises():
    return [
        dict(title='From seconds to metres',
             steps=[
                 ['Measure time', 't = 2 s', 'The ball starts from rest. Down is positive.'],
                 ['Square the input', 't² = 2 × 2 = 4 s²', 'Doubling time multiplies this feature by four.'],
                 ['Scale by gravity', 'd = (9.81 / 2) × 4 = 19.62 m', 'Acceleration times seconds squared gives metres.']],
             task='On a world with g = 8 m/s², how far does a ball fall from rest in 3 s?',
             unit='m', answer=8*3**2/2,
             code='g, t = 8, 3\ndistance = g * ____ / 2',
             options=['t * 2', 't ** 2', 't / 2'], right=1,
             hint='Use two copies of time as factors. In Python ** raises a number to a power.'),
        dict(title='How far off is the sensor?',
             steps=[
                 ['Subtract the reference', 'Readings [3, 5] − truth [2, 7] = [1, −2] m', 'Keep the sign to see which reading is too low.'],
                 ['Remove signs', '|1| + |−2| = 3 m', 'Opposite mistakes should not cancel.'],
                 ['Average', 'MAE = 3 / 2 = 1.5 m', 'Divide by the number of readings.']],
             task='A new sensor has signed errors of −3, 1 and 2 m. Find its mean absolute error.',
             unit='m', answer=(3+1+2)/3,
             code='errors = pd.Series([-3, 1, 2])\nmae = errors.____',
             options=['abs().mean()', 'mean()', 'abs().max()'], right=0,
             hint='Take each magnitude first, then average the three positive numbers.'),
        dict(title='Which way does drag act?',
             steps=[
                 ['Set the sign', 'vᵧ = −4 m/s', 'Up is positive. A falling ball has negative vertical velocity.'],
                 ['Reverse motion', '−k vᵧ = −0.5 × (−4) = +2 m/s²', 'Linear drag points up during descent.'],
                 ['Combine forces per unit mass', 'aᵧ = −9.81 + 2 = −7.81 m/s²', 'The ball still accelerates downwards.']],
             task='Now the ball rises at 6 m/s with k = 0.5 per second. Find its signed vertical acceleration.',
             unit='m/s²', answer=-9.81-.5*6,
             code='vy, k = 6, 0.5\nay = -9.81 ____',
             options=['+ k * vy', '- k', '- k * vy'], right=2,
             hint='For upward motion gravity and drag both point down. Include the minus sign.'),
        dict(title='One gradient step by hand',
             steps=[
                 ['Read the slope', 'w = 0.5, gradient = −0.2', 'A small increase in this weight will reduce the loss locally.'],
                 ['Scale the slope', 'rate × gradient = 0.3 × (−0.2) = −0.06', 'The learning rate controls the size of the move.'],
                 ['Subtract', 'new w = 0.5 − (−0.06) = 0.56', 'Plain SGD moves against the gradient.']],
             task='With weight 0.8, rate 0.2 and positive gradient 0.5, find the next weight using plain SGD.',
             unit='unitless', answer=.8-.2*.5,
             code='w, rate, grad = 0.8, 0.2, 0.5\nnew_w = ____',
             options=['w + rate * grad', 'w - rate * grad', 'w - grad'], right=1,
             hint='A positive gradient calls for a decrease. Multiply before subtracting.'),
        dict(title='Fit one multiplier',
             steps=[
                 ['Prepare a product', 'x = gt² = [2, 4] m', 'For this worked example the measured distances are [1, 2] m.'],
                 ['Multiply and sum', 'Σxd = 2 × 1 + 4 × 2 = 10 m²', 'Each observation contributes to the numerator.'],
                 ['Divide by feature energy', 'c = 10 / (2² + 4²) = 0.5', 'This is the best least-squares fit through zero for these rows.']],
             task='Given x = [2, 4] m and d = [3, 6] m, find c for d ≈ cx.',
             unit='unitless', answer=(2*3+4*6)/(2**2+4**2),
             code='x = np.array([2., 4.])\nd = np.array([3., 6.])\nc = (x @ d) / ____',
             options=['(d @ d)', 'len(x)', '(x @ x)'], right=2,
             hint='The @ operator takes a dot product of vectors. Divide by the sum of squared inputs.'),
        dict(title='Find circular speed',
             steps=[
                 ['Balance acceleration', 'v²/r = μ/r²', 'Gravity supplies the inward acceleration required for a circle.'],
                 ['Cancel one radius', 'v² = μ/r = 400 / 100 = 4 km²/s²', 'Use consistent kilometre and second units on this example world.'],
                 ['Take a square root', 'v = √4 = 2 km/s', 'Speed is the positive magnitude. Launch tangentially.']],
             task='A small world has μ = 900 km³/s². What speed maintains a circular orbit at radius 100 km?',
             unit='km/s', answer=(900/100)**.5,
             code='mu, r = 900, 100\nspeed = ____',
             options=['(mu / r) ** 0.5', 'mu / r', '(mu * r) ** 0.5'], right=0,
             hint='Divide first. The exponent 0.5 gives a square root.')
    ]
