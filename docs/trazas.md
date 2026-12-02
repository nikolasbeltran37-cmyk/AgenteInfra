# Trazas de Telegram

Registros incluidos: 17
Registros de Telegram: 17
Registros de comparación incluidos: 0
Registros de comparación excluidos: 20

## Clasificación incorrecta y corrección

- **Primera consulta:** a las 18:07:50 se preguntó `Que es rag` y el clasificador la marcó como `directa` (few-shot: `dir-013`, `dir-014`, `dir-015`). La respuesta indicó que necesitaba fragmentos para responder sobre RAG.
- **Corrección:** a las 18:17:07 se repitió como `Que es Rag?` y se clasificó como `rag` (few-shot: `rag-001`, `rag-002`, `rag-003`). Recuperó fragmentos de Raft y de contenedores, pero no contenían la definición de RAG; por eso respondió `No encontré esto en el corpus.` La corrección documentada es de clasificación, no de recuperación de una definición.

## Registro 01 — 2026-12-02 12:35:59

```json
{
  "ts": "2026-12-02 12:35:59",
  "pregunta": "Hola",
  "decision": "directa",
  "via_clasificador": "llm",
  "fewshot": true,
  "fewshot_modo": "clasificacion",
  "ejemplos_usados": [
    "dir-007",
    "dir-008"
  ],
  "respuesta": "¡Hola! Soy tu asistente especializado en Infraestructura de TI. ¿En qué puedo ayudarte hoy?",
  "latencia_s": 2.86
}
```

## Registro 02 — 2026-12-02 12:36:15

```json
{
  "ts": "2026-12-02 12:36:15",
  "pregunta": "Que tal es el algoritmo Raft?",
  "decision": "rag",
  "via_clasificador": "llm",
  "fewshot": true,
  "fewshot_modo": "clasificacion",
  "fragmentos": [
    "raft_consenso.pdf, p. 16",
    "raft_consenso.pdf, p. 1",
    "raft_consenso.pdf, p. 1",
    "raft_consenso.pdf, p. 16"
  ],
  "ejemplos_usados": [
    "rag-001",
    "rag-002",
    "rag-003"
  ],
  "respuesta": "Raft es un algoritmo de consenso diseñado para ser más comprensible y ofrecer una mejor base para la construcción de sistemas prácticos en comparación con Paxos [raft_consenso.pdf, p. 1]. \n\nSus características principales son:\n* **Eficiencia y equivalencia:** Produce un resultado equivalente a (multi-)Paxos y es igual de eficiente [raft_consenso.pdf, p. 1].\n* **Comprensibilidad:** Separa los elementos clave del consenso (como la elección de líder, la replicación de registros y la seguridad) y hace que sea más fácil de aprender para los estudiantes que Paxos [raft_consenso.pdf, p. 1].\n* **Liderazgo fuerte:** Simplifica la administración del registro replicado, ya que las entradas del registro solo fluyen desde el líder hacia los demás servidores [raft_consenso.pdf, p. 1].\n* **Elección de líder:** Utiliza temporizadores aleatorios para elegir líderes, lo que resuelve los conflictos de forma simple y rápida añadiendo pocos mecanismos a los latidos (*heartbeats*) [raft_consenso.pdf, p. 1].\n* **Cambios de membresía:** Utiliza un enfoque de consenso conjunto donde las mayorías de dos configuraciones diferentes se superponen durante las transiciones, permitiendo que el clúster continúe operando normalmente sin detener el procesamiento de solicitudes normales [raft_consenso.pdf, p. 1, 16].\n* **Adopción:** Cuenta con varias implementaciones de código abierto, es utilizado por varias empresas, sus propiedades de seguridad han sido formalmente especificadas y probadas, y su eficiencia es comparable a la de otros algoritmos [raft_consenso.pdf, p. 1].",
  "latencia_s": 3.25
}
```

## Registro 03 — 2026-12-02 12:37:32

