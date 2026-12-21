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
    server.shutdown()
    server.server_close()
    context.set_offline(True)
    for width in [375, 390, 820]:
        page.set_viewport_size(dict(width=width, height=920))
        assert page.goto(url).from_service_worker
        assert page.locator('li a').count() == 6
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert page.evaluate("""[...document.querySelectorAll('a,summary')]
            .every(e=>e.offsetHeight>=44 && e.offsetWidth>=44)""")
        page.screenshot(path=f'/tmp/home-{width}.png', full_page=True)
    for i in range(6):
        page.locator('li a').nth(i).click()
        assert page.title().startswith('Newton')
        page.locator('nav a').click()
        assert '0 of 6' in page.inner_text('#count')
    page.locator('li a').nth(3).click()
    page.select_option('#pick', index=1)
    page.fill('#why', 'It underestimates distance.')
    page.click('#guess button')
    page.select_option('#change', 'activation')
    page.click('#last')
    page.locator('nav a').click()
    assert 'Resume lesson 04' in page.inner_text('#resume')
    # A second lesson can be in progress without losing the first checkpoint.
    page.locator('li a').nth(1).click()
    page.select_option('#pick', index=1)
    page.fill('#why', 'Compare both methods.')
    page.click('#guess button')
    page.locator('nav a').click()
    assert 'Resume lesson 02' in page.inner_text('#resume')
    page.locator('li a').nth(3).click()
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
    page.fill('#quantity', '0.7')
    page.select_option('#expression', value='1')
    page.press('#quantity', 'Enter')
    assert 'Mastered' in page.inner_text('#academyStatus')
    page.locator('nav a').click()
    assert '1 of 6 complete · 1 mastered' in page.inner_text('#count')
    assert 'Resume lesson 02' in page.inner_text('#resume')
    page.click('#resume')
    assert page.is_visible('#lab')
    other = context.new_page()
    other.goto(url+'Newton-02.html#resume')
    other.click('#reset')
    page.locator('nav a').click()
    assert page.locator('li em').nth(1).inner_text() == 'Not started'
    other.close()
    page.locator('li a').nth(3).click()
    page.click('#reset')
    page.locator('nav a').click()
    assert '0 of 6' in page.inner_text('#count')
    # Existing M7 completion records remain complete but do not grant practice.
    page.evaluate("localStorage.setItem('newton.academy.1.done','1')")
    page.reload()
    assert page.inner_text('#count') == '1 of 6 complete · 0 mastered'
    assert page.locator('li em').first.inner_text() == '✓ Complete'
    assert not errors, errors
    browser.close()
    print('Offline navigation, dashboard, resume, grading and reset passed')
