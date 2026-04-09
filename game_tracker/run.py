"""
run.py
╔══════════════════════════════════════════════════════╗
║   GG TRACKER — Sistema de Partidas de Videojuego     ║
║   Caso de Estudio: Listas Doblemente Enlazadas       ║
║   Estructuras de Datos · Universidad Cooperativa     ║
╚══════════════════════════════════════════════════════╝

Docente : Jhonatan Andres Mideros Narvaez
Materia : Estructuras de Datos — Cuarto Semestre
Fecha   : Abril 09, 2026

INSTRUCCIONES:
  1. Abre una terminal en esta carpeta
  2. Ejecuta:  python run.py
  3. Abre en tu navegador:  http://127.0.0.1:5000
"""

import sys
import os

# Ensure the project root is on sys.path
sys.path.insert(0, os.path.dirname(__file__))

from app import create_app

if __name__ == "__main__":
    app = create_app()
    print("\n" + "═"*55)
    print("  🎮  GG TRACKER · Lista Doblemente Enlazada")
    print("  🐍  Backend: Python + Flask")
    print("  🌐  Frontend: http://127.0.0.1:5000")
    print("  📚  Estructuras de Datos — Listas Dobles")
    print("═"*55 + "\n")
    app.run(debug=True, host="127.0.0.1", port=5000)
