@echo off
cd /d "%~dp0"
python --version
if errorlevel 1 (
 echo Python install nahi hai. README.txt dekhein.
 pause
 exit /b
)
python -m pip install -r requirements.txt
python app.py
pause
