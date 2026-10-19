---
tipo: regra
dominio: mensageria
dono: Marcos Paulo
status: rascunho
atualizado: 2026-10-19
---

# Telefone brasileiro e montagem do público

Volta para [[mensageria/CONTEXT]]. Lista de contatos nunca fica nesta pasta: ela mora no CRM. As quatro supressões obrigatórias do disparo do Comercial moram no playbook do Comercial, e não são copiadas aqui.

**Origem:** Livro de Mensageria do repositório `jotacraq/segundo-cerebro-ias`, seção 1 (lido em 19/10/2026). Regras do time do João Pedro, com a prova de cada uma.

## Telefone BR (as 5 regras)

| Regra | Prova |
|---|---|
| **Só celular:** 55 + DDD + 9 + 8 dígitos (13 dígitos). Sai o de 12 dígitos e o de 13 cujo 5º dígito não é 9 | Unnichat aceitou 611 de 615 |
| **DDI 55 é obrigatório** (E.164). Número "inválido" pode ser só a falta do 55 | 773 inválidos eram só falta do DDI |
| **Conferir o 55 duplicado:** ele come o 9 do celular | 140 de 796 leads numa base; um export corrompeu 1.363 números |
| **A faixa 9[0-5] é válida.** Descartar por faixa joga fora base boa. A Infobip reprova pela faixa da Anatel, não pelo formato | — |
| **Telefone não é chave única.** Dedupe por e-mail. Telefone de escritório compartilhado fica, marcado | 120 números em 2 ou mais contas |

Base tratada com essas regras: 22.476 de 23.021 aproveitados.
Para cruzar listas, a pessoa é **DDD + 8 últimos dígitos** (o 9 e o 55 divergem entre plataformas). ⚖️ Outra regra do mesmo time diz que "match só por telefone não conta". Em aberto: definir a chave antes do primeiro cruzamento.

## De onde sai a base

- Do **banco ou do export da plataforma**, nunca da planilha operacional. Uma coluna "cega" inflou uma lista em 5.661 nomes. ❌
- Para grupos, limpar pelo **export direto do SendFlow**, nunca pelo kanban. ✅
- Duas fontes com perda: a verdade é a **união**, não a substituição. ❌
- Ter a lista de exclusão **pronta antes** da campanha. Na renovação de 2025 quem já tinha renovado recebeu e reclamou. ❌

## Limpeza antes de cada disparo

Quem já está ou esteve no grupo da ação, quem clicou em **Sair**, quem **já recebeu este disparo** e quem está na **blocklist** da Infobip. Se a exportação do grupo falhar, o disparo **para**. Melhor atrasar do que repetir. Detalhe do fluxo: [[mensageria/fluxo-de-disparo]].

## Opt-out

- A automação Sair já existe no Unnichat (tag de bloqueio). Não duplicar. Todo fluxo filtra quem tem a tag.
- A blocklist da Infobip **respeita opt-out anterior**: contar os bloqueados como perda esperada (49 de 698 num disparo).
- Não testar o botão Sair no número de teste.

## Importação no Unnichat

Lotes de até 3.200 contatos, uma tag por lote. Mapear Telefone para "Número de telefone", e não para o campo personalizado "Phone".

## Dado pessoal

CSVs e planilhas com CPF, e-mail e telefone ficam **fora do repositório**. No relatório, só agregados.
