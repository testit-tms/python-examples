import os

import pytest
from appium import webdriver
from appium.options.common import AppiumOptions

from appium_helpers import chrome_options_args, platform_name


@pytest.fixture
def appium_driver(tms_appium_listener):
    # Fail artifacts + Appium UI steps via listener API.
    tms_appium_listener.save_screenshots(True).save_page_source(True).include_appium_steps(True)

    appium_url = os.getenv('APPIUM_URL', 'http://127.0.0.1:4723')
    options = AppiumOptions()
    options.set_capability('platformName', platform_name())
    options.set_capability('browserName', 'chrome')
    options.set_capability('appium:automationName', 'Chromium')
    options.set_capability('goog:chromeOptions', {'args': chrome_options_args()})
    driver = webdriver.Remote(appium_url, options=options)
    tms_appium_listener.set_driver(driver)
    yield driver
    driver.quit()
