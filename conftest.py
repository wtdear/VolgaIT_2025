import pytest, allure, os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from pathlib import Path

REPORTS_DIR = Path(os.getcwd()) / "reports"
REPORTS_DIR.mkdir(exist_ok=True)

def pytest_addoption(parser):
    parser.addoption('--browser', action='store', default='chrome', help='browser: chrome or firefox')

@pytest.fixture(scope='function')
def driver(request):
    browser = request.config.getoption('--browser')
    if browser.lower() == 'firefox':
        opts = FirefoxOptions()
        opts.add_argument('--headless=new')
        service = FirefoxService(GeckoDriverManager().install())
        drv = webdriver.Firefox(service=service, options=opts)
    else:
        opts = ChromeOptions()
        opts.add_argument('--no-sandbox')
        opts.add_argument('--disable-dev-shm-usage')
        # comment the next line if you want to see browser
        opts.add_argument('--headless=new')
        service = ChromeService(ChromeDriverManager().install())
        drv = webdriver.Chrome(service=service, options=opts)

    drv.set_window_size(1280, 900)
    yield drv
    try:
        drv.quit()
    except Exception:
        pass

# Attach screenshot on failure
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get('driver') if 'driver' in item.funcargs else None
        if driver is not None:
            try:
                png = driver.get_screenshot_as_png()
                allure.attach(png, name=f"screenshot-{item.name}", attachment_type=allure.attachment_type.PNG)
            except Exception:
                try:
                    path = REPORTS_DIR / f"screenshot-{item.name}.png"
                    with open(path, 'wb') as f:
                        f.write(b'')
                except Exception:
                    pass
