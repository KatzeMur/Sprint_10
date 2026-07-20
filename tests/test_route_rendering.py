import pytest
import allure
from pages.main_page import MainPage
from data.data import BASE_URL, ADDRESS_FROM, ADDRESS_TO


class TestRouteRendering:
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.page = MainPage(driver)
        self.page.open(BASE_URL)
        self.page.get_input_from().send_keys(ADDRESS_FROM)
        self.page.get_input_to().send_keys(ADDRESS_TO)

    @allure.title("Проверка отображения двух точек маршрута на карте")
    def test_two_pins_displayed(self):
        assert self.page.is_element_visible(MainPage.ROUTE_PIN_START)
        assert self.page.is_element_visible(MainPage.ROUTE_PIN_END)
        