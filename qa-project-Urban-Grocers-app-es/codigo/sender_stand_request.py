import requests
import configuration
import data

def get_docs():
    return requests.get(configuration.URL_SERVICE + configuration.DOC_PATH)
response = get_docs()
print(response.status_code)

def get_logs():
    return (requests.get
            (configuration.URL_SERVICE +
             configuration.LOG_MAIN_PATH,
             params={"count": 20}))
respose = get_logs()
print(respose.status_code)
print(response.headers)

def get_users_table():
    return requests.get(configuration.URL_SERVICE + configuration.USERS_TABLE_PATH)
response = get_users_table()
print(response.status_code)


def post_new_user(body):
    return requests.post(
        configuration.URL_SERVICE + configuration.CREATE_USER_PATH,
                         json = body,
                         headers= data.headers)
if __name__ == "__main__":
    response = post_new_user(data.user_body)
    print("URL enviada:", response.url)
    print("Status code:", response.status_code)
    print("Content-Type:", response.headers.get("Content-Type"))
    print("CAuthorization:", response.headers.get("Authorization"))
    print("Respuesta:")
    print(response.text)
try:
    print(response.json())
except requests.exceptions.JSONDecodeError:
    print("La respuesta no contiene JSON válido.")

def post_new_client_kit(kit_body, auth_token):
    header_autorizacion = data.headers.copy()
    header_autorizacion["Authorization"] = f"Bearer {auth_token}"
    return requests.post(
        configuration.URL_SERVICE + configuration.KITS_PATH,
        json=kit_body,
        headers = header_autorizacion)