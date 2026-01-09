from POM.homepage import HomePage
from POM.productlistpage import ProductListPage
from POM.productpage import ProductPage
from POM.bagpage import BagPage
from POM.loginpage import LoginPage
from general_utilities.excel_utility import read_excel

path = r'C:\Users\Mehak Jain\PycharmProjects\Myntra-End-To-End\external_files\myntra_testdata.xlsx'
data = read_excel(path, 'Sheet1')

def add_to_wishlist(setup):
    home = HomePage(setup)
    prod_list = ProductListPage(setup)

    home.search(data['search'])
    home.select_from_search_results()

    prod_list.sort_by_popularity()
    prod_list.scroll_by_page()
    prod_list.choose_color()
    prod_list.hover_on_product()
    prod_list.click_on_wishlist()

def test_order_product(setup):
    home = HomePage(setup)
    prod_list = ProductListPage(setup)
    product = ProductPage(setup)
    bag = BagPage(setup)
    login = LoginPage(setup)

    home.search(data['search'])
    home.select_from_search_results()

    prod_list.sort_by_popularity()
    prod_list.scroll_by_page()
    prod_list.choose_color()
    prod_list.choose_product()
    prod_list.switch_window()

    product.select_size()
    product.add_to_bag()
    product.select_bag()

    bag.validate_item_added()
    bag.click_enter_pin_code()
    bag.enter_pin_code(data['pincode'])
    bag.check_pin_code()
    bag.click_apply_coupon()
    bag.enter_coupon_code(data['coupon'])
    bag.check_coupon_code()
    bag.select_coupon_code()
    bag.click_apply_coupon()
    bag.click_place_order()

    login.enter_phone_number(data['phone'])
    login.select_terms()
    login.click_continue()