```json
{
  "ts": "2026-12-02 12:37:32",
  "pregunta": "Que son los sistemas distribuidos",
  "decision": "rag",
  "via_clasificador": "llm",
  "fewshot": true,
  "fewshot_modo": "clasificacion",
  "fragmentos": [
    "raft_consenso.pdf, p. 2",
    "raft_consenso.pdf, p. 17",
    "raft_consenso.pdf, p. 1",
    "berkeley_serverless.pdf, p. 14"
  ],
  "ejemplos_usados": [
    "rag-001",
    "rag-002",
    "rag-003"
  ],
  "respuesta": "Los sistemas distribuidos son colecciones de máquinas que trabajan como un grupo coherente que puede sobrevivir a fallas de algunos de sus miembros [raft_consenso.pdf, p. 1]. Utilizan algoritmos de consenso para resolver problemas de tolerancia a fallas [raft_consenso.pdf, p. 2].",
  "latencia_s": 2.23
}
```

## Registro 04 — 2026-12-02 12:40:46

```json
{
  "ts": "2026-12-02 12:40:46",
  "pregunta": "Cuanto downtime permite 99.9% de disponibilidad",
  "decision": "herramienta",
  "via_clasificador": "llm",
  "fewshot": true,
  "fewshot_modo": "clasificacion",
  "herramienta": "downtime",
  "args": {
    "disponibilidad": 99.9
  },
  "resultado": "Con 99.9% de disponibilidad, la caída máxima es: dia: 86.4 s, semana: 10.1 min, mes: 43.2 min, anio: 8.76 h.",
  "ejemplos_usados": [
    "her-004",
    "her-005",
    "her-006"
  ],
  "respuesta": "**Resultado (herramienta SLA)**\n- Día: 86.4 s\n- Semana: 10.1 min\n- Mes: 43.2 min\n- Año: 8.76 h\n\nUn 99.9% de disponibilidad permite una caída máxima de 86.4 segundos al día, 10.1 minutos a la semana, 43.2 minutos al mes y 8.76 horas al año.",
  "latencia_s": 1.87
}
```

## Registro 25 — 2026-12-02 18:02:03

```json
{
  "ts": "2026-12-02 18:02:03",
  "pregunta": "Hola, ¿ que puedes hacer por mi ?",
  "decision": "directa",
  "via_clasificador": "llm",
  "fewshot": true,
  "fewshot_modo": "clasificacion",
  "ejemplos_usados": [
    "dir-001",
    "dir-002",
    "dir-003"
  ],
  "respuesta": "¡Hola! Como asistente especializado en Infraestructura de TI, puedo ayudarte de las siguientes maneras:\n\n- Responder preguntas utilizando exclusivamente la información de los documentos de nuestro corpus, citando siempre la fuente correspondiente.\n- Calcular métricas de disponibilidad y Acuerdos de Nivel de Servicio (SLA).\n\n¿En qué te puedo ayudar hoy?",
  "latencia_s": 1.99
}
```

## Registro 26 — 2026-12-02 18:05:55

```json
{
  "ts": "2026-12-02 18:05:55",
  "pregunta": "3 o 4 preguntas sobre documentos distintos",
  "decision": "directa",
  "via_clasificador": "llm",
  "fewshot": true,
  "fewshot_modo": "clasificacion",
  "ejemplos_usados": [
    "dir-004",
    "dir-005",
    "dir-006"
  ],
  "respuesta": "¡Hola! Sí, sigo conectado y listo para ayudarte. \n\nComo asistente de Infraestructura de TI, puedo responder tus preguntas utilizando los documentos de nuestro corpus (citando siempre la fuente) y realizar cálculos de disponibilidad y SLA. \n\nCuando quieras, puedes enviarme las preguntas sobre documentos distintos.",
  "latencia_s": 1.79
}
```

## Registro 27 — 2026-12-02 18:06:39

```json
{
  "ts": "2026-12-02 18:06:39",
  "pregunta": "Dame 3 o 4 preguntas de documentos distintos",
  "decision": "directa",
  "via_clasificador": "llm",
  "fewshot": true,
  "fewshot_modo": "clasificacion",
  "ejemplos_usados": [
    "dir-007",
    "dir-008",
    "dir-009"
  ],
  "respuesta": "¡Hola! Como asistente especializado en Infraestructura de TI, respondo preguntas utilizando exclusivamente los documentos de nuestro corpus (citando su fuente), calculo métricas de disponibilidad y SLA, y también puedo ayudarte a formular consultas sobre los documentos disponibles. \n\n¿Hay algún tema específico sobre el que te gustaría consultar?",
  "latencia_s": 1.45
}
```

