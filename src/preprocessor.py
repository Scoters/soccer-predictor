from src.api_client import get_estadisticas_auto


def calcular_penalizacion_lesiones(lesiones):
    penalizacion = 0
    for lesion in lesiones:
        if lesion["gravedad"] == "alta" and lesion["es_titular"]:
            penalizacion += 0.15
        elif lesion["gravedad"] == "media" and lesion["es_titular"]:
            penalizacion += 0.07
        elif lesion["gravedad"] == "alta":
            penalizacion += 0.05
    return min(penalizacion, 0.40)


def preparar_equipo(nombre, lesiones=[]):
    stats = get_estadisticas_auto(nombre)

    if not stats:
        raise ValueError(f"No se encontraron datos para: {nombre}")

    penalizacion = calcular_penalizacion_lesiones(lesiones)

    score_final = round(
        (stats["forma_normalizada"] * 0.30)
        + (stats["goles_favor_promedio"] * 0.25)
        - (stats["goles_contra_promedio"] * 0.20)
        + (stats["porterias_cero"] / max(stats["partidos_jugados"], 1) * 0.15)
        + (stats["efectividad_penal"] * 0.10)
        - (penalizacion * 0.15),
        4
    )

    return {
        "equipo": nombre,
        "forma_normalizada": stats["forma_normalizada"],
        "goles_favor_promedio": stats["goles_favor_promedio"],
        "goles_contra_promedio": stats["goles_contra_promedio"],
        "porterias_cero": stats["porterias_cero"],
        "partidos_jugados": stats["partidos_jugados"],
        "victorias": stats["victorias"],
        "efectividad_penal": stats["efectividad_penal"],
        "penalizacion_lesiones": penalizacion,
        "score_final": score_final,
    }


def preparar_enfrentamiento(equipo_a, equipo_b, lesiones_a=[], lesiones_b=[]):
    datos_a = preparar_equipo(equipo_a, lesiones_a)
    datos_b = preparar_equipo(equipo_b, lesiones_b)
    return datos_a, datos_b