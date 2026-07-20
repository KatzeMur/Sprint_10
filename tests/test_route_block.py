import pytest
import allure
from pages.main_page import MainPage
from data.data import BASE_URL, ADDRESS_FROM, ADDRESS_TO


class TestRouteBlockRendering:
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.page = MainPage(driver)
        self.page.open(BASE_URL)

    @allure.title("Проверка отображения блока маршрута при разных адресах")
    def test_route_block_displayed_different_addresses(self):
        self.page.get_input_from().send_keys(ADDRESS_FROM)
        self.page.get_input_to().send_keys(ADDRESS_TO)
        assert self.page.is_element_visible(MainPage.ROUTE_BLOCK)

    @allure.title("Проверка текста и времени маршрута при одинаковых адресах")
    def test_route_block_same_address_text(self):
        self.page.get_input_from().send_keys(ADDRESS_FROM)
        self.page.get_input_to().send_keys(ADDRESS_FROM)
        text = self.page.get_element_text(MainPage.ROUTE_TEXT_SAME_ADDRESS)
        duration = self.page.get_element_text(MainPage.ROUTE_DURATION_SAME_ADDRESS)
        assert "Авто Бесплатно" in text
        assert "В пути 0 мин." in duration
        