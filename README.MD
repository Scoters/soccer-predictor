# Soccer Predictor Bot - Mundial 2026

Bot de Telegram que predice los favoritos al Mundial 2026 usando estadisticas de API-Football y analisis de sentimiento de Reddit.

## Estado actual
- Predicciones basadas en estadisticas reales de eliminatorias
- Integracion con Reddit en desarrollo (pendiente acceso a API)

## Datos que analiza
- Forma reciente de cada equipo
- Promedio de goles a favor y en contra
- Porterias en cero
- Efectividad en penales

## Tecnologias
- Python 3.12
- API-Football (estadisticas)
- PRAW (Reddit - pendiente)
- python-telegram-bot
- pandas, scikit-learn, xgboost

## Instalacion
```bash
git clone https://github.com/tu_usuario/soccer-predictor
cd soccer-predictor
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Agrega tus API keys en .env
python3 -m src.bot
```

## Comandos del bot
- /prediccion - ranking de favoritos al mundial
- /actualizar - busca informacion nueva
- /equipos - lista de equipos disponibles

## Proximas funciones
- Analisis de sentimiento de Reddit (r/soccer, r/football, r/worldcup)
- Deteccion automatica de lesiones desde Reddit
- Convocatorias oficiales
- Alineaciones probables
