@echo off
title ResumeIQ - AI Resume Analyzer
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    echo Creating project virtual environment...
    py -m venv .venv
)
call ".venv\Scripts\activate.bat"
echo Installing or checking required packages...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
echo Starting ResumeIQ...
python -m streamlit run app.py
pause
