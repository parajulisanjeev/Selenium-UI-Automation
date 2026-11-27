
import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    # Start a new Chrome browser for each test
    browser = webdriver.Chrome()
    browser.maximize_window()

    # Provide browser to the test
    try:
        yield browser
    finally:
        # Close browser after each test
        browser.quit()