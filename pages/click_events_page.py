from selenium.webdriver.common.by import By
from .base_page import BasePage

class ClickEventsPage(BasePage):
    URL = "https://practice-automation.com/click-events/"
    BUTTONS = [
        (By.XPATH, "//button[contains(., 'Click Me') or contains(., 'Click')]"),
        (By.CSS_SELECTOR, "button.btn"),
    ]
    RESULT_LOCATORS = [
        (By.ID, "click-result"),
        (By.XPATH, "//p[contains(@class,'result') or contains(., 'clicked')]"),
    ]

    def open(self):
        super().open(self.URL)

    def click_first_button(self):
        for sel in self.BUTTONS:
            try:
                self.click(sel)
                return True
            except Exception:
                continue
        return False

    def get_result_text(self):
        for sel in self.RESULT_LOCATORS:
            try:
                el = self.find(sel, timeout=3)
                return el.text.strip()
            except Exception:
                continue
        return None
