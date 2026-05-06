import re

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException

import data.test_data as test_data


class OrderStatusPage:
    ORDER_MODAL = (By.CSS_SELECTOR, '.order.shown')
    ORDER_TITLE = (By.CSS_SELECTOR, '.order.shown .order-header-title')
    ORDER_TIMER = (By.CSS_SELECTOR, '.order.shown .order-header-time')
    ORDER_PROGRESS = (By.CSS_SELECTOR, '.order.shown .order-progress')
    ORDER_CAR_PLATE_NUM = (By.CSS_SELECTOR, '.order.shown .order-number .number')
    ORDER_NUMBER_IMAGE = (By.CSS_SELECTOR, '.order.shown .order-number img[alt="Car"]')
    DRIVER_RATING = (By.CSS_SELECTOR, '.order.shown .order-btn-rating')
    DRIVER_PHOTO = (By.CSS_SELECTOR, '.order.shown div.order-button img')
    DRIVER_NAME = (By.XPATH, '(//div[@class="order-btn-group"])[1]//div[not(@class)]')
    CANCEL_BUTTON = (By.XPATH, '//div[@class="order-btn-group"][div[text()="Отменить"]]//button')
    DETAILS_BUTTON = (By.XPATH, '//div[@class="order-btn-group"][div[text()="Детали"]]//button')
    ORDER_DETAILS = (By.CSS_SELECTOR, '.order-details.shown')
    DELIVERY_ADDRESS_VALUE = (By.CSS_SELECTOR, '.order-details-row:first-child .o-d-h')
    DESTINATION_ADDRESS_VALUE = (By.CSS_SELECTOR, '.order-details-row:nth-child(2) .o-d-h')
    PAYMENT_METHOD_VALUE = (By.CSS_SELECTOR, '.order-details-row:nth-child(3) .o-d-h')
    TRIP_COST_VALUE = (By.CSS_SELECTOR, '.order-details-row:last-child .o-d-sh')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.wait_long = WebDriverWait(driver, 45)

    def wait_for_search_modal(self):
        self.wait.until(
            lambda d: d.find_element(*self.ORDER_TITLE).text == test_data.SEARCH_MODAL_TITLE
        )

    def is_search_modal_shown(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.ORDER_MODAL))
            return True
        except Exception:
            return False

    def get_order_title(self):
        return self.wait.until(EC.visibility_of_element_located(self.ORDER_TITLE)).text

    def get_timer_text(self):
        el = self.wait.until(EC.presence_of_element_located(self.ORDER_TIMER))
        return el.text

    def is_timer_visible(self):
        el = self.driver.find_element(*self.ORDER_TIMER)
        return bool(re.match(r'^\d{2}:\d{2}$', el.text))

    def are_search_modal_buttons_displayed(self):
        cancel = self.wait.until(EC.visibility_of_element_located(self.CANCEL_BUTTON))
        details = self.wait.until(EC.visibility_of_element_located(self.DETAILS_BUTTON))
        return cancel.is_displayed() and details.is_displayed()

    def wait_for_completed_order(self):
        self.wait_long.until(
            lambda d: test_data.COMPLETED_ORDER_TITLE_PART in d.find_element(*self.ORDER_TITLE).text
            and d.find_element(*self.ORDER_TITLE).text != '0 мин. и приедет'
        )

    def get_car_plate(self):
        return self.driver.find_element(*self.ORDER_CAR_PLATE_NUM).text

    def is_car_image_displayed(self):
        try:
            el = self.driver.find_element(*self.ORDER_NUMBER_IMAGE)
            return el.is_displayed()
        except NoSuchElementException:
            return False

    def get_driver_rating(self):
        return self.driver.find_element(*self.DRIVER_RATING).text

    def is_driver_photo_displayed(self):
        try:
            el = self.driver.find_element(*self.DRIVER_PHOTO)
            return el.is_displayed()
        except NoSuchElementException:
            return False

    def get_driver_name(self):
        return self.driver.find_element(*self.DRIVER_NAME).text

    def are_order_modal_buttons_displayed(self):
        cancel = self.wait.until(EC.visibility_of_element_located(self.CANCEL_BUTTON))
        details = self.wait.until(EC.visibility_of_element_located(self.DETAILS_BUTTON))
        return cancel.is_displayed() and details.is_displayed()

    def click_cancel(self):
        self.wait.until(EC.element_to_be_clickable(self.CANCEL_BUTTON)).click()

    def click_details(self):
        self.wait.until(EC.element_to_be_clickable(self.DETAILS_BUTTON)).click()

    def is_order_modal_closed(self):
        try:
            self.wait.until(EC.invisibility_of_element_located(self.ORDER_MODAL))
            return True
        except Exception:
            return False

    def get_trip_cost_price_number(self):
        self.wait.until(EC.visibility_of_element_located(self.ORDER_DETAILS))
        text = self.driver.find_element(*self.TRIP_COST_VALUE).text
        match = re.search(r'\d+', text)
        return match.group() if match else ''

    def get_delivery_address(self):
        self.wait.until(EC.visibility_of_element_located(self.ORDER_DETAILS))
        return self.driver.find_element(*self.DELIVERY_ADDRESS_VALUE).text

    def get_destination_address(self):
        self.wait.until(EC.visibility_of_element_located(self.ORDER_DETAILS))
        return self.driver.find_element(*self.DESTINATION_ADDRESS_VALUE).text



