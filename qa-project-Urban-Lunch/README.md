# Urban.Lunch — Testing de aplicaciones móviles Android

## Descripción del proyecto

Proyecto académico desarrollado durante mi formación en QA Engineering
en TripleTen, enfocado en las pruebas funcionales de una aplicación
móvil Android para la selección y solicitud de alimentos.

El proyecto comprende el análisis de requisitos, la validación de
interfaces, el diseño y ejecución de pruebas manuales y la documentación
de defectos que pueden afectar la funcionalidad y experiencia del usuario.

## Objetivo

Verificar que la aplicación cumpla con los requisitos funcionales
y de diseño, identificando y documentando posibles defectos relacionados
con la navegación, la selección de alimentos, el flujo de pedidos
y los permisos del dispositivo móvil.

## Herramientas y tecnologías utilizadas

| Herramienta | Uso |
|-------------|-----|
| Android Studio | Configuración del entorno de pruebas |
| Android Emulator | Ejecución de pruebas en dispositivos virtuales |
| Logcat | Inspección de registros y errores de la aplicación |
| Jira | Documentación y seguimiento de defectos |
| Figma | Comparación de interfaces con los diseños |
| Excel | Documentación de casos y resultados de prueba |
| Git y GitHub | Organización y publicación de evidencias |

## Contribución personal

- Análisis de requisitos funcionales y de diseño.
- Identificación de escenarios de prueba.
- Diseño y ejecución de pruebas manuales.
- Configuración del entorno de pruebas Android.
- Validación de interfaces y navegación entre pantallas.
- Validación del comportamiento de los permisos del dispositivo.
- Investigación de errores mediante Logcat.
- Comparación de resultados esperados y obtenidos.
- Elaboración de reportes de defectos.
- Documentación de resultados y evidencias.

## Estructura del proyecto

```text
qa-project-Urban-Lunch/
├── README.md
└── evidencias/
    └── Pablo Lopez Pascual Urban Luch.xlsx
```

## Alcance de las pruebas

- Validación de interfaces de usuario.
- Navegación entre pantallas.
- Selección de platillos.
- Flujo de pedidos de alimentos.
- Validación de permisos de geolocalización.
- Comportamiento de la aplicación ante permisos concedidos.
- Comportamiento de la aplicación ante permisos denegados.
- Identificación de errores durante la ejecución.

## Estrategia y técnicas de prueba

Durante el proyecto se utilizaron los siguientes tipos y técnicas
de prueba:

- Pruebas funcionales.
- Pruebas manuales.
- Pruebas positivas y negativas.
- Pruebas exploratorias.
- Listas de comprobación.
- Validación de interfaces de usuario.
- Comparación de resultados esperados y obtenidos.
- Análisis de registros mediante Logcat.
- Reporte y documentación de defectos.

## Escenarios de prueba

| Escenario | Objetivo de la validación |
|-----------|--------------------------|
| Inicio de la aplicación | Verificar que la aplicación se inicie correctamente |
| Interfaz de usuario | Comparar los elementos visuales con los diseños |
| Navegación | Validar el comportamiento entre pantallas |
| Selección de alimentos | Comprobar la funcionalidad de selección de platillos |
| Flujo de pedidos | Validar el proceso de solicitud de alimentos |
| Permiso de geolocalización concedido | Comprobar el comportamiento de la aplicación con el permiso activo |
| Permiso de geolocalización denegado | Verificar el comportamiento de la aplicación sin acceso a la ubicación |
| Estabilidad de la aplicación | Identificar cierres inesperados y errores de ejecución |

## Metodología de trabajo

1. Análisis de los requisitos de la aplicación móvil.
2. Revisión de los diseños de interfaz en Figma.
3. Diseño de escenarios y casos de prueba.
4. Configuración del emulador Android.
5. Instalación y ejecución de la aplicación.
6. Ejecución de pruebas funcionales y de interfaz.
7. Comparación de resultados esperados y obtenidos.
8. Investigación de errores mediante Logcat.
9. Documentación de defectos y evidencias.

## Resultados obtenidos

Como resultado de las pruebas realizadas se generó documentación
de los escenarios evaluados y se identificaron comportamientos
incorrectos de la aplicación móvil.

Entre los hallazgos se incluyen incidencias relacionadas con:

- El manejo de los permisos de geolocalización.
- La estabilidad de la aplicación.
- El comportamiento de la aplicación ante permisos denegados.

### Ejemplo de defecto identificado

**Cierre inesperado de la aplicación al denegar el permiso
de geolocalización.**

- **Escenario:** rechazo del permiso de acceso a la ubicación.
- **Resultado esperado:** la aplicación debe gestionar la
  denegación del permiso sin cerrarse inesperadamente.
- **Resultado obtenido:** la aplicación se cierra.
- **Impacto:** interrupción del flujo de navegación del usuario.

Este escenario demuestra la importancia de validar el manejo
de permisos y las condiciones negativas en aplicaciones móviles.

## Evidencias y documentación

La documentación del proyecto se encuentra disponible en
el siguiente archivo:

- [Casos de prueba y documentación de Urban.Lunch](./evidencias/Pablo%20Lopez%20Pascual%20Urban%20Luch.xlsx)

También se puede consultar el directorio completo:

- [Evidencias del proyecto](./evidencias/)

## Instrucciones para realizar las pruebas

### Requisitos previos

- Android Studio instalado.
- Emulador Android configurado.
- Acceso al archivo de instalación APK de Urban.Lunch.
- Requisitos funcionales y diseños de la aplicación.

### Configuración del entorno

1. Abrir Android Studio.
2. Iniciar un dispositivo virtual desde Device Manager.
3. Instalar la aplicación Urban.Lunch en el emulador.
4. Iniciar la aplicación.
5. Consultar los escenarios documentados en el archivo Excel.
6. Ejecutar manualmente los casos de prueba.
7. Comparar los resultados esperados y obtenidos.
8. Consultar Logcat cuando se identifiquen errores.
9. Documentar los defectos encontrados.

> [!NOTE]
> Este proyecto está enfocado en pruebas manuales de aplicaciones
> móviles Android. No requiere la ejecución de scripts automatizados.
> Para reproducir las pruebas es necesario disponer de la aplicación
> proporcionada durante la formación en TripleTen.

## Conclusiones

Este proyecto permitió fortalecer mis conocimientos en aseguramiento
de calidad de aplicaciones móviles, diseño y ejecución de pruebas
manuales, análisis de requisitos, validación de interfaces y
documentación de defectos.

También permitió desarrollar habilidades para investigar errores
mediante Logcat y evaluar el comportamiento de una aplicación
Android ante diferentes condiciones de uso.

## Autor

**Pablo López Pascual**

Ingeniero en Sistemas Computacionales | QA Engineer

- [LinkedIn](https://www.linkedin.com/in/pablo-lópez-pascual-27b653426)
- [Portafolio QA](https://github.com/lopezpascualpablo/Proyectos_QA)