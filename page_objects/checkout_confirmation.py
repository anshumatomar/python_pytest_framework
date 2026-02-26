from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class CheckoutConfirmation:
    def __init__(self, driver):
        self.driver = driver
        self.proceed_to_checkout = (By.XPATH, "//button[@class='btn btn-success']")
        self.country_input = (By.ID, "country")
        self.country_option = (By.LINK_TEXT, "India")
        self.checkbox_primary = (By.XPATH, "//div[@class='checkbox checkbox-primary']")
        self.purchase = (By.CSS_SELECTOR, "input[value='Purchase']")
        self.alert_success = (By.CLASS_NAME, "alert-success")




    def checkout(self):
        self.driver.find_element(*self.proceed_to_checkout).click()


    def enter_delivery_address(self, enter_country):
        self.driver.find_element(*self.country_input).send_keys(enter_country)
        wait = WebDriverWait(self.driver, 10).until(expected_conditions.presence_of_element_located(self.country_option))
        self.driver.find_element(*self.country_option).click()
        self.driver.find_element(*self.checkbox_primary).click()
        self.driver.find_element(*self.purchase).click()


    def validate_order(self):
        success = self.driver.find_element(*self.alert_success).text
        print(success)
        assert "Success! Thank you!" in success