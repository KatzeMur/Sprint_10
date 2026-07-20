from pages.base_page import BasePage
from pages.order_status_page import OrderStatusPage
from locators.locators import (
    INPUT_FROM, INPUT_TO, ROUTE_PIN_START, ROUTE_PIN_END,
    ROUTE_BLOCK, ROUTE_TEXT_NORMAL, ROUTE_DURATION_NORMAL,
    ROUTE_TEXT_SAME_ADDRESS, ROUTE_DURATION_SAME_ADDRESS,
    MODE_OPTIMAL, MODE_FAST, MODE_CUSTOM, MODE_OPTIMAL_ACTIVE,
    TYPE_CAR, TYPE_WALK, TYPE_TAXI, TYPE_BIKE, TYPE_SCOOTER, TYPE_DRIVE,
    BUTTON_CALL_TAXI, BUTTON_BOOK_DRIVE
)


class MainPage(BasePage):
    INPUT_FROM = INPUT_FROM
    INPUT_TO = INPUT_TO
    ROUTE_PIN_START = ROUTE_PIN_START
    ROUTE_PIN_END = ROUTE_PIN_END
    ROUTE_BLOCK = ROUTE_BLOCK
    ROUTE_TEXT_NORMAL = ROUTE_TEXT_NORMAL
    ROUTE_DURATION_NORMAL = ROUTE_DURATION_NORMAL
    ROUTE_TEXT_SAME_ADDRESS = ROUTE_TEXT_SAME_ADDRESS
    ROUTE_DURATION_SAME_ADDRESS = ROUTE_DURATION_SAME_ADDRESS
    MODE_OPTIMAL = MODE_OPTIMAL
    MODE_FAST = MODE_FAST
    MODE_CUSTOM = MODE_CUSTOM
    MODE_OPTIMAL_ACTIVE = MODE_OPTIMAL_ACTIVE
    TYPE_CAR = TYPE_CAR
    TYPE_WALK = TYPE_WALK
    TYPE_TAXI = TYPE_TAXI
    TYPE_BIKE = TYPE_BIKE
    TYPE_SCOOTER = TYPE_SCOOTER
    TYPE_DRIVE = TYPE_DRIVE
    BUTTON_CALL_TAXI = BUTTON_CALL_TAXI
    BUTTON_BOOK_DRIVE = BUTTON_BOOK_DRIVE

    def get_input_from(self):
        return self.find_element(INPUT_FROM)

    def get_input_to(self):
        return self.find_element(INPUT_TO)

    def get_route_pin_start(self):
        return self.find_element(ROUTE_PIN_START)

    def get_route_pin_end(self):
        return self.find_element(ROUTE_PIN_END)

    def get_mode_optimal(self):
        return self.find_element(MODE_OPTIMAL)

    def get_mode_fast(self):
        return self.find_element(MODE_FAST)

    def get_mode_custom(self):
        return self.find_element(MODE_CUSTOM)

    def get_type_car(self):
        return self.find_element(TYPE_CAR)

    def get_type_walk(self):
        return self.find_element(TYPE_WALK)

    def get_type_taxi(self):
        return self.find_element(TYPE_TAXI)

    def get_type_bike(self):
        return self.find_element(TYPE_BIKE)

    def get_type_scooter(self):
        return self.find_element(TYPE_SCOOTER)

    def get_type_drive(self):
        return self.find_element(TYPE_DRIVE)

    def get_button_call_taxi(self):
        return self.find_element(BUTTON_CALL_TAXI)

    def get_button_book_drive(self):
        return self.find_element(BUTTON_BOOK_DRIVE)

    def click_call_taxi(self):
        from pages.taxi_order_page import TaxiOrderPage
        self.get_button_call_taxi().click()
        return TaxiOrderPage(self.get_driver())

    def get_order_status_page(self):
        return OrderStatusPage(self.get_driver())
    