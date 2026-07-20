from pages.base_page import BasePage
from locators.locators import (
    ORDER_SEARCH_TITLE, ORDER_TIMER,
    ORDER_COMPLETED_TITLE, BUTTON_DETAILS, ORDER_COST_TEXT, 
    BUTTON_CANCEL_MODAL, BUTTON_CANCEL_ORDER
)


class OrderStatusPage(BasePage):
    ORDER_SEARCH_TITLE = ORDER_SEARCH_TITLE
    ORDER_TIMER = ORDER_TIMER
    ORDER_COMPLETED_TITLE = ORDER_COMPLETED_TITLE
    BUTTON_DETAILS = BUTTON_DETAILS
    ORDER_COST_TEXT = ORDER_COST_TEXT
    BUTTON_CANCEL_MODAL = BUTTON_CANCEL_MODAL
    BUTTON_CANCEL_ORDER = BUTTON_CANCEL_ORDER

    def get_order_search_title(self):
        return self.find_element(ORDER_SEARCH_TITLE)

    def get_order_timer(self):
        return self.find_element(ORDER_TIMER)

    def get_order_completed_title(self):
        return self.find_element(ORDER_COMPLETED_TITLE)

    def get_button_details(self):
        return self.find_element(BUTTON_DETAILS)

    def get_order_cost_text(self):
        return self.find_element(ORDER_COST_TEXT)

    def get_button_cancel_modal(self):
        return self.find_element(BUTTON_CANCEL_MODAL)

    def get_button_cancel_order(self):
        return self.find_element(BUTTON_CANCEL_ORDER)
    