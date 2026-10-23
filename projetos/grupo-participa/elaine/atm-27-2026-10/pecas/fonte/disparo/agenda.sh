#!/bin/zsh -i
# uso: agenda.sh HH:MM(teste) HH:MM(envio) template imagem bulkId
cd "${0:A:h}"
ate(){ while [ "$(date +%H:%M)" != "$1" ]; do sleep 20; done; }
ate $1; python3 -I envia.py $3 $4 $5 teste
ate $2; python3 -I lista.py $PWD/lista_$5.txt && python3 -I envia.py $3 $4 $5 $PWD/lista_$5.txt
