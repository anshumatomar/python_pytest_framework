import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService

driver = None

def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome", help="browser selection"
    )

@pytest.fixture(scope="function")
def browser_instance(request):
    global driver
    browser_name = request.config.getoption("browser_name")
    #service_obj = Service()
    if browser_name == "chrome":
        driver = webdriver.Chrome(service=ChromeService())
        driver.implicitly_wait(5)
    elif browser_name == "firefox":
        #driver = webdriver.Firefox(service=service_obj)
        driver = webdriver.Firefox(service=FirefoxService())
        driver.implicitly_wait(5)
    else:
        # Raise an error so the test fails immediately with a clear reason
        raise ValueError(f"Unsupported browser: {browser_name}")


    driver.implicitly_wait(5)
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")
    driver.maximize_window()
    yield driver
    driver.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    """
    Extends the PyTest Plugin to take and embed screenshot in html report, whenever test fails.
    :param item:
    """
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])

    if report.when == 'call' or report.when == "setup":
        xfail = hasattr(report, 'was_xfail')
        if (report.skipped and xfail) or (report.failed and not xfail):
            reports_dir = os.path.join(os.path.dirname(__file__), 'reports')
            file_name = os.path.join(reports_dir, report.nodeid.replace("::", "_") + ".png")
            print("File name is:", file_name)
            _capture_screenshot(file_name)
            if file_name:
                html = '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" ' \
                       'onclick="window.open(this.src)" align="right"/></div>' % file_name
                extra.append(pytest_html.extras.html(html))
        report.extra = extra

def _capture_screenshot(file_name):
    driver.get_screenshot_as_file(file_name)


@pytest.fixture()
def data_load():
    print("User profile data is being loaded")
    return ["Anshuma", "Tomar", "anshtomar@gmail.com"]


@pytest.fixture(params=[("chrome","Anshuma"),("firefox","Tomar"), "edge"])
def cross_browser(request):
    return request.param