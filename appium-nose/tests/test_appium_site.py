import os

import testit
from appium import webdriver
from appium.options.common import AppiumOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from testit_adapter_appium import AppiumListener

from appium_helpers import WAIT_TIMEOUT, assert_page_loaded, chrome_options_args, platform_name


def _create_session():
    listener = (
        AppiumListener()
        .save_screenshots(True)
        .save_page_source(True)
        .include_appium_steps(True)
    )
    appium_url = os.getenv('APPIUM_URL', 'http://127.0.0.1:4723')
    options = AppiumOptions()
    options.set_capability('platformName', platform_name())
    options.set_capability('browserName', 'chrome')
    options.set_capability('appium:automationName', 'Chromium')
    options.set_capability('goog:chromeOptions', {'args': chrome_options_args()})
    driver = webdriver.Remote(appium_url, options=options)
    listener.set_driver(driver)
    return driver, listener


@testit.step('openPage')
def open_page(driver, listener):
    with listener.before_command('openPage'):
        driver.get('https://testit.software/')
        assert_page_loaded(driver)


@testit.step('Search element by xpath')
def get_element_by_xpath(driver, listener, xpath: str):
    with listener.before_command('Search element by xpath'):
        return WebDriverWait(driver, WAIT_TIMEOUT).until(
            EC.visibility_of_element_located((By.XPATH, xpath))
        )


@testit.externalId('appium_site_failed')
@testit.displayName('appium_site_failed DisplayName')
@testit.title('appium_site_failed Title')
@testit.description('Intentional fail on testit.software via Appium Chromium')
@testit.labels('Label1', 'Label2')
def test_site_failed():
    driver, listener = _create_session()
    try:
        open_page(driver, listener)
        title = get_element_by_xpath(driver, listener, '//h1')
        assert 'INTENTIONAL_FAIL' in title.text
    except Exception:
        listener.on_fail()
        raise
    finally:
        driver.quit()


@testit.externalId('appium_site_success')
@testit.displayName('appium_site_success DisplayName')
@testit.title('appium_site_success Title')
@testit.description('Open testit.software via Appium Chromium')
@testit.labels('Label1', 'Label2')
def test_site_success():
    driver, listener = _create_session()
    try:
        open_page(driver, listener)
        title = get_element_by_xpath(driver, listener, '//h1')
        assert 'платформа управления тестированием' in title.text
    except Exception:
        listener.on_fail()
        raise
    finally:
        driver.quit()
