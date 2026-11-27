
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class NavigationPage:

    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    ALL_ITEMS_LINK = (By.ID, "inventory_sidebar_link")
    LOGIN_BUTTON = (By.ID, "login-button")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_menu(self):
        menu = self.wait.until(
            EC.element_to_be_clickable(self.MENU_BUTTON)
        )
        menu.click()

        self.wait.until(
            EC.visibility_of_element_located(
                self.LOGOUT_LINK
            )
        )

    def menu_links_visible(self):
        logout = self.wait.until(
            EC.visibility_of_element_located(
                self.LOGOUT_LINK
            )
        )

        all_items = self.wait.until(
            EC.visibility_of_element_located(
                self.ALL_ITEMS_LINK
            )
        )

        return logout.is_displayed() and all_items.is_displayed()

    def logout(self):
        self.open_menu()

        logout_button = self.wait.until(
            EC.element_to_be_clickable(
                self.LOGOUT_LINK
            )
        )
        logout_button.click()

        self.wait.until(
            EC.visibility_of_element_located(
                self.LOGIN_BUTTON
            )
        )

        return (
            "inventory.html" not in self.driver.current_url
        )
