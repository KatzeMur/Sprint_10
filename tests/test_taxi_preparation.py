import pytest
import allure
from pages.main_page import MainPage
from locators.locators import MainPageLocators
from data.data import BASE_URL, ADDRESS_FROM, ADDRESS_TO


class TestTaxiPreparation:
    @allure.title("Проверка смены активного таба при переключении режимов маршрута")
    def test_switching_modes_changes_active_tab(self, setup_page):
        page = setup_page
        page.get_mode_optimal().click()
        assert page.is_element_visible(MainPageLocators.MODE_OPTIMAL_ACTIVE)

    @allure.title("Проверка активации типов передвижения в режиме Свой")
    def test_custom_mode_activates_transport_types(self, setup_page):
        page = setup_page
        page.get_mode_custom().click()
        assert page.is_element_visible(MainPageLocators.TYPE_CAR)
        assert page.is_element_visible(MainPageLocators.TYPE_WALK)
        assert page.is_element_visible(MainPageLocators.TYPE_TAXI)

    @allure.title("Проверка наличия кнопки Вызвать такси в режиме Быстрый")
    def test_fast_mode_has_call_taxi_button(self, setup_page):
        page = setup_page
        page.get_mode_fast().click()
        assert page.is_element_visible(MainPageLocators.BUTTON_CALL_TAXI)

    @allure.title("Проверка наличия кнопки Забронировать в режиме Свой + Драйв")
    def test_custom_drive_mode_has_book_button(self, setup_page):
        page = setup_page
        page.get_mode_custom().click()
        page.get_type_drive().click()
        assert page.is_element_visible(MainPageLocators.BUTTON_BOOK_DRIVE)
        