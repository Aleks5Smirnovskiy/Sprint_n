import allure

import data.test_data as test_data


@allure.feature('Отрисовка маршрута')
class TestRouteDrawing:

    @allure.title('При вводе двух разных адресов на карте отображаются две точки маршрута')
    def test_two_different_addresses_show_two_map_markers(self, with_two_addresses):
        markers_count = with_two_addresses.main.get_map_route_pins_count()
        assert markers_count == test_data.MAP_ROUTE_MARKERS_COUNT
