from pages.base_page import BasePage
from pages.order_status_page import OrderStatusPage
from pages.taxi_order_page import TaxiOrderPage
from locators.locators import MainPageLocators


class MainPage(BasePage):
    def get_input_from(self):
        return self.find_element(MainPageLocators.INPUT_FROM)

    def get_input_to(self):
        return self.find_element(MainPageLocators.INPUT_TO)

    def get_route_pin_start(self):
        return self.find_element(MainPageLocators.ROUTE_PIN_START)

    def get_route_pin_end(self):
        return self.find_element(MainPageLocators.ROUTE_PIN_END)

    def get_mode_optimal(self):
        return self.find_element(MainPageLocators.MODE_OPTIMAL)

    def get_mode_fast(self):
        return self.find_element(MainPageLocators.MODE_FAST)

    def get_mode_custom(self):
        return self.find_element(MainPageLocators.MODE_CUSTOM)

    def get_type_car(self):
        return self.find_element(MainPageLocators.TYPE_CAR)

    def get_type_walk(self):
        return self.find_element(MainPageLocators.TYPE_WALK)

    def get_type_taxi(self):
        return self.find_element(MainPageLocators.TYPE_TAXI)

    def get_type_bike(self):
        return self.find_element(MainPageLocators.TYPE_BIKE)

    def get_type_scooter(self):
        return self.find_element(MainPageLocators.TYPE_SCOOTER)

    def get_type_drive(self):
        return self.find_element(MainPageLocators.TYPE_DRIVE)

    def get_button_call_taxi(self):
        return self.find_element(MainPageLocators.BUTTON_CALL_TAXI)

    def get_button_book_drive(self):
        return self.find_element(MainPageLocators.BUTTON_BOOK_DRIVE)

    def is_route_block_visible(self):
        return self.is_element_visible(MainPageLocators.ROUTE_BLOCK)

    def is_route_pin_start_visible(self):
        return self.is_element_visible(MainPageLocators.ROUTE_PIN_START)

    def is_route_text_same_address_visible(self):
        return self.is_element_visible(MainPageLocators.ROUTE_TEXT_SAME_ADDRESS)

    def is_mode_optimal_active(self):
        return self.is_element_visible(MainPageLocators.MODE_OPTIMAL_ACTIVE)

    def is_type_car_visible(self):
        return self.is_element_visible(MainPageLocators.TYPE_CAR)

    def is_type_walk_visible(self):
        return self.is_element_visible(MainPageLocators.TYPE_WALK)

    def is_type_taxi_visible(self):
        return self.is_element_visible(MainPageLocators.TYPE_TAXI)

    def is_button_call_taxi_visible(self):
        return self.is_element_visible(MainPageLocators.BUTTON_CALL_TAXI)

    def is_button_book_drive_visible(self):
        return self.is_element_visible(MainPageLocators.BUTTON_BOOK_DRIVE)

    def click_call_taxi(self):
        self.get_button_call_taxi().click()
        return TaxiOrderPage(self.get_driver())

    def get_order_status_page(self):
        return OrderStatusPage(self.get_driver())
    