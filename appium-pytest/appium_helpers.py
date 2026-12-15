import os
import sys

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

WAIT_TIMEOUT = 20


def platform_name():
    override = os.getenv('APPIUM_PLATFORM')
    if override:
        return override
    if sys.platform.startswith('win'):
        return 'windows'
    if sys.platform == 'darwin':
        return 'mac'
    return 'linux'


def chrome_options_args():
    args = ['--proxy-auto-detect']
    proxy = (os.getenv('HTTPS_PROXY') or os.getenv('HTTP_PROXY') or '').strip()
    if proxy:
        args.append(f'--proxy-server={proxy}')
    extra = (os.getenv('APPIUM_CHROME_ARGS') or '').strip()
    if extra:
        args.extend(part for part in extra.split() if part)
    return args


def assert_page_loaded(driver):
    url = driver.current_url or ''
    title = WebDriverWait(driver, WAIT_TIMEOUT).until(
        EC.visibility_of_element_located((By.XPATH, '//h1'))
    )
    text = title.text or ''
    if url.startswith('chrome-error://') or 'Не удается получить доступ' in text:
        raise RuntimeError(
            'Appium Chrome could not open https://testit.software/ (chrome error page). '
            'Appium uses a clean Chromium profile (unlike local ChromeDriver). '
            'Set HTTPS_PROXY/HTTP_PROXY or APPIUM_CHROME_ARGS, then retry. '
            f'url={url}, h1={text}'
        )
    return title
