
from decimal import Decimal

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:

    PAGE_TITLE = (By.CLASS_NAME, "title")
    PRODUCTS = (By.CLASS_NAME, "inventory_item")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_page_title(self):
        title = self.wait.until(
            EC.visibility_of_element_located(self.PAGE_TITLE)
        )
        return title.text

    def get_products(self):
        items = self.wait.until(
            EC.visibility_of_all_elements_located(self.PRODUCTS)
        )

        products = []

        for item in items:
            name = item.find_element(
                By.CLASS_NAME, "inventory_item_name"
            ).text

            price_text = item.find_element(
                By.CLASS_NAME, "inventory_item_price"
            ).text

            price = Decimal(price_text.replace("$", ""))

            products.append({
                "name": name,
                "price": price
            })

        return products

    def get_product_count(self):
        return len(self.get_products())

    def get_product_prices(self):
        return [
            product["price"]
            for product in self.get_products()
        ]

    def sort_products(self, sort_value):
        dropdown = self.wait.until(
            EC.element_to_be_clickable(self.SORT_DROPDOWN)
        )

        Select(dropdown).select_by_value(sort_value)

    def get_selected_sort(self):
        dropdown = self.driver.find_element(
            *self.SORT_DROPDOWN
        )

        return Select(
            dropdown
        ).first_selected_option.get_attribute("value")

    
    def add_product_to_cart(self, product_slug):
        add_button = self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, f"add-to-cart-{product_slug}")
            )
        )

        add_button.click()

        # Verify that the button changes to Remove
        self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, f"remove-{product_slug}")
            )
        )

    def get_cart_count(self):
        badges = self.driver.find_elements(
            By.CLASS_NAME, "shopping_cart_badge"
        )

        if not badges:
            return 0

        return int(badges[0].text)

    
    def open_cart(self):
        cart_button = self.wait.until(
            EC.element_to_be_clickable(
                (By.CLASS_NAME, "shopping_cart_link")
            )
        )

        cart_button.click()

        # Wait for cart URL
        self.wait.until(
            EC.url_contains("cart.html")
        )

        # Wait for the actual cart page content
        self.wait.until(
            EC.text_to_be_present_in_element(
                (By.CLASS_NAME, "title"),
                "Your Cart"
            )
        )
