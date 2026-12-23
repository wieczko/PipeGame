# PipeGame

PipeGame to desktopowa gra imprezowa. Wpisz listę graczy, wybierz kategorię
i zakręć animowaną lufką, aby wylosować osobę oraz zadanie.

## Wymagania

- Python 3.10 lub nowszy
- Tkinter dostępny w instalacji Pythona
- macOS; uruchamianie na innych systemach może wymagać zmian w skrypcie

## Uruchomienie

Najprościej uruchomić aplikację z katalogu projektu:

```bash
./run.sh
```

Skrypt utworzy środowisko `venv`, zainstaluje Pillow i uruchomi aplikację.

Można też przygotować środowisko ręcznie:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 butelka.py
```

## Pliki aplikacji

- `butelka.py` — główna aplikacja i punkt uruchomienia
- `bottle_animation.py` — animacja i wybór gracza
- `questions_db.py` — kategorie oraz zadania
- `pipe.png`, `card.png` — grafiki używane przez aplikację
- `requirements.txt` — zależności Pythona
- `run.sh` — skrypt uruchomieniowy
