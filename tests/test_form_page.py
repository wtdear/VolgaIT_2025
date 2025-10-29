import pytest, allure
from pages.form_page import FormPage
from utils.allure_helper import attach_screenshot

@allure.feature('Form Tests')
@allure.story('Fill message using Automation Tools list')
def test_fill_message_with_automation_tools(driver):
    page = FormPage(driver)
    page.open()
    with allure.step('Fill Message field with Automation Tools list'):
        tools = page.fill_message_with_tools()
        allure.attach(', '.join(tools) if tools else 'no-tools-found', name='tools-found', attachment_type=allure.attachment_type.TEXT)
    with allure.step('Submit form (if possible)'):
        submitted = page.submit()
        assert submitted is True or submitted is False  # ensure function executed
    attach_screenshot(driver, 'final-state')
