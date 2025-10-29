from selenium.webdriver.common.by import By
from .base_page import BasePage

class PopupsPage(BasePage):
    URL = "https://practice-automation.com/popups/"
    ALERT_BUTTON = (By.XPATH, "//button[contains(., 'Alert') or contains(., 'Show alert')]")
    CONFIRM_BUTTON = (By.XPATH, "//button[contains(., 'Confirm') or contains(., 'Show confirm')]")
    PROMPT_BUTTON = (By.XPATH, "//button[contains(., 'Prompt') or contains(., 'Show prompt')]")

    def open(self):
        super().open(self.URL)

    def trigger_alert(self):
        try:
            self.click(self.ALERT_BUTTON)
            alert = self.driver.switch_to.alert
            text = alert.text
            alert.accept()
            return text
        except Exception as e:
            return None

    def trigger_confirm(self, accept=True):
        try:
            self.click(self.CONFIRM_BUTTON)
            alert = self.driver.switch_to.alert
            text = alert.text
            if accept:
                alert.accept()
            else:
                alert.dismiss()
            return text
        except Exception:
            return None

    def trigger_prompt(self, text_to_send="hello"):
        try:
            self.click(self.PROMPT_BUTTON)
            alert = self.driver.switch_to.alert
            alert.send_keys(text_to_send)
            alert.accept()
            return True
        except Exception:
            return False
