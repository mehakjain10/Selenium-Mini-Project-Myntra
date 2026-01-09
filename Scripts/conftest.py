import time
import pytest

from selenium import webdriver

@pytest.fixture()
def setup():
    opts = webdriver.ChromeOptions()
    opts.add_argument('--disable-notifications')
    driver = webdriver.Chrome(opts)
    driver.get('https://www.myntra.com/')
    time.sleep(2)
    driver.maximize_window()
    yield driver
    driver.quit()