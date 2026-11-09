#!/bin/bash
# Gatilho: depois de um comando de envio (API, e-mail), roda uma vez o atualizador da planilha do evento atual.
# O atualizador do evento fica em ~/.config/planilha/atualizador (uma linha: caminho do script; aceita o argumento "uma").
cmd=$(jq -r '.tool_input.command // ""')
echo "$cmd" | grep -Eq 'dispara[_a-z0-9]*\.py|agenda_[a-z0-9_]*\.sh|teste_seg\.py|cria_1819\.py|campaign_(status|create|send)' || exit 0
cfg="$HOME/.config/planilha/atualizador"
[ -f "$cfg" ] || exit 0
alvo=$(head -1 "$cfg")
[ -f "$alvo" ] || exit 0
nohup python3 -I "$alvo" uma >> "$HOME/.config/planilha/atualizador.log" 2>&1 &
echo '{"systemMessage":"Planilha: atualização disparada depois do envio."}'
