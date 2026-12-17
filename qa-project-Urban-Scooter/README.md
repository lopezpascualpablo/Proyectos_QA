# Urban Scooter — Proyecto final de QA Engineering

## Descripción del proyecto

Proyecto final desarrollado durante mi formación en QA Engineering
en TripleTen, enfocado en evaluar la calidad de una plataforma
de alquiler de scooters mediante pruebas funcionales web, pruebas
de aplicaciones móviles Android, testing de API REST y validación
de información en bases de datos.

El proyecto integra diferentes actividades del proceso de
aseguramiento de calidad, incluyendo análisis de requisitos,
diseño de pruebas, ejecución, identificación de defectos
y documentación de resultados.

## Objetivo

Verificar el cumplimiento de los requisitos funcionales y de diseño
de la plataforma Urban Scooter, identificando comportamientos
incorrectos en sus diferentes componentes y documentando los
resultados obtenidos durante las pruebas.

## Componentes evaluados

| Componente | Descripción |
|------------|-------------|
| Aplicación web | Creación, consulta y seguimiento de pedidos |
| Aplicación móvil | Gestión de pedidos por parte del repartidor |
| API REST | Validación de servicios y operaciones del back-end |
| Base de datos | Consulta y validación de información mediante SQL |

## Herramientas y tecnologías utilizadas

| Herramienta | Uso |
|-------------|-----|
| Jira | Documentación y seguimiento de defectos |
| Postman | Ejecución de pruebas de API REST |
| Android Studio | Configuración del entorno de pruebas móviles |
| Android Emulator | Ejecución de pruebas en dispositivos virtuales |
| Logcat | Análisis de registros de aplicaciones Android |
| PostgreSQL | Consulta y validación de información |
| SQL | Desarrollo de consultas a bases de datos |
| Chrome DevTools | Inspección de aplicaciones web |
| Figma | Validación de diseños e interfaces |
| Excel | Documentación de casos y resultados de prueba |
| Cygwin y SSH | Acceso al entorno remoto de pruebas |
| Git y GitHub | Organización y publicación de evidencias |

## Contribución personal

- Análisis de requisitos funcionales y de diseño.
- Elaboración de mapas mentales y listas de comprobación.
- Diseño y ejecución de casos de prueba.
- Aplicación de clases de equivalencia y valores límite.
- Ejecución de pruebas funcionales web y móviles.
- Validación de servicios API REST mediante Postman.
- Desarrollo de consultas SQL.
- Comparación de resultados esperados y obtenidos.
- Identificación, reproducción y documentación de defectos.
- Organización de resultados y evidencias de las pruebas.

## Estrategia y técnicas de diseño de pruebas

Durante el desarrollo del proyecto se utilizaron diferentes
técnicas de diseño y ejecución de pruebas:

- Partición de clases de equivalencia.
- Análisis de valores límite.
- Pruebas positivas y negativas.
- Pruebas funcionales.
- Pruebas exploratorias.
- Listas de comprobación.
- Mapas mentales.
- Validación de interfaces.
- Validación de respuestas HTTP.
- Validación de información mediante SQL.
- Reporte y documentación de defectos.

## Etapa 1 — Testing de la aplicación web

### Alcance

- Validación del formulario de creación de pedidos.
- Validación de campos obligatorios y opcionales.
- Validación de datos personales.
- Validación de direcciones y números telefónicos.
- Selección de fechas y periodos de alquiler.
- Consulta del estado de los pedidos.
- Cancelación de pedidos.
- Comparación de interfaces con los diseños de Figma.

### Escenarios evaluados

| Escenario | Objetivo de la validación |
|-----------|--------------------------|
| Formulario de pedido | Verificar el cumplimiento de los requisitos funcionales |
| Campos obligatorios | Validar el comportamiento ante campos vacíos |
| Valores límite | Comprobar longitudes mínimas y máximas permitidas |
| Número telefónico | Validar caracteres y longitud del campo |
| Fecha de alquiler | Verificar las restricciones de fechas |
| Estado del pedido | Comprobar la visualización y actualización del estado |
| Cancelación de pedido | Validar el comportamiento después de cancelar |
| Interfaz web | Comparar los elementos visuales con Figma |

### Resultados de las pruebas web

Durante la ejecución se identificaron diferentes comportamientos
incorrectos relacionados con:

- Campos obligatorios que permiten continuar sin información.
- Validaciones incorrectas de números telefónicos.
- Selección de fechas anteriores a las permitidas.
- Problemas visuales y superposición de elementos.
- Comportamiento incorrecto durante la cancelación de pedidos.
- Problemas en la creación de pedidos según el entorno evaluado.

## Etapa 2 — Testing de la aplicación móvil Android

### Alcance

- Inicio de sesión del repartidor.
- Consulta de pedidos disponibles.
- Aceptación de pedidos.
- Visualización de pedidos asignados.
- Actualización del estado de los pedidos.
- Recepción y visualización de notificaciones.
- Comportamiento de la aplicación en diferentes estados.
- Validación del comportamiento sin conexión a internet.
- Comparación de interfaces con los diseños establecidos.

### Escenarios evaluados

| Escenario | Objetivo de la validación |
|-----------|--------------------------|
| Inicio de sesión | Validar el acceso del repartidor |
| Pedidos disponibles | Comprobar la visualización de pedidos |
| Aceptación de pedido | Verificar la asignación correcta del pedido |
| Mis pedidos | Validar que los pedidos se muestren correctamente |
| Notificaciones | Comprobar su recepción y contenido |
| Aplicación en segundo plano | Evaluar el comportamiento de las notificaciones |
| Dispositivo bloqueado | Validar el funcionamiento de las notificaciones |
| Sin conexión a internet | Evaluar el manejo de errores de conectividad |
| Interfaz móvil | Validar los elementos visuales de la aplicación |

### Resultados de las pruebas móviles

Se identificaron y documentaron incidencias relacionadas con:

- Ausencia de notificaciones esperadas.
- Duplicación de pedidos en la sección Mis pedidos.
- Información de pedidos que no se visualiza correctamente.
- Comportamientos incorrectos durante la gestión de pedidos.

## Etapa 3 — Testing de API REST

### Alcance

Las pruebas de back-end se realizaron mediante Postman,
considerando los requisitos y la documentación técnica de la API.

Se evaluaron las siguientes operaciones:

- Creación de repartidores.
- Inicio de sesión de repartidores.
- Creación de pedidos.
- Consulta de información de pedidos.
- Validación de parámetros obligatorios.
- Validación de datos válidos e inválidos.
- Comprobación de códigos de respuesta HTTP.
- Validación del contenido de respuestas JSON.

### Estrategia de pruebas API

- Envío de solicitudes con datos válidos.
- Envío de solicitudes con datos inválidos.
- Omisión de parámetros.
- Validación de valores mínimos y máximos.
- Validación de diferentes tipos de datos.
- Comparación de códigos HTTP esperados y obtenidos.
- Validación de la información devuelta por el servicio.

### Resultados de las pruebas API

Durante la ejecución se identificaron comportamientos incorrectos
relacionados con las validaciones de entrada de datos.

En determinados escenarios, la API devolvió respuestas exitosas
HTTP 201 (Created) ante solicitudes con información que no cumplía
con las restricciones establecidas.

Estas incidencias fueron documentadas considerando los datos de
entrada, los pasos de reproducción y los resultados esperados
y obtenidos.

## Etapa 4 — Validación de bases de datos mediante SQL

### Alcance

- Acceso al entorno de pruebas mediante SSH.
- Conexión a la base de datos PostgreSQL.
- Identificación de tablas disponibles.
- Consulta de registros almacenados.
- Validación de información de pedidos y repartidores.
- Desarrollo de consultas para obtener información específica.

### Técnicas utilizadas

- Consultas SELECT.
- Filtros mediante WHERE.
- Ordenamiento mediante ORDER BY.
- Agrupación de registros mediante GROUP BY.
- Funciones de agregación.
- Validación de información almacenada.

### Resultados de las pruebas SQL

Se desarrollaron consultas para obtener y validar información
de las bases de datos utilizadas durante el proyecto, fortaleciendo
las habilidades de análisis de datos y evaluación del comportamiento
del back-end.

## Ejemplos de defectos identificados

| Componente | Defecto identificado | Resultado esperado |
|------------|----------------------|--------------------|
| Web | Un campo obligatorio permite continuar sin información | Mostrar una validación e impedir continuar |
| Web | Se permite seleccionar una fecha anterior | Respetar las restricciones de fechas |
| Móvil | No se recibe una notificación esperada | Mostrar la notificación según los requisitos |
| Móvil | Se duplica un pedido aceptado | Mostrar únicamente el pedido correspondiente |
| API REST | Se obtiene HTTP 201 con determinados datos inválidos | Rechazar la solicitud según los requisitos |

## Metodología de trabajo

1. Análisis de los requisitos funcionales y técnicos.
2. Revisión de los diseños de interfaz en Figma.
3. Identificación de funcionalidades y escenarios de prueba.
4. Elaboración de mapas mentales y listas de comprobación.
5. Diseño de casos de prueba positivos y negativos.
6. Preparación de los entornos de pruebas.
7. Ejecución de pruebas web, móviles y API REST.
8. Desarrollo y ejecución de consultas SQL.
9. Comparación de resultados esperados y obtenidos.
10. Documentación de defectos y evidencias.

## Resultados y entregables

Como resultado del proyecto final se generaron los siguientes
entregables:

- Mapas mentales de funcionalidades.
- Listas de comprobación.
- Tablas de validaciones.
- Casos de prueba de aplicaciones web.
- Casos de prueba de aplicaciones móviles.
- Documentación de pruebas de API REST.
- Consultas SQL.
- Reportes de defectos.
- Documentación de resultados y evidencias.

El proyecto permitió identificar defectos en distintos componentes
de una aplicación y analizar su comportamiento desde una
perspectiva funcional y técnica.

## Estructura del proyecto

```text
qa-project-Urban-Scooter/
├── README.md
└── evidencias/
    └── Proyecto General.xlsx
```

## Evidencias y documentación

La documentación del proyecto final, los casos de prueba y los
resultados se encuentran disponibles en el siguiente directorio:

- [Evidencias del proyecto Urban Scooter](./evidencias/)

- [Documentación del proyecto final](./evidencias/Pablo%20Lopez%20Pascual%20%E2%80%94%20Proyecto%20General.xlsx)

## Instrucciones para realizar las pruebas

### Requisitos previos

- Acceso a un entorno activo de Urban Scooter.
- Navegador web.
- Android Studio y un emulador Android.
- Aplicación móvil de Urban Scooter.
- Postman.
- Acceso autorizado al entorno de base de datos PostgreSQL.
- Documentación de requisitos y casos de prueba.

### Pruebas web

1. Abrir la aplicación web.
2. Consultar los casos de prueba documentados.
3. Ejecutar los escenarios correspondientes.
4. Comparar los resultados esperados y obtenidos.
5. Documentar los defectos encontrados.

### Pruebas móviles

1. Configurar un dispositivo virtual en Android Studio.
2. Instalar la aplicación móvil de Urban Scooter.
3. Ejecutar los escenarios documentados.
4. Validar el comportamiento de los pedidos y notificaciones.
5. Registrar resultados e incidencias.

### Pruebas API REST

1. Iniciar Postman.
2. Configurar la URL del servidor activo.
3. Consultar la documentación técnica de los endpoints.
4. Preparar las solicitudes con los datos de prueba.
5. Enviar las solicitudes.
6. Validar los códigos HTTP y el contenido de las respuestas.

### Validaciones SQL

1. Acceder al entorno autorizado de pruebas mediante SSH.
2. Conectarse a la base de datos PostgreSQL.
3. Identificar las tablas disponibles.
4. Ejecutar las consultas SQL correspondientes.
5. Analizar y validar la información obtenida.

> [!NOTE]
> Este proyecto se enfoca en pruebas manuales web, móviles,
> API REST y consultas SQL.
> La reproducción de las pruebas requiere acceso a los entornos
> proporcionados durante la formación en TripleTen.
> No se incluyen credenciales ni datos de acceso al servidor.

## Conclusiones

El proyecto final Urban Scooter permitió integrar los conocimientos
adquiridos durante el programa de QA Engineering.

La evaluación de aplicaciones web, móviles, servicios API REST
y bases de datos permitió fortalecer mis habilidades de análisis
de requisitos, diseño de pruebas, identificación de defectos,
validación técnica y documentación de resultados.

Este proyecto representa mi capacidad para analizar la calidad
de una aplicación considerando diferentes componentes y
perspectivas del aseguramiento de calidad de software.

## Autor

**Pablo López Pascual**

Ingeniero en Sistemas Computacionales | QA Engineer

- [LinkedIn](https://www.linkedin.com/in/pablo-lópez-pascual-27b653426)
- [Portafolio QA](https://github.com/lopezpascualpablo/Proyectos_QA)