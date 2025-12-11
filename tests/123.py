from selene import browser, be, have
import pytest


@pytest.fixture(scope="function", autouse=True)
def setup_browser():
    browser.config.window_width = 1920
    browser.config.window_height = 1080
    browser.config.base_url = 'https://todomvc.com/examples/emberjs/todomvc/dist/'
    browser.config.timeout = 10

    yield

    browser.quit()


def test_complete_todo():
    browser.open('/')


    browser.element('#new-todo').should(be.visible)

    browser.element('#new-todo').double_click().type('a').press_enter()
    browser.element('#new-todo').double_click().type('b').press_enter()
    browser.element('#new-todo').double_click().type('c').press_enter()

    browser.all('#todo-list li').should(have.size(3))