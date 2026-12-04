from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    BASE_URL = "https://demoblaze.com/"

    def __init__(self, driver, timeout: int = 15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))


class StorePage(BasePage):
    NEXUS_6 = (By.XPATH, "//a[normalize-space()='Nexus 6']")

    def open(self):
        self.driver.get(self.BASE_URL)
        self.visible(self.NEXUS_6)

    def select_nexus_6(self):
        self.click(self.NEXUS_6)
        self.wait.until(EC.url_contains("prod.html"))


class ProductPage(BasePage):
    ADD_TO_CART = (By.XPATH, "//a[normalize-space()='Add to cart']")

    def add_to_cart(self):
        self.click(self.ADD_TO_CART)
        # Demoblaze acknowledges cart additions through a JavaScript alert.
        alert = self.wait.until(EC.alert_is_present())
        alert_text = alert.text
        alert.accept()
        if "added" not in alert_text.lower():
            raise AssertionError(f"Unexpected add-to-cart alert: {alert_text}")


class CartPage(BasePage):
    CART_LINK = (By.ID, "cartur")
    PLACE_ORDER = (By.XPATH, "//button[normalize-space()='Place Order']")
    ORDER_MODAL = (By.ID, "orderModal")

    def open(self):
        self.click(self.CART_LINK)
        self.wait.until(EC.url_contains("cart.html"))

    def place_order(self):
        self.click(self.PLACE_ORDER)
        self.wait.until(EC.visibility_of_element_located(self.ORDER_MODAL))


class OrderPage(BasePage):
    NAME = (By.ID, "name")
    COUNTRY = (By.ID, "country")
    CITY = (By.ID, "city")
    CARD = (By.ID, "card")
    MONTH = (By.ID, "month")
    YEAR = (By.ID, "year")
    PURCHASE = (By.XPATH, "//button[normalize-space()='Purchase']")
    SUCCESS_TITLE = (By.CSS_SELECTOR, ".sweet-alert h2")
    SUCCESS_DETAILS = (By.CSS_SELECTOR, ".sweet-alert p")
    SUCCESS_OK = (By.CSS_SELECTOR, ".sweet-alert button.confirm")

    def complete_purchase(self, customer: dict[str, str]):
        fields = (
            (self.NAME, customer["name"]),
            (self.COUNTRY, customer["country"]),
            (self.CITY, customer["city"]),
            (self.CARD, customer["card"]),
            (self.MONTH, customer["month"]),
            (self.YEAR, customer["year"]),
        )
        for locator, value in fields:
            field = self.visible(locator)
            field.clear()
            field.send_keys(value)
        self.click(self.PURCHASE)
        self.wait.until(EC.visibility_of_element_located(self.SUCCESS_TITLE))
        title = self.visible(self.SUCCESS_TITLE).text.strip()
        details = self.visible(self.SUCCESS_DETAILS).text.strip()
        self.click(self.SUCCESS_OK)
        return title, details
