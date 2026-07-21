import pytest
import allure
from pages.main_page import MainPage
from locators.locators import MainPageLocators
from data.data import BASE_URL, ADDRESS_FROM


class TestRouteBlockSameAddress:
    @allure.title("Проверка текста и времени маршрута при одинаковых адресах")
    def test_route_block_same_address_text(self, driver):
        page = MainPage(driver)
        page.open(BASE_URL)
        page.get_input_from().send_keys(ADDRESS_FROM)
        page.get_input_to().send_keys(ADDRESS_FROM)
        
        text = page.get_element_text(MainPageLocators.ROUTE_TEXT_SAME_ADDRESS)
        duration = page.get_element_text(MainPageLocators.ROUTE_DURATION_SAME_ADDRESS)
        assert "Авто Бесплатно" in text
        assert "В пути 0 мин." in duration
        