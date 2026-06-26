"""
Coleta de dados meteorológicos via Open-Meteo API
Fonte: https://open-meteo.com/ (gratuita, sem chave de API)
Exporta previsão de 7 dias para 10 cidades brasileiras em CSV.
"""

import requests
import csv
import os
from datetime import datetime

# ---------------------------------------------------------------------------
# Configuração das cidades
# ---------------------------------------------------------------------------
CITIES = [
    {"name": "São Paulo",     "lat": -23.5505, "lon": -46.6333, "state": "SP"},
    {"name": "Rio de Janeiro","lat": -22.9068, "lon": -43.1729, "state": "RJ"},
    {"name": "Brasília",      "lat": -15.7939, "lon": -47.8828, "state": "DF"},
    {"name": "Salvador",      "lat": -12.9714, "lon": -38.5014, "state": "BA"},
    {"name": "Fortaleza",     "lat":  -3.7172, "lon": -38.5433, "state": "CE"},
    {"name": "Manaus",        "lat":  -3.1190, "lon": -60.0217, "state": "AM"},
    {"name": "Recife",        "lat":  -8.0476, "lon": -34.8770, "state": "PE"},
    {"name": "Porto Alegre",  "lat": -30.0346, "lon": -51.2177, "state": "RS"},
    {"name": "Curitiba",      "lat": -25.4284, "lon": -49.2733, "state": "PR"},
    {"name": "Belém",         "lat":  -1.4558, "lon": -48.5044, "state": "PA"},
]

DAILY_VARS = [
    "temperature_2m_max",
    "temperature_2m_min",
    "precipitation_sum",
    "windspeed_10m_max",
    "weathercode",
]

WEATHER_DESCRIPTIONS = {
    0: "Céu limpo", 1: "Predominantemente limpo", 2: "Parcialmente nublado",
    3: "Nublado", 45: "Névoa", 48: "Névoa com gelo", 51: "Garoa leve",
    53: "Garoa moderada", 55: "Garoa intensa", 61: "Chuva leve",
    63: "Chuva moderada", 65: "Chuva intensa", 71: "Neve leve",
    73: "Neve moderada", 75: "Neve intensa", 80: "Pancadas de chuva leves",
    81: "Pancadas de chuva moderadas", 82: "Pancadas de chuva violentas",
    95: "Trovoada", 96: "Trovoada com granizo leve", 99: "Trovoada com granizo forte",
}

BASE_URL = "https://api.open-meteo.com/v1/forecast"
OUTPUT_DIR = "/data"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "weather.csv")


def fetch_forecast(city: dict) -> list:
    params = {
        "latitude": city["lat"],
        "longitude": city["lon"],
        "daily": ",".join(DAILY_VARS),
        "timezone": "America/Sao_Paulo",
        "forecast_days": 7,
    }
    resp = requests.get(BASE_URL, params=params, timeout=15)
    resp.raise_for_status()
    daily = resp.json()["daily"]

    records = []
    for i, date in enumerate(daily["time"]):
        wcode = daily["weathercode"][i]
        records.append({
            "cidade":             city["name"],
            "estado":             city["state"],
            "data":               date,
            "temp_max_c":         daily["temperature_2m_max"][i],
            "temp_min_c":         daily["temperature_2m_min"][i],
            "precipitacao_mm":    daily["precipitation_sum"][i],
            "vento_max_kmh":      daily["windspeed_10m_max"][i],
            "codigo_tempo":       wcode,
            "descricao_tempo":    WEATHER_DESCRIPTIONS.get(wcode, "Desconhecido"),
            "coletado_em":        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        })
    return records


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    all_records = []

    print(f"[{datetime.now():%H:%M:%S}] Iniciando coleta para {len(CITIES)} cidades...")
    for city in CITIES:
        try:
            records = fetch_forecast(city)
            all_records.extend(records)
            print(f"  OK {city['name']} - {len(records)} registros coletados")
        except Exception as e:
            print(f"  ERRO {city['name']}: {e}")

    if not all_records:
        print("Nenhum dado coletado. Encerrando.")
        return

    fieldnames = list(all_records[0].keys())
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_records)

    print(f"\n[{datetime.now():%H:%M:%S}] CSV gerado com sucesso!")
    print(f"  Arquivo : {OUTPUT_FILE}")
    print(f"  Registros: {len(all_records)}")


if __name__ == "__main__":
    main()
