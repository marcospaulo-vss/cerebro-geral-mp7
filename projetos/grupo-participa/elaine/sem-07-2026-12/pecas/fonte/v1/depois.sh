#!/bin/zsh
# Depois do envio do vídeo 1: números na planilha e CSV de quem recebeu (19h15 e 19h45).
cd /Users/admcsm/orca/cerebro-geral-mp7
T="Vídeo 1 · Quando um dos pais falta, o que acontece com a conta no banco e com os imóveis?"
for alvo in "19:15" "19:45"; do
  while [[ "$(date +%H:%M)" < "$alvo" ]]; do sleep 30; done
  python3 -I projetos/grupo-participa/elaine/sem-07-2026-12/pecas/fonte/recebidos.py api-18 "$T" --planilha
  python3 -I projetos/grupo-participa/elaine/sem-07-2026-12/pecas/fonte/recebidos.py email-20 "$T" --planilha --campanha 4011
done
