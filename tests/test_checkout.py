
from decimal import Decimal

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def prepare_checkout(driver, two_products=False):
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")

    assert login.is_login_successful()

    inventory = InventoryPage(driver)
    inventory.add_product_to_cart("sauce-labs-backpack")

    if two_products:
        inventory.add_product_to_cart("sauce-labs-bike-light")

    inventory.open_cart()

    cart = CartPage(driver)
    cart.start_checkout()

    return CheckoutPage(driver)


# TC_CHECKOUT_001 - Successful checkout
def test_successful_checkout(driver):
    checkout = prepare_checkout(driver)

    checkout.fill_information(
        "Test", "Customer", "12345"
    )
    checkout.continue_checkout()
    checkout.wait_for_overview()

    assert checkout.get_order_product_names() == [
        "Sauce Labs Backpack"
    ]

    checkout.finish_order()

    assert checkout.get_confirmation_message() == (
        "Thank you for your order!"
    )


# TC_CHECKOUT_002 - Empty first name
def test_empty_first_name(driver):
    checkout = prepare_checkout(driver)

    checkout.fill_information(
        "", "Customer", "12345"
    )
    checkout.continue_checkout()

    assert "First Name is required" in (
        checkout.get_error_message()
    )
    assert "checkout-step-one.html" in driver.current_url


# TC_CHECKOUT_003 - Empty last name
def test_empty_last_name(driver):
    checkout = prepare_checkout(driver)

    checkout.fill_information(
        "Test", "", "12345"
    )
    checkout.continue_checkout()

    assert "Last Name is required" in (
        checkout.get_error_message()
    )
    assert "checkout-step-one.html" in driver.current_url


# TC_CHECKOUT_004 - Empty postal code
def test_empty_postal_code(driver):
    checkout = prepare_checkout(driver)

    checkout.fill_information(
        "Test", "Customer", ""
    )
    checkout.continue_checkout()

    assert "Postal Code is required" in (
        checkout.get_error_message()
    )
    assert "checkout-step-one.html" in driver.current_url


# TC_CHECKOUT_005 - Verify order summary
def test_checkout_order_summary(driver):
    checkout = prepare_checkout(
        driver, two_products=True
    )

    checkout.fill_information(
        "Test", "Customer", "12345"
    )
    checkout.continue_checkout()
    checkout.wait_for_overview()

    names = checkout.get_order_product_names()

    assert set(names) == {
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light"
    }

    totals = checkout.get_order_totals()

    assert totals["subtotal"] == Decimal("39.98")
    assert totals["tax"] >= Decimal("0.00")
    assert totals["total"] == (
        totals["subtotal"] + totals["tax"]
    )
