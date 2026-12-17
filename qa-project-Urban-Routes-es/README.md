# Urban Routes — Testing funcional y automatización web

## Descripción del proyecto

Proyecto académico desarrollado durante mi formación en QA Engineering
en TripleTen, enfocado en el aseguramiento de calidad de una aplicación
web de transporte, planificación de rutas y solicitud de vehículos.

El proyecto se desarrolló en dos etapas: inicialmente se realizaron
pruebas funcionales manuales y, posteriormente, se implementaron
pruebas automatizadas utilizando Python, Selenium WebDriver y pytest.

## Objetivo

Verificar el cumplimiento de los requisitos funcionales de la aplicación,
identificar defectos y desarrollar pruebas automatizadas que permitan
validar de manera repetible los principales escenarios de solicitud
de transporte.

## Etapas del proyecto

| Etapa | Actividades |
|-------|-------------|
| Testing manual | Análisis de requisitos, diseño de casos de prueba, listas de comprobación y reporte de defectos |
| Testing automatizado | Desarrollo de scripts con Python, Selenium WebDriver y pytest |

## Herramientas y tecnologías utilizadas

| Herramienta | Uso |
|-------------|-----|
| Jira | Documentación y seguimiento de defectos |
| Figma | Consulta de diseños de interfaz |
| Draw.io | Elaboración de diagramas de flujo |
| Excel | Documentación de casos y resultados de prueba |
| Chrome DevTools | Inspección de elementos web |
| Python | Desarrollo de pruebas automatizadas |
| Selenium WebDriver | Automatización de interacciones web |
| pytest | Ejecución de pruebas automatizadas |
| Git y GitHub | Control de versiones y publicación del proyecto |

## Etapa 1 — Pruebas funcionales manuales

Durante esta etapa se analizaron los requisitos de la aplicación
y se diseñaron pruebas para validar el comportamiento de los
formularios, opciones de transporte y procesos de reserva.

### Alcance de las pruebas manuales

- Validación de los campos de origen y destino.
- Validación de direcciones válidas e inválidas.
- Selección de modos de transporte.
- Visualización de rutas en el mapa.
- Validación de formularios de reserva.
- Selección de vehículos.
- Validación de métodos de pago.
- Adición y validación de tarjetas bancarias.
- Validación de interfaces y mensajes de error.
- Validación de botones y elementos interactivos.

### Técnicas y estrategias de prueba

- Partición de clases de equivalencia.
- Análisis de valores límite.
- Pruebas positivas y negativas.
- Pruebas funcionales.
- Pruebas exploratorias.
- Listas de comprobación.
- Diagramas de flujo.
- Diseño y ejecución de casos de prueba.
- Reporte de defectos.

### Escenarios evaluados

| Escenario | Objetivo de la validación |
|-----------|--------------------------|
| Dirección de origen | Validar entradas permitidas y no permitidas |
| Dirección de destino | Comprobar validaciones y mensajes de error |
| Selección de transporte | Verificar la disponibilidad de las opciones |
| Visualización del mapa | Validar la representación de las rutas |
| Reserva de vehículos | Comprobar el comportamiento del formulario |
| Adición de tarjeta | Validar los campos del método de pago |
| Cancelación de operaciones | Verificar el funcionamiento de los botones |
| Interfaz de usuario | Identificar problemas visuales y funcionales |

### Resultados de las pruebas manuales

Durante la ejecución de las pruebas se identificaron comportamientos
incorrectos relacionados con:

- Validaciones de los campos de dirección.
- Visualización de elementos en el mapa.
- Habilitación de opciones de transporte.
- Validación de números de tarjetas bancarias.
- Comportamiento de botones y formularios de reserva.

Los resultados fueron documentados mediante casos de prueba,
listas de comprobación y reportes de defectos.

## Etapa 2 — Automatización de pruebas web

En esta etapa se desarrollaron pruebas automatizadas utilizando
Python, Selenium WebDriver y pytest para validar escenarios
relacionados con la solicitud de un taxi con tarifa Comfort.

### Alcance de la automatización

- Introducción de las direcciones de origen y destino.
- Selección de la opción de solicitud de taxi.
- Selección y validación de la tarifa Comfort.
- Introducción del número telefónico.
- Interacción con los elementos del formulario de reserva.
- Validación del comportamiento de la interfaz web.

### Metodología de automatización

- Implementación del patrón Page Object Model (POM).
- Definición de localizadores de elementos web.
- Uso de esperas explícitas.
- Separación de datos de prueba y lógica de automatización.
- Implementación de funciones auxiliares.
- Validación de resultados mediante aserciones.
- Investigación y resolución de errores durante la ejecución.

