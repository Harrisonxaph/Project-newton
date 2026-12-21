"""Optional offline UI regression. Requires Playwright and local Chromium."""
from shutil import which
from playwright.sync_api import sync_playwright

url = 'https://newton.test/'
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=which('chromium'))
    for width in (375, 390, 820):
        page = browser.new_page(viewport=dict(width=width, height=1000),
                                offline=True, reduced_motion='reduce' if width == 375 else 'no-preference', has_touch=True)
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        if width == 375:
            page.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw Error()}})")
        page.route(url, lambda route: route.fulfill(path='Newton.html', content_type='text/html'))
        page.goto(url)
        def check():
            assert not errors, errors
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            assert page.evaluate("""[...document.querySelectorAll('input,textarea,button,select,summary')]
                .every(e=>!e.offsetWidth || (e.offsetWidth>=44 && e.offsetHeight>=44))""")
        check()
        page.keyboard.press('Tab')
        assert page.evaluate('document.activeElement.id') == 'choice'
        page.keyboard.press('End')
        page.keyboard.press('Tab')
        page.keyboard.type('   ')
        page.click('#predict button')
        assert page.is_hidden('#results')
        assert page.eval_on_selector('#reason', 'e => e.validity.customError')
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
        page.select_option('#slopes',index=3)
        page.select_option('#tool',index=2)
        page.click('#transfer button')
        page.press('#tick','End')
        assert '7.290' in page.inner_text('#numbers')
        assert '2.835' in page.inner_text('#errors')
        assert page.inner_text('#feedback').count('Correct') == 2
        check()
        page.locator('#results section').first.screenshot(path=f'/tmp/moon-{width}.png')
        if width != 375:
            page.reload()
            assert 'Moon' in page.inner_text('#heading')
        else:
            assert 'unavailable' in page.inner_text('#storage')
        page.click('#switch')
        assert 'Earth' in page.inner_text('#heading')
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
        page.close()
        print(width, 'passed')
    browser.close()
