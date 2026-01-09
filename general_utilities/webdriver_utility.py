from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class WebDriverUtility:
    def __init__(self, driver):
        self.driver = driver
        self.ac = ActionChains(driver)
        self.wait = WebDriverWait(driver, 10)

    def click_on_element(self, locator):
        self.driver.find_element(*locator).click()

    def enter_data(self, locator, data):
        self.driver.find_element(*locator).send_keys(data)

    def page_down(self):
        self.ac.send_keys(Keys.PAGE_DOWN).perform()

    def change_window(self):
        self.driver.switch_to.window(self.driver.window_handles[1])

    def element_is_visible(self, locator):
        self.wait.until(EC.visibility_of_element_located(locator))

    def hover(self, locator):
        element = self.driver.find_element(*locator)
        self.ac.move_to_element(element)


