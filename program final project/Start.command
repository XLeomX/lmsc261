#!/bin/bash
set -e
cd "$(dirname "$0")"
python_bin=python3
if ! python3 -c 'import customtkinter' 2>/dev/null; then
    python3 -m venv .venv
    python_bin=.venv/bin/python
    "$python_bin" -c 'import customtkinter' 2>/dev/null || "$python_bin" -m pip install customtkinter
fi
exec "$python_bin" main.py