### Patrón Page Object Model

Se utilizó Page Object Model para separar los localizadores
y métodos de interacción con la interfaz de la lógica de las pruebas.

Esta organización facilita la lectura, reutilización y mantenimiento
del código automatizado.

## Estructura del proyecto

```text
qa-project-Urban-Routes-es/
├── README.md
├── evidencias/
└── web/
    ├── README.md
    ├── data.py
    ├── helpers.py
    ├── main.py
    └── pages.py
```

### Descripción de los archivos

- [data.py](./web/data.py):
  contiene los datos utilizados durante las pruebas.

- [pages.py](./web/pages.py):
  contiene los localizadores y métodos de interacción con
  los elementos de la aplicación mediante Page Object Model.

- [helpers.py](./web/helpers.py):
  contiene funciones auxiliares utilizadas durante la automatización.

- [main.py](./web/main.py):
  contiene las pruebas automatizadas y las validaciones.

## Contribución personal

### Testing manual

- Análisis e interpretación de requisitos funcionales.
- Diseño de escenarios y casos de prueba.
- Aplicación de clases de equivalencia y valores límite.
- Elaboración de listas de comprobación y diagramas.
- Ejecución de pruebas funcionales manuales.
- Identificación y documentación de defectos.

### Testing automatizado

- Desarrollo de scripts con Python y Selenium WebDriver.
- Implementación del patrón Page Object Model.
- Configuración de localizadores de elementos web.
- Implementación de esperas explícitas.
- Organización de los datos de prueba.
- Validación de resultados mediante pytest.
- Investigación y resolución de problemas durante la automatización.

## Resultados obtenidos

### Resultados de testing manual

- Documentación de escenarios y casos de prueba.
- Elaboración de listas de comprobación.
- Desarrollo de diagramas de flujo.
- Identificación de defectos funcionales y visuales.
- Documentación de comportamientos incorrectos.

### Resultados de testing automatizado

- Desarrollo de scripts para validar el flujo de solicitud de taxi.
- Implementación de una estructura organizada mediante Page Object Model.
- Separación de los datos, localizadores y lógica de las pruebas.
- Uso de esperas explícitas para gestionar la carga dinámica
  de los elementos de la aplicación.
- Preparación de pruebas que facilitan la ejecución repetible
  de los escenarios automatizados.

## Evidencias y documentación

### Evidencias de testing manual

- [Documentación y evidencias](./evidencias/)
- [Diagrama de licencia de conducir](./evidencias/pdf-urban-routes-driving-license_es.drawio.pdf)
- [Diagrama de flujo de Urban Routes](./evidencias/pdf-urban-routes-flowchart_esp%20%281%29.drawio.pdf)

### Evidencias de testing automatizado

- [Código fuente del proyecto](./web/)
- [Pruebas automatizadas](./web/main.py)
- [Page Object Model](./web/pages.py)
- [Datos de prueba](./web/data.py)
- [Funciones auxiliares](./web/helpers.py)

## Instalación y ejecución de pruebas automatizadas

### Requisitos previos

- Python instalado.
- Navegador Google Chrome.
- Acceso a un servidor activo de Urban Routes.
- Selenium WebDriver.
- pytest.

### 1. Instalar las dependencias

```bash
python -m pip install selenium pytest
```

### 2. Acceder a la carpeta del código

Desde la raíz del repositorio Proyectos_QA:

```bash
cd qa-project-Urban-Routes-es/web
```

### 3. Configurar el entorno de pruebas

1. Iniciar el servidor de Urban Routes.
2. Copiar la URL generada.
3. Abrir el archivo data.py.
4. Actualizar la URL del entorno de pruebas.

### 4. Ejecutar las pruebas

```bash
python -m pytest main.py -v
```

> [!IMPORTANT]
> La ejecución de las pruebas requiere un entorno activo de Urban Routes.
> La disponibilidad del servidor depende de la plataforma de formación.

## Conclusiones

Este proyecto permitió desarrollar competencias de aseguramiento
de calidad de software desde el análisis de requisitos y el diseño
de pruebas manuales hasta la implementación de pruebas automatizadas.

La combinación de testing manual y automatización web permitió
fortalecer mis habilidades para identificar defectos, analizar
comportamientos de aplicaciones y desarrollar soluciones de
automatización organizadas y reutilizables.

## Autor

**Pablo López Pascual**

Ingeniero en Sistemas Computacionales | QA Engineer

- [LinkedIn](https://www.linkedin.com/in/pablo-lópez-pascual-27b653426)
- [Portafolio QA](https://github.com/lopezpascualpablo/Proyectos_QA)