#!/bin/bash
# Testa o ditado inteiro sem tocar no que está aberto. Sai com 1 se algo quebrou.
#   teste/rodar.sh                 dicionário, módulos e ditado simulado (poucos segundos)
#   teste/rodar.sh --precisao      mais as gravações de ~/Documents/ditado-testes; falha acima do teto (--teto N)
#   teste/rodar.sh --pasta CAMINHO testa uma cópia, antes de colocar no ar
#   teste/rodar.sh --detalhe       lista todos os casos, não só os que falharam
[[ "$1" == -h || "$1" == --help ]] && { sed -n '2,6s/^# //p' "$0"; exit; }
exec python3 -B "$(dirname "$0")/rodar.py" "$@"
