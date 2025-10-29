import allure
def attach_screenshot(driver, name='screenshot'):
    try:
        allure.attach(driver.get_screenshot_as_png(), name=name, attachment_type=allure.attachment_type.PNG)
    except Exception:
        pass
