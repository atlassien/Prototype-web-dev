# Tiny Desktop Browser

A small desktop browser prototype built with Python, PyQt5, and QtWebEngine.
It demonstrates navigation controls, an address bar, and a few bookmarks.

## Run locally on Windows

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    python app.py

QtWebEngine may download a large dependency and can require a desktop session.

Run the URL helper tests with:

    python -m pytest

## Project structure

- app.py contains the Qt window and browser controls.
- url_utils.py normalizes user-entered addresses.
- tests/ covers URL validation without starting a GUI.

This is an educational browser shell. It does not implement a security model,
content filtering system, password manager, or privacy guarantees.
