import pytest
import allure
from pages.main_page import MainPage
from data.data import BASE_URL, ADDRESS_FROM, ADDRESS_TO


class TestTaxiPreparation:
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.page = MainPage(driver)
        self.page.open(BASE_URL)
        self.page.get_input_from().send_keys(ADDRESS_FROM)
        self.page.get_input_to().send_keys(ADDRESS_TO)
        self.page.is_element_visible(MainPage.ROUTE_BLOCK)

    @allure.title("Проверка смены активного таба при переключении режимов маршрута")
    def test_switching_modes_changes_active_tab(self):
        self.page.get_mode_optimal().click()
        assert self.page.is_element_visible(MainPage.MODE_OPTIMAL_ACTIVE)

    @allure.title("Проверка активации типов передвижения в режиме Свой")
    def test_custom_mode_activates_transport_types(self):
        self.page.get_mode_custom().click()
        assert self.page.is_element_visible(MainPage.TYPE_CAR)
        assert self.page.is_element_visible(MainPage.TYPE_WALK)
        assert self.page.is_element_visible(MainPage.TYPE_TAXI)

    @allure.title("Проверка наличия кнопки Вызвать такси в режиме Быстрый")
    def test_fast_mode_has_call_taxi_button(self):
        self.page.get_mode_fast().click()
        assert self.page.is_element_visible(MainPage.BUTTON_CALL_TAXI)

    @allure.title("Проверка наличия кнопки Забронировать в режиме Свой + Драйв")
    def test_custom_drive_mode_has_book_button(self):
        self.page.get_mode_custom().click()
        self.page.get_type_drive().click()
        assert self.page.is_element_visible(MainPage.BUTTON_BOOK_DRIVE)
        