import json
import os
import time
import urllib.error
import urllib.request
from uuid import uuid4

agenda = os.getenv("AGENDA_URL", "http://agenda:8000")
notifications = os.getenv("NOTIFICATIONS_URL", "http://notificaciones:8001")


def request_json(url, method="GET", body=None):
    data = json.dumps(body).encode() if body is not None else None
    request = urllib.request.Request(
        url, data=data, method=method,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=3) as response:
        return response.status, json.load(response)


def wait_for_services():
    last_error = None
    for _ in range(30):
        try:
            request_json(f"{agenda}/health")
            request_json(f"{notifications}/health")
            return
        except (OSError, urllib.error.URLError) as error:
            last_error = error
            time.sleep(2)
    raise RuntimeError(f"Servicios no disponibles: {last_error}")


wait_for_services()
email = f"ci-{uuid4().hex[:8]}@example.com"
status, reservation = request_json(
    f"{agenda}/reservations", "POST",
    {
        "customer_name": "Prueba CI",
        "email": email,
        "service": "Validación de comunicación",
        "starts_at": "2026-12-10T15:00:00",
    },
)
assert status == 201, f"Agenda respondió {status}"

# Una reserva en Agenda debe originar una notificación persistida en el segundo servicio.
_, items = request_json(f"{notifications}/notifications")
matches = [item for item in items if item["reservation_id"] == reservation["id"]]
assert matches, f"No apareció notificación para reserva {reservation['id']}"
assert matches[0]["email"] == email
print(f"OK: agenda -> notificaciones; reserva={reservation['id']}, email={email}")
