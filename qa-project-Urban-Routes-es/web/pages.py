from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class UrbanRoutesPage:
    # 1. Configurar las direcciones y abrir las opciones del taxi.
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    route_fields = (By.CLASS_NAME, 'dst-picker')

    open_taxi_options_button = (By.CSS_SELECTOR, '.button.round')
    route_picker = (By.CSS_SELECTOR, '.type-picker.shown')

    tariff_picker = (By.CSS_SELECTOR, '.tariff-picker.shown')
    comfort_card = (By.XPATH, "//div[@class='tcard-title' and normalize-space()='Comfort']/parent::div")
    selected_tariff_title = (By.CSS_SELECTOR, '.tariff-picker.shown .tcard.active .tcard-title')
    title_confort = (By.CSS_SELECTOR, '.tariff-picker.shown .tcard.active .tcard-title')
    phone_button = (By.CSS_SELECTOR, '.np-button')
    phone_field = (By.ID, 'phone')

    phone_next_button = (By.CSS_SELECTOR, '.number-picker.open .section.active button.button.full')

    phone_code_field = (By.ID, 'code')

    confirmed_phone_number_2 = (
        By.CSS_SELECTOR,
        '.np-button.filled .np-text'
    )
    phone_confirm_button = (
        By.CSS_SELECTOR,
        '.number-picker.open .section.active button[type="submit"]'
    )

    card_number_field = (
        By.CSS_SELECTOR,
        '.payment-picker.open .section.active input#number'
    )

    card_cvv_field = (
        By.CSS_SELECTOR,
        '.payment-picker.open .section.active input#code'
    )

    payment_method_button = (By.CSS_SELECTOR, '.pp-button')
    add_card_option = (
        By.XPATH,
        "//div[@class='pp-title' and normalize-space()='Agregar tarjeta']/parent::div"
    )

    add_card_submit_button = (By.CSS_SELECTOR,
                              '.payment-picker.open .section.active button[type="submit"]')

    close_payment_button = (
        By.CSS_SELECTOR,
        '.payment-picker.open .section.active button.close-button.section-close'
    )

    added_card_title = (
        By.XPATH,
        "//div[@class='payment-picker open']"
        "//div[@class='section active']"
        "//div[@class='pp-title' and normalize-space()='Tarjeta']"
    )

    blanket_and_tissues_switch = (By.CLASS_NAME, 'switch')

    blanket_and_tissues_checkbox = (
        By.XPATH,
        "//div[@class='r-sw-label' and normalize-space()='Manta y pañuelos']"
        "/parent::div//input[@type='checkbox']"
    )
    ice_cream_plus_button = (
        By.XPATH,
        "//div[@class='r-counter-label' and normalize-space()='Helado']"
        "/parent::div//div[@class='counter-plus']"
    )
    ice_cream_counter = (
        By.XPATH,
        "//div[@class='r-counter-label' and normalize-space()='Helado']"
        "/parent::div//div[@class='counter-value']"
    )
    driver_message_field = (By.ID, 'comment')

    request_taxi_button = By.CSS_SELECTOR, '.smart-button-main'
    taxi_search_modal = (By.CSS_SELECTOR, '.order.shown .order-body')
    # Ingresa r todos los localizadores
    def __init__(self, driver):
        self.driver = driver

    # Ingresar la ruta  un taxi
    def set_from(self, from_address):
        self.driver.find_element(*self.from_field).send_keys(from_address)

    def set_to(self, to_address):
        self.driver.find_element(*self.to_field).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def wait_for_route_fields(self):
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(self.route_fields))

    # seleccionar el auto

    def click_open_taxi_options(self):
        self.driver.find_element(*self.open_taxi_options_button).click()

    def wait_for_route_picker(self):
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(self.route_picker))

    def wait_for_open_taxi_options_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.open_taxi_options_button))

    # Selectr confort
    def click_comfort(self):
        self.driver.find_element(*self.comfort_card).click()

    def wait_for_comfort(self):
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(self.comfort_card))

    def wait_for_tariff_picker(self):
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(self.tariff_picker))

    def get_selected_tariff(self):
        return self.driver.find_element(*self.selected_tariff_title).text

    def open_taxi_options(self):
        self.wait_for_open_taxi_options_button()
        self.wait_for_route_picker()
        self.click_open_taxi_options()

    def get_text_confort(self):
        return self.driver.find_element(*self.title_confort).text

    # Ingresar numero
    def click_phone_button(self):
        self.driver.find_element(*self.phone_button).click()

    def wait_for_phone_button(self):
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_all_elements_located(self.phone_button))

    def set_phone_number(self, number):
        nn = self.driver.find_element(*self.phone_field)
        nn.send_keys(number)
        nn.send_keys(Keys.TAB)

    def wait_for_phone_field(self):
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_all_elements_located(self.phone_field))

    def get_phone_number(self):
        return self.driver.find_element(*self.phone_field).get_property('value')

    def click_phone_next(self):
        self.driver.find_element(*self.phone_next_button).click()

    def wait_for_phone_next_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_all_elements_located(self.phone_next_button))

    def set_route(self, fron_adress, to_adres):
        self.set_from(fron_adress)
        self.set_to(to_adres)

    # esperearcodigo
    def set_phone_code(self, code):
        self.driver.find_element(*self.phone_code_field).send_keys(code)

    def wait_for_phone_code_field(self):
        return WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                self.phone_code_field
            )
        )

    def click_phone_confirm(self):
        self.driver.find_element(*self.phone_confirm_button).click()

    def wait_for_phone_confirm_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_all_elements_located(self.phone_confirm_button))

    def confirmed_phone(self):
       return self.driver.find_element(*self.confirmed_phone_number_2).text

    def wait_phone_confirmed(self):
        return WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.confirmed_phone_number_2))
    # Selecccionar_trajeta
    def click_payment_method(self):
        self.driver.find_element(*self.payment_method_button).click()

    def wait_for_payment_method(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.payment_method_button))

    def click_add_card_option(self):
        self.driver.find_element(*self.add_card_option).click()

    def wait_for_add_card_option(self):
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(self.add_card_option))

    def set_card_number(self, numero):
        self.driver.find_element(*self.card_number_field).send_keys(numero)

    def set_card_cvv(self, code):
        self.driver.find_element(*self.card_cvv_field).send_keys(code, Keys.TAB)

    def wait_for_card_number_field(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_all_elements_located(self.card_number_field))

    def wait_for_card_cvv_field(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.card_cvv_field))

    def click_add_card(self):
        self.driver.find_element(*self.add_card_submit_button).click()

    def wait_for_add_card_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_all_elements_located(self.add_card_submit_button))

    def click_close_payment(self):
        self.driver.find_element(*self.close_payment_button).click()

    def wait_for_close_payment_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_all_elements_located(self.close_payment_button))

    def is_add_card_enabled(self):
        return self.driver.find_element(*self.add_card_submit_button).is_enabled()

    def wait_for_add_card_enabled(self):
        WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable(
            self.add_card_submit_button
        )
        )

    def get_added_card_title(self):
        return self.driver.find_element(*self.added_card_title).text

    def wait_for_added_card(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.added_card_title))

    def get_card_title(self):
        return self.driver.find_element(*self.added_card_title).text

    # Mensaje a conductor
    def write_driver_message(self, message):
        self.driver.find_element(*self.driver_message_field).send_keys(message)

    def get_driver_message(self):
        return self.driver.find_element(*self.driver_message_field).get_property('value')

    def wait_for_driver_message_field(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_all_elements_located(self.driver_message_field))

    ##selecionar pañluelo y manta
    def click_blanket_and_tissues(self):
        self.driver.find_element(*self.blanket_and_tissues_switch).click()

    def wait_for_blanket_and_tissues(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_all_elements_located(self.blanket_and_tissues_switch))

    def wait_for_blanket_and_tissues_checkbox(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.presence_of_element_located(self.blanket_and_tissues_checkbox))

    def is_blanket_and_tissues_selected(self):
        return self.driver.find_element(*self.blanket_and_tissues_checkbox).is_selected()

    ##selecionar 2 elados
    def click_ice_cream_twice(self):
        for i in range(2):
            self.driver.find_element(*self.ice_cream_plus_button).click()

    def wait_for_ice_cream_plus(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_all_elements_located(self.ice_cream_plus_button))

    def get_ice_cream_count(self):
        return int(self.driver.find_element(*self.ice_cream_counter).text)

    # pedirtaxi
    def click_request_taxi(self):
        self.driver.find_element(*self.request_taxi_button).click()

    def wait_for_request_taxi_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_all_elements_located(self.request_taxi_button))

    def scroll_to_phone_button(self):
        phone_button = WebDriverWait(self.driver, 10).until(
            expected_conditions.presence_of_element_located(self.phone_button)
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});",
            phone_button
        )

    def wait_for_taxi_search_modal(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                self.taxi_search_modal
            )
        )

    def is_taxi_search_modal_visible(self):
        return self.driver.find_element(
            *self.taxi_search_modal
        ).is_displayed()

    def select_comfort(self):
        self.wait_for_tariff_picker()
        self.wait_for_comfort()
        self.click_comfort()

    def open_phone_modal(self):
        self.wait_for_phone_button()
        self.click_phone_button()

    def enter_phone_and_request_code(self, phone):
        self.wait_for_phone_field()
        self.set_phone_number(phone)
        self.wait_for_phone_next_button()
        self.click_phone_next()

    def confirm_phone_number(self, code):
        self.wait_for_phone_code_field()
        self.set_phone_code(code)
        self.wait_for_phone_confirm_button()
        self.click_phone_confirm()

    def add_credit_card(self, cardnum, codecard):
        self.wait_for_payment_method()
        self.click_payment_method()
        self.wait_for_add_card_option()
        self.click_add_card_option()
        self.wait_for_card_number_field()
        self.set_card_number(cardnum)
        self.wait_for_card_cvv_field()
        self.set_card_cvv(codecard)
        self.wait_for_add_card_button()
        self.click_add_card()
        self.wait_for_close_payment_button()
        self.click_close_payment()

    def set_driver_message(self, mesage):
        self.wait_for_driver_message_field()
        self.write_driver_message(mesage)
        # self.get_messa_driver()

    def select_blanket_and_tissues(self):
        self.wait_for_blanket_and_tissues()
        self.click_blanket_and_tissues()

    def add_two_ice_creams(self):
        self.wait_for_ice_cream_plus()
        self.click_ice_cream_twice()

    def request_taxi(self):
        self.wait_for_request_taxi_button()
        self.click_request_taxi()

    def taximodal(self):
        self.wait_for_taxi_search_modal()

