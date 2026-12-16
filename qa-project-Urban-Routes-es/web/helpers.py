import data
from pages import UrbanRoutesPage

# no modificar
def retrieve_phone_code(driver) -> str:
    """Este código devuelve un número de confirmación de teléfono y lo devuelve como un string.
    Utilízalo cuando la aplicación espere el código de confirmación para pasarlo a tus pruebas.
    El código de confirmación del teléfono solo se puede obtener después de haberlo solicitado en la aplicación."""

    import json
    import time
    from selenium.common import WebDriverException

    code = None
    for i in range(10):
        try:
            logs = [log["message"] for log in driver.get_log('performance') if log.get("message")
                    and 'api/v1/number?number' in log.get("message")]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd('Network.getResponseBody',
                                              {'requestId': message_data["params"]["requestId"]})
                code = ''.join([x for x in body['body'] if x.isdigit()])
        except WebDriverException:
            time.sleep(1)
            continue
        if not code:
            raise Exception("No se encontró el código de confirmación del teléfono.\n"
                            "Utiliza 'retrieve_phone_code' solo después de haber solicitado el código en tu aplicación.")
        return code


def prepare_route(driver):
    driver.get(data.urban_routes_url)
    routes_page = UrbanRoutesPage(driver)

    routes_page.wait_for_route_fields()
    routes_page.set_route(
        data.address_from,
        data.address_to
    )

    return routes_page


def prepare_comfort(driver):
    routes_page = prepare_route(driver)

    routes_page.open_taxi_options()
    routes_page.select_comfort()

    return routes_page


def prepare_phone_confirmed(driver):
    routes_page = prepare_comfort(driver)

    routes_page.scroll_to_phone_button()
    routes_page.open_phone_modal()

    routes_page.wait_for_phone_field()
    routes_page.set_phone_number(data.phone_number)

    routes_page.wait_for_phone_next_button()
    routes_page.click_phone_next()

    confirmation_code = retrieve_phone_code(driver)
    routes_page.confirm_phone_number(confirmation_code)

    return routes_page


def prepare_payment(driver):
    routes_page = prepare_phone_confirmed(driver)

    routes_page.wait_for_payment_method()
    routes_page.click_payment_method()

    routes_page.wait_for_add_card_option()
    routes_page.click_add_card_option()
    routes_page.wait_for_add_card_button()

    routes_page.wait_for_card_number_field()
    routes_page.set_card_number(data.card_number)

    routes_page.wait_for_card_cvv_field()
    routes_page.set_card_cvv(data.card_code)

    routes_page.wait_for_add_card_enabled()
    routes_page.click_add_card()

    routes_page.wait_for_close_payment_button()
    routes_page.click_close_payment()

    return routes_page
