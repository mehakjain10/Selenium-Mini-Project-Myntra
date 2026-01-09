## TS2

import time
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
opts.add_argument('--disable-notifications')

driver = webdriver.Chrome(opts)

driver.get('https://www.myntra.com/')
time.sleep(2)
driver.maximize_window()

ac = ActionChains(driver)
wait = WebDriverWait(driver, 20)

driver.find_element('xpath', '//input[@class="desktop-searchBar"]').send_keys('Kurti')
time.sleep(2)

driver.find_element('xpath', '//li[@data-index="2"]').click()
time.sleep(2)

## sort by popularity

ac.send_keys(Keys.PAGE_DOWN).perform()
time.sleep(2)

driver.find_element('xpath', '//label[text()="Black"]//div[@class="common-checkboxIndicator"]').click()
time.sleep(2)

driver.find_element('xpath', '//li[@class="product-base"]').click()
time.sleep(2)

driver.switch_to.window(driver.window_handles[1])
time.sleep(2)

driver.find_element('xpath', '//p[text()="M"]').click()
time.sleep(1)
driver.find_element('xpath', '//div[text()="ADD TO BAG"]').click()
time.sleep(1)

driver.find_element('xpath', '//span[text()="Bag"]').click()
time.sleep(1)

wait.until(EC.visibility_of_element_located(('xpath', '//span[text()="1/1 ITEMS SELECTED"]')))

driver.find_element('xpath', '//div[text()="ENTER PIN CODE"]').click()
time.sleep(2)

driver.find_element('id', 'pincode').send_keys('110052')
time.sleep(1)

driver.find_element('xpath', '//div[text()="CHECK"]').click()
time.sleep(2)

driver.find_element('xpath', '//div[text()="APPLY"]').click()
time.sleep(2)

driver.find_element('id', 'coupon-input-field').send_keys('MYNTRASAVE')
time.sleep(2)

driver.find_element('xpath', '//div[text()="CHECK"]').click()
time.sleep(2)

driver.find_element('xpath', '//span[text()="MYNTRASAVE"]').click()
time.sleep(2)

driver.find_element('xpath', '//div[text()="APPLY"]').click()
time.sleep(2)

driver.find_element('xpath', '//div[text()="PLACE ORDER"]').click()
time.sleep(2)

driver.find_element('xpath', '//input[@class="form-control mobileNumberInput"]').send_keys('9873267629')
time.sleep(2)

driver.find_element('xpath', '//input[@class="consentCheckbox"]').click()
time.sleep(2)

driver.find_element('xpath', '//div[@class="submitBottomOption"]').click()
time.sleep(2)

# driver.close() ## closes a single tab
driver.quit() ## closes the whole browser