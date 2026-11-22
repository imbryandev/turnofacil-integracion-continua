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

