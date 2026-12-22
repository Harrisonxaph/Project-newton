"""Serve only the public academy assets under the Pages path, then go offline."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from shutil import copy, which
from tempfile import TemporaryDirectory
from threading import Thread

from playwright.sync_api import sync_playwright


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


with TemporaryDirectory() as root, sync_playwright() as pw:
    site = Path(root) / 'Project-newton'
    site.mkdir()
    for pattern in ['index.html', 'Newton*.html', 'icon-*.png', 'manifest.webmanifest', 'sw.js']:
        for file in Path('.').glob(pattern):
            copy(file, site)
    server = ThreadingHTTPServer(('127.0.0.1', 0),
                                 lambda *args: Handler(*args, directory=root))
    Thread(target=server.serve_forever, daemon=True).start()
    url = f'http://127.0.0.1:{server.server_port}/Project-newton/'
    browser = pw.chromium.launch(executable_path=which('chromium'))
    context = browser.new_context(has_touch=True)
    page = context.new_page()
    page.set_default_timeout(4000)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(url)
    page.get_by_text('Offline ready', exact=True).wait_for(timeout=8000)
    page.wait_for_function('!!navigator.serviceWorker.controller')
    assert page.evaluate('navigator.serviceWorker.controller.scriptURL') == url+'sw.js'
    # Simulate the next release in this temporary site only.
    worker = site / 'sw.js'
    worker.write_text(worker.read_text().replace('newton:', 'newton:release2:'))
    home = site / 'index.html'
    home.write_text(home.read_text().replace('<main>', '<main data-release="2">'))
    page.evaluate("localStorage.setItem('newton.academy.last','2')")
    page.evaluate('navigator.serviceWorker.ready.then(r=>r.update()).then(()=>true)')
    page.locator('#upgrade').wait_for(state='visible')
    assert page.locator('main').get_attribute('data-release') is None
    page.click('#applyUpdate')
    page.locator('main[data-release="2"]').wait_for()
    assert page.evaluate("localStorage.getItem('newton.academy.last')") == '2'
    server.shutdown()
    server.server_close()
    context.set_offline(True)
    for width in [375, 390, 820]:
        page.set_viewport_size(dict(width=width, height=920))
        assert page.goto(url).from_service_worker
        assert page.locator('li a').count() == 7
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert page.evaluate("""[...document.querySelectorAll('a,summary')]
            .every(e=>e.offsetHeight>=44 && e.offsetWidth>=44)""")
        page.screenshot(path=f'/tmp/home-{width}.png', full_page=True)
    for i in range(7):
        page.locator('li a').nth(i).click()
        assert page.title().startswith('Newton')
        page.locator('nav a').click()
        assert '0 of 7' in page.inner_text('#count')
    page.locator('li a').nth(4).click()
    page.select_option('#pick', index=1)
    page.fill('#why', 'It underestimates distance.')
    page.click('#guess button')
    page.select_option('#change', 'activation')
    page.click('#last')
    page.locator('nav a').click()
    assert 'Resume lesson 04' in page.inner_text('#resume')
    # A second lesson can be in progress without losing the first checkpoint.
    page.locator('li a').nth(2).click()
    page.select_option('#pick', index=1)
    page.fill('#why', 'Compare both methods.')
    page.click('#guess button')
    page.locator('nav a').click()
    assert 'Resume lesson 02' in page.inner_text('#resume')
    page.locator('li a').nth(4).click()
    assert page.input_value('#step') == '30'
    assert page.input_value('#change') == 'activation'
    page.select_option('#bound', index=1)
    page.select_option('#control', index=1)
    page.click('#quiz button')
    assert 'Complete' not in page.inner_text('#academyStatus')
    page.select_option('#bound', index=2)
    page.click('#quiz button')
    assert 'Complete' in page.inner_text('#academyStatus')
    assert 'Mastered' not in page.inner_text('#academyStatus')
    page.select_option('#expression', value='1')
    page.click('#guide button:not([type])')
    assert 'Mastered' in page.inner_text('#academyStatus')
    page.locator('nav a').click()
    assert '1 of 7 complete · 1 mastered' in page.inner_text('#count')
    assert 'Resume lesson 02' in page.inner_text('#resume')
    page.click('#resume')
    assert page.is_visible('#lab')
    other = context.new_page()
    other.goto(url+'Newton-02.html#resume')
    other.click('#reset')
    page.locator('nav a').click()
    assert page.locator('li em').nth(2).inner_text() == 'Not started'
    other.close()
    page.locator('li a').nth(4).click()
    page.click('#reset')
    page.locator('nav a').click()
    assert '0 of 7' in page.inner_text('#count')
    # Existing M7 completion records remain complete but do not grant practice.
    page.evaluate("localStorage.setItem('newton.academy.1.done','1')")
    page.reload()
    assert page.inner_text('#count') == '1 of 7 complete · 0 mastered'
    assert page.locator('li em').nth(1).inner_text() == '✓ Complete'
    # A first-time learner can master every lesson without physics or prose.
    page.evaluate('localStorage.clear()')
    page.reload()
    assert 'Start lesson 00' in page.inner_text('#resume')
    answers = [(1, 2, 1), (3, 2, 1), (1, 2, 0), (2, 1, 2),
               (2, 1, 1), (2, 1, 2), (1, 2, 0)]
    for i, (first, second, expression) in enumerate(answers):
        page.set_viewport_size(dict(width=375, height=900))
        page.locator('li a').nth(i).click()
        assert 'M10' in page.inner_text('nav')
        assert page.locator('.terms summary').count() == 3
        page.press('.terms summary >> nth=1', 'Enter')
        assert page.locator('.terms details[open]').count() == 1
        assert page.locator('.choiceHelp').first.is_visible()
        for width in (375, 390, 820):
            page.set_viewport_size(dict(width=width, height=900))
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            if i == 2:
                page.locator('.beginner').screenshot(path=f'/tmp/m10-{width}.png')
        page.set_viewport_size(dict(width=375, height=900))
        buttons = page.locator('.replay button')
        buttons.last.click()
        assert buttons.last.inner_text() == 'Pause'
        buttons.last.click()
        buttons.nth(1).press('Enter')
        buttons.first.click()
        assert 'Step 1 of' in page.inner_text('.replay strong')
        states = []
        control_y = buttons.nth(1).bounding_box()['y'] + page.evaluate('scrollY')
        for _ in range(20):
            if buttons.nth(1).is_disabled():
                break
            buttons.nth(1).press('Enter')
            states.append(page.inner_text('.replay [role=status]'))
            y = buttons.nth(1).bounding_box()['y'] + page.evaluate('scrollY')
            assert abs(y-control_y)<1, (i,y,control_y)
        if i == 2:
            assert any('No more values' in state for state in states)
        assert 'Returned' in page.inner_text('.replay code')
        if i == 2:
            assert 'Equal medians' in page.inner_text('.choiceHelp >> nth=0')
            page.locator('form#guess').locator('..').screenshot(path='/tmp/m10-choices.png')
        page.press('#predict button' if i == 1 else '#guess button', 'Enter')
        assert page.is_visible('#guide')
        if i == 0:
            for value, expected in [('3', '[1 4 9]'), ('4', '[1 4 16]'), ('-1', '[1 4]')]:
                page.select_option('#sample', value)
                assert expected.split() == page.text_content('#result').split('→ ')[1].split()
            page.locator('nav a').click()
            page.click('#resume')
            assert page.input_value('#sample') == '-1'
            for width in (820, 390, 375):
                page.set_viewport_size(dict(width=width, height=900))
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                page.locator('#trace').screenshot(path=f'/tmp/python-{width}.png')
        elif i == 1:
            page.click('#moon')
            assert 'Moon' in page.inner_text('#heading')
        elif i == 5:
            page.click('#transfer button')
            assert 'Result' in page.inner_text('#verdict')
        elif i == 6:
            page.click('#compareMars')
            assert page.is_visible('#mars')
        assert page.evaluate("""[...document.querySelectorAll('select,textarea,input,button,summary')]
            .filter(e=>e.offsetHeight).every(e=>e.offsetHeight>=44 && e.offsetWidth>=44 &&
              (e.matches('button,summary') || e.labels.length || e.hasAttribute('aria-label')))"""), i
        page.press('#jumpPractice', 'Enter')
        assert page.evaluate('document.activeElement.id') == 'guide'
        form = page.locator('#transfer' if i in (1, 6) else '#quiz')
        fields = form.locator('select')
        fields.first.select_option(index=2 if first == 1 else 1)
        fields.last.select_option(index=second)
        form.locator('button').click()
        assert 'Complete' not in page.inner_text('#academyStatus')
        fields.first.select_option(index=first)
        form.locator('button').click()
        assert 'Complete' in page.inner_text('#academyStatus')
        page.select_option('#expression', value=str(expression))
        page.click('#guide button:not([type])')
        assert 'Mastered' in page.inner_text('#academyStatus')
        page.locator('nav a').click()
    assert page.inner_text('#count') == '7 of 7 complete · 7 mastered'
    assert not errors, errors
    browser.close()
    print('Offline navigation, dashboard, resume, grading and reset passed')
