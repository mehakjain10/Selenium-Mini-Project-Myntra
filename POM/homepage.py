import time

from general_utilities.webdriver_utility import WebDriverUtility
from object_repository.homepagelocators import HomePageLocator

home_loc = HomePageLocator()

class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.util = WebDriverUtility(driver)

    def search(self, item):
        self.util.enter_data(home_loc.search_bar, item)
        time.sleep(2)

    def select_from_search_results(self):
        self.util.click_on_element(home_loc.select_search_result)
        time.sleep(2)