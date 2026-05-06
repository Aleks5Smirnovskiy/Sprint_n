import allure

import data.test_data as test_data


@allure.feature('Отрисовка блока с выбором маршрута')
class TestRouteBlock:

    @allure.title('При вводе двух разных адресов отображается блок с выбором маршрута')
    def test_two_different_addresses_show_route_block(self, with_two_addresses):
        is_displayed = with_two_addresses.route.is_results_container_displayed()
        assert is_displayed

    @allure.title('При вводе одинакового адреса блок маршрута показывает Авто Бесплатно В пути 0 мин.')
    def test_same_address_shows_free_route_text(self, with_same_addresses):
        results_text = ' '.join(with_same_addresses.route.get_results_container_text().split())
        assert test_data.SAME_ADDRESS_ROUTE_TEXT in results_text