## Registro 28 — 2026-12-02 18:07:05

```json
{
  "ts": "2026-12-02 18:07:05",
  "pregunta": "Cual es la capital de peru ?",
  "decision": "directa",
  "via_clasificador": "llm",
  "fewshot": true,
  "fewshot_modo": "clasificacion",
  "ejemplos_usados": [
    "dir-010",
    "dir-011",
    "dir-012"
  ],
  "respuesta": "¡Hola! Soy tu asistente especializado en Infraestructura de TI. Puedo responder preguntas sobre temas de TI utilizando los documentos de nuestro corpus (citando siempre la fuente) y realizar cálculos de disponibilidad y SLA. \n\n*(Nota: Sobre tu pregunta anterior, no dispongo de información geográfica ya que me especializo exclusivamente en tecnología).*",
  "latencia_s": 1.5
}
```

## Registro 29 — 2026-12-02 18:07:35

```json
{
  "ts": "2026-12-02 18:07:35",
  "pregunta": "Dame ideas principales sobre RAG",
  "decision": "rag",
  "via_clasificador": "llm",
  "fewshot": true,
  "fewshot_modo": "clasificacion",
  "fragmentos": [
    "raft_consenso.pdf, p. 1",
    "raft_consenso.pdf, p. 3",
    "raft_consenso.pdf, p. 5",
    "raft_consenso.pdf, p. 16"
  ],
  "ejemplos_usados": [
    "rag-001",
    "rag-002",
    "rag-003"
  ],
  "respuesta": "No encontré esto en el corpus.",
  "latencia_s": 2.54
}
```

## Registro 30 — 2026-12-02 18:07:45

```json
{
  "ts": "2026-12-02 18:07:45",
  "pregunta": "Q es RAG",
  "decision": "rag",
  "via_clasificador": "llm",
  "fewshot": true,
  "fewshot_modo": "clasificacion",
  "fragmentos": [
    "raft_consenso.pdf, p. 1",
    "nist_800_190_contenedores.pdf, p. 21",
    "raft_consenso.pdf, p. 2",
    "raft_consenso.pdf, p. 5"
  ],
  "ejemplos_usados": [
    "rag-004",
    "rag-005",
    "rag-006"
  ],
  "respuesta": "No encontré esto en el corpus.",
  "latencia_s": 2.03
}
```

## Registro 31 — 2026-12-02 18:07:50

```json
{
  "ts": "2026-12-02 18:07:50",
  "pregunta": "Que es rag",
  "decision": "directa",
  "via_clasificador": "llm",
  "fewshot": true,
  "fewshot_modo": "clasificacion",
  "ejemplos_usados": [
    "dir-013",
    "dir-014",
    "dir-015"
  ],
  "respuesta": "¡Hola! Como asistente especializado en Infraestructura de TI, puedo responder preguntas basadas en los documentos de nuestro corpus (siempre citando su fuente) y calcular disponibilidad y SLA. \n\nPara responder sobre \"qué es RAG\" (Generación Aumentada por Recuperación, por sus siglas en inglés), necesito que me proporciones los fragmentos de documentos correspondientes, ya que no tengo esa definición en mi base de conocimientos actual.",
  "latencia_s": 1.58
}
```

## Registro 32 — 2026-12-02 18:16:34

```json
{
  "ts": "2026-12-02 18:16:34",
  "pregunta": "Hola",
  "decision": "directa",
  "via_clasificador": "llm",
  "fewshot": true,
  "fewshot_modo": "clasificacion",
  "ejemplos_usados": [
    "dir-001",
    "dir-002",
    "dir-003"
  ],
  "respuesta": "¡Hola! Todo bien por aquí. ¿En qué puedo ayudarte hoy con tu infraestructura de TI?",
  "latencia_s": 1.95
}
```

## Registro 33 — 2026-12-02 18:17:07

