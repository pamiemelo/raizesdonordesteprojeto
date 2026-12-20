from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_pedido_payload_invalido_retorna_422():
  resp = client.post("/pedidos/", json={})
  assert resp.status_code == 422


def test_pagamento_pedido_inexistente_retorna_404():
  resp = client.post(
      "/pagamentos/",
      json={"pedido_id": 999999, "metodo": "PIX", "valor": 90.0},
  )
  assert resp.status_code == 404