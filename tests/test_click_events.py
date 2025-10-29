import allure
from pages.click_events_page import ClickEventsPage
from utils.allure_helper import attach_screenshot

@allure.feature('Click Tests')
@allure.story('Click a button and validate result text')
def test_click_button_and_check_result(driver):
    page = ClickEventsPage(driver)
    page.open()
    with allure.step('Click first available button'):
        clicked = page.click_first_button()
        assert clicked, 'No clickable button found on page'
    with allure.step('Check result text appears'):
        result = page.get_result_text()
        allure.attach(result or 'None', name='result-text', attachment_type=allure.attachment_type.TEXT)
        assert result is not None and result != '', 'Expected a result text after click'
    attach_screenshot(driver, 'click-final')
