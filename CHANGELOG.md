# Historial de cambios

Este archivo sigue versionado semántico (`MAJOR.MINOR.PATCH`). Los tags publicados en GitHub identifican los commits de cierre de cada avance; la versión mayor cambia al cerrar una entrega académica.

## [3.0.0] — Entrega 3 — 2026-12-05 — `5572bf2`

### Añadido

- Configuración versionada de CircleCI con construcción de imágenes, pruebas unitarias y verificación de comunicación entre servicios; la activación del proyecto hospedado requiere vincular la cuenta.
- Tags por número de build y SHA para Jenkins, GitHub Actions y CircleCI, con etiquetas OCI de revisión y versión.
- Registro de diagnóstico con causas, soluciones, prevención y referencias verificables.

### Mejorado

- Pipeline Jenkins reforzado para mostrar e inspeccionar los tags de ambas imágenes.
- Workflow GitHub Actions ejecutado en push a cualquier rama y en pull requests hacia `main`.
- Guía de ejecución local, Jenkins y los dos proveedores de CI en el README.

## [3.0.1] — Ajuste de disparadores — 2026-12-05

### Corregido

- GitHub Actions limita `push` a ramas para que crear un tag de versión no genere un segundo build redundante.

## [3.0.2] — Refuerzo de CI — 2026-12-05

### Corregido

- Actualizada `actions/checkout` a v7 para retirar la advertencia de Node.js 20 del run anterior.
- Jenkins evita el checkout declarativo duplicado y conserva el stage Checkout explícito.

### Añadido

- Publicación condicional de las dos imágenes a GHCR desde CircleCI cuando se agregan credenciales de proyecto; los secretos no se guardan en Git.

## [2.1.0] — Corrección de Entrega 2 — 2026-12-05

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
