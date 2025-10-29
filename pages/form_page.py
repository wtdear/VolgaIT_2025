from selenium.webdriver.common.by import By
from .base_page import BasePage

class FormPage(BasePage):
    # locators - defensive: try several possible selectors
    MESSAGE_SELECTORS = [
        (By.ID, 'message'),
        (By.NAME, 'message'),
        (By.XPATH, "//textarea[contains(@id,'message') or contains(@name,'message')]")
    ]

    AUTOMATION_TOOLS_SELECTORS = [
        (By.XPATH, "//label[contains(., 'Automation Tools')]/following-sibling::*"),
        (By.XPATH, "//h3[contains(., 'Automation')]/following::ul[1]"),
        (By.XPATH, "//div[contains(., 'Automation Tools')]//input/.."),
        (By.CSS_SELECTOR, 'select#automation-tools'),
    ]

    SUBMIT_SELECTORS = [
        (By.CSS_SELECTOR, 'button[type=submit]'),
        (By.XPATH, "//button[contains(., 'Submit') or contains(., 'submit')]")
    ]

    def open(self):
        super().open('https://practice-automation.com/form-fields/')

    def _find_message(self):
        for sel in self.MESSAGE_SELECTORS:
            try:
                el = self.find(sel, timeout=5)
                return el
            except Exception:
                continue
        raise Exception('Message field not found; please update selectors in pages/form_page.py')

    def _collect_automation_tools(self):
        texts = []
        for sel in self.AUTOMATION_TOOLS_SELECTORS:
            try:
                container = self.find(sel, timeout=3)
                try:
                    inputs = container.find_elements('xpath', ".//input|.//option|.//li|.//label")
                    for i in inputs:
                        txt = i.text.strip()
                        if txt:
                            texts.append(txt)
                except Exception:
                    t = container.text.strip()
                    if t:
                        texts.append(t)
            except Exception:
                continue
        seen = set(); out = []
        for t in texts:
            if t not in seen:
                seen.add(t); out.append(t)
        return out

    def fill_message_with_tools(self):
        msg_el = self._find_message()
        tools = self._collect_automation_tools()
        if not tools:
            msg_el.clear()
            msg_el.send_keys('Automation Tools: Selenium, PyTest, Allure')
            return tools
        joined = ', '.join(tools)
        msg_el.clear()
        msg_el.send_keys(joined)
        return tools

    def submit(self):
        for sel in self.SUBMIT_SELECTORS:
            try:
                self.click(sel)
                return True
            except Exception:
                continue
        return False
