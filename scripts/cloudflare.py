"""Comando de build do projeto Pages conectado ao GitHub."""

import os

from app.build import build
from app.content import ROOT

if __name__ == "__main__":
    production = os.getenv("CF_PAGES_BRANCH") == "main"
    build(ROOT / "dist", production=production)
