import time

from general_utilities.webdriver_utility import WebDriverUtility
from object_repository.loginpagelocators import LoginPageLocators

login_loc = LoginPageLocators()

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.util = WebDriverUtility(driver)

    def enter_phone_number(self, phone_number):
        self.util.enter_data(login_loc.phone, phone_number)
        time.sleep(2)

    def select_terms(self):
        self.util.click_on_element(login_loc.terms)
        time.sleep(2)

    def click_continue(self):
        self.util.click_on_element(login_loc.click_continue)
        time.sleep(2)