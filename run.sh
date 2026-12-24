#!/bin/bash
set -e

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

PYTHON_BIN=""
for candidate in python3 python3.15 python3.14 python3.13 python3.12 python3.11; do
    candidate_path="$(command -v "$candidate" 2>/dev/null || true)"
    if [ -n "$candidate_path" ] && "$candidate_path" -c 'import tkinter' >/dev/null 2>&1; then
        PYTHON_BIN="$candidate_path"
        break
    fi
done

if [ -z "$PYTHON_BIN" ]; then
    echo "Error: Python with Tkinter was not found."
    echo "Install Tkinter for your Homebrew Python, for example:"
    echo "  brew install python-tk@3.15"
    exit 1
fi

PYTHON_VERSION="$("$PYTHON_BIN" -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')"
VENV_DIR="$SCRIPT_DIR/.venv-tk-$PYTHON_VERSION"

if [ ! -x "$VENV_DIR/bin/python" ] || ! "$VENV_DIR/bin/python" -c 'import tkinter' >/dev/null 2>&1; then
    echo "Creating Python $PYTHON_VERSION virtual environment with Tkinter..."
    "$PYTHON_BIN" -m venv "$VENV_DIR"
fi

echo "Checking dependencies..."
"$VENV_DIR/bin/python" -m pip install -q -r requirements.txt

echo "🎲 Launching Bottle Game..."
"$VENV_DIR/bin/python" butelka.py
