import time

from general_utilities.webdriver_utility import WebDriverUtility
from object_repository.productpagelocators import ProductPageLocator

prod_loc = ProductPageLocator()

class ProductPage:

    def __init__(self, driver):
        self.driver = driver
        self.util = WebDriverUtility(driver)

    def select_size(self):
        size_field = self.driver.find_element(*prod_loc.size_btn)
        if size_field.is_enabled():
            size_field.click()
            time.sleep(1)

    def add_to_bag(self):
        self.util.click_on_element(prod_loc.add_to_bag_btn)
        time.sleep(1)

    def select_bag(self):
        self.util.click_on_element(prod_loc.bag_btn)
        time.sleep(1)