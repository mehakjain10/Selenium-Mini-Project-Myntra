import time

from general_utilities.webdriver_utility import WebDriverUtility
from object_repository.prodlistpagelocators import ProductListPageLocator

prod_list_loc = ProductListPageLocator()

class ProductListPage:
    def __init__(self, driver):
        self.driver = driver
        self.util = WebDriverUtility(driver)

    def sort_by_popularity(self):
        pass

    def scroll_by_page(self):
        self.util.page_down()
        time.sleep(2)

    def choose_color(self):
        self.util.click_on_element(prod_list_loc.color_btn)
        time.sleep(2)

    def choose_product(self):
        self.util.click_on_element(prod_list_loc.product)
        time.sleep(2)

    def hover_on_product(self):
        self.util.hover(prod_list_loc.product)
        time.sleep(2)

    def click_on_wishlist(self):
        pass

    def switch_window(self):
        self.util.change_window()
        time.sleep(2)