import pytest
from selene import browser

@pytest.fixture(scope="session", autouse=True)

def setup_browser():
    browser.config.window_width = 800
    browser.config.window_height = 600
    browser.config.timeout = 10
    browser.config.base_url = 'https://todomvc.com/examples/emberjs/todomvc/dist/'

    yield

    browser.quit()