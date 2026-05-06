import re

import allure
import pytest

import data.test_data as test_data


@allure.feature('Заказ тарифа Такси — форма')
class TestTaxiOrderForm:

    @allure.title('Форма заказа содержит 6 тарифов, один из которых активный')
    def test_order_form_shows_all_6_tariffs_with_one_active(self, with_order_form):
        tariff_count = with_order_form.order.get_tariff_cards_count()
        active_count = with_order_form.order.get_active_tariff_cards_count()
        assert tariff_count == test_data.TARIFF_COUNT
        assert active_count == 1

    @allure.title('Тултип тарифа Рабочий содержит описание по ТЗ')
    def test_rabochiy_tariff_tooltip_description(self, with_order_form):
        index = test_data.TARIFF_DESCRIPTION_INDICES['Рабочий']
        with_order_form.order.hover_tariff_info_button(index)
        description = with_order_form.order.get_tooltip_description(index)
        assert description == test_data.TARIFF_DESCRIPTIONS['Рабочий']

    @allure.title('Тултип тарифа Сонный содержит описание по ТЗ')
    @pytest.mark.xfail(reason='Баг: описание тарифа Сонный перепутано с Разговорчивым')
    def test_sonny_tariff_tooltip_description(self, with_order_form):
        index = test_data.TARIFF_DESCRIPTION_INDICES['Сонный']
        with_order_form.order.hover_tariff_info_button(index)
        description = with_order_form.order.get_tooltip_description(index)
        assert description == test_data.TARIFF_DESCRIPTIONS['Сонный']

    @allure.title('Тултип тарифа Отпускной содержит описание по ТЗ')
    def test_otpusknoy_tariff_tooltip_description(self, with_order_form):
        index = test_data.TARIFF_DESCRIPTION_INDICES['Отпускной']
        with_order_form.order.hover_tariff_info_button(index)
        description = with_order_form.order.get_tooltip_description(index)
        assert description == test_data.TARIFF_DESCRIPTIONS['Отпускной']

    @allure.title('Тултип тарифа Разговорчивый содержит описание по ТЗ')
    @pytest.mark.xfail(reason='Баг: описание тарифа Разговорчивый перепутано с Сонным')
    def test_razgovorchivy_tariff_tooltip_description(self, with_order_form):
        index = test_data.TARIFF_DESCRIPTION_INDICES['Разговорчивый']
        with_order_form.order.hover_tariff_info_button(index)
        description = with_order_form.order.get_tooltip_description(index)
        assert description == test_data.TARIFF_DESCRIPTIONS['Разговорчивый']

    @allure.title('Тултип тарифа Утешительный содержит описание по ТЗ')
    def test_uteshitelny_tariff_tooltip_description(self, with_order_form):
        index = test_data.TARIFF_DESCRIPTION_INDICES['Утешительный']
        with_order_form.order.hover_tariff_info_button(index)
        description = with_order_form.order.get_tooltip_description(index)
        assert description == test_data.TARIFF_DESCRIPTIONS['Утешительный']

    @allure.title('Тултип тарифа Глянцевый содержит описание по ТЗ')
    def test_glyanzevy_tariff_tooltip_description(self, with_order_form):
        index = test_data.TARIFF_DESCRIPTION_INDICES['Глянцевый']
        with_order_form.order.hover_tariff_info_button(index)
        description = with_order_form.order.get_tooltip_description(index)
        assert description == test_data.TARIFF_DESCRIPTIONS['Глянцевый']

    @allure.title('Под тарифами отображается блок с полями Телефон, Способ оплаты, Комментарий, Требования')
    def test_order_form_shows_required_fields_block(self, with_order_form):
        assert with_order_form.order.is_phone_field_displayed()
        assert with_order_form.order.is_payment_field_displayed()
        assert with_order_form.order.is_comment_field_displayed()
        assert with_order_form.order.is_requirements_block_displayed()


@allure.feature('Заказ тарифа Такси — полный сценарий')
class TestTaxiOrderFlow:

    @allure.title('После нажатия Ввести номер и заказать появляется окно Поиск машины с таймером и кнопками')
    def test_order_button_shows_search_modal(self, with_search_modal):
        title = with_search_modal.status.get_order_title()
        assert title == test_data.SEARCH_MODAL_TITLE
        assert with_search_modal.status.is_timer_visible()
        assert with_search_modal.status.are_search_modal_buttons_displayed()

    @allure.title('После завершения таймера отображается окно совершённого заказа с данными по ТЗ')
    def test_completed_order_modal_shows_required_elements(self, with_completed_order):
        title = with_completed_order.status.get_order_title()
        assert test_data.COMPLETED_ORDER_TITLE_PART in title
        assert with_completed_order.status.is_car_image_displayed()
        assert with_completed_order.status.get_driver_rating() != ''
        assert with_completed_order.status.is_driver_photo_displayed()
        assert with_completed_order.status.are_order_modal_buttons_displayed()

    @allure.title('В блоке Детали указана стоимость, соответствующая выбранному тарифу')
    def test_details_show_tariff_price(self, with_completed_order):
        expected_price_text = with_completed_order.context['selected_tariff_price']
        expected_price_num = re.search(r'\d+', expected_price_text).group()
        with_completed_order.status.click_details()
        trip_cost_text = with_completed_order.status.get_trip_cost_text()
        assert expected_price_num in trip_cost_text

    @allure.title('Нажатие кнопки Отменить закрывает окно заказа')
    def test_cancel_button_closes_order_modal(self, with_completed_order):
        with_completed_order.status.click_cancel()
        assert with_completed_order.status.is_order_modal_closed()
