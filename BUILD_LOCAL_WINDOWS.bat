@echo off
chcp 65001 >nul
echo === Universel Image Converted - Python Flet Android Build ===
pip install -r requirements.txt
flet build apk --org com.pct --project uic --product "Universel Image Converted" --build-version 1.0.0
pause
