# RutaSur Tracking

API de rastreo de envíos de **RutaSur Courier**, operador logístico de última milla con operación en Lima, Arequipa y Trujillo. Empresa, personas y datos son **ficticios**: es el caso común del curso *DevOps & Project Management Fundamentals* (DMC).

## Qué hace hoy

| Método y ruta | Qué devuelve |
|---|---|
| `GET /health` | `{"estado": "ok"}` si la API está arriba |
| `GET /` | La página web de seguimiento: campo de código y botón "Consultar" |
| `GET /envios/{codigo}` | El envío con su estado actual, su distrito de destino, su última ubicación, su fecha estimada de entrega y su historial. El código no distingue mayúsculas de minúsculas. Responde 400 si el formato es inválido y 404 si no existe |
| `POST /envios/{codigo}/eventos` | Registra un cambio de estado y lo agrega al historial con fecha y hora. Si el estado es `Incidencia`, exige el campo `motivo`. Responde 201, 404 si el envío no existe, 409 si la transición no es válida y 422 si falta el motivo |

Los envíos de ejemplo están en `datos/envios.json`. Los códigos tienen el formato `LIM-48213`, `AQP-10577` o `TRU-20931` (prefijo de ciudad, guion y 5 dígitos). Estados: Registrado → En almacén → En ruta → Entregado, o Incidencia.

El backlog está en Jira, en el espacio **RutaSur Tracking** (clave `RTS`). Las historias terminadas están en [Funciones disponibles](#funciones-disponibles); el resto del trabajo pendiente se prioriza en el backlog.

## Funciones disponibles

- **RST-2** Mensaje claro cuando el código de envío no existe (404) o tiene formato inválido (400).
- **RTS-4** Registrar un cambio de estado del envío desde el almacén (`POST /envios/{codigo}/eventos`).
- **RTS-5** Registrar el motivo de una incidencia de entrega (obligatorio al pasar a Incidencia).
- **RTS-6** Validar las transiciones de estado (por ejemplo, un envío Entregado no vuelve a En ruta).
- **RTS-7** Página web de seguimiento (`GET /`) para consultar el estado, la última ubicación y la fecha estimada de entrega.
- **RTS-14** Configurar el CI con GitHub Actions.

## Cómo trabajamos (GitHub Flow)

1. Cada cambio sale de `main` en una rama con la clave de Jira en MAYÚSCULAS: `RST-4-registrar-evento`.
2. Cada commit empieza con la clave: `RST-4 Agrega POST /envios/{codigo}/eventos`.
3. El cambio entra a `main` solo por un pull request con la clave en el título (`RST-4 Registrar un cambio de estado del envío`), revisado y aprobado por otra persona del equipo.
4. Después del merge, se borra la rama.

## Convenciones

Las convenciones del equipo (workflow del tablero, Definition of Done, nombres de ramas, commits y PR, backlog) están en [docs/acuerdos-de-trabajo.md](docs/acuerdos-de-trabajo.md).

Tests: se ejecutan en cada PR con GitHub Actions (workflow CI, job tests).

## Cómo correrlo en tu equipo (opcional)

Requiere **Python 3.11 o superior** (FastAPI 0.165 no funciona con versiones anteriores).

```bash
python -m venv .venv
source .venv/bin/activate        # en Windows (Git Bash): source .venv/Scripts/activate
pip install -r requirements.txt
pytest                           # corre los tests de la carpeta tests/
fastapi dev main.py              # levanta la API en http://127.0.0.1:8000 (documentación en /docs)
```

## Estructura

```text
main.py              la API (FastAPI)
datos/envios.json    envíos de ejemplo
tests/               tests con pytest y TestClient
requirements.txt     dependencias con versión fija
pyproject.toml       Python requerido y configuración de pytest
```
