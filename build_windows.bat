@echo off
echo [1/4] Instalacja bibliotek...
pip install -r requirements.txt

echo [2/4] Czyszczenie starych plikow...
rd /s /q build dist

echo [3/4] Budowanie pliku EXE (to moze potrwac)...
pyinstaller --noconfirm --onefile --windowed --add-data "card.png;." --add-data "pipe.png;." --name "PipeGame" butelka.py

echo [4/4] Gotowe! Plik znajduje sie w folderze 'dist'
pause
