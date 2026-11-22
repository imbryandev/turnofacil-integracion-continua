# TurnoFácil — integración continua

Proyecto académico de ejemplo para practicar contenedores, comunicación entre servicios y CI. Agenda registra reservas; Notificaciones persiste el aviso simulado asociado.

Repositorio: <https://github.com/imbryandev/turnofacil-integracion-continua>

## Servicios

- `api-agenda`: API FastAPI para crear y consultar reservas; guarda datos en SQLite.
- `servicio-notificaciones`: API FastAPI que recibe y almacena los avisos generados por una reserva.
- Ambos servicios usan imágenes Python 3.11, usuario de aplicación sin privilegios, healthchecks y volúmenes persistentes.
- `compose.yaml` crea la red puente `turnofacil-network`; el servicio Agenda llama a `http://notificaciones:8001`, usando DNS interno de Compose.

## Ejecutar la entrega Docker

Requisito: Docker Desktop o Docker Engine con Docker Compose v2.

```powershell
Copy-Item .env.example .env
docker compose up --build -d
docker ps
docker network inspect turnofacil-network
```

Documentación de las APIs: <http://localhost:8000/docs> y <http://localhost:8001/docs>. Los puertos configurables están en `.env`; usa `.env.example` como plantilla y no publiques valores privados.

## Jenkins local

Jenkins requiere Docker Desktop/Engine y Docker Compose v2. El controlador se construye desde `jenkins/` con la imagen base `jenkins/jenkins:lts`; `jenkins/plugins.txt` declara Git, GitHub, Pipeline y Docker Pipeline. La configuración permanece en el volumen `jenkins-home`. Jenkins publica TCP 8080 para la interfaz y TCP 50000 para agentes entrantes.

```powershell
docker compose -f compose.jenkins.yaml up --build -d
docker compose -f compose.jenkins.yaml exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
```

Abre <http://localhost:8080>, desbloquea Jenkins con la contraseña inicial y termina el asistente. `jenkins/init.groovy.d/create-pipeline.groovy` crea el job **TurnoFacil-CI** automáticamente, toma `Jenkinsfile` desde `main`, programa el primer build y configura Poll SCM (`H/2 * * * *`) para detectar pushes posteriores. La consola y el historial quedan en Jenkins.

## GitHub Actions complementario

`.github/workflows/ci.yml` se ejecuta en cada push a `main` y en pull requests. Construye ambas imágenes y corre las mismas pruebas. GitHub Actions complementa las comprobaciones; Jenkins sigue siendo la integración principal de esta segunda entrega.

