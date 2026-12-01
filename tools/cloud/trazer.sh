#!/usr/bin/env bash
# No notebook: traz da VM o pacote completo mais novo de um perfil e o abre no repositório, para nada se perder.
#
#   tools/cloud/trazer.sh usuario@vm [perfil]        (perfil padrão: demo)
#
# 1. Na VM, acha o pacote mais novo em ~/model_gate_data/pacotes/testes_<perfil>_*.tar.gz (o completo, que o
#    campanha_gpu.sh grava no fim da rodada; sem ele, gera agora com make testes-pacote).
# 2. Copia o pacote e o .sha256 para $MODEL_GATE_DATA/pacotes/ daqui e confere o SHA-256.
# 3. todos.py importar: abre em resultados_nuvem/<pacote>/ e junta o histórico ao DSN2027/testes/.
# Depois: git add resultados_nuvem/<pacote> DSN2027/testes && git commit.
#
# O pacote leva tudo da campanha (textos gerados, respostas, referências, derivados, acompanhamento, ficha
# da máquina, log do serviço). Só arquivos > 50 MB ficam na VM, listados com o SHA-256 em fora_do_pacote.json.
set -euo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
HOST="${1:?uso: tools/cloud/trazer.sh usuario@vm [perfil]}"
PERFIL="${2:-demo}"
DATA="${MODEL_GATE_DATA:-$HOME/model_gate_data}"
case "$PERFIL" in mini|demo|ensaio|piloto|nuvem) ;; *) echo "perfil desconhecido: $PERFIL" >&2; exit 2 ;; esac

ultimo() { ssh "$HOST" "ls -1t model_gate_data/pacotes/testes_${PERFIL}_*.tar.gz 2>/dev/null | grep -v _leve | head -1" || true; }
pkg=$(ultimo)
if [ -z "$pkg" ]; then
  echo "nenhum pacote do perfil $PERFIL na VM; gerando agora"
  ssh "$HOST" "cd dnat-identity-validator && make testes-pacote PERFIL=$PERFIL"
  pkg=$(ultimo)
  [ -n "$pkg" ] || { echo "a VM não gerou o pacote" >&2; exit 1; }
fi
mkdir -p "$DATA/pacotes"
nome=$(basename "$pkg")
echo "trazendo $nome"
scp -q "$HOST:$pkg" "$HOST:$pkg.sha256" "$DATA/pacotes/"
(cd "$DATA/pacotes" && sha256sum -c "$nome.sha256")
python3 -I "$REPO/tools/testes/todos.py" importar "$DATA/pacotes/$nome"
