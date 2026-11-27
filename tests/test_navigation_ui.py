
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.navigation_page import NavigationPage


def login_to_application(driver):
    login = LoginPage(driver)
    login.open()

    login.login("standard_user", "secret_sauce")

    assert login.is_login_successful()

    return InventoryPage(driver)


# TC_NAV_001 - Verify navigation menu
def test_navigation_menu(driver):
    login_to_application(driver)

    navigation = NavigationPage(driver)
    navigation.open_menu()

    assert navigation.menu_links_visible()


# TC_NAV_002 - Verify logout functionality
def test_logout(driver):
    login_to_application(driver)

    navigation = NavigationPage(driver)

    assert navigation.logout()

    username = driver.find_element(
        By.ID, "user-name"
    )

    assert username.is_displayed()


# TC_UI_001 - Verify login page UI
def test_login_page_ui(driver):
    login = LoginPage(driver)
    login.open()

    wait = WebDriverWait(driver, 10)

    username = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "user-name")
        )
    )

    password = driver.find_element(
        By.ID, "password"
    )

    login_button = driver.find_element(
        By.ID, "login-button"
    )

    assert username.is_displayed()
    assert password.is_displayed()
    assert login_button.is_displayed()
    assert login_button.is_enabled()


# TC_UI_002 - Verify inventory page UI
def test_inventory_page_ui(driver):
    inventory = login_to_application(driver)

    wait = WebDriverWait(driver, 10)

    cart = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "shopping_cart_link")
        )
    )

    sort_dropdown = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "product_sort_container")
        )
    )

    assert inventory.get_page_title() == "Products"
    assert cart.is_displayed()
    assert sort_dropdown.is_displayed()


# TC_UI_003 - Verify product card UI
def test_product_cards_ui(driver):
    login_to_application(driver)

    wait = WebDriverWait(driver, 10)

    wait.until(
        lambda d: len(
            d.find_elements(
                By.CLASS_NAME, "inventory_item"
            )
        ) == 6
    )

    items = driver.find_elements(
        By.CLASS_NAME, "inventory_item"
    )

    assert len(items) == 6

    for item in items:
        name = item.find_element(
            By.CLASS_NAME, "inventory_item_name"
        )

        price = item.find_element(
            By.CLASS_NAME, "inventory_item_price"
        )

        image = item.find_element(
            By.CSS_SELECTOR, "img"
        )

        button = item.find_element(
            By.CSS_SELECTOR,
            "button[id^='add-to-cart-']"
        )

        assert name.is_displayed()
        assert name.text.strip() != ""

        assert price.is_displayed()
        assert price.text.startswith("$")

        assert image.is_displayed()
        assert image.get_attribute("src")

        assert button.is_displayed()
        assert button.is_enabled()
