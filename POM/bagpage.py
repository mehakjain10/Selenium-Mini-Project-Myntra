import time

from general_utilities.webdriver_utility import WebDriverUtility
from object_repository.bagpagelocators import BagPageLocators

bag_loc = BagPageLocators()

class BagPage:
    def __init__(self, driver):
        self.driver = driver
        self.util = WebDriverUtility(driver)

    def validate_item_added(self):
        self.util.element_is_visible(bag_loc.item_added)

    def click_enter_pin_code(self):
        self.util.click_on_element(bag_loc.pincode_btn)
        time.sleep(2)

    def enter_pin_code(self, pin_code):
        self.util.enter_data(bag_loc.enter_pin, pin_code)
        time.sleep(1)

    def check_pin_code(self):
        self.util.click_on_element(bag_loc.check_pin)
        time.sleep(2)

    def click_apply_coupon(self):
        self.util.click_on_element(bag_loc.coupon_btn)
        time.sleep(2)

    def enter_coupon_code(self, coupon_code):
        self.util.enter_data(bag_loc.enter_coupon, coupon_code)
        time.sleep(2)

    def check_coupon_code(self):
        self.util.click_on_element(bag_loc.check_coupon)
        time.sleep(2)

    def select_coupon_code(self):
        self.util.click_on_element(bag_loc.select_coupon)
        time.sleep(2)

    def apply_coupon_code(self):
        self.util.click_on_element(bag_loc.apply_coupon)
        time.sleep(2)

    def click_place_order(self):
        self.util.click_on_element(bag_loc.place_order)
        time.sleep(2)