# TurnoFácil — integración continua

Proyecto académico para practicar un flujo frecuente de desarrollo: una API registra reservas y un segundo servicio recibe y persiste la notificación simulada. El alcance incluye Docker Compose, pruebas automáticas y pipelines como código.

Repositorio: <https://github.com/imbryandev/turnofacil-integracion-continua>

## Servicios y comunicación

- `api-agenda`: API FastAPI que crea y consulta reservas en SQLite.
- `servicio-notificaciones`: API FastAPI que guarda los avisos simulados recibidos de Agenda.
- Compose crea una red puente propia (`turnofacil-network`). Agenda llama a `http://notificaciones:8001`, nombre que resuelve el DNS interno de Docker.
- Los dos servicios definen healthchecks, volúmenes persistentes y ejecución como usuario sin privilegios.

## Ejecución local

Requisitos: Docker Desktop o Docker Engine y Docker Compose v2.

```powershell
Copy-Item .env.example .env
docker compose up --build -d
docker compose ps
docker network inspect turnofacil-network
```

La documentación OpenAPI queda en <http://localhost:8000/docs> y <http://localhost:8001/docs>. Una prueba de extremo a extremo entre contenedores se ejecuta así:

```powershell
docker compose -f compose.yaml -f compose.test.yaml --profile test up --build --abort-on-container-exit --exit-code-from smoke-test smoke-test
docker compose -f compose.yaml -f compose.test.yaml --profile test down --volumes --remove-orphans
```

## Jenkins (Entrega 2)

Jenkins local se define en `compose.jenkins.yaml`, usa el volumen persistente `jenkins-home`, los puertos 8080/50000 y los plugins declarados en `jenkins/plugins.txt`. El script de inicialización crea `TurnoFacil-CI`; `Jenkinsfile` conserva Checkout, Build, Test, `post` y Poll SCM (`H/2 * * * *`).

```powershell
docker compose -f compose.jenkins.yaml up --build -d
docker compose -f compose.jenkins.yaml ps
```

Abre <http://localhost:8080>. En el build se etiquetan las imágenes como `turnofacil/agenda:jenkins-<build>-<commit>` y `turnofacil/notificaciones:jenkins-<build>-<commit>`. Las etiquetas OCI registran también el SHA completo. La consola inspecciona esos tags antes de correr las pruebas. No almacenes contraseñas ni tokens en este repositorio.

## GitHub Actions

`.github/workflows/ci.yml` se ejecuta con cada push y pull request. Construye las dos imágenes con tags asociados al número del run y SHA, verifica las etiquetas OCI, ejecuta pruebas unitarias y prueba Agenda → Notificaciones por el nombre del servicio. GitHub Actions usa runners hospedados; Jenkins sigue siendo parte del flujo solicitado para la Entrega 2.

## CircleCI

`.circleci/config.yml` declara el mismo build y pruebas sobre un executor Linux con Docker. Para habilitar el historial remoto, inicia sesión con GitHub en CircleCI, configura este repositorio con la rama `main` y ejecuta el primer pipeline. Para publicar imágenes en GitHub Container Registry, agrega en **Project Settings → Environment Variables** las variables `GHCR_USERNAME` (usuario de GitHub) y `GHCR_TOKEN` (token con permiso de escritura de paquetes). No escribas el token en el repositorio. La publicación se limita a pushes a `main`; en ramas y pull requests se ejecutan construcción y pruebas sin publicar.

## Versiones e incidencias

`CHANGELOG.md` relaciona las versiones con los commits de cada entrega. `docs/diagnostico.md` documenta causas, correcciones, prevención y la evidencia disponible de los problemas encontrados durante las revisiones.
