from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        self.driver.get(url)

    def find(self, locator, timeout=None):
        if timeout is None:
            timeout = self.wait._timeout
        return WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator))

    def finds(self, locator, timeout=None):
        if timeout is None:
            timeout = self.wait._timeout
        return WebDriverWait(self.driver, timeout).until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        el = self.find(locator)
        el.click()

    def send_keys(self, locator, value):
        el = self.find(locator)
        el.clear()
        el.send_keys(value)
