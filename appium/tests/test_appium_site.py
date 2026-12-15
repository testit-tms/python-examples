import testit
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from appium_helpers import WAIT_TIMEOUT, assert_page_loaded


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
def test_site_failed(appium_driver, tms_appium_listener):
    open_page(appium_driver, tms_appium_listener)
    title = get_element_by_xpath(appium_driver, tms_appium_listener, '//h1')
    assert 'INTENTIONAL_FAIL' in title.text


@testit.externalId('appium_site_success')
@testit.displayName('appium_site_success DisplayName')
@testit.title('appium_site_success Title')
@testit.description('Open testit.software via Appium Chromium')
@testit.labels('Label1', 'Label2')
def test_site_success(appium_driver, tms_appium_listener):
    open_page(appium_driver, tms_appium_listener)
    title = get_element_by_xpath(appium_driver, tms_appium_listener, '//h1')
    assert 'платформа управления тестированием' in title.text
