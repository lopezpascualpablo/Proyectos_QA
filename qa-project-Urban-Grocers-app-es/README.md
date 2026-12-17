# Urban Grocers — Automatización de pruebas API REST

## Descripción del proyecto

Proyecto desarrollado durante mi formación en QA Engineering en TripleTen,
enfocado en la automatización de pruebas de una API REST para la creación
de kits de productos en la aplicación Urban Grocers.

Para crear un kit personal, primero se registra un usuario y se obtiene
su token de autenticación (authToken), el cual se utiliza en el encabezado
Authorization de las solicitudes posteriores.

Las pruebas verifican el comportamiento de la API ante datos válidos e
inválidos, utilizando técnicas de valores límite y clases de equivalencia.

## Objetivo

Validar que la API de Urban Grocers cumpla con los requisitos funcionales
establecidos para la creación de kits de productos, verificando los
códigos de respuesta HTTP, el contenido de las respuestas JSON y el
comportamiento ante diferentes valores del parámetro name.

## Herramientas y tecnologías utilizadas

- Python
- pytest
- Requests
- apiDoc
- Git
- GitHub

## Contribución personal

- Análisis de los requisitos funcionales de la API REST.
- Diseño de escenarios de prueba positivos y negativos.
- Identificación de clases de equivalencia y valores límite.
- Desarrollo de nueve pruebas automatizadas con Python y pytest.
- Implementación de solicitudes HTTP para la creación de usuarios y kits.
- Manejo del token de autenticación para el consumo de la API.
- Validación de códigos de respuesta y contenido JSON.
- Identificación y documentación de comportamientos incorrectos.
- Organización y documentación del código fuente.

## Estructura del proyecto

```text
qa-project-Urban-Grocers-app-es/
├── README.md
└── codigo/
    ├── configuration.py
    ├── data.py
    ├── sender_stand_request.py
    └── create_kit_name_kit_test.py
```

### Descripción de los archivos

- [configuration.py](./codigo/configuration.py):
  contiene la URL del servidor y las rutas de los endpoints.

- [data.py](./codigo/data.py):
  contiene los cuerpos JSON y los datos utilizados en las pruebas.

- [sender_stand_request.py](./codigo/sender_stand_request.py):
  contiene las funciones para realizar solicitudes HTTP a la API.

- [create_kit_name_kit_test.py](./codigo/create_kit_name_kit_test.py):
  contiene las nueve pruebas automatizadas.

- README.md:
  contiene la descripción, resultados e instrucciones del proyecto.

## Alcance de las pruebas

- Creación de usuarios.
- Obtención del token de autenticación.
- Creación de kits de productos.
- Validación del campo obligatorio name.
- Validación de longitudes permitidas y no permitidas.
- Validación de caracteres especiales, espacios y números.
- Validación de tipos de datos incorrectos.
- Comprobación de códigos de respuesta HTTP.
- Comparación de los datos enviados y recibidos.

## Estrategia y técnicas de prueba

Durante el proyecto se aplicaron las siguientes técnicas:

- Partición de clases de equivalencia.
- Análisis de valores límite.
- Pruebas positivas.
- Pruebas negativas.
- Validación de respuestas HTTP 201 y 400.
- Validación del contenido de respuestas JSON.
- Separación de configuración, datos, solicitudes y pruebas.
- Uso de copias de diccionarios mediante copy() para preparar
  datos de prueba sin modificar los datos originales.

## Documentación de la API

La documentación técnica puede consultarse cuando el servidor
de Urban Grocers se encuentra activo:

`<URL_DEL_SERVIDOR>/docs/`

### Endpoints utilizados

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | /api/v1/users/ | Creación de un usuario |
| POST | /api/v1/kits | Creación de un kit de productos |

## Escenarios y resultados de las pruebas

Se diseñaron y ejecutaron nueve pruebas automatizadas para validar
el comportamiento del parámetro name durante la creación de kits.

