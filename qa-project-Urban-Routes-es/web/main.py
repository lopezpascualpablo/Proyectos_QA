import data
from selenium import webdriver
from helpers import (retrieve_phone_code, prepare_route, prepare_comfort, prepare_phone_confirmed, prepare_payment)


class TestUrbanRoutes:
    driver = None

    @classmethod
    def setup_class(cls):
        # no lo modifiques, ya que necesitamos un registro adicional habilitado para recuperar el código de confirmación del teléfono
        from selenium.webdriver import DesiredCapabilities
        options = webdriver.ChromeOptions()

        # Mantiene el registro necesario para recuperar
        # el código de confirmación del teléfono.
        options.set_capability(
            "goog:loggingPrefs",
            {"performance": "ALL"}
        )

        cls.driver = webdriver.Chrome(options=options)

        # capabilities = DesiredCapabilities.CHROME
        # capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
        # cls.driver = webdriver.Chrome(desired_capabilities=capabilities)

    def test_set_route(self):
        routes_page = prepare_route(self.driver)
        assert routes_page.get_from() == data.address_from
        assert routes_page.get_to() == data.address_to

    def test_2_select_comfort_tariff(self):
        routes_page = prepare_comfort(self.driver)
        assert routes_page.get_text_confort() == "Comfort"

    def test_3_add_phone_number(self):
        routes_page = prepare_comfort(self.driver)
        routes_page.scroll_to_phone_button()
        routes_page.open_phone_modal()
        routes_page.wait_for_phone_field()
        phone_number = data.phone_number
        routes_page.set_phone_number(phone_number)
        assert routes_page.get_phone_number() == phone_number

        routes_page.wait_for_phone_next_button()
        routes_page.click_phone_next()
        confirmation_code = retrieve_phone_code(self.driver)
        routes_page.confirm_phone_number(confirmation_code)
        routes_page.wait_phone_confirmed()
        assert routes_page.confirmed_phone() == phone_number

    def test_4_add_credit_card(self):
        routes_page = prepare_phone_confirmed(self.driver)
        routes_page.wait_for_payment_method()
        routes_page.click_payment_method()
        routes_page.wait_for_add_card_option()
        routes_page.click_add_card_option()
        routes_page.wait_for_add_card_button()

        assert not routes_page.is_add_card_enabled()
        card_number = data.card_number
        card_cvv = data.card_code
        routes_page.wait_for_card_number_field()
        routes_page.set_card_number(card_number)
        routes_page.wait_for_card_cvv_field()
        routes_page.set_card_cvv(card_cvv)
        routes_page.wait_for_add_card_enabled()
        assert routes_page.is_add_card_enabled()
        routes_page.click_add_card()
        routes_page.wait_for_added_card()
        assert routes_page.get_card_title() == "Tarjeta"
        routes_page.wait_for_close_payment_button()
        routes_page.click_close_payment()

    def test_5_add_driver_message(self):
        routes_page = prepare_comfort(self.driver)
        driver_message = data.message_for_driver
        routes_page.set_driver_message(driver_message)
        assert routes_page.get_driver_message() == driver_message

    def test_6_order_blanket_and_tissues(self):
        routes_page = prepare_comfort(self.driver)
        routes_page.select_blanket_and_tissues()
        routes_page.wait_for_blanket_and_tissues_checkbox()
        assert routes_page.is_blanket_and_tissues_selected()

    def test_7_order_two_ice_creams(self):
        routes_page = prepare_comfort(self.driver)
        routes_page.add_two_ice_creams()
        assert routes_page.get_ice_cream_count() == 2

    def test_8_search_car_modal(self):
        routes_page = prepare_payment(self.driver)
        routes_page.request_taxi()
        routes_page.taximodal()
        assert routes_page.is_taxi_search_modal_visible()

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
