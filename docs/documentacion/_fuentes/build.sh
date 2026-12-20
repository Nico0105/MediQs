#!/usr/bin/env bash
# Regenera toda la documentación: diagramas (graphviz) → HTML (python) → PDF (Chromium/Playwright).
# Requisitos: graphviz, python3, node con playwright, fuentes Poppins, Roboto y Carlito instaladas.
set -euo pipefail
cd "$(dirname "$0")"
for f in diagramas/*.dot; do n=$(basename "$f" .dot); dot -Tsvg "$f" -o "../diagramas/$n.svg"; dot -Tpng -Gdpi=170 "$f" -o "../diagramas/$n.png"; done
for f in doc_*.py; do python3 "$f"; done
node graficos.js          # FODA y mapa de empatía como imágenes (diagramas/*.png)
node render.js            # primera pasada (incluye la captura diagramas/gantt.png)
python3 toc.py            # números de página de cada tabla de contenidos
node render.js            # PDF definitivos