| N.º | Escenario | Datos de prueba | HTTP esperado | HTTP obtenido | Estado |
|:---:|-----------|-----------------|:-------------:|:-------------:|:------:|
| 1 | Longitud mínima permitida | 1 carácter | 201 | 201 | PASSED |
| 2 | Longitud máxima permitida | 511 caracteres | 201 | 201 | PASSED |
| 3 | Nombre vacío | 0 caracteres | 400 | 201 | FAILED |
| 4 | Longitud superior al límite | 512 caracteres | 400 | 201 | FAILED |
| 5 | Caracteres especiales | Caracteres especiales | 201 | 201 | PASSED |
| 6 | Nombre con espacios | " A Aaa " | 201 | 201 | PASSED |
| 7 | Números como texto | "123" | 201 | 201 | PASSED |
| 8 | Parámetro name omitido | {} | 400 | 201 | FAILED |
| 9 | Tipo de dato incorrecto | Número entero 123 | 400 | 201 | FAILED |

En los escenarios positivos también se contempla la validación
del campo name de la respuesta respecto al valor enviado.

### Significado de los estados

- **PASSED:** el resultado obtenido coincide con el esperado.
- **FAILED:** el resultado obtenido no coincide con el esperado
  o se produjo un error durante la ejecución.

## Resumen de resultados

| Indicador | Resultado |
|-----------|:---------:|
| Total de pruebas ejecutadas | 9 |
| Pruebas exitosas | 5 |
| Pruebas fallidas | 4 |
| Porcentaje de éxito | 55.56% |
| Porcentaje de fallos | 44.44% |

### Defectos identificados

Durante la ejecución se identificaron cuatro escenarios en los
que la API no cumplió con el comportamiento esperado:

1. La API permite crear kits con un nombre vacío.
2. La API permite crear kits con nombres de 512 caracteres.
3. La API permite crear kits sin enviar el parámetro name.
4. La API permite crear kits enviando un número entero como nombre.

En estos escenarios se esperaba una respuesta HTTP 400 (Bad Request).
Sin embargo, la API devolvió HTTP 201 (Created).

Estos resultados evidencian problemas en las validaciones de entrada
de datos del servicio.

## Evidencias y documentación

El código fuente y los escenarios automatizados se encuentran
disponibles en los siguientes enlaces:

- [Código fuente del proyecto](./codigo/)
- [Pruebas automatizadas](./codigo/create_kit_name_kit_test.py)
- [Solicitudes a la API](./codigo/sender_stand_request.py)
- [Datos de prueba](./codigo/data.py)
- [Configuración del servidor](./codigo/configuration.py)

Los resultados documentados de la ejecución se presentan en la
tabla de escenarios y resultados de este README.

## Instrucciones de ejecución

### Requisitos previos

- Python instalado.
- Acceso a un servidor activo de Urban Grocers.
- Conexión a internet.
- Dependencias pytest y requests.

### 1. Instalar las dependencias

```bash
python -m pip install pytest requests
```

### 2. Acceder al directorio del código

Desde la raíz del repositorio Proyectos_QA:

```bash
cd qa-project-Urban-Grocers-app-es/codigo
```

### 3. Configurar el servidor

Antes de ejecutar las pruebas:

1. Iniciar el servidor de Urban Grocers.
2. Copiar la URL generada.
3. Abrir el archivo configuration.py.
4. Sustituir el valor de URL_SERVICE por la URL actual del servidor.

> [!IMPORTANT]
> Las pruebas requieren un servidor activo de Urban Grocers.
> La disponibilidad del entorno depende de la plataforma de formación.

### 4. Ejecutar las pruebas

```bash
python -m pytest create_kit_name_kit_test.py -v
```

## Conclusiones

Este proyecto permitió aplicar conocimientos de automatización
de pruebas de API REST, diseño de escenarios positivos y negativos,
validación de datos y análisis de respuestas HTTP.

Los resultados permitieron identificar deficiencias en las validaciones
del servicio y demostrar la importancia de las pruebas automatizadas
para detectar comportamientos que no cumplen con los requisitos
funcionales.

## Autor

**Pablo López Pascual**

Ingeniero en Sistemas Computacionales | QA Engineer

- [LinkedIn](https://www.linkedin.com/in/pablo-lópez-pascual-27b653426)
- [Portafolio QA](https://github.com/lopezpascualpablo/Proyectos_QA)