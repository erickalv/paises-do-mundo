#!/bin/bash
# zonas -> formas -> emenda -> arquivo do mapa e provas (GUARDADO=1 aproveita a divisão já feita)
cd "$(dirname "$0")"; python3 roda.py > r2.txt 2>&1 && python3 emenda57.py && ./indigenas.sh && ./faz.sh
