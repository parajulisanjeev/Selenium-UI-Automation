
from decimal import Decimal

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    StaleElementReferenceException,
    NoSuchElementException
)


class CartPage:

    CART_TITLE = (By.CLASS_NAME, "title")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_page_title(self):
        title = self.wait.until(
            EC.visibility_of_element_located(self.CART_TITLE)
        )
        return title.text

    def get_cart_items(self):
        # Wait until the cart page has loaded
        self.wait.until(
            EC.presence_of_element_located(
                (By.CLASS_NAME, "cart_list")
            )
        )

        elements = self.driver.find_elements(
            *self.CART_ITEMS
        )

        items = []

        for element in elements:
            name = element.find_element(
                By.CLASS_NAME, "inventory_item_name"
            ).text

            price_text = element.find_element(
                By.CLASS_NAME, "inventory_item_price"
            ).text

            quantity_text = element.find_element(
                By.CLASS_NAME, "cart_quantity"
            ).text

            items.append({
                "name": name,
                "price": Decimal(
                    price_text.replace("$", "")
                ),
                "quantity": int(quantity_text)
            })

        return items

    def get_cart_count(self):
        badges = self.driver.find_elements(
            *self.CART_BADGE
        )

        if not badges:
            return 0

        return int(badges[0].text)

    
    def remove_product(self, product_slug):
        locator = (By.ID, f"remove-{product_slug}")

        def click_remove(driver):
            try:
                button = driver.find_element(*locator)

                if not button.is_displayed():
                    return False

                if not button.is_enabled():
                    return False

                button.click()
                return True

            except (
                StaleElementReferenceException,
                NoSuchElementException
            ):
                return False

        # Retry if the webpage replaces the button
        self.wait.until(click_remove)

        # Verify the Remove button disappears
        self.wait.until(
            EC.invisibility_of_element_located(locator)
        )

    def start_checkout(self):
        self.wait.until(
            EC.text_to_be_present_in_element(
                self.CART_TITLE, "Your Cart"
            )
        )

        checkout_button = self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "checkout")
            )
        )
        checkout_button.click()

        self.wait.until(
            EC.url_contains("checkout-step-one.html")
        )

        self.wait.until(
            EC.text_to_be_present_in_element(
                (By.CLASS_NAME, "title"),
                "Checkout: Your Information"
            )
        )
