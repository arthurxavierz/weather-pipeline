# Weather Data Pipeline — Open-Meteo + Docker + Power BI

Pipeline de dados que coleta previsoes meteorologicas de 10 cidades brasileiras via API publica, processa os dados dentro de um container Docker isolado e persiste o CSV no host para visualizacao no Power BI.

---

## Estrutura do projeto

```
weather-pipeline/
├── collect.py           # Script Python de coleta e exportacao
├── requirements.txt     # Dependencias Python
├── Dockerfile           # Imagem customizada baseada em python:3.11-slim
├── docker-compose.yml   # Orquestracao + volume compartilhado
├── data/                # Criada automaticamente -- contém o CSV gerado
│   └── weather.csv
└── README.md
```

---

## Pre-requisitos

| Ferramenta | Versao minima |
|---|---|
| Docker Engine | 24.x |
| Docker Compose | 2.x (`docker compose` sem hifen) |

---

## Como executar

### 1. Clone o repositorio

```bash
git clone https://github.com/SEU_USUARIO/weather-pipeline.git
cd weather-pipeline
```

### 2. Construa a imagem e execute

```bash
docker compose up --build
```

Isso ira:
1. Construir a imagem `weather-collector:latest` a partir do `Dockerfile`
2. Criar o container `weather-collector`
3. Executar `collect.py` dentro do container
4. Salvar `data/weather.csv` na pasta do host via volume compartilhado
5. Encerrar o container automaticamente apos a coleta

### 3. Verifique o arquivo gerado

```bash
ls -lh data/
cat data/weather.csv
```

Voce vera 70 registros (10 cidades x 7 dias de previsao).

---

## Estrutura do CSV

| Coluna | Tipo | Descricao |
|---|---|---|
| cidade | texto | Nome da cidade |
| estado | texto | Sigla do estado |
| data | data | Data da previsao (YYYY-MM-DD) |
| temp_max_c | numero | Temperatura maxima (C) |
| temp_min_c | numero | Temperatura minima (C) |
| precipitacao_mm | numero | Precipitacao acumulada (mm) |
| vento_max_kmh | numero | Velocidade maxima do vento (km/h) |
| codigo_tempo | inteiro | Codigo WMO do tempo |
| descricao_tempo | texto | Descricao da condicao climatica |
| coletado_em | datetime | Timestamp da coleta |

---

## Power BI -- Guia de importacao e dashboard

### Importar o CSV

1. Abra o Power BI Desktop
2. Pagina inicial -> Obter dados -> Texto/CSV
3. Selecione `data/weather.csv`
4. Clique em Transformar dados
5. Verifique os tipos de coluna e clique em Fechar e Aplicar

### Estrutura sugerida do dashboard

- Cartoes de destaque: MAX(temp_max_c), SUM(precipitacao_mm)
- Grafico de linhas: data x temp_max_c e temp_min_c por cidade
- Grafico de barras: cidade x precipitacao_mm
- Tabela: cidade, estado, data, temp_max_c, temp_min_c, precipitacao_mm, descricao_tempo

---

## Como funciona o isolamento e a persistencia

```
HOST (sua maquina)              CONTAINER Docker
┌─────────────────┐             ┌──────────────────┐
│  ./data/        │◄── volume ──│  /data/          │
│  weather.csv    │   montado   │  weather.csv     │
└─────────────────┘             │                  │
                                │  collect.py      │
                                │  -> API Open-Meteo│
                                └──────────────────┘
```

---

## API utilizada

Open-Meteo -- https://open-meteo.com
- Gratuita e sem necessidade de cadastro ou chave de API
- Dados baseados em modelos meteorologicos oficiais (ECMWF, GFS, ICON)
- Endpoint: https://api.open-meteo.com/v1/forecast

---

## Video demonstrativo

Link do YouTube: (substituir apos gravacao)

---

## Autor

Arthur Xavier -- arthurx318@gmail.com
