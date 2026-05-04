EQUIPOS_MOCK = {
    "Argentina": {
        "id": 26,
        "ranking_fifa": 1,
        "valor_mercado_millones": 850,
        "edad_promedio_plantilla": 27.3,
        "jugadores_top_ligas": 18,
    },
    "Francia": {
        "id": 2,
        "ranking_fifa": 2,
        "valor_mercado_millones": 1100,
        "edad_promedio_plantilla": 26.1,
        "jugadores_top_ligas": 22,
    },
    "Brasil": {
        "id": 6,
        "ranking_fifa": 5,
        "valor_mercado_millones": 950,
        "edad_promedio_plantilla": 25.8,
        "jugadores_top_ligas": 20,
    },
    "Inglaterra": {
        "id": 10,
        "ranking_fifa": 4,
        "valor_mercado_millones": 1200,
        "edad_promedio_plantilla": 26.5,
        "jugadores_top_ligas": 23,
    },
    "Alemania": {
        "id": 25,
        "ranking_fifa": 3,
        "valor_mercado_millones": 900,
        "edad_promedio_plantilla": 25.2,
        "jugadores_top_ligas": 21,
    },
}

PARTIDOS_MOCK = [
    {
        "local": "Argentina",
        "visitante": "Francia",
        "goles_local": 3,
        "goles_visitante": 3,
        "xg_local": 2.8,
        "xg_visitante": 2.1,
        "posesion_local": 52,
        "posesion_visitante": 48,
        "resultado": "empate",
        "fase": "final",
    },
    {
        "local": "Brasil",
        "visitante": "Argentina",
        "goles_local": 0,
        "goles_visitante": 1,
        "xg_local": 1.2,
        "xg_visitante": 1.8,
        "posesion_local": 61,
        "posesion_visitante": 39,
        "resultado": "visitante",
        "fase": "eliminatoria",
    },
    {
        "local": "Francia",
        "visitante": "Inglaterra",
        "goles_local": 2,
        "goles_visitante": 1,
        "xg_local": 2.2,
        "xg_visitante": 1.4,
        "posesion_local": 55,
        "posesion_visitante": 45,
        "resultado": "local",
        "fase": "eliminatoria",
    },
    {
        "local": "Alemania",
        "visitante": "Brasil",
        "goles_local": 1,
        "goles_visitante": 2,
        "xg_local": 1.5,
        "xg_visitante": 2.3,
        "posesion_local": 58,
        "posesion_visitante": 42,
        "resultado": "visitante",
        "fase": "grupo",
    },
]

LESIONES_MOCK = {
    "Argentina": [
        {
            "jugador": "Lisandro Martinez",
            "posicion": "defensa",
            "es_titular": True,
            "gravedad": "alta",
        },
    ],
    "Francia": [
        {
            "jugador": "Lucas Hernandez",
            "posicion": "defensa",
            "es_titular": True,
            "gravedad": "alta",
        },
    ],
    "Brasil": [],
    "Inglaterra": [
        {
            "jugador": "Reece James",
            "posicion": "defensa",
            "es_titular": True,
            "gravedad": "media",
        },
    ],
    "Alemania": [],
}


def get_equipo(nombre):
    return EQUIPOS_MOCK.get(nombre)


def get_partidos(equipo):
    return [
        p for p in PARTIDOS_MOCK
        if p["local"] == equipo or p["visitante"] == equipo
    ]


def get_lesiones(equipo):
    return LESIONES_MOCK.get(equipo, [])