from selenium.webdriver.common.by import By


def test_sort(browser_instance):
    driver = browser_instance
    browser_sorted_veggie = []
    driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")

    # click on the column header
    driver.find_element(By.XPATH, "//span[text() = 'Veg/fruit name']").click()

    # collect all veggie names
    veggie_web_elements = driver.find_elements(By.XPATH, "//tr/td[1]")
    for element in veggie_web_elements:
        browser_sorted_veggie.append(element.text)

    original_browser_sorted_list = browser_sorted_veggie.copy()

    # Sort this browserSortedVeggie names
    browser_sorted_veggie.sort()
    assert browser_sorted_veggie == original_browser_sorted_list
    print(browser_sorted_veggie)
    print(original_browser_sorted_list)