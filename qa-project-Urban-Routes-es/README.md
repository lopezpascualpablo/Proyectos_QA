# Urban Routes - Automatización de pruebas web

## Descripción del proyecto

Proyecto académico del programa QA Engineering de TripleTen, enfocado en la automatización de pruebas funcionales de una aplicación web de transporte y solicitud de taxis.

## Objetivo

Automatizar las pruebas del flujo de solicitud de un taxi con tarifa Comfort, verificando el comportamiento de los elementos de la interfaz.

## Alcance de las pruebas

- Introducción de las direcciones de origen y destino.
- Selección de la tarifa Comfort.
- Introducción del número telefónico.
- Interacción con los elementos del formulario de reserva.
- Validación del comportamiento de la interfaz web.

## Herramientas y tecnologías

| Herramienta | Uso |
|---|---|
| Python | Lenguaje de programación |
| Selenium WebDriver | Automatización de pruebas web |
| pytest | Ejecución de pruebas automatizadas |
| Chrome DevTools | Inspección de elementos web |
| Git y GitHub | Control de versiones |

## Metodología

- Implementación del patrón Page Object Model (POM).
- Definición de localizadores de elementos web.
- Uso de esperas explícitas.
- Organización de los datos de prueba.
- Validación de resultados mediante aserciones.

## Estructura del proyecto

- data.py: datos utilizados durante las pruebas.
- pages.py: localizadores y métodos de interacción.
- helpers.py: funciones auxiliares.
- main.py: pruebas automatizadas.

## Instalación y ejecución

1. Acceder a la carpeta de código del proyecto.
2. Tener Python instalado.
3. Instalar las dependencias:

    pip install selenium pytest

4. Configurar la URL de un entorno de pruebas disponible en data.py.
5. Ejecutar las pruebas:

    python -m pytest main.py -v

## Contribución personal

- Análisis de requisitos funcionales.
- Diseño y automatización de escenarios de prueba.
- Implementación de Page Object Model.
- Configuración de localizadores y esperas explícitas.
- Investigación y resolución de problemas durante la automatización.

## Resultados

Desarrollo de scripts de automatización para validar el flujo de solicitud de taxi y facilitar la ejecución repetible de las pruebas.


