import copy

import pytest
from fastapi.testclient import TestClient

import main
from main import app

cliente = TestClient(app)


@pytest.fixture(autouse=True)
def restaurar_envios():
    copia = copy.deepcopy(main.ENVIOS)
    yield
    main.ENVIOS.clear()
    main.ENVIOS.update(copia)


def test_incidencia_con_motivo_queda_en_el_historial():
    respuesta = cliente.post(
        "/envios/AQP-10577/eventos",
        json={"estado": "Incidencia", "motivo": "Cliente ausente"},
    )
    assert respuesta.status_code == 201
    envio = cliente.get("/envios/AQP-10577").json()
    assert envio["estado"] == "Incidencia"
    assert envio["historial"][-1]["motivo"] == "Cliente ausente"


@pytest.mark.parametrize("cuerpo", [{"estado": "Incidencia"}, {"estado": "Incidencia", "motivo": "   "}])
def test_incidencia_sin_motivo_se_rechaza_y_no_cambia_el_envio(cuerpo):
    respuesta = cliente.post("/envios/AQP-10577/eventos", json=cuerpo)
    assert respuesta.status_code == 422
    envio = cliente.get("/envios/AQP-10577").json()
    assert envio["estado"] == "En ruta"
    assert len(envio["historial"]) == 3


def test_motivo_se_ignora_en_estados_que_no_son_incidencia():
    respuesta = cliente.post("/envios/LIM-48213/eventos", json={"estado": "En almacén", "motivo": "x"})
    assert respuesta.status_code == 201
    assert "motivo" not in respuesta.json()["historial"][-1]


def test_motivo_de_la_incidencia_se_guarda_sin_espacios_sobrantes():
    cliente.post("/envios/AQP-10577/eventos", json={"estado": "Incidencia", "motivo": "  Dirección errada  "})
    envio = cliente.get("/envios/AQP-10577").json()
    assert envio["historial"][-1]["motivo"] == "Dirección errada"


def test_incidencia_en_envio_inexistente_devuelve_404():
    respuesta = cliente.post("/envios/LIM-99999/eventos", json={"estado": "Incidencia", "motivo": "Cliente ausente"})
    assert respuesta.status_code == 404
    assert "LIM-99999" not in main.ENVIOS
