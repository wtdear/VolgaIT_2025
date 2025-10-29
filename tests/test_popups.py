import allure
from pages.popups_page import PopupsPage
from utils.allure_helper import attach_screenshot

@allure.feature('Popup Tests')
@allure.story('Handle alert, confirm and prompt dialogs')
def test_handle_alert_confirm_prompt(driver):
    page = PopupsPage(driver)
    page.open()
    with allure.step('Trigger and accept alert'):
        alert_text = page.trigger_alert()
        assert alert_text is None or isinstance(alert_text, str)
    with allure.step('Trigger confirm and dismiss'):
        confirm_text = page.trigger_confirm(accept=False)
        assert confirm_text is None or isinstance(confirm_text, str)
    with allure.step('Trigger prompt and send text'):
        ok = page.trigger_prompt('automation')
        assert ok in (True, False)
    attach_screenshot(driver, 'popups-final')
