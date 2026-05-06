from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MainPage:
    FROM_LABEL = (By.CSS_SELECTOR, 'label[for="from"]')
    TO_LABEL = (By.CSS_SELECTOR, 'label[for="to"]')
    FROM_INPUT = (By.ID, 'from')
    TO_INPUT = (By.ID, 'to')
    MAP_ROUTE_PINS = (By.CSS_SELECTOR, '.ymaps-2-1-79-route-pin')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self, url):
        self.driver.get(url)

    def enter_from_address(self, address):
        self.wait.until(EC.element_to_be_clickable(self.FROM_LABEL)).click()
        from_input = self.driver.find_element(*self.FROM_INPUT)
        from_input.clear()
        from_input.send_keys(address)

    def enter_to_address(self, address):
        self.wait.until(EC.element_to_be_clickable(self.TO_LABEL)).click()
        to_input = self.driver.find_element(*self.TO_INPUT)
        to_input.clear()
        to_input.send_keys(address)

    def get_map_route_pins_count(self):
        self.wait.until(
            lambda d: len(d.find_elements(*self.MAP_ROUTE_PINS)) >= 2
        )
        return len(self.driver.find_elements(*self.MAP_ROUTE_PINS))
