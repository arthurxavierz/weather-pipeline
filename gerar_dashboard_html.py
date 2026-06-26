"""
Gera um dashboard HTML com os dados de weather.csv.
Abre automaticamente no navegador.
Util como backup/demonstracao se o Power BI nao abrir.
"""

import csv
import os
import webbrowser
from collections import defaultdict

CSV_PATH = os.path.join(os.path.dirname(__file__), "data", "weather.csv")
OUT_PATH = os.path.join(os.path.dirname(__file__), "data", "dashboard_backup.html")


def ler_csv():
    with open(CSV_PATH, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def gerar_html(rows):
    # Agrega temp_max media por cidade
    city_temps = defaultdict(list)
    for r in rows:
        city_temps[r["cidade"]].append(float(r["temp_max_c"]))
    city_avg = {c: round(sum(v) / len(v), 1) for c, v in city_temps.items()}
    city_avg_sorted = sorted(city_avg.items(), key=lambda x: x[1], reverse=True)

    total = len(rows)
    max_temp = max(float(r["temp_max_c"]) for r in rows)
    min_temp = min(float(r["temp_min_c"]) for r in rows)

    bar_max = max(v for _, v in city_avg_sorted)
    bars = ""
    for city, avg in city_avg_sorted:
        pct = round(avg / bar_max * 100)
        bars += f"""
        <div class="bar-row">
          <span class="bar-label">{city}</span>
          <div class="bar" style="width:{pct}%">{avg}°C</div>
        </div>"""

    table_rows = ""
    for r in rows[:70]:
        table_rows += f"""
        <tr>
          <td>{r['cidade']}</td>
          <td>{r['estado']}</td>
          <td>{r['data']}</td>
          <td>{r['temp_max_c']}</td>
          <td>{r['temp_min_c']}</td>
          <td>{r['precipitacao_mm']}</td>
          <td>{r['vento_max_kmh']}</td>
          <td>{r['descricao_tempo']}</td>
        </tr>"""

    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<title>Dashboard Meteorologico - 10 Cidades Brasileiras</title>
<style>
  body {{ font-family: 'Segoe UI', sans-serif; background:#f0f2f5; color:#333; margin:0; padding:20px; }}
  h1 {{ color:#1a5276; text-align:center; }}
  .subtitle {{ text-align:center; color:#666; margin-bottom:30px; }}
  .cards {{ display:flex; gap:20px; justify-content:center; margin-bottom:30px; flex-wrap:wrap; }}
  .card {{ background:#1a5276; color:white; border-radius:12px; padding:24px 36px; text-align:center; min-width:160px; }}
  .card .num {{ font-size:3em; font-weight:bold; }}
  .card .lbl {{ font-size:0.9em; opacity:0.85; }}
  .section {{ background:white; border-radius:12px; padding:24px; margin-bottom:24px; box-shadow:0 2px 8px rgba(0,0,0,0.08); }}
  h2 {{ color:#1a5276; margin-top:0; }}
  .bar-row {{ display:flex; align-items:center; margin:8px 0; }}
  .bar-label {{ width:140px; font-size:0.9em; flex-shrink:0; }}
  .bar {{ background:linear-gradient(90deg,#2980b9,#1a5276); color:white; font-size:0.85em; padding:6px 10px; border-radius:4px; min-width:40px; }}
  table {{ width:100%; border-collapse:collapse; font-size:0.88em; }}
  th {{ background:#1a5276; color:white; padding:10px; text-align:left; }}
  td {{ padding:8px 10px; border-bottom:1px solid #eee; }}
  tr:hover {{ background:#eaf4fb; }}
  .footer {{ text-align:center; color:#999; font-size:0.8em; margin-top:20px; }}
</style>
</head>
<body>
<h1>🌦️ Dashboard Meteorologico</h1>
<p class="subtitle">Previsao 7 dias — 10 Cidades Brasileiras | Fonte: Open-Meteo API</p>

<!-- CARTOES DE DESTAQUE -->
<div class="cards">
  <div class="card">
    <div class="num">{total}</div>
    <div class="lbl">Total de Registros</div>
  </div>
  <div class="card" style="background:#c0392b">
    <div class="num">{max_temp}°C</div>
    <div class="lbl">Temp. Máxima</div>
  </div>
  <div class="card" style="background:#2471a3">
    <div class="num">{min_temp}°C</div>
    <div class="lbl">Temp. Mínima</div>
  </div>
  <div class="card" style="background:#1e8449">
    <div class="num">10</div>
    <div class="lbl">Cidades</div>
  </div>
</div>

<!-- GRAFICO DE BARRAS -->
<div class="section">
  <h2>📊 Temperatura Máxima Média por Cidade (°C)</h2>
  {bars}
</div>

<!-- TABELA -->
<div class="section">
  <h2>📋 Dados Detalhados — 70 Registros</h2>
  <table>
    <thead>
      <tr>
        <th>Cidade</th><th>UF</th><th>Data</th>
        <th>Temp. Máx (°C)</th><th>Temp. Mín (°C)</th>
        <th>Precip. (mm)</th><th>Vento (km/h)</th><th>Descrição</th>
      </tr>
    </thead>
    <tbody>{table_rows}</tbody>
  </table>
</div>

<p class="footer">Gerado automaticamente por collect.py · Pipeline: Open-Meteo API → Docker → CSV → Dashboard</p>
</body>
</html>"""
    return html


if __name__ == "__main__":
    rows = ler_csv()
    html = gerar_html(rows)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Dashboard gerado: {OUT_PATH}")
    webbrowser.open(f"file:///{OUT_PATH.replace(chr(92), '/')}")
