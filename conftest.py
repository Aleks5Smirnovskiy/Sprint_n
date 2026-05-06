import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

import data.test_data as test_data
from pages.main_page import MainPage
from pages.route_page import RoutePage
from pages.order_page import OrderPage
from pages.order_status_page import OrderStatusPage


class Pages:
    def __init__(self, driver):
        self.main = MainPage(driver)
        self.route = RoutePage(driver)
        self.order = OrderPage(driver)
        self.status = OrderStatusPage(driver)
        self.context = {}


@pytest.fixture
def driver():
    options = Options()
    options.add_argument('--window-size=1920,1080')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    service = Service(ChromeDriverManager().install())
    d = webdriver.Chrome(service=service, options=options)
    yield d
    d.quit()


@pytest.fixture
def app(driver):
    pages = Pages(driver)
    pages.main.open(test_data.URL)
    return pages


@pytest.fixture
def with_two_addresses(app):
    app.main.enter_from_address(test_data.ADDRESS_FROM)
    app.main.enter_to_address(test_data.ADDRESS_TO)
    return app


@pytest.fixture
def with_same_addresses(app):
    app.main.enter_from_address(test_data.ADDRESS_FROM)
    app.main.enter_to_address(test_data.ADDRESS_FROM)
    return app


@pytest.fixture
def with_order_form(with_two_addresses):
    with_two_addresses.route.click_route_type(test_data.ROUTE_TYPE_FAST)
    with_two_addresses.route.click_call_taxi()
    return with_two_addresses


@pytest.fixture
def with_search_modal(with_order_form):
    price_text = with_order_form.order.get_active_tariff_price()
    with_order_form.context['selected_tariff_price_num'] = price_text.replace('\u20bd', '').strip()
    with_order_form.order.enable_laptop_table_checkbox()
    with_order_form.order.click_order_button()
    with_order_form.status.wait_for_search_modal()
    return with_order_form


@pytest.fixture
def with_completed_order(with_search_modal):
    with_search_modal.status.wait_for_completed_order()
    return with_search_modal
