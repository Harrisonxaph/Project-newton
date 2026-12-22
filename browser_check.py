"""Optional offline UI regression. Requires Playwright and local Chromium."""
from shutil import which
from playwright.sync_api import sync_playwright

url = 'https://newton.test/'
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=which('chromium'))
    for width in (375, 390, 820):
        context = browser.new_context(viewport=dict(width=width, height=1000),
                                offline=True, reduced_motion='reduce' if width == 375 else 'no-preference', has_touch=True)
        page = context.new_page()
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        if width == 375:
            page.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw Error()}})")
        page.route(url, lambda route: route.fulfill(path='Newton.html', content_type='text/html'))
        page.route(url+'Newton-02.html', lambda route: route.fulfill(
            path='Newton-02.html', content_type='text/html'))
        page.route(url+'Newton-03.html', lambda route: route.fulfill(
            path='Newton-03.html', content_type='text/html'))
        page.route(url+'Newton-04.html', lambda route: route.fulfill(
            path='Newton-04.html', content_type='text/html'))
        page.route(url+'Newton-05.html', lambda route: route.fulfill(
            path='Newton-05.html', content_type='text/html'))
        page.route(url+'Newton-06.html', lambda route: route.fulfill(
            path='Newton-06.html', content_type='text/html'))
        page.goto(url)
        def check():
            assert not errors, errors
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            assert page.evaluate("""[...document.querySelectorAll('input,textarea,button,select,summary')]
                .every(e=>!e.offsetWidth || (e.offsetWidth>=44 && e.offsetHeight>=44))""")
        def playback(first):
            buttons = page.locator('.timeline button')
            buttons.nth(2).click()
            assert page.inner_text('.timeline span').startswith(str(first)+' /')
            buttons.first.click()
            page.wait_for_function('''n => parseInt(document.querySelector(
                '.timeline span').textContent) > n''', arg=first, timeout=3000)
            buttons.nth(1).click()
            check()

        def practice(answer, option):
            for summary in page.locator('#guide summary').all():
                if not summary.evaluate('e=>e.parentElement.open'):
                    summary.click()
            page.locator('#guide .pager button').last.click()
            assert '2 / 3' in page.inner_text('.walk')
            page.locator('#guide .pager button').last.click()
            assert '3 / 3' in page.inner_text('.walk')
            page.click('#guide .hint')
            page.fill('#quantity', '99')
            page.select_option('#expression', value=str((option+1)%3))
            page.press('#quantity', 'Enter')
            assert 'Recheck the calculation' in page.inner_text('.outcome')
            assert 'Mastered' not in page.inner_text('#academyStatus')
            page.fill('#quantity', answer)
            page.select_option('#expression', value=str((option+1)%3))
            page.press('#quantity', 'Enter')
            assert 'Recheck the Python' in page.inner_text('.outcome')
            assert 'Mastered' not in page.inner_text('#academyStatus')
            page.select_option('#expression', value=str(option))
            page.press('#quantity', 'Enter')
            assert 'Practice passed' in page.inner_text('.outcome')
            page.fill('#quantity', '99')
            page.press('#quantity', 'Enter')
            assert 'Recheck the calculation' in page.inner_text('.outcome')
            assert 'Practice passed' in page.inner_text('.outcome')
            if width != 375:
                assert 'Mastered' in page.inner_text('#academyStatus')
            check()

        check()
        page.keyboard.press('Tab')
        assert page.evaluate('document.activeElement.textContent') == '← Academy'
        page.keyboard.press('Tab')
        page.focus('#choice')
        page.keyboard.press('End')
        page.keyboard.press('Tab')
        page.keyboard.type('   ')
        page.focus('#reason')
        page.keyboard.type('I expect both lines to agree.')
        page.keyboard.press('Tab')
        page.keyboard.press('Enter')
        check()
        assert page.locator('#rows tr').count() == 5
        assert page.locator('#review').is_hidden()
        assert '-2.453' in page.inner_text('#numbers')
        page.focus('#tick')
        page.keyboard.press('ArrowRight')
        assert page.inner_text('#clock') == '0.05 s'
        page.press('#step','Enter')
        assert page.inner_text('#clock') == '0.10 s'
        assert page.get_attribute('#tick', 'aria-valuetext') == '0.10 seconds'
        page.select_option('#speed','2')
        page.click('#play')
        page.wait_for_function('document.querySelector("#tick").valueAsNumber > 2')
        page.click('#pause')
        assert page.evaluate('frame===null')
        page.press('#tick','End')
        assert '44.145' in page.inner_text('#numbers')
        assert '17.168' in page.inner_text('#errors')
        page.locator('#results section').first.screenshot(path=f'/tmp/earth-{width}.png')
        page.click('#replay')
        assert float(page.input_value('#tick')) < 60
        page.click('#pause')
        for summary in page.locator('summary').all():
            summary.click()
        for tab in page.locator('#tabs button').all():
            tab.click()
            check()
        page.select_option('#heldOut',index=3)
        page.select_option('#tool',index=2)
        page.click('#transfer button')
        page.press('#tick','End')
        assert '7.290' in page.inner_text('#numbers')
        assert '2.835' in page.inner_text('#errors')
        assert page.inner_text('#score').count('Correct') == 2
        if width != 375:
            assert ('Complete' in page.inner_text('#academyStatus')) == (True)
        check()
        page.locator('#results section').first.screenshot(path=f'/tmp/moon-{width}.png')
        if width != 375:
            page.reload()
            assert 'Moon' in page.inner_text('#heading')
        else:
            assert 'unavailable' in page.inner_text('#storage')
        page.click('#switch')
        assert 'Earth' in page.inner_text('#heading')
        practice('36', 1)
        page.locator('#guide').screenshot(path=f'/tmp/guide-{width}.png')
        page.click('#clear')
        assert page.is_hidden('#results') and not page.input_value('#reason')
        page.reload()
        assert page.is_visible('#guess')
        check()
        if width == 820:
            page.evaluate("localStorage.setItem('newton.freefall.m1', 'true')")
            page.reload()
            page.select_option('#choice', index=2)
            page.fill('#reason', 'Distance grows quadratically.')
            page.click('#predict button')
            page.reload()
            assert page.is_visible('#transfer')
            assert 'quadratically' in page.inner_text('#journal')
        page.click('a[href="Newton-02.html"]')
        check()
        assert page.is_hidden('#lab')
        page.focus('#pick')
        page.keyboard.press('ArrowDown')
        page.keyboard.press('Tab')
        page.keyboard.type('The arithmetic stays the same.')
        page.keyboard.press('Tab')
        page.keyboard.press('Enter')
        assert page.is_visible('#lab')
        assert page.locator('#trials tr').count() == 6
        for index, count in enumerate([5, 1000, 100000]):
            page.select_option('#size', index=index)
            assert f'All {count} squared' in page.inner_text('#ratio')
            check()
        page.select_option('#size', index=1)
        page.locator('#lab section').first.screenshot(path=f'/tmp/timing-{width}.png')
        for index, error in enumerate(['0.000', '0.500', '0.962', '0.417']):
            page.select_option('#condition', index=index)
            assert page.inner_text('#result').endswith(error+' m.')
            assert page.locator('#readings tr').count() == 5
            check()
        page.locator('#lab section').nth(1).screenshot(path=f'/tmp/sensor-{width}.png')
        for summary in page.locator('summary').all():
            summary.click()
            check()
        for effect, fix, expected in [(2, 1, 'Try again.'), (1, 2, 'Correct.')]:
            page.select_option('#effect', index=effect)
            assert not page.inner_text('#grade')
            page.select_option('#fix', index=fix)
            page.click('#quiz button')
            assert page.inner_text('#grade').count(expected) == 2
            if width != 375:
                assert ('Complete' in page.inner_text('#academyStatus')) == (expected == 'Correct.')
        playback(1)
        assert 'sensor' in page.inner_text('#sampleInfo')
        practice('2', 0)
        page.click('#reset')
        assert page.is_hidden('#lab') and not page.input_value('#why')
        page.click('a[href="Newton-03.html"]')
        check()
        assert page.is_hidden('#lab')
        page.select_option('#pick', index=1)
        page.fill('#why', 'Drag slows horizontal motion.')
        page.press('#guess button', 'Enter')
        assert 'Correct' in page.inner_text('#feedback')
        page.press('#step', 'Enter')
        assert page.inner_text('#clock') == '0.050 s'
        page.click('#play')
        page.wait_for_function('document.querySelector("#tick").valueAsNumber > 1')
        page.click('#pause')
        page.press('#tick', 'End')
        assert 'Landed' in page.inner_text('#readout')
        page.click('#replay')
        page.click('#pause')
        assert float(page.input_value('#tick')) < 66
        page.press('#tick', 'Home')
        for _ in range(4):
            page.press('#tick', 'PageUp')
        for index, distance in enumerate(['39.144', '26.871', '17.717']):
            page.select_option('#drag', index=index)
            for method in ('DOP853', 'RK45'):
                page.select_option('#solver', label=method)
                assert 'Selected '+distance in page.inner_text('#landing')
                assert page.locator('#metrics tr').count() == 2
                check()
        assert '6.588' in page.inner_text('#failure')
        assert page.locator('#heights tr').count() == 3
        assert page.input_value('#testDrag') == page.input_value('#drag')
        page.select_option('#testDrag', index=0)
        assert page.inner_text('#heights').count('< 1e-10') == 3
        assert page.input_value('#drag').startswith('0 ·')
        page.select_option('#testDrag', index=2)
        assert '6.588' in page.inner_text('#heights')
        check()
        page.locator('#lab section').nth(2).screenshot(path=f'/tmp/model-{width}.png')
        page.locator('#lab section').first.screenshot(path=f'/tmp/flight-{width}.png')
        page.locator('#lab section').nth(1).screenshot(path=f'/tmp/solver-{width}.png')
        for summary in page.locator('summary').all():
            summary.click()
            check()
        page.select_option('#fix', index=2)
        page.select_option('#apex', index=1)
        page.click('#quiz button')
        assert page.inner_text('#grade').count('Correct.') == 2
        if width != 375:
            assert ('Complete' in page.inner_text('#academyStatus')) == (True)
        practice('−12.81', 2)
        page.click('#reset')
        assert page.is_hidden('#lab') and not page.input_value('#why')
        page.click('a[href="Newton-04.html"]')
        check()
        assert page.is_hidden('#lab')
        page.select_option('#pick', index=1)
        page.fill('#why', 'Too short a drop.')
        page.press('#guess button', 'Enter')
        assert '0.395805' in page.inner_text('#update')
        assert '0.1361434' in page.inner_text('#progress')
        assert '5.588 m' in page.inner_text('#initial')
        page.locator('#network button').last.click()
        assert '5.588 m' in page.inner_text('#signal')
        page.select_option('#signalRow', index=2)
        assert '1.397 m' in page.inner_text('#signal')
        page.select_option('#signalRow', index=4)
        page.press('#step', 'ArrowRight')
        assert page.inner_text('#counter') == '2 / 30'
        page.click('#prev')
        page.select_option('#change', 'optimiser')
        assert 'Equal error' in page.inner_text('#summary')
        page.click('#next')
        page.select_option('#side', index=1)
        assert 'Direction = 0.8' in page.inner_text('#gradient')
        page.locator('#lab section').nth(1).screenshot(path=f'/tmp/update-{width}.png')
        page.click('#last')
        for change in ('loss', 'optimiser', 'activation'):
            page.select_option('#change', change)
            for seed in range(3):
                page.select_option('#seed', index=seed)
                assert page.locator('#rows tr').count() == 5
                assert page.locator('#seeds tr').count() == 3
                check()
        page.locator('#lab section').first.screenshot(path=f'/tmp/learn-{width}.png')
        for summary in page.locator('summary').all():
            summary.click()
            check()
        page.select_option('#bound', index=2)
        page.select_option('#control', index=1)
        page.click('#quiz button')
        assert page.inner_text('#grade').count('Correct.') == 2
        if width != 375:
            assert ('Complete' in page.inner_text('#academyStatus')) == (True)
        playback(1)
        assert page.inner_text('.timeline span') == page.inner_text('#counter')
        practice('0,7', 1)
        page.click('#reset')
        assert page.is_hidden('#lab') and not page.input_value('#why')
        page.click('a[href="Newton-05.html"]')
        check()
        assert page.is_hidden('#lab')
        page.select_option('#pick', index=2)
        page.fill('#why', 'Gravity stays fixed.')
        page.press('#guess button', 'Enter')
        assert 'Correct' in page.inner_text('#answer')
        for train, limit, answer in [(0, 1, 3), (0, 0, 3), (1, 0, 2), (1, 1, 2)]:
            page.select_option('#train', index=train)
            page.select_option('#limit', index=limit)
            assert page.is_hidden('#test')
            assert page.inner_text('#winner') in page.inner_text('#frozen')
            assert page.locator('#scores tr').count() == (9 if limit else 5)
            page.select_option('#prediction', index=answer)
            page.press('#transfer button', 'Enter')
            assert 'Correct' in page.inner_text('#verdict')
            assert '7.290' in page.inner_text('#numbers')
            for world in [0, 1, 2]:
                page.select_option('#world', index=world)
                check()
        assert '0.500 × g × t²' in page.inner_text('#winner')
        page.locator('#lab section').first.screenshot(path=f'/tmp/search-{width}.png')
        page.locator('#lab section').nth(2).screenshot(path=f'/tmp/moon-test-{width}.png')
        page.press('#tick', 'Home')
        assert page.inner_text('#clock') == '0.00 s'
        for summary in page.locator('summary').all():
            summary.click()
            check()
        page.select_option('#evidence', index=2)
        page.select_option('#operator', index=1)
        page.click('#quiz button')
        assert page.inner_text('#grade').count('Correct.') == 2
        if width != 375:
            assert ('Complete' in page.inner_text('#academyStatus')) == (True)
        playback(1)
        assert int(page.input_value('#tick')) > 1
        practice('1.5', 2)
        page.click('#reset')
        assert page.is_hidden('#lab') and not page.input_value('#why')
        page.click('a[href="Newton-06.html"]')
        check()

        def launch(page=page):
            page.select_option('#pick', index=3)
            page.fill('#why', 'A tangent leaves the circle.')
            page.press('#guess button', 'Enter')
            assert page.is_hidden('#world')
            assert 'Correct' in page.inner_text('#feedback')

        launch()
        assert page.input_value('#tick') == '0'
        page.press('#next', 'Enter')
        assert page.inner_text('#clock').startswith('1 /')
        page.click('#play')
        page.click('#pause')
        page.click('#end')
        for n in ('32', '512', '128'):
            page.select_option('#steps', label=n)
            for method in ('Euler', 'Verlet'):
                page.select_option('#method', label=method)
                assert method in page.inner_text('#position')
                check()
            page.click('#save')
        assert '50.420' in page.inner_text('#metrics')
        assert 'e-' in page.inner_text('#metrics')
        assert page.locator('#journal p').count() == 3
        page.locator('#lab section').first.screenshot(path=f'/tmp/orbit-{width}.png')
        if width != 375:
            page.reload()
            launch()
            assert page.locator('#journal p').count() == 3
        else:
            assert 'unavailable' in page.inner_text('#notice')
        page.select_option('#period', index=1)
        page.select_option('#tool', index=2)
        page.fill('#reason', 'The known parameters give an exact result.')
        page.click('#transfer button')
        assert page.inner_text('#grade').count('Correct.') == 2
        if width != 375:
            assert ('Complete' in page.inner_text('#academyStatus')) == (True)
        assert '30360.860' in page.inner_text('#comparison')
        page.locator('#lab section').nth(3).screenshot(path=f'/tmp/transfer-{width}.png')
        practice('3', 0)
        page.click('#mars')
        assert 'Mars' in page.inner_text('#heading')
        page.click('#save')
        assert page.locator('#journal p').count() == 4
        if width != 375:
            page.reload()
            launch()
            assert 'Mars' not in page.inner_text('#journal')
            page.select_option('#period', index=2)
            page.select_option('#tool', index=1)
            page.fill('#reason', 'Check the unfamiliar planet.')
            page.click('#transfer button')
            assert page.inner_text('#grade').count('Try again') == 2
            assert 'Mars' in page.inner_text('#journal')
            page.fill('#reason', 'Revised explanation')
            assert page.is_visible('#review') and not page.inner_text('#grade')
        for summary in page.locator('summary').all():
            summary.click()
            check()
        page.click('#reset')
        assert page.is_hidden('#lab') and not page.input_value('#why')
        launch()
        page.click('#next')
        assert page.input_value('#tick') == '1'
        page.reload()
        launch()
        assert not page.locator('#journal p').count()
        if width != 375:
            other = page.context.new_page()
            other.route(url+'Newton-06.html', lambda route: route.fulfill(
                path='Newton-06.html', content_type='text/html'))
            other.goto(url+'Newton-06.html')
            launch(other)
            for tab, size in [(page, '32'), (other, '512')]:
                tab.select_option('#steps', label=size)
                tab.click('#save')
            for tab in (page, other):
                tab.locator('#journal p').nth(1).wait_for(timeout=3000)
                assert '32 steps' in tab.inner_text('#journal')
                assert '512 steps' in tab.inner_text('#journal')
            page.reload()
            launch()
            assert page.locator('#journal p').count() == 2
            page.click('#reset')
            other.locator('#journal p').first.wait_for(state='detached', timeout=3000)
            other.select_option('#steps', label='128')
            other.click('#save')
            page.reload()
            launch()
            assert page.locator('#journal p').count() == 1
            assert '128 steps' in page.inner_text('#journal')
            other.close()
            page.evaluate('''localStorage.setItem("newton.orbits.v1",
                JSON.stringify(["Earth · old run", "Mars · old run"]))''')
            page.reload()
            launch()
            assert 'Earth · old run' in page.inner_text('#journal')
            assert 'Mars · old run' not in page.inner_text('#journal')
            page.click('#reset')
            assert page.evaluate("localStorage.getItem('newton.orbits.v1')") is None
        check()
        context.close()
        print(width, 'passed')
    browser.close()
