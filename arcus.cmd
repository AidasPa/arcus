@echo off
if exist "%~dp0.venv\Scripts\python.exe" (
  "%~dp0.venv\Scripts\python.exe" "%~dp0arcus.py" %*
) else (
  python "%~dp0arcus.py" %*
)
exit /b %errorlevel%
