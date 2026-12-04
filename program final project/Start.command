#!/bin/bash

# Stop the script if setup or installation fails.
set -e

# Go to the folder containing this script so Python can find main_2.py.
cd "$(dirname "$0")"

# Use the default Python 3 interpreter.
python_bin=python3

# If Python cannot import CustomTkinter, use a local virtual environment.
if ! python3 -c 'import customtkinter' 2>/dev/null; then
    # Set up the project's virtual environment and select its Python interpreter.
    python3 -m venv .venv
    python_bin=.venv/bin/python

    # Install CustomTkinter only if the virtual environment cannot import it.
    "$python_bin" -c 'import customtkinter' 2>/dev/null || "$python_bin" -m pip install customtkinter
fi

# Launch the tarot app.
exec "$python_bin" main_2.py
