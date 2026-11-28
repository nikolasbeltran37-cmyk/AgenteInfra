# Criterio de comparación (declarado ANTES de medir)

Fecha de declaración: ____

Se compara el agente **con banco de ejemplos** vs **sin banco de ejemplos** sobre las mismas 10 preguntas,
con el mismo prompt de sistema y los mismos fragmentos recuperados. Solo varía la inclusión de ejemplos.

Se mide (1 punto cada criterio por pregunta, 0 si no se cumple):
1. **Formato**: usa el formato esperado (títulos en negrita, lista cuando corresponde).
2. **Estructura**: respuesta organizada (definición / idea clave / resultado).
3. **Uso correcto de la herramienta**: en preguntas de cálculo, invoca la operación correcta y reporta el resultado sin alterarlo; en las demás no la usa.
4. **Citación de fuentes**: en preguntas de contenido, cita [documento, ubicación] de un fragmento realmente recuperado.

NO se mide conocimiento factual: eso lo aporta el corpus del RAG.
