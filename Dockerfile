# ── Imagem base oficial do Python (leve, baseada em Debian Slim) ──────────────
FROM python:3.11-slim

# Metadados da imagem
LABEL maintainer="arthurx318@gmail.com"
LABEL description="Coleta de dados meteorológicos via Open-Meteo API"

# Variável de ambiente para saída sem buffer (logs aparecem em tempo real)
ENV PYTHONUNBUFFERED=1

# Diretório de trabalho dentro do container
WORKDIR /app

# Copia e instala dependências primeiro (aproveita cache do Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o script de coleta
COPY collect.py .

# Cria o diretório de saída (será sobreposto pelo volume)
RUN mkdir -p /data

# Comando padrão ao iniciar o container
CMD ["python", "collect.py"]
