from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains


class OrderPage:
    TARIFF_CARDS = (By.CSS_SELECTOR, '.tcard')
    ACTIVE_TARIFF_CARD = (By.CSS_SELECTOR, '.tcard.active')
    TARIFF_TITLE_IN_CARD = (By.CSS_SELECTOR, '.tcard-title')
    TARIFF_PRICE_IN_CARD = (By.CSS_SELECTOR, '.tcard-price')
    TARIFF_INFO_BUTTONS = (By.CSS_SELECTOR, '.i-button.tcard-i')
    PHONE_FIELD = (By.CSS_SELECTOR, '.np-button')
    PAYMENT_FIELD = (By.CSS_SELECTOR, '.pp-button')
    COMMENT_FIELD = (By.ID, 'comment')
    REQUIREMENTS_BLOCK = (By.CSS_SELECTOR, '.reqs')
    REQUIREMENTS_HEADER = (By.CSS_SELECTOR, '.reqs-header')
    REQUIREMENTS_BODY = (By.CSS_SELECTOR, '.reqs-body')
    LAPTOP_TABLE_CHECKBOX = (By.CSS_SELECTOR, '.switch-input')
    LAPTOP_TABLE_SLIDER = (By.CSS_SELECTOR, '.reqs-body .slider.round')
    ORDER_BUTTON = (By.CSS_SELECTOR, 'button.smart-button')
    TARIFF_PICKER = (By.CSS_SELECTOR, '.tariff-picker.shown')

    TARIFF_TOOLTIPS = [
        (By.ID, 'tariff-card-0'),
        (By.ID, 'tariff-card-1'),
        (By.ID, 'tariff-card-2'),
        (By.ID, 'tariff-card-3'),
        (By.ID, 'tariff-card-4'),
        (By.ID, 'tariff-card-5'),
    ]
    TARIFF_TOOLTIP_DESCRIPTIONS = [
        (By.CSS_SELECTOR, '#tariff-card-0 .i-dPrefix'),
        (By.CSS_SELECTOR, '#tariff-card-1 .i-dPrefix'),
        (By.CSS_SELECTOR, '#tariff-card-2 .i-dPrefix'),
        (By.CSS_SELECTOR, '#tariff-card-3 .i-dPrefix'),
        (By.CSS_SELECTOR, '#tariff-card-4 .i-dPrefix'),
        (By.CSS_SELECTOR, '#tariff-card-5 .i-dPrefix'),
    ]

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.actions = ActionChains(driver)

    def get_tariff_cards_count(self):
        return len(self.wait.until(EC.presence_of_all_elements_located(self.TARIFF_CARDS)))

    def get_active_tariff_cards_count(self):
        return len(self.driver.find_elements(*self.ACTIVE_TARIFF_CARD))

    def get_active_tariff_name(self):
        card = self.wait.until(EC.presence_of_element_located(self.ACTIVE_TARIFF_CARD))
        return card.find_element(*self.TARIFF_TITLE_IN_CARD).text

    def get_active_tariff_price(self):
        self.wait.until(
            lambda d: d.find_element(*self.ACTIVE_TARIFF_CARD)
                       .find_element(*self.TARIFF_PRICE_IN_CARD)
                       .text.strip() != ''
        )
        card = self.driver.find_element(*self.ACTIVE_TARIFF_CARD)
        return card.find_element(*self.TARIFF_PRICE_IN_CARD).text

    def get_tariff_price(self, tariff_name):
        cards = self.wait.until(EC.presence_of_all_elements_located(self.TARIFF_CARDS))
        for card in cards:
            if card.find_element(*self.TARIFF_TITLE_IN_CARD).text == tariff_name:
                return card.find_element(*self.TARIFF_PRICE_IN_CARD).text
        raise ValueError(f"Tariff '{tariff_name}' not found")

    def hover_tariff_info_button(self, index):
        buttons = self.wait.until(EC.presence_of_all_elements_located(self.TARIFF_INFO_BUTTONS))
        button = buttons[index]
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center', inline: 'center'});", button)
        self.driver.execute_script("arguments[0].style.display = 'block';", button)
        self.driver.execute_script(
            "arguments[0].dispatchEvent(new MouseEvent('mouseenter', {bubbles: true, cancelable: true}));"
            "arguments[0].dispatchEvent(new MouseEvent('mouseover', {bubbles: true, cancelable: true}));",
            button
        )

    def get_tooltip_description(self, index):
        tooltip_id = self.TARIFF_TOOLTIPS[index][1]
        description_locator = self.TARIFF_TOOLTIP_DESCRIPTIONS[index]
        self.wait.until(
            lambda d: d.execute_script(
                "var el = document.getElementById(arguments[0]);"
                "return el && window.getComputedStyle(el).opacity === '1';",
                tooltip_id
            )
        )
        self.wait.until(
            lambda d: d.find_element(*description_locator).text != ''
        )
        return self.driver.find_element(*description_locator).text

    def is_phone_field_displayed(self):
        try:
            el = self.wait.until(EC.visibility_of_element_located(self.PHONE_FIELD))
            return el.is_displayed()
        except Exception:
            return False

    def is_payment_field_displayed(self):
        try:
            el = self.wait.until(EC.visibility_of_element_located(self.PAYMENT_FIELD))
            return el.is_displayed()
        except Exception:
            return False

    def is_comment_field_displayed(self):
        try:
            el = self.wait.until(EC.visibility_of_element_located(self.COMMENT_FIELD))
            return el.is_displayed()
        except Exception:
            return False

    def is_requirements_block_displayed(self):
        try:
            el = self.wait.until(EC.visibility_of_element_located(self.REQUIREMENTS_BLOCK))
            return el.is_displayed()
        except Exception:
            return False

    def enable_laptop_table_checkbox(self):
        reqs_body = self.driver.find_element(*self.REQUIREMENTS_BODY)
        if not reqs_body.is_displayed():
            reqs_header = self.wait.until(EC.presence_of_element_located(self.REQUIREMENTS_HEADER))
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'}); arguments[0].click();", reqs_header)
            self.wait.until(
                lambda d: d.find_element(*self.REQUIREMENTS_BODY).is_displayed()
            )
        slider = self.wait.until(EC.element_to_be_clickable(self.LAPTOP_TABLE_SLIDER))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'}); arguments[0].click();", slider)

    def click_order_button(self):
        self.wait.until(EC.element_to_be_clickable(self.ORDER_BUTTON)).click()

    def is_tariff_picker_displayed(self):
        try:
            el = self.wait.until(EC.visibility_of_element_located(self.TARIFF_PICKER))
            return el.is_displayed()
        except Exception:
            return False
