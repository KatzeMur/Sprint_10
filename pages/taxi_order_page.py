from pages.base_page import BasePage
from locators.locators import (
    TARIFF_CARD_WORKING, TOOLTIP_ICON, TOOLTIP_DESCRIPTION,
    INPUT_PHONE, PAYMENT_METHOD, INPUT_COMMENT,
    REQUIREMENTS_HEADER, REQUIREMENTS_SECTION, SWITCH_LAPTOP_TABLE,
    BUTTON_ORDER_SUBMIT
)


class TaxiOrderPage(BasePage):
    TARIFF_CARD_WORKING = TARIFF_CARD_WORKING
    TOOLTIP_ICON = TOOLTIP_ICON
    TOOLTIP_DESCRIPTION = TOOLTIP_DESCRIPTION
    INPUT_PHONE = INPUT_PHONE
    PAYMENT_METHOD = PAYMENT_METHOD
    INPUT_COMMENT = INPUT_COMMENT
    REQUIREMENTS_HEADER = REQUIREMENTS_HEADER
    REQUIREMENTS_SECTION = REQUIREMENTS_SECTION
    SWITCH_LAPTOP_TABLE = SWITCH_LAPTOP_TABLE
    BUTTON_ORDER_SUBMIT = BUTTON_ORDER_SUBMIT

    def get_tariff_card_working(self):
        return self.find_element(TARIFF_CARD_WORKING)

    def get_tooltip_icon(self):
        return self.find_element(TOOLTIP_ICON)

    def get_tooltip_description(self):
        return self.find_element(TOOLTIP_DESCRIPTION)

    def get_input_phone(self):
        return self.find_element(INPUT_PHONE)

    def get_payment_method(self):
        return self.find_element(PAYMENT_METHOD)

    def get_input_comment(self):
        return self.find_element(INPUT_COMMENT)

    def get_requirements_header(self):
        return self.find_element(REQUIREMENTS_HEADER)

    def get_requirements_section(self):
        return self.find_element(REQUIREMENTS_SECTION)

    def get_switch_laptop_table(self):
        return self.find_element(SWITCH_LAPTOP_TABLE)

    def get_button_order_submit(self):
        return self.find_element(BUTTON_ORDER_SUBMIT)
    