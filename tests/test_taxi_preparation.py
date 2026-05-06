import allure

import data.test_data as test_data


@allure.feature('Подготовка к заказу такси')
class TestTaxiPreparation:

    @allure.title('Переключение между Оптимальный и Быстрый меняет активную вкладку и показывает данные маршрута')
    def test_switching_route_types_changes_active_tab_and_shows_route_data(self, with_two_addresses):
        with_two_addresses.route.click_route_type(test_data.ROUTE_TYPE_OPTIMAL)
        assert with_two_addresses.route.get_active_route_type_text() == test_data.ROUTE_TYPE_OPTIMAL
        assert with_two_addresses.route.get_route_cost_text() != ''
        assert with_two_addresses.route.get_route_duration_text() != ''

        with_two_addresses.route.click_route_type(test_data.ROUTE_TYPE_FAST)
        assert with_two_addresses.route.get_active_route_type_text() == test_data.ROUTE_TYPE_FAST
        assert with_two_addresses.route.get_route_cost_text() != ''
        assert with_two_addresses.route.get_route_duration_text() != ''

    @allure.title('Переключение на Свой активирует все типы передвижения')
    def test_custom_mode_activates_all_transport_types(self, with_two_addresses):
        with_two_addresses.route.click_route_type(test_data.ROUTE_TYPE_CUSTOM)
        assert with_two_addresses.route.get_active_route_type_text() == test_data.ROUTE_TYPE_CUSTOM
        assert with_two_addresses.route.get_disabled_transport_types_count() == 0

    @allure.title('При выборе вида маршрута Быстрый активна кнопка Вызвать такси')
    def test_fast_mode_shows_call_taxi_button(self, with_two_addresses):
        with_two_addresses.route.click_route_type(test_data.ROUTE_TYPE_FAST)
        assert with_two_addresses.route.get_action_button_text() == test_data.CALL_TAXI_BUTTON_TEXT

    @allure.title('При выборе вида маршрута Свой и типа Драйв активна кнопка Забронировать')
    def test_custom_drive_mode_shows_book_button(self, with_two_addresses):
        with_two_addresses.route.click_route_type(test_data.ROUTE_TYPE_CUSTOM)
        with_two_addresses.route.click_drive_type()
        assert with_two_addresses.route.get_action_button_text() == test_data.BOOK_BUTTON_TEXT
