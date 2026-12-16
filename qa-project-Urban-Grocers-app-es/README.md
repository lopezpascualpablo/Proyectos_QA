****
# Proyecto Urban Grocers 
****
## Descripcion de proyecto
**El el proyecto de Urban Groces se realizaron las pruebas relacionadas para crear un Kits de productos 
en estas prubas se realizan los valores limite y diferentes clases de equivalencia que son permitidas y rechzadas
Para crear un kit personal ptimero se crea un usaurii que obtiene el authToken y despues se envua el encabezado authorization**

****

## Estructura

    qa-project-Urban-Grocers-app-es                 
        configuration.py    
        data.py   
        sender_stand_request.py   
        create_kit_name_kit_test.py  
        README.md  
       .gitignore**
****

## Descrpicon de proyceto

- configuration.py: Tiene la URL del servidor y las rutas para crear usuario y un producto a un Kit.
- data.py: Realiza el cuerpo en JSON de las solicitudes enviadas de condifuration.py.
- sender_stand_request.py: contiene las solicitudes a la API.
- create_kit_name_kit_test.py: contiene las nueve pruebas automatizadas.
- README.md: Tiene la descripción y las instrucciones del proyecto.
- .gitignore: Muestra los archivos y directorios que Git debe ignorar.

****
## Configuración del servidor
>[!IMPORTANT] 
**Antes de ejecutar las pruebas:**

1. Inicia el servidor de Urban Grocers.
2. Copia la URL generada.
3. Abre configuration.py.
4. Sustituye el valor de URL_SERVICE por la URL actual.

****

## Lista de Pruebas

| №	 | Description	                                                       |ER:| 
|--:|-------------------------------------------------------------------|---|
| 1	 | El número permitido de caracteres (1): kit_body = { "name": "a"}  |Código de respuesta: 201 El campo "name" del cuerpo de la respuesta coincide con el campo "name" del cuerpo de la |
| 2 |	El número permitido de caracteres (511): kit_body = { "name":"El valor de prueba para esta comprobación será inferior a"}|Código de respuesta: 201 El campo "name" en el cuerpo de la respuesta coincide con el campo "name" en el cuerpo de la solicitud|
| 3 |El número de caracteres es menor que la cantidad permitida (0): kit_body = { "name": "" }|Código de respuesta: 400|
| 4 |	El número de caracteres es mayor que la cantidad permitida (512): kit_body = { "name":"El valor de prueba para esta comprobación será inferior a” }|Código de respuesta: 400|
| 5 |	Se permiten caracteres especiales: kit_body = { "name": ""№%@"," }|Código de respuesta: 201 El campo "name" del cuerpo de la respuesta coincide con el campo "name" del cuerpo de la solicitud|
| 6 |	Se permiten espacios: kit_body = { "name": " A Aaa " }|	Código de respuesta: 201 El campo "name" del cuerpo de la respuesta coincide con el campo "name" del cuerpo de la solicitud|
| 7 |	Se permiten números: kit_body = { "name": "123" }|Código de respuesta: 201 El campo "name" del cuerpo de la respuesta coincide con el campo "name" del cuerpo de la solicitud|
| 8 |	El parámetro no se pasa en la solicitud: kit_body = { }|Código de respuesta: 400|
| 9 |	Se ha pasado un tipo de parámetro diferente (número): kit_body = { "name": 123 }|Código de respuesta: 400|

****

## Documentacion

>[!TIP]
**Para obtener la documnetacion del API de urban Groces es ingresar a la URL 
de API Doc**

**La documentacion se encuentra en:**

**<URL_DEL_SERVIDOR>/docs/**

**Endpoint utilizados**

- POST /api/v1/users/ 
- POST /api/v1/kits
****
## Prubas utilizadas

- Validación de códigos de estado HTTP 201 y 400.
- Validación del cuerpo de respuestas JSON.
- Separación de configuración, datos, solicitudes y pruebas.
- Uso de copias de diccionarios con copy().
- Pruebas positivas y negativas.
****

## Ejecucion de pruebas
 
**Se realizan 9 tests para comprobar la lista de pruebas**

### Significado de los estados

- ✅ **PASSED:** el resultado obtenido coincide con el resultado esperado.
- ❌ **FAILED:** el resultado obtenido no coincide con el esperado o se produjo un error durante la ejecución.

| N.º | Nombre de la prueba | Descripcion                                                    | Valor                                 | Resultado esperado | Resultado obtenido | Estado |
|:---:|---|----------------------------------------------------------------|:--------------------------------------|:------------------:|:------------------:|:------:|
|  1  |test_create_kit_1_letter_in_name_get_success_response()| El número permitido de caracteres es 1                         | `kit_body = { "name": "a"}`           |     Codigo 201     |          Codigo 201          |   ✅   |
|  2  |test_create_kit_511_letter_in_name_get_success_response():| El número permitido de caracteres es 511                       | `kit_body = { "name"*511} `           |     Codigo 201     | Codigo 201                   |   ✅   |
|  3  |test_create_kit_0_letter_in_name_get_error_response():| 	El número de caracteres es menor que la cantidad permitida 0  | `kit_body = { "name": "" } `          |     Codigo 400     |      Codigo 201              |   ❌   |
|  4  |test_create_kit_512_letter_in_name_get_error_response():| El número de caracteres es mayor que la cantidad permitida a 512 | `kit_body = { "name"*512} `           |     Codigo 400     |  Codigo 201                  |    ❌     |
|  5  |test_create_kit_special_characters_in_name_get_success_response():| Se permiten caracteres especiales                              | `kit_body = { "name": "\"№%@"\," }  ` |     Codigo 201     | Codigo 201                   |   ✅   |
|  6  |test_create_kit_with_spaces_in_name_get_success_response():| Se permiten espacios                                           |        `kit_body = { "name": " A Aaa " } `                              |     Codigo 201     | Codigo 201                   |   ✅   |
|  7  |test_create_kit_with_numbers_in_name_get_success_response():| Se permiten números                                            |      `kit_body = { "name": "123" }  `                               |     Codigo 201     | Codigo 201                   |   ✅   |
|  8  |test_create_kit_in_white_in_name_get_error_response():| El parámetro no se pasa en la solicitud                        |               ` kit_body = { }  `                     |     Codigo 400     | Codigo 201                   |   ❌  |
|  9  |test_create_kit_number_name_characters_in_name_get_error_response():| 	Se ha pasado un tipo de parámetro diferente (número):         |     `kit_body = { "name": 123 } `                                 |     Codigo 400     | Codigo 201                   |   ❌  |

****
## Tecnologias

- Python
- Pytest
- apiDoc
- Git y GitHub

