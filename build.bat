@echo off
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m PyInstaller --noconfirm --clean --onefile --windowed --name MinikHamster main.py
echo.
echo EXE dosyasi dist\MinikHamster.exe konumunda.
pause
