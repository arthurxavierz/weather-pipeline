@echo off
cd /d "%~dp0"
echo === Construindo imagem Docker e executando coleta ===
docker compose up --build
echo.
echo === Concluido! Verifique a pasta data\ para o weather.csv ===
pause
