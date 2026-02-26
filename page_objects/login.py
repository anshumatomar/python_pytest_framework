from selenium.webdriver.common.by import By

from page_objects.shop import ShopPage
from utils.browser_utils import BrowserUtils


class LoginPage(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.username_input = (By.ID, "username")
        self.password_input = (By.ID, "password")
        self.terms_of_use_input = (By.ID, "terms")
        self.signIn_btn = (By.ID, "signInBtn")


    def login(self, username, password):
        self.driver.find_element(*self.username_input).send_keys(username)
        self.driver.find_element(*self.password_input).send_keys(password)
        self.driver.find_element(*self.terms_of_use_input).click()
        self.driver.find_element(*self.signIn_btn).click()
        shop_page = ShopPage(self.driver)
        return shop_page