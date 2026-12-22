@echo off
rem Abre o fluxo de decisoes no herdr. Rode dentro de um painel do herdr.
setlocal
set PYTHONUTF8=1
where py >nul 2>nul
if errorlevel 1 (python "%~dp0orquestra\orquestra.py" iniciar %*) else (py -3 "%~dp0orquestra\orquestra.py" iniciar %*)
