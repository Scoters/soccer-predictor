import os
import json
import requests
from datetime import date
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_FOOTBALL_KEY")
API_HOST = os.getenv("API_FOOTBALL_HOST", "v3.football.api-sports.io")
LIMITE_DIARIO = int(os.getenv("REQUESTS_DIARIAS_MAX", 90))
CACHE_DIR = "data/cache"
CONTADOR_FILE = "data/cache/contador.json"

HEADERS = {
    "x-apisports-key": API_KEY,
    "x-apisports-host": API_HOST,
}

IDS_LIGAS = {
    "eliminatoria_conmebol":     9,
    "eliminatoria_uefa":         960,
    "eliminatoria_uefa_mundial": 32,
    "eliminatoria_concacaf":     30,
    "concacaf_nations":          536,
    "mundial":                   1,
}

LIGA_POR_EQUIPO = {
    "Argentina":   ("eliminatoria_conmebol",     2024),
    "Brazil":      ("eliminatoria_conmebol",     2024),
    "Uruguay":     ("eliminatoria_conmebol",     2024),
    "France":      ("eliminatoria_uefa",         2023),
    "England":     ("eliminatoria_uefa",         2023),
    "Spain":       ("eliminatoria_uefa",         2023),
    "Portugal":    ("eliminatoria_uefa",         2023),
    "Germany":     ("eliminatoria_uefa_mundial", 2024),
    "Netherlands": ("eliminatoria_uefa",         2023),
    "Belgium":     ("eliminatoria_uefa",         2023),
    "USA":         ("concacaf_nations",          2024),
    "Mexico":      ("concacaf_nations",          2024),
}

def cargar_ids_equipos():
    ruta = "data/cache/team_ids.json"
    if not os.path.exists(ruta):
        print("[ERROR] No existe team_ids.json — corre primero descargar_equipos.py")
        return {}
    with open(ruta, "r") as f:
        return json.load(f)


def _leer_contador():
    try:
        with open(CONTADOR_FILE, "r") as f:
            data = json.load(f)
            if data.get("fecha") == str(date.today()):
                return data.get("requests", 0)
    except FileNotFoundError:
        pass
    return 0


def _guardar_contador(n):
    os.makedirs(CACHE_DIR, exist_ok=True)
    with open(CONTADOR_FILE, "w") as f:
        json.dump({"fecha": str(date.today()), "requests": n}, f)


def _cache_path(endpoint, params):
    nombre = endpoint.replace("/", "_") + "_" + "_".join(str(v) for v in params.values())
    return f"{CACHE_DIR}/{nombre}.json"


def llamar_api(endpoint, params={}):
    cache_file = _cache_path(endpoint, params)

    if os.path.exists(cache_file):
        with open(cache_file, "r") as f:
            print(f"[CACHE] {endpoint}")
            return json.load(f)

    requests_usadas = _leer_contador()
    if requests_usadas >= LIMITE_DIARIO:
        print(f"[LIMITE] Se alcanzaron {LIMITE_DIARIO} requests hoy.")
        return None

    url = f"https://{API_HOST}/{endpoint}"
    response = requests.get(url, headers=HEADERS, params=params)
    _guardar_contador(requests_usadas + 1)
    print(f"[API] {endpoint} — requests usadas hoy: {requests_usadas + 1}")

    if response.status_code == 200:
        data = response.json()
        os.makedirs(CACHE_DIR, exist_ok=True)
        with open(cache_file, "w") as f:
            json.dump(data, f)
        return data
    else:
        print(f"[ERROR] {response.status_code}: {response.text}")
        return None


def get_estadisticas_equipo(nombre_equipo, liga_key, temporada):
    ids_equipos = cargar_ids_equipos()
    team_id = ids_equipos.get(nombre_equipo)
    liga_id = IDS_LIGAS.get(liga_key)

    if not team_id:
        print(f"[ERROR] Equipo no encontrado: {nombre_equipo}")
        print(f"Nombres validos: {list(ids_equipos.keys())}")
        return None

    if not liga_id:
        print(f"[ERROR] Liga no encontrada: {liga_key}")
        return None

    data = llamar_api("teams/statistics", {
        "team": team_id,
        "season": temporada,
        "league": liga_id,
    })

    if not data or not data.get("response"):
        return None

    r = data["response"]

    forma_raw = r.get("form") or ""
    puntos_forma = sum(3 if f == "W" else 1 if f == "D" else 0 for f in forma_raw[-5:])
    forma_normalizada = round(puntos_forma / 15, 3)

    goles_favor = float(r["goals"]["for"]["average"]["total"] or 0)
    goles_contra = float(r["goals"]["against"]["average"]["total"] or 0)
    partidos_jugados = r["fixtures"]["played"]["total"]
    victorias = r["fixtures"]["wins"]["total"]
    porterias_cero = r["clean_sheet"]["total"]

    penales_totales = r["penalty"]["total"]
    penales_anotados = r["penalty"]["scored"]["total"]
    efectividad_penal = round(penales_anotados / penales_totales, 3) if penales_totales > 0 else 0.5

    return {
        "equipo": nombre_equipo,
        "forma_raw": forma_raw,
        "forma_normalizada": forma_normalizada,
        "goles_favor_promedio": goles_favor,
        "goles_contra_promedio": goles_contra,
        "partidos_jugados": partidos_jugados,
        "victorias": victorias,
        "porterias_cero": porterias_cero,
        "efectividad_penal": efectividad_penal,
    }


def get_estadisticas_auto(nombre_equipo):
    if nombre_equipo not in LIGA_POR_EQUIPO:
        print(f"[ERROR] Equipo no configurado: {nombre_equipo}")
        return None
    liga_key, temporada = LIGA_POR_EQUIPO[nombre_equipo]
    return get_estadisticas_equipo(nombre_equipo, liga_key, temporada)