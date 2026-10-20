#!/bin/bash
# Painel ao vivo do Maestro: redesenha o quadro a cada 1 s. Nao gasta token.
D="$(cd "$(dirname "$0")" && pwd)"; F="$D/quadro.json"
trap 'printf "\033[?25h"; exit 0' INT TERM; printf '\033[?25l'
while true; do
  out=$(jq -r --argjson now "$(date +%s)" '
    def c(n): "\u001b[" + n + "m"; def r: c("0");
    def barra(f; t): (if t==0 then 0 else (f*20/t|floor) end) as $n | c("92") + ([range(0;$n)]|map("█")|join("")) + c("90") + ([range(0;20-$n)]|map("░")|join("")) + r;
    def idade(t): ($now-t) as $s | if $s<60 then "\($s)s" elif $s<3600 then "\($s/60|floor)m" else "\($s/3600|floor)h" end;
    def lista(st; icone; cor; rot):
      (.tarefas | map(select(.status==st))) as $l
      | if ($l|length)>0 then "", (c(cor)+c("1")+icone+" "+rot+" ("+($l|length|tostring)+")"+r),
          ($l[] | "  " + c(cor) + "#\(.id)" + r + " " + c("1") + .agente + r + "  " + .titulo + c("90") + "  há " + idade(.atualizado) + r
                  + (if .resultado!="" then "\n     " + c("90") + "↳ " + .resultado + r else "" end)) else empty end;
    (.tarefas|length) as $t | ([.tarefas[]|select(.status=="concluido")]|length) as $ok |
    (c("1;96")+"MAESTRO"+r+c("90")+"  quadro de tarefas"+r),
    (barra($ok;$t) + " " + c("1") + "\($ok)/\($t)" + r + " concluídas"),
    lista("fazendo";"▶";"96";"FAZENDO"),
    lista("aguardando";"⏸";"93";"AGUARDANDO SEU OK"),
    lista("pendente";"○";"90";"PENDENTE"),
    lista("falhou";"✖";"91";"FALHOU"),
    lista("concluido";"✔";"92";"CONCLUÍDO"),
    (if $t==0 then "\n"+c("90")+"nenhuma tarefa ainda"+r else empty end)
  ' "$F" 2>/dev/null)
  printf '\033[H\033[2J%s\n\n\033[90matualizado %s · Ctrl+C para sair\033[0m\n' "$out" "$(date +%H:%M:%S)"
  sleep 1
done
