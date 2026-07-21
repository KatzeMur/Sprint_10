import pytest
import allure
from pages.main_page import MainPage
from locators.locators import MainPageLocators
from data.data import BASE_URL, ADDRESS_FROM, ADDRESS_TO


class TestRouteRendering:
    @allure.title("Проверка отображения двух точек маршрута на карте")
    def test_two_pins_displayed(self, setup_page):
        page = setup_page
        assert page.is_element_visible(MainPageLocators.ROUTE_PIN_START)
        assert page.is_element_visible(MainPageLocators.ROUTE_PIN_END)
        