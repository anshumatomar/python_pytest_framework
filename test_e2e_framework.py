import json
import os
import sys

import pytest

from page_objects.login import LoginPage

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

test_data_path = 'data/test_e2e_framework.json'
with open(test_data_path) as json_file:
    test_data = json.load(json_file)
    test_list = test_data["data"]

@pytest.mark.smoke
@pytest.mark.parametrize("test_case",test_list)
def test_e2e(browser_instance, test_case):
    driver = browser_instance
    login_page = LoginPage(driver)
    print(login_page.get_title())
    shop_page = login_page.login(test_case["userEmail"],test_case["userPassword"])
    shop_page.add_product_to_cart(test_case["productName"])
    checkout_confirmation = shop_page.goto_cart()
    checkout_confirmation.checkout()
    checkout_confirmation.enter_delivery_address("ind")
    checkout_confirmation.validate_order()





