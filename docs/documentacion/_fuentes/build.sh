#!/usr/bin/env bash
# Regenera toda la documentación: diagramas (graphviz) → HTML (python) → PDF (Chromium/Playwright).
# Requisitos: graphviz, python3, node con playwright, fuentes Poppins, Roboto y Carlito instaladas.
set -euo pipefail
cd "$(dirname "$0")"
for f in diagramas/*.dot; do n=$(basename "$f" .dot); dot -Tsvg "$f" -o "../diagramas/$n.svg"; dot -Tpng -Gdpi=170 "$f" -o "../diagramas/$n.png"; done
for f in doc_*.py; do python3 "$f"; done
node render.js            # incluye la captura diagramas/gantt.png
node render.js Propuesta  # se vuelve a generar para incluir el Gantt actualizado
