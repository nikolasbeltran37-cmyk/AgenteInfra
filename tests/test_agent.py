import unittest
from unittest.mock import patch

from src.agent import agent


class TestAgentDirecta(unittest.TestCase):
    def test_preguntas_generales_reciben_regla_sin_fragmentos(self):
        pregunta = "Hola, ¿qué puedes hacer por mí?"
        respuesta = "Puedo responder preguntas de Infraestructura de TI y calcular SLA."

        with patch("src.agent.agent.clasificar", return_value={"tipo": "directa", "via": "llm"}), \
             patch("src.agent.agent.llm.chat", return_value=respuesta) as chat, \
             patch("src.agent.agent.trace.registrar"):
            resultado = agent.procesar(pregunta, usar_fewshot=False)

        mensajes = chat.call_args[0][0]
        prompt = mensajes[0]["content"]
        self.assertIn("Si recibes FRAGMENTOS y no contienen la respuesta", prompt)
        self.assertIn("Si no recibes FRAGMENTOS ni herramienta", prompt)
        self.assertIn("NO digas \"No encontré esto en el corpus\"", prompt)
        self.assertEqual(mensajes[-1]["content"], pregunta)
        self.assertEqual(resultado["respuesta"], respuesta)


if __name__ == "__main__":
    unittest.main()
