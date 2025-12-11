from selene import browser, be, have
import pytest

def test_complete_todo():
    browser.open('/')
    browser.element('#new-todo').should(be.visible)
    browser.element('#new-todo').type('a').press_enter()
    browser.element('#new-todo').type('b').press_enter()
    browser.element('#new-todo').type('c').press_enter()
    browser.all('#todo-list li').should(have.size(3))


