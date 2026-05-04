import json
import os
from src.api_client import llamar_api

def descargar_ids_mundial():
    print("Descargando equipos del Mundial 2022...")
    
    data = llamar_api("teams", {"league": 1, "season": 2022})
    
    if not data or not data.get("response"):
        print("Error: no se obtuvieron datos")
        return

    equipos = data["response"]
    diccionario_equipos = {}

    for item in equipos:
        team_info = item["team"]
        nombre = team_info["name"]
        team_id = team_info["id"]
        diccionario_equipos[nombre] = team_id

    os.makedirs("data/cache", exist_ok=True)
    ruta_archivo = "data/cache/team_ids.json"
    with open(ruta_archivo, "w", encoding="utf-8") as f:
        json.dump(diccionario_equipos, f, indent=4, ensure_ascii=False)

    print(f"Exito. Se guardaron {len(diccionario_equipos)} equipos.")
    print()
    for nombre, team_id in diccionario_equipos.items():
        print(f"  {nombre}: {team_id}")

if __name__ == "__main__":
    descargar_ids_mundial()