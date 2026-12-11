@echo off
cd /d "%~dp0"
echo Iniciando o servidor Django em http://127.0.0.1:8000/ ...
echo Pressione Ctrl+C nesta janela para encerrar.
.\venv\Scripts\python.exe manage.py runserver
pause
