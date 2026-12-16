# Urban Routes — Pruebas automatizadas de solicitud de taxi

## Descripción del proyecto

La pruebas automatizadas de la aplicaion Urban Routes, Su objetivo pricipal es comprbar el flujo de solicitud de un taxi con la tarifa confort desde la cponfiguracion de direcciones hata ekl envio de la solicitud

Los localizadores y métodos de interacción se encuentran en `UrbanRoutesPage`. Los escenarios y sus validaciones se encuentran en `TestUrbanRoutes`, dentro de `main.py`

## Acciones y validaciones

| Paso | Acción | Validación o comportamiento utilizado                                                                                                             |
| --- | --- |---------------------------------------------------------------------------------------------------------------------------------------------------|
| 1 | Configurar las direcciones Desde y Hasta. | Comparar los valores de los campos con las direcciones de `data.py`.                                                                              |
| 2 | Seleccionar la tarifa Comfort. | Comprobar que el título de la tarjeta activa sea `Comfort`.                                                                                       |
| 3 | Ingresar y confirmar el teléfono del usuario. | Comparar el número escrito antes de pulsar Siguiente; recuperar el código y confirmar el teléfono.                                                |
| 4 | Agregar una tarjeta. | Comprobar que Agregar esté deshabilitado con los campos vacíos y habilitado después de ingresar datos válidos de `data.py` y salir del campo CVV. |
| 5 | Escribir un mensaje para el conductor. | Comparar el contenido del campo con el mensaje de prueba en `data.py`.                                                                            |
| 6 | Pedir manta y pañuelos. | Activar el interruptor correspondiente y validar que se haya seleccionado.                                                                        |
| 7 | Pedir dos helados. | Pulsar dos veces el botón de incremento y comprobar que el contador de Helado sea `2`.                                                            |
| 8 | Solicitar el taxi. | Hacer clic en el botón de solicitud.                                                                                                              |

Nota: El requisito de aparición del modal de búsqueda requiere una espera y una validación de su visibilidad 
después de solicitar el taxi. El clic en el botón, por sí solo, no comprueba que el modal haya aparecido.

## Tecnologías utilizadas

| Tecnología | Uso |
| --- | --- |
| Python 3 | Implementación de las clases, métodos y pruebas. |
| Selenium WebDriver | Automatización de las interacciones con el navegador. |
| pytest | Ejecución de las pruebas y presentación de resultados y errores. |
| Google Chrome y ChromeDriver | Navegador y controlador utilizados para ejecutar las pruebas. |
| `venv` | Aislamiento de las dependencias del proyecto. |
| PyCharm y PowerShell | Edición y ejecución local en Windows. |


## Técnicas utilizadas

- **Page Object Model (POM):** separación de los localizadores y metodos de `UrbanRoutesPage` respecto de las pruebas de `TestUrbanRoutes`.
- **Localizadores por ID, clase, CSS y XPath:** permiten identificar campos, botones, tarjetas y contadores.
- **Esperas explícitas:** `WebDriverWait(self.driver, 10)` y `expected_conditions` Los métodos de espera se mantienen separados de las acciones.
- **Validaciones con `assert`:** comprueban valores de campos, la tarifa seleccionada, el estado del botón Agregar y la cantidad de helados.
- **Lectura de valores:** `get_property('value')` obtiene lo escrito en los campos; `.text` obtiene textos visibles, como títulos y contadores.
- **Estado de botones:** `.is_enabled()` permite comprobar si Agregar está habilitado o deshabilitado.
- **Cambio de foco con `Keys.TAB`:** después de escribir el CVV, se sale del campo para que la aplicación realice la validación y pueda habilitar Agregar.
- **Confirmación del teléfono:** el helper proporcionado `retrieve_phone_code()` utiliza los registros de rendimiento de Chrome y `Network.getResponseBody` para obtener el código solicitado en la aplicación.
- **Desplazamiento hasta elementos:** `execute_script()` y `scrollIntoView()` muestran controles fuera del área visible del formulario.

## Archivos principales

| Archivo      | Contenido                                                                                                      |
|--------------|----------------------------------------------------------------------------------------------------------------|
| `main.py`    | `UrbanRoutesPage` y `TestUrbanRoutes`.                                                                         |
| `data.py`    | URL del entorno, direcciones, teléfono, número de tarjeta, CVV y mensaje.                                      |
| `helpers.py ` | Funciones auxiliares que no pertenecen directamente a las pruebas ni a las interacciones comunes con la página |
| `pages.py`   | Clase que contiene localizadores y metodos para interactuar con la App de Urban Routes                         |
| `README.md`  | Descripción del proyecto e instrucciones de ejecución.                                                         |


## Cómo ejecutar las pruebas

Ejecutar todas las pruebas de `main.py` y mostrar los mensajes de seguimiento:

```powershell
python -m pytest main.py -v -s
```

Ejecutar las 8 pruebas que actualmente contiene el flujo completo:

```powershell
python -m pytest main.py::TestUrbanRoutes::test_set_route -v -s
```
```powershell
python -m pytest main.py::TestUrbanRoutes::test_2_select_comfort_tariff -v -s
```

```powershell
python -m pytest main.py::TestUrbanRoutes::test_3_add_phone_number -v -s
```

```powershell
python -m pytest main.py::TestUrbanRoutes::test_4_add_credit_card -v -s
```

```powershell
python -m pytest main.py::TestUrbanRoutes::test_5_add_driver_message -v -s
```
```powershell
python -m pytest main.py::TestUrbanRoutes::test_6_order_blanket_and_tissues -v -s
```

```powershell
python -m pytest main.py::TestUrbanRoutes::test_7_order_two_ice_creams -v -s
```

```powershell
python -m pytest main.py::TestUrbanRoutes::test_8_search_car_modal -v -s
```

- `-v` muestra el nombre y resultado de cada prueba con más detalle.
- `-s` muestra los mensajes de `print()` en consola en caso de haberlos
- `PASSED` indica que la prueba terminó sin errores y superó sus validaciones.
- `FAILED` indica un error durante la ejecución o una validación que no se cumplió; el traceback señala el punto de fallo.

## Ajustes de los datos de prueba

### Mensaje para el conductor

El mensaje original utilizado como referencia tenía **24 caracteres**. Para realizar la prueba se utilizó una versión más corta, definida en `data.message_for_driver`. El `assert` compara el contenido del campo con esa versión abreviada.

### Formato del teléfono

Durante las pruebas se observó que el entorno no aceptaba el formato **`+1` seguido de 10 dígitos**. Para continuar el flujo se utilizó un teléfono de **10 dígitos, sin el prefijo `+1`**, almacenado como cadena en `data.phone_number`.


## Seguimiento de errores

Los mensajes numerados permiten identificar la última acción anunciada antes de un fallo. Por ejemplo, si la consola muestra `[4] Esperar a que Agregar esté habilitado` y después aparece un `TimeoutException`, la ejecución se detuvo esperando ese estado del botón.

