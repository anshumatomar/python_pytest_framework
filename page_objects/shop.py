from selenium.webdriver.common.by import By

from page_objects.checkout_confirmation import CheckoutConfirmation


class ShopPage:
    def __init__(self, driver):
        self.driver = driver
        self.shop_input = (By.CSS_SELECTOR, "a[href*='shop']")
        self.products_input = (By.XPATH, "//div[@class='card h-100']")
        self.product_name_input = (By.XPATH, "div/h4/a")
        self.add_to_cart = (By.XPATH, "div/button")
        self.checkout_cart = (By.CSS_SELECTOR, "a[class*='btn-primary']")

    def add_product_to_cart(self, product_name):
        self.driver.find_element(*self.shop_input).click()
        products = self.driver.find_elements(*self.products_input)
        for product in products:
            products_name = product.find_element(*self.product_name_input).text
            if products_name == product_name:
                product.find_element(*self.add_to_cart).click()

    def goto_cart(self):
        self.driver.find_element(*self.checkout_cart).click()
        checkout_confirmation = CheckoutConfirmation(self.driver)
        return checkout_confirmation