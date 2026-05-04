import os
import logging
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from src.api_client import get_estadisticas_auto, LIGA_POR_EQUIPO
from src.model import predecir

load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

EQUIPOS = list(LIGA_POR_EQUIPO.keys())


def generar_ranking():
    resultados = []
    for equipo in EQUIPOS:
        try:
            stats = get_estadisticas_auto(equipo)
            if not stats:
                continue
            score = round(
                (stats["forma_normalizada"] * 0.30)
                + (stats["goles_favor_promedio"] * 0.25)
                - (stats["goles_contra_promedio"] * 0.20)
                + (stats["porterias_cero"] / max(stats["partidos_jugados"], 1) * 0.15)
                + (stats["efectividad_penal"] * 0.10),
                4
            )
            resultados.append({
                "equipo": equipo,
                "score": score,
                "forma": stats["forma_normalizada"],
                "goles_favor": stats["goles_favor_promedio"],
                "goles_contra": stats["goles_contra_promedio"],
            })
        except Exception:
            continue

    resultados.sort(key=lambda x: x["score"], reverse=True)
    return resultados


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    mensaje = (
        "Bot de prediccion Mundial 2026\n\n"
        "Comandos:\n"
        "/prediccion — ranking de favoritos al mundial\n"
        "/actualizar — busca informacion nueva de todos los equipos\n"
        "/equipos — lista de equipos disponibles\n\n"
        "Pronto: analisis de Reddit para predicciones mas precisas."
    )
    await update.message.reply_text(mensaje)


async def equipos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lista = "\n".join(f"- {e}" for e in EQUIPOS)
    await update.message.reply_text(f"Equipos analizados:\n\n{lista}")


async def prediccion(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Analizando todos los equipos...")

    try:
        ranking = generar_ranking()

        mensaje = "FAVORITOS AL MUNDIAL 2026\n"
        mensaje += "=" * 30 + "\n\n"

        medallas = ["1", "2", "3"]

        for i, r in enumerate(ranking):
            posicion = medallas[i] if i < 3 else f"{i+1}."
            mensaje += (
                f"{posicion} {r['equipo']}\n"
                f"   Score: {r['score']}\n"
                f"   Forma: {r['forma']} | Goles: +{r['goles_favor']} -{r['goles_contra']}\n\n"
            )

        mensaje += "Nota: prediccion basada en estadisticas recientes.\nProximamente incluira analisis de Reddit."
        await update.message.reply_text(mensaje)

    except Exception as e:
        await update.message.reply_text(f"Error al generar prediccion: {str(e)}")


async def actualizar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Buscando informacion nueva de todos los equipos...")

    actualizados = []
    errores = []

    for equipo in EQUIPOS:
        try:
            stats = get_estadisticas_auto(equipo)
            if stats:
                actualizados.append(equipo)
            else:
                errores.append(equipo)
        except Exception:
            errores.append(equipo)

    mensaje = f"Actualizacion completada.\n\n"
    mensaje += f"Equipos actualizados: {len(actualizados)}\n"
    mensaje += "\n".join(f"  - {e}" for e in actualizados)

    if errores:
        mensaje += f"\n\nErrores: {len(errores)}\n"
        mensaje += "\n".join(f"  - {e}" for e in errores)

    mensaje += "\n\nUsa /prediccion para ver el ranking actualizado."
    await update.message.reply_text(mensaje)


def main():
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("equipos", equipos))
    app.add_handler(CommandHandler("prediccion", prediccion))
    app.add_handler(CommandHandler("actualizar", actualizar))
    print("Bot iniciado. Presiona Ctrl+C para detener.")
    app.run_polling()


if __name__ == "__main__":
    main()