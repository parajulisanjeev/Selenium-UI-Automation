
from decimal import Decimal

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")

    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    PAGE_TITLE = (By.CLASS_NAME, "title")

    SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX = (By.CLASS_NAME, "summary_tax_label")
    TOTAL = (By.CLASS_NAME, "summary_total_label")

    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def fill_information(self, first_name, last_name, postal_code):
        fields = [
            (self.FIRST_NAME, first_name),
            (self.LAST_NAME, last_name),
            (self.POSTAL_CODE, postal_code)
        ]

        for locator, value in fields:
            element = self.wait.until(
                EC.visibility_of_element_located(locator)
            )
            element.clear()
            if value:
                element.send_keys(value)

    def continue_checkout(self):
        button = self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE)
        )
        button.click()

    def get_error_message(self):
        element = self.wait.until(
            EC.visibility_of_element_located(self.ERROR)
        )
        return element.text

    def wait_for_overview(self):
        self.wait.until(
            EC.url_contains("checkout-step-two.html")
        )
        self.wait.until(
            EC.text_to_be_present_in_element(
                self.PAGE_TITLE,
                "Checkout: Overview"
            )
        )

    def get_order_totals(self):
        def extract_amount(locator):
            text = self.wait.until(
                EC.visibility_of_element_located(locator)
            ).text
            return Decimal(text.split("$")[-1].strip())

        return {
            "subtotal": extract_amount(self.SUBTOTAL),
            "tax": extract_amount(self.TAX),
            "total": extract_amount(self.TOTAL)
        }

    def get_order_product_names(self):
        items = self.wait.until(
            EC.visibility_of_all_elements_located(
                (By.CLASS_NAME, "inventory_item_name")
            )
        )
        return [item.text for item in items]

    def finish_order(self):
        button = self.wait.until(
            EC.element_to_be_clickable(self.FINISH)
        )
        button.click()

        self.wait.until(
            EC.url_contains("checkout-complete.html")
        )

    def get_confirmation_message(self):
        message = self.wait.until(
            EC.visibility_of_element_located(
                self.COMPLETE_HEADER
            )
        )
        return message.text