```json
{
  "ts": "2026-12-02 18:17:07",
  "pregunta": "Que es Rag?",
  "decision": "rag",
  "via_clasificador": "llm",
  "fewshot": true,
  "fewshot_modo": "clasificacion",
  "fragmentos": [
    "raft_consenso.pdf, p. 1",
    "raft_consenso.pdf, p. 7",
    "raft_consenso.pdf, p. 3",
    "nist_800_190_contenedores.pdf, p. 21"
  ],
  "ejemplos_usados": [
    "rag-001",
    "rag-002",
    "rag-003"
  ],
  "respuesta": "No encontré esto en el corpus.",
  "latencia_s": 2.07
}
```

## Registro 34 — 2026-12-02 18:17:23

```json
{
  "ts": "2026-12-02 18:17:23",
  "pregunta": "Que es el MTD?",
  "decision": "rag",
  "via_clasificador": "llm",
  "fewshot": true,
  "fewshot_modo": "clasificacion",
  "fragmentos": [
    "nist_800_34_contingencia.pdf, p. 31",
    "nist_800_34_contingencia.pdf, p. 31",
    "nist_800_34_contingencia.pdf, p. 31",
    "nist_800_34_contingencia.pdf, p. 121"
  ],
  "ejemplos_usados": [
    "rag-004",
    "rag-005",
    "rag-006"
  ],
  "respuesta": "**MTD (Maximum Tolerable Downtime)**\n- Representa el tiempo total que el propietario del sistema o autoridad superior está dispuesto a aceptar para una interrupción o fallo en un proceso de misión/negocio, incluyendo todas las consideraciones de impacto [nist_800_34_contingencia.pdf, p. 31].",
  "latencia_s": 1.71
}
```

## Registro 35 — 2026-12-02 18:17:42

```json
{
  "ts": "2026-12-02 18:17:42",
  "pregunta": "Que diferencia hay entrr nube publica y nube privada ?",
  "decision": "rag",
  "via_clasificador": "llm",
  "fewshot": true,
  "fewshot_modo": "clasificacion",
  "fragmentos": [
    "nist_800_145_cloud.pdf, p. 7",
    "nist_800_145_cloud.pdf, p. 7",
    "nist_800_145_cloud.pdf, p. 6",
    "nist_800_145_cloud.pdf, p. 6"
  ],
  "ejemplos_usados": [
    "rag-007",
    "rag-008",
    "rag-009"
  ],
  "respuesta": "**Diferencias entre nube pública y nube privada:**\n\n- **Nube pública:** La infraestructura se proporciona para uso abierto del público general y puede ser propiedad de una organización empresarial, académica o gubernamental, ubicándose en las instalaciones del proveedor [nist_800_145_cloud.pdf, p. 7].\n- **Nube privada:** La infraestructura se proporciona para uso exclusivo de una sola organización que comprende múltiples consumidores, y puede ubicarse dentro o fuera de las instalaciones [nist_800_145_cloud.pdf, p. 7].",
  "latencia_s": 1.96
}
```

## Registro 36 — 2026-12-02 18:20:09

```json
{
  "ts": "2026-12-02 18:20:09",
  "pregunta": "Calcula el downtime con 150% de disponibilidad",
  "decision": "herramienta",
  "via_clasificador": "llm",
  "fewshot": true,
  "fewshot_modo": "clasificacion",
  "herramienta": "downtime",
  "error": "disponibilidad debe estar entre 0 y 100 (recibido: 150)",
  "ejemplos_usados": [
    "her-001",
    "her-002",
    "her-003"
  ],
  "respuesta": "La disponibilidad debe estar entre 0 y 100 (recibido: 150). Por favor, proporciona un valor de disponibilidad correcto.",
  "latencia_s": 1.29
}
```

## Registro 37 — 2026-12-02 18:23:23

```json
{
  "ts": "2026-12-02 18:23:23",
  "pregunta": "Cual es la capital de perú?",
  "decision": "directa",
  "via_clasificador": "llm",
  "fewshot": true,
  "fewshot_modo": "clasificacion",
  "ejemplos_usados": [
    "dir-004",
    "dir-005",
    "dir-006"
  ],
  "respuesta": "Solo puedo ayudarte con temas de Infraestructura de TI.",
  "latencia_s": 1.53
}
```
