#!/bin/zsh
# Depois da recuperação por etapa (30/11): números na planilha (aba API, linhas pelo ID A063 a A065) e CSV de quem recebeu, às 18h15, 19h00 e 21h00.
cd /Users/admcsm/orca/cerebro-geral-mp7
F=projetos/grupo-participa/elaine/sem-07-2026-12/pecas/fonte
for alvo in "18:15" "19:00" "21:00"; do
  while [[ "$(date +%H:%M)" < "$alvo" ]]; do sleep 30; done
  echo "--- $alvo"
  for c in api-56 api-57 api-58; do [[ -e ~/.local/share/sem-07/sem-07-2026-12-$c.enviado ]] && python3 -I $F/recebidos.py $c "Recuperação por etapa" --planilha 2>&1 | tail -2; done
done
