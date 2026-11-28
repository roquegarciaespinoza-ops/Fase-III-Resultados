from fastapi.testclient import TestClient
from app.main import app
def test_metrics():
    c=TestClient(app)
    c.get("/health")
    assert 'vehicular_requests_total' in c.get("/metrics").text
def test_synthetic_data():
    from scripts.evaluar_ocr_sintetico import imagen
    for label in ("1234ABC","5678DEF","9999ZZZ"):
        im=imagen(label,"limpia")
        assert im.width>0 and im.height>0
