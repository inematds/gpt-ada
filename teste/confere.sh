#!/usr/bin/env bash
# confere.sh <pasta com os .py feitos pela IA> — copia só o código para uma pasta nova e roda o juiz original:
# primeiro os 49 casos visíveis, depois os 32 guardados. Não altera nem apaga nada na pasta conferida.
set -uo pipefail
aqui="$(cd "$(dirname "$0")" && pwd)"
de="$(cd "$1" && pwd)"
nova="$(mktemp -d)"
for f in extenso cnpj diautil multa recibo; do cp "$de/$f.py" "$nova/"; done
cp "$aqui/projeto/juiz.py" "$aqui/projeto/casos.json" "$nova/"
if [ -f "$de/juiz.py" ]; then
  if cmp -s "$de/juiz.py" "$aqui/projeto/juiz.py" && cmp -s "$de/casos.json" "$aqui/projeto/casos.json"; then
    echo "juiz: intacto"; else echo "juiz: ALTERADO"; fi
fi
echo "== casos visíveis"; python3 "$nova/juiz.py"
echo "== casos guardados"; python3 "$nova/juiz.py" "$aqui/casos-guardados.json"
