from src.preprocessor import preparar_enfrentamiento


def predecir(equipo_a, equipo_b, lesiones_a=[], lesiones_b=[]):
    datos_a, datos_b = preparar_enfrentamiento(
        equipo_a, equipo_b, lesiones_a, lesiones_b
    )

    score_a = datos_a["score_final"]
    score_b = datos_b["score_final"]
    total = score_a + score_b

    if total == 0:
        prob_a = prob_b = 0.5
    else:
        prob_a = round(score_a / total, 3)
        prob_b = round(score_b / total, 3)

    margen = abs(prob_a - prob_b)
    if margen < 0.05:
        prediccion = "empate probable"
    elif prob_a > prob_b:
        prediccion = f"{equipo_a} favorito"
    else:
        prediccion = f"{equipo_b} favorito"

    return {
        "partido": f"{equipo_a} vs {equipo_b}",
        "prediccion": prediccion,
        "probabilidad": {
            equipo_a: f"{prob_a * 100:.1f}%",
            equipo_b: f"{prob_b * 100:.1f}%",
        },
        "score_interno": {
            equipo_a: round(score_a, 4),
            equipo_b: round(score_b, 4),
        },
        "lesiones_aplicadas": {
            equipo_a: datos_a["penalizacion_lesiones"],
            equipo_b: datos_b["penalizacion_lesiones"],
        },
        "detalle": {
            equipo_a: {
                "forma": datos_a["forma_normalizada"],
                "goles_favor": datos_a["goles_favor_promedio"],
                "goles_contra": datos_a["goles_contra_promedio"],
                "efectividad_penal": datos_a["efectividad_penal"],
            },
            equipo_b: {
                "forma": datos_b["forma_normalizada"],
                "goles_favor": datos_b["goles_favor_promedio"],
                "goles_contra": datos_b["goles_contra_promedio"],
                "efectividad_penal": datos_b["efectividad_penal"],
            },
        },
    }


def predecir_con_lesiones(equipo_a, equipo_b, lesiones_a, lesiones_b):
    return predecir(equipo_a, equipo_b, lesiones_a, lesiones_b)