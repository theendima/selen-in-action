from selene import browser, be, have
import pytest

def test_complete():
    browser.open('/')
    browser.element("#firstName").should(be.blank).type('ivan')
    browser.element("#lastName").should(be.blank).type('navi')
    browser.element("#userEmail").should(be.blank).type('ivannavi@mail.ru')
    browser.element('label[for="gender-radio-1"]').click()
    browser.element("#userNumber").should(be.blank).type('+373533103')




