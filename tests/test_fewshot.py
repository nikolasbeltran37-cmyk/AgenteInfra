import unittest

from src.agent import fewshot


class TestFewshotRotation(unittest.TestCase):
    def setUp(self):
        fewshot._rotacion_por_tipo.clear()

    def test_por_clasificacion_avanza_y_reinicia_en_el_banco(self):
        banco = [{"id": str(i), "tipo": "herramienta"} for i in range(5)]

        primeras = fewshot.por_clasificacion(banco, "herramienta", 2)
        segundas = fewshot.por_clasificacion(banco, "herramienta", 2)
        terceras = fewshot.por_clasificacion(banco, "herramienta", 2)

        self.assertEqual([[e["id"] for e in grupo] for grupo in (primeras, segundas, terceras)],
                         [["0", "1"], ["2", "3"], ["4", "0"]])

    def test_rotacion_es_independiente_por_tipo(self):
        banco = [
            {"id": "r1", "tipo": "rag"},
            {"id": "r2", "tipo": "rag"},
            {"id": "h1", "tipo": "herramienta"},
            {"id": "h2", "tipo": "herramienta"},
        ]

        self.assertEqual(fewshot.por_clasificacion(banco, "rag", 1)[0]["id"], "r1")
        self.assertEqual(fewshot.por_clasificacion(banco, "herramienta", 1)[0]["id"], "h1")
        self.assertEqual(fewshot.por_clasificacion(banco, "rag", 1)[0]["id"], "r2")


if __name__ == "__main__":
    unittest.main()
