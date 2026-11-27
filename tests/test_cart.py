
from decimal import Decimal

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


def login_to_inventory(driver):
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")

    assert login.is_login_successful()

    return InventoryPage(driver)


# TC_CART_001 - Add one product
def test_add_single_product(driver):
    inventory = login_to_inventory(driver)

    inventory.add_product_to_cart(
        "sauce-labs-backpack"
    )

    assert inventory.get_cart_count() == 1

    inventory.open_cart()
    cart = CartPage(driver)

    assert cart.get_page_title() == "Your Cart"
    assert len(cart.get_cart_items()) == 1
    assert cart.get_cart_items()[0]["name"] == (
        "Sauce Labs Backpack"
    )


# TC_CART_002 - Add two products
def test_add_multiple_products(driver):
    inventory = login_to_inventory(driver)

    inventory.add_product_to_cart(
        "sauce-labs-backpack"
    )
    inventory.add_product_to_cart(
        "sauce-labs-bike-light"
    )

    assert inventory.get_cart_count() == 2

    inventory.open_cart()
    cart = CartPage(driver)

    assert len(cart.get_cart_items()) == 2


# TC_CART_003 - Verify product details
def test_cart_product_details(driver):
    inventory = login_to_inventory(driver)

    inventory.add_product_to_cart(
        "sauce-labs-backpack"
    )

    inventory.open_cart()
    cart = CartPage(driver)

    items = cart.get_cart_items()

    assert len(items) == 1
    assert items[0]["name"] == "Sauce Labs Backpack"
    assert items[0]["price"] == Decimal("29.99")
    assert items[0]["quantity"] == 1


# TC_CART_004 - Remove one product
def test_remove_product(driver):
    inventory = login_to_inventory(driver)

    inventory.add_product_to_cart(
        "sauce-labs-backpack"
    )
    inventory.add_product_to_cart(
        "sauce-labs-bike-light"
    )

    inventory.open_cart()
    cart = CartPage(driver)

    cart.remove_product(
        "sauce-labs-backpack"
    )

    items = cart.get_cart_items()
    names = [item["name"] for item in items]

    assert "Sauce Labs Backpack" not in names
    assert "Sauce Labs Bike Light" in names
    assert len(items) == 1
    assert cart.get_cart_count() == 1


# TC_CART_005 - Remove all products
def test_remove_all_products(driver):
    inventory = login_to_inventory(driver)

    inventory.add_product_to_cart(
        "sauce-labs-backpack"
    )
    inventory.add_product_to_cart(
        "sauce-labs-bike-light"
    )

    inventory.open_cart()
    cart = CartPage(driver)

    cart.remove_product(
        "sauce-labs-backpack"
    )
    cart.remove_product(
        "sauce-labs-bike-light"
    )

    assert len(cart.get_cart_items()) == 0
    assert cart.get_cart_count() == 0
