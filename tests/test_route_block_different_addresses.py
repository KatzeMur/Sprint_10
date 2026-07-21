import pytest
import allure
from pages.main_page import MainPage
from locators.locators import MainPageLocators
from data.data import BASE_URL, ADDRESS_FROM, ADDRESS_TO


class TestRouteBlockDifferentAddresses:
    @allure.title("Проверка отображения блока маршрута при разных адресах")
    def test_route_block_displayed_different_addresses(self, setup_page):
        page = setup_page
        assert page.is_element_visible(MainPageLocators.ROUTE_BLOCK)
        