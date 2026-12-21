import unittest

from fastapi.testclient import TestClient

from app.main import app


class TestApi(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_health_returns_ok(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_predict_returns_setosa(self):
        payload = {"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}
        response = self.client.post("/predict", json=payload)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["species"], "setosa")

    def test_predict_rejects_negative_values(self):
        payload = {"sepal_length": -1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}
        response = self.client.post("/predict", json=payload)
        self.assertEqual(response.status_code, 422)

    def test_ask_rejects_short_question(self):
        response = self.client.post("/ask", json={"question": "Hi", "top_k": 3})
        self.assertEqual(response.status_code, 422)


if __name__ == "__main__":
    unittest.main()
