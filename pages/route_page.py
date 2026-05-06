from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class RoutePage:
    ROUTE_TYPE_TABS = (By.CSS_SELECTOR, '.mode')
    ACTIVE_ROUTE_TYPE = (By.CSS_SELECTOR, '.mode.active')
    RESULTS_CONTAINER = (By.CSS_SELECTOR, '.results-container')
    ROUTE_COST = (By.CSS_SELECTOR, '.results-text .text')
    ROUTE_DURATION = (By.CSS_SELECTOR, '.results-text .duration')
    ACTION_BUTTON = (By.CSS_SELECTOR, '.results-text .button.round')
    TRANSPORT_TYPES = (By.CSS_SELECTOR, '.type')
    DISABLED_TRANSPORT_TYPES = (By.CSS_SELECTOR, '.type.disabled')
    DRIVE_TYPE = (By.CSS_SELECTOR, '.type.drive')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def click_route_type(self, route_type_text):
        tabs = self.wait.until(EC.presence_of_all_elements_located(self.ROUTE_TYPE_TABS))
        for tab in tabs:
            if tab.text == route_type_text:
                tab.click()
                return
        raise ValueError(f"Route type '{route_type_text}' not found")

    def get_active_route_type_text(self):
        return self.wait.until(EC.presence_of_element_located(self.ACTIVE_ROUTE_TYPE)).text

    def is_results_container_displayed(self):
        try:
            el = self.wait.until(EC.visibility_of_element_located(self.RESULTS_CONTAINER))
            return el.is_displayed()
        except Exception:
            return False

    def get_results_container_normalized_text(self):
        container = self.wait.until(EC.visibility_of_element_located(self.RESULTS_CONTAINER))
        return ' '.join(container.text.split())

    def get_route_cost_text(self):
        return self.wait.until(EC.visibility_of_element_located(self.ROUTE_COST)).text

    def get_route_duration_text(self):
        return self.wait.until(EC.visibility_of_element_located(self.ROUTE_DURATION)).text

    def get_action_button_text(self):
        return self.wait.until(EC.visibility_of_element_located(self.ACTION_BUTTON)).text

    def is_action_button_displayed(self):
        try:
            el = self.wait.until(EC.visibility_of_element_located(self.ACTION_BUTTON))
            return el.is_displayed()
        except Exception:
            return False

    def click_call_taxi(self):
        self.wait.until(EC.element_to_be_clickable(self.ACTION_BUTTON)).click()

    def get_transport_types_count(self):
        return len(self.wait.until(EC.presence_of_all_elements_located(self.TRANSPORT_TYPES)))

    def get_disabled_transport_types_count(self):
        return len(self.driver.find_elements(*self.DISABLED_TRANSPORT_TYPES))

    def click_drive_type(self):
        self.wait.until(
            lambda d: 'disabled' not in d.find_element(*self.DRIVE_TYPE).get_attribute('class')
        )
        self.driver.find_element(*self.DRIVE_TYPE).click()
