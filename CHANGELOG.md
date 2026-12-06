# Historial de cambios

Este archivo sigue versionado semántico (`MAJOR.MINOR.PATCH`). Los tags publicados en GitHub identifican los commits de cierre de cada avance; la versión mayor cambia al cerrar una entrega académica.

## [3.0.2] — Refuerzo y verificación de CI — 2026-12-05

### Corregido

- Actualizada `actions/checkout` a v7 para retirar la advertencia de Node.js 20 del run anterior.
- Jenkins evita el checkout declarativo duplicado y conserva el stage Checkout explícito.
- Actualizada la imagen base de Jenkins a 2.580.3 (JDK 21) y fijadas versiones corregidas de Pipeline: Groovy, Script Security y Gradle.
- Configurado Git en Jenkins con la ruta `/usr/bin/git` del contenedor.

### Añadido

- Proyecto CircleCI conectado y pipeline #1 exitoso en el commit `dfeb749`; se construyeron las dos imágenes y pasaron pruebas unitarias y de comunicación.
- Publicación condicional de las imágenes a GHCR desde CircleCI cuando se configuran las credenciales del proyecto; la publicación se omite de forma segura si faltan.

## [3.0.1] — Ajuste de disparadores — 2026-12-05 — `902c96a`

### Corregido

- GitHub Actions limita `push` a ramas para que crear un tag de versión no genere un segundo build redundante.

## [3.0.0] — Entrega 3 — 2026-12-05 — `5572bf2`

### Añadido

- Configuración versionada de CircleCI con construcción de imágenes, pruebas unitarias y verificación de comunicación entre servicios.
- Tags por número de build y SHA para Jenkins, GitHub Actions y CircleCI, con etiquetas OCI de revisión y versión.
- Registro de diagnóstico con causas, soluciones, prevención y referencias verificables.

### Mejorado

- Pipeline Jenkins reforzado para mostrar e inspeccionar los tags de ambas imágenes.
- Workflow GitHub Actions ejecutado en push a cualquier rama y en pull requests hacia `main`.
- Guía de ejecución local, Jenkins y los dos proveedores de CI en el README.

## [2.1.0] — Corrección de Entrega 2 — 2026-12-05 — `68a20f6`

### Mejorado

- Tags únicos por build y SHA para ambas imágenes de aplicación.
- Verificación de metadatos OCI en la consola de Jenkins.

## [2.0.0] — Entrega 2 — 2026-11-22 — `94fa0ff`

### Añadido

- Jenkins declarativo con Checkout, Build, Test, limpieza en `post` y Poll SCM.
- Jenkins Compose con volumen persistente, plugins y aprovisionamiento del job desde SCM.
- Workflow complementario de GitHub Actions.

## [1.1.0] — Mejora posterior a Entrega 1 — 2026-11-22 — `4a03a0c`

### Añadido

- Red propia de Docker Compose.
- Pruebas unitarias para las dos APIs y prueba de comunicación de Agenda a Notificaciones.
- Archivo `.env.example` y separación del entorno de pruebas.

## [1.0.0] — Entrega 1 — 2026-11-07 — `21c8cf9`

### Añadido

- API de agenda y servicio de notificaciones en contenedores separados.
- Persistencia SQLite, configuración inicial de Compose y documentación del proyecto.
