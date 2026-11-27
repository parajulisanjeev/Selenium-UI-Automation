
from pages.login_page import LoginPage


# TC_LOGIN_001
def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.open()

    login_page.login("standard_user", "secret_sauce")

    assert login_page.is_login_successful()


# TC_LOGIN_002
def test_invalid_login(driver):
    login_page = LoginPage(driver)
    login_page.open()

    login_page.login("invalid_user", "wrong_password")

    error = login_page.get_error_message()

    assert "Username and password do not match" in error


# TC_LOGIN_003
def test_empty_username(driver):
    login_page = LoginPage(driver)
    login_page.open()

    login_page.login("", "secret_sauce")

    error = login_page.get_error_message()

    assert "Username is required" in error


# TC_LOGIN_004
def test_empty_password(driver):
    login_page = LoginPage(driver)
    login_page.open()

    login_page.login("standard_user", "")

    error = login_page.get_error_message()

    assert "Password is required" in error