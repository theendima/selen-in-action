from selene import browser, be, have
import pytest

@pytest.fixture
def setup_browser():
    browser.config.window_width = 800
    browser.config.window_height = 600
    yield
    browser.quit()

def test_complete_todo():
    browser.config.base_url='https://duckduckgo.com/'
    browser.open('')

    #browser.element("№")
    #browser.all(selectors)
    browser.element('#searchbox_input').should(be.blank).type('hello world test').press_enter()
    browser.element('input[name="q"]').should(have.value('hello world test'))