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

### Evidencia de comunicación real entre contenedores

El siguiente flujo crea una reserva por HTTP en Agenda. Luego consulta directamente Notificaciones y comprueba que quedó guardado el aviso con el mismo identificador.

```powershell
$body = @{ customer_name = 'Ana Pérez'; email = 'ana@example.com'; service = 'Corte de cabello'; starts_at = '2026-12-10T15:00:00' } | ConvertTo-Json
$reserva = Invoke-RestMethod -Method Post -Uri http://localhost:8000/reservations -ContentType 'application/json' -Body $body
$avisos = Invoke-RestMethod -Uri http://localhost:8001/notifications
$avisos | Where-Object { $_.reservation_id -eq $reserva.id }
```

El resultado esperado contiene el `reservation_id` devuelto por Agenda y el correo de prueba. También puede probarse desde el contenedor Agenda contra la dirección `http://notificaciones:8001`, que demuestra la resolución por nombre de servicio.

Para cerrar y conservar las bases de datos: `docker compose down`. Para eliminar también los datos locales de los volúmenes: `docker compose down --volumes`.

## Pruebas automáticas

Las pruebas unitarias de cada API y el smoke test entre servicios se ejecutan en contenedores separados:

```powershell
docker compose -f compose.yaml -f compose.test.yaml build agenda-tests notificaciones-tests smoke-test
docker compose -f compose.yaml -f compose.test.yaml run --rm --no-deps agenda-tests
docker compose -f compose.yaml -f compose.test.yaml run --rm --no-deps notificaciones-tests
docker compose -f compose.yaml -f compose.test.yaml --profile test up --abort-on-container-exit --exit-code-from smoke-test smoke-test
docker compose -f compose.yaml -f compose.test.yaml --profile test down --volumes --remove-orphans
```

Un error de unidad, de salud de servicio o de comunicación produce un código distinto de cero y falla el build.

## Jenkins local

Jenkins requiere Docker Desktop/Engine y Docker Compose v2. Como referencia para un equipo de desarrollo: 4 núcleos, 8 GB de RAM disponibles (reservar al menos 2 GB para Jenkins) y espacio para imágenes y builds. El controlador se construye desde `jenkins/` con la imagen base `jenkins/jenkins:lts`; `jenkins/plugins.txt` declara Git, GitHub, Pipeline y Docker Pipeline. La configuración permanece en el volumen `jenkins-home`. Jenkins publica TCP 8080 para la interfaz y TCP 50000 para agentes entrantes.

```powershell
docker compose -f compose.jenkins.yaml up --build -d
docker compose -f compose.jenkins.yaml exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
```

Abre <http://localhost:8080>, desbloquea Jenkins con la contraseña inicial y termina el asistente. Si el asistente pregunta por plugins, confirma Git, GitHub, Pipeline y Docker Pipeline. Crea un ítem de tipo **Pipeline**. En **Pipeline**, selecciona **Pipeline script from SCM**, SCM **Git**, URL `https://github.com/imbryandev/turnofacil-integracion-continua`, rama `*/main` y ruta `Jenkinsfile`. Guarda y ejecuta el primer build. El archivo incluye Poll SCM (`H/2 * * * *`), para que Jenkins revise GitHub periódicamente y active el job cuando detecta pushes.

Como el repositorio es público, el checkout de lectura puede ser anónimo y no necesita token. Si se vuelve privado, crea una credencial GitHub de solo lectura en **Manage Jenkins → Credentials** y selecciónala en la configuración del SCM. Las credenciales no se guardan en el código. El enlace al socket de Docker da al controlador acceso elevado al motor local; úsalo solo en desarrollo, sin exponer el puerto 8080 a Internet ni ejecutar código no confiable en el job.

El pipeline separa Checkout, Build y Test. Construye las imágenes de Agenda y Notificaciones, ejecuta las pruebas unitarias y levanta los servicios para comprobar por HTTP que la reserva produce un aviso persistido. `post` limpia los recursos incluso cuando una prueba falla. Los proyectos y redes de CI llevan el número del build para evitar colisiones.

## GitHub Actions complementario

`.github/workflows/ci.yml` se ejecuta en cada push a `main` y en pull requests. Construye ambas imágenes y corre las mismas pruebas. GitHub Actions complementa las comprobaciones; Jenkins sigue siendo la integración principal de esta segunda entrega.

## Flujo de integración

```text
Commit local → push a GitHub → Poll SCM de Jenkins → Checkout → Build (dos imágenes) → Test (unidades y comunicación HTTP) → resultado del build
```

Para evidencias de sustentación, presenta la vista de etapas de Jenkins, salida de consola, historial de builds, `docker ps`, inspección de la red y la consulta HTTP de la notificación. El código de pipeline y los comandos automatizan las verificaciones; toma capturas de la interfaz de tu ejecución local al hacer la demostración.

