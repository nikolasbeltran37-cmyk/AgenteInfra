"""Herramienta propia: calculadora de disponibilidad y SLA.

Todas las funciones validan sus entradas y lanzan ValueError con un mensaje claro.
"""

PERIODOS_MIN = {
    "dia": 24 * 60,
    "semana": 7 * 24 * 60,
    "mes": 30 * 24 * 60,        # se asume mes de 30 días
    "anio": 365 * 24 * 60,
}

PERIODOS_TEXTO = {
    "dia": "un día",
    "semana": "una semana",
    "mes": "un mes",
    "anio": "un año",
}


def _validar_disponibilidad(valor, nombre="disponibilidad"):
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ValueError(f"{nombre} debe ser un número")
    if not (0 <= valor <= 100):
        raise ValueError(f"{nombre} debe estar entre 0 y 100 (recibido: {valor})")
    return float(valor)


def _fmt(minutos: float) -> str:
    """Convierte minutos a texto legible."""
    seg = minutos * 60
    if seg < 1:
        return f"{seg * 1000:.0f} ms"
    if seg < 120:
        return f"{seg:.1f} s"
    if minutos < 120:
        return f"{minutos:.1f} min"
    return f"{minutos / 60:.2f} h"


def downtime(disponibilidad: float) -> dict:
    """Tiempo máximo de caída permitido por periodo para un % de disponibilidad."""
    d = _validar_disponibilidad(disponibilidad)
    frac_caida = (100 - d) / 100
    return {p: _fmt(m * frac_caida) for p, m in PERIODOS_MIN.items()}


def disponibilidad_desde_downtime(minutos_caida: float, periodo: str = "mes") -> float:
    """% de disponibilidad dado el tiempo caído (en minutos) en un periodo."""
    if periodo not in PERIODOS_MIN:
        raise ValueError(f"periodo debe ser uno de {list(PERIODOS_MIN)}")
    if isinstance(minutos_caida, bool) or not isinstance(minutos_caida, (int, float)):
        raise ValueError("minutos_caida debe ser un número")
    if minutos_caida < 0:
        raise ValueError("minutos_caida no puede ser negativo")
    total = PERIODOS_MIN[periodo]
    if minutos_caida > total:
        raise ValueError(f"minutos_caida ({minutos_caida}) excede la duración del periodo ({total} min)")
    return round((1 - minutos_caida / total) * 100, 6)


def serie(disponibilidades: list) -> float:
    """Componentes en serie: A = A1 * A2 * ... (todos deben funcionar)."""
    if not isinstance(disponibilidades, list) or len(disponibilidades) == 0:
        raise ValueError("se requiere una lista no vacía de disponibilidades")
    r = 1.0
    for a in disponibilidades:
        r *= _validar_disponibilidad(a) / 100
    return round(r * 100, 6)


def paralelo(disponibilidades: list) -> float:
    """Componentes redundantes en paralelo: A = 1 - (1-A1)(1-A2)... (basta con uno)."""
    if not isinstance(disponibilidades, list) or len(disponibilidades) == 0:
        raise ValueError("se requiere una lista no vacía de disponibilidades")
    fallo = 1.0
    for a in disponibilidades:
        fallo *= 1 - _validar_disponibilidad(a) / 100
    return round((1 - fallo) * 100, 6)


def ejecutar(operacion: str, args: dict) -> str:
    """Punto de entrada para el agente. Devuelve texto o lanza ValueError."""
    if operacion == "downtime":
        d = downtime(args["disponibilidad"])
        return (f"Con {args['disponibilidad']}% de disponibilidad, la caída máxima es: "
                + ", ".join(f"{p}: {v}" for p, v in d.items()) + ".")
    if operacion == "disponibilidad_desde_downtime":
        p = args.get("periodo", "mes")
        a = disponibilidad_desde_downtime(args["minutos_caida"], p)
        return f"{args['minutos_caida']} min de caída en {PERIODOS_TEXTO[p]} equivalen a {a}% de disponibilidad."
    if operacion == "serie":
        return f"Disponibilidad en serie de {args['disponibilidades']}: {serie(args['disponibilidades'])}%."
    if operacion == "paralelo":
        return f"Disponibilidad en paralelo de {args['disponibilidades']}: {paralelo(args['disponibilidades'])}%."
    raise ValueError(f"operación desconocida: {operacion}")


DESCRIPCION = """Operaciones disponibles (herramienta 'sla'):
- downtime {disponibilidad: 0-100}: caída máxima permitida por día/semana/mes/año.
- disponibilidad_desde_downtime {minutos_caida: número, periodo: dia|semana|mes|anio}
- serie {disponibilidades: [números 0-100]}: componentes en serie.
- paralelo {disponibilidades: [números 0-100]}: componentes redundantes en paralelo."""
