
from decimal import Decimal

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def login_and_open_inventory(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    assert login_page.is_login_successful()

    return InventoryPage(driver)


# TC_INV_001 - Verify inventory page title
def test_inventory_page_title(driver):
    inventory = login_and_open_inventory(driver)

    assert inventory.get_page_title() == "Products"


# TC_INV_002 - Verify product count
def test_product_count(driver):
    inventory = login_and_open_inventory(driver)

    assert inventory.get_product_count() == 6


# TC_INV_003 - Verify product names and prices
def test_product_names_and_prices(driver):
    inventory = login_and_open_inventory(driver)

    actual_products = {
        product["name"]: product["price"]
        for product in inventory.get_products()
    }

    expected_products = {
        "Sauce Labs Backpack": Decimal("29.99"),
        "Sauce Labs Bike Light": Decimal("9.99"),
        "Sauce Labs Bolt T-Shirt": Decimal("15.99"),
        "Sauce Labs Fleece Jacket": Decimal("49.99"),
        "Sauce Labs Onesie": Decimal("7.99"),
        "Test.allTheThings() T-Shirt (Red)": Decimal("15.99")
    }

    assert actual_products == expected_products


# TC_INV_004 - Sort price low to high
def test_sort_price_low_to_high(driver):
    inventory = login_and_open_inventory(driver)

    inventory.sort_products("lohi")

    prices = inventory.get_product_prices()

    assert inventory.get_selected_sort() == "lohi"
    assert prices == sorted(prices)


# TC_INV_005 - Sort price high to low
def test_sort_price_high_to_low(driver):
    inventory = login_and_open_inventory(driver)

    inventory.sort_products("hilo")

    prices = inventory.get_product_prices()

    assert inventory.get_selected_sort() == "hilo"
    assert prices == sorted(prices, reverse=True)