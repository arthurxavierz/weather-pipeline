@echo off
echo ============================================
echo  Enviando projeto para o GitHub
echo ============================================
echo.
echo INSTRUCAO: Antes de rodar este script, crie um repositorio no GitHub:
echo   1. Acesse: https://github.com/new
echo   2. Nome do repositorio: weather-pipeline
echo   3. Deixe como PUBLICO
echo   4. Clique em "Create repository" (sem inicializar com README)
echo.
set /p GITHUB_USER=Digite seu usuario do GitHub (ex: arthurx318):
echo.

cd /d "%~dp0"

REM Remove artefatos desnecessarios
if exist "Dockerfile.txt" del /f /q "Dockerfile.txt"

REM Remove .git antigo se existir (limpa estado corrompido)
if exist ".git" rmdir /s /q .git

REM Inicializa git
git init -b main
git config user.email "arthurx318@gmail.com"
git config user.name "Arthur Xavier"

REM Adiciona todos os arquivos
git add .
git commit -m "feat: pipeline meteorologico Open-Meteo - Docker + Python + CSV"

REM Define o remote e faz push
git remote add origin https://github.com/%GITHUB_USER%/weather-pipeline.git
git push -u origin main

echo.
echo Se pediu usuario/senha, use seu token do GitHub como senha:
echo   GitHub.com > Settings > Developer settings > Personal access tokens
echo.
pause
