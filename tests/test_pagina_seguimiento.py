from fastapi.testclient import TestClient

from main import app

cliente = TestClient(app)


def test_pagina_de_seguimiento_tiene_campo_y_boton_consultar():
    respuesta = cliente.get("/")
    assert respuesta.status_code == 200
    assert "text/html" in respuesta.headers["content-type"]
    assert 'id="codigo"' in respuesta.text
    assert "Consultar" in respuesta.text


def test_pagina_define_el_mensaje_para_codigo_inexistente():
    texto = cliente.get("/").text
    assert "No encontramos un envío con ese código. Verifica el código e inténtalo de nuevo" in texto


def test_consulta_exitosa_devuelve_estado_ubicacion_y_fecha_estimada():
    envio = cliente.get("/envios/AQP-10577").json()
    assert envio["estado"] == "En ruta"
    assert envio["ubicacion"]
    assert envio["fecha_estimada"]


def test_codigo_inexistente_o_invalido_no_devuelve_datos_de_envio():
    for codigo in ("XXX-0000", "LIM-99999"):
        respuesta = cliente.get(f"/envios/{codigo}")
        assert respuesta.status_code in (400, 404)
        assert "estado" not in respuesta.json()
