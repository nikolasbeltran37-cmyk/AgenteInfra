import unittest
from src.tools import sla


class TestSLA(unittest.TestCase):
    def test_downtime_999(self):
        d = sla.downtime(99.9)
        self.assertEqual(d["anio"], "8.76 h")
        self.assertEqual(d["mes"], "43.2 min")

    def test_limites(self):
        self.assertEqual(sla.downtime(100)["anio"], "0 ms")
        self.assertEqual(sla.downtime(0)["dia"], "24.00 h")

    def test_invalidos(self):
        for v in (-1, 101, "99", None, True):
            with self.assertRaises(ValueError):
                sla.downtime(v)

    def test_serie_paralelo(self):
        self.assertEqual(sla.serie([99, 99]), 98.01)
        self.assertEqual(sla.paralelo([99, 99]), 99.99)
        with self.assertRaises(ValueError):
            sla.serie([])

    def test_desde_downtime(self):
        self.assertEqual(sla.disponibilidad_desde_downtime(43.2, "mes"), 99.9)
        with self.assertRaises(ValueError):
            sla.disponibilidad_desde_downtime(-5)
        with self.assertRaises(ValueError):
            sla.disponibilidad_desde_downtime(10**9, "dia")
        with self.assertRaises(ValueError):
            sla.disponibilidad_desde_downtime(5, "decada")

    def test_ejecutar(self):
        self.assertIn("99.99%", sla.ejecutar("paralelo", {"disponibilidades": [99, 99]}))
        with self.assertRaises(ValueError):
            sla.ejecutar("xyz", {})

    def test_ejecutar_muestra_periodos_con_articulo_correcto(self):
        frases = {
            "dia": "en un día",
            "semana": "en una semana",
            "mes": "en un mes",
            "anio": "en un año",
        }
        for periodo, frase in frases.items():
            resultado = sla.ejecutar(
                "disponibilidad_desde_downtime",
                {"minutos_caida": 1, "periodo": periodo},
            )
            self.assertIn(frase, resultado)


if __name__ == "__main__":
    unittest.main()
