---
tipo: notas
atualizado: 2026-10-22
---

# Notas · Patrimônio Brasil (número da Dra. Elaine)

Voltar: [[projetos/grupo-participa/elaine/pb-2026-11/README|Patrimônio Brasil]].

## 22/10/2026

| Hora | Frente | O quê | Status | Importância |
|---|---|---|---|---|
| 15h | Chat | Levantamento do projeto no gp-operacoes (`2026-11-seminario-conjunto`): fases, métricas e pendências | FEITO | ALTA |
| 16h | API | Arte `pb_rec_grupo_mql` na identidade da página do PB, com a Dra. Elaine (98% concluída + entre no grupo VIP) | FEITO | ALTA |
| 16h | API | Templates `pb_2026_11_rec_grupo_mql_u1` e `_u2` submetidos como Utilidade no 2976 (botões Entrar no grupo + Parar mensagens) | FEITO: os dois APPROVED/UTILITY | ALTA |
| 16h | API | Infobip: tag `[pb-2026-11] REC GRUPO MQL` aplicada aos 763 celulares (a Infobip mostra 705 pessoas, porque alguns telefones já estavam juntos no mesmo cadastro) | FEITO | ALTA |
| 16h | API | Teste do `u1` enviado para o 1203 (aceito pela Infobip) | FEITO | ALTA |
| 16h07 | API | **Disparo da recuperação de grupo** (`u1`, bulkId `pb-2026-11-rec-grupo-mql`) para a base toda, com ok do Marcos Paulo: 844 (763 que nunca entraram + 81 que saíram). 844 aceitos; às 16h10 havia 675 entregues, 64 pendentes, 99 não entregáveis e 6 na blocklist. **Custo R$ 59,12** pelo saldo da Infobip. Registro em [[projetos/grupo-participa/elaine/pb-2026-11/controle/api\|controle/api]] | FEITO | ALTA |
| 16h10 | API | Medir a entrada no grupo VIP pelo Sendflow e conferir quem tocou em Parar mensagens | PENDENTE | ALTA |
| 16h | API | 259 telefones fora do padrão (a maioria começa com 55 55, DDI duplicado) ficaram de fora: avisar o Victor Hugo | PENDENTE | MÉDIA |
