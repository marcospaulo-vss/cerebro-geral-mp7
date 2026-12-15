---
tipo: spec
atualizado: 2026-12-15
status: proposta (aguarda ok do Marcos Paulo)
---

# Back-end do sistema de mensageria: tudo automático

Pedido de 15/12/2026: "quero entender o que preciso ter no back-end para que tudo que aparece no sistema esteja correto, e deixar de atualizar à mão; primeiro o back, depois o front". Continua o desenho do livro de disparos ([[livro/README]]) e a revisão de 08/12 ([[plano-melhorias]]).

## O problema hoje

- O painel lê a **planilha**. Se a linha não foi preenchida (ou foi preenchida errada), o disparo não aparece. Em 08/12 havia 46 disparos sem linha.
- O registro de um envio é feito à mão em 5 lugares: planilha, NOTAS, notas.md, Drive e painel.
- Cada projeto novo exige copiar e trocar IDs em vários arquivos.

## A ideia central

**O nome é o cadastro.** Toda peça nasce com um código (`<tag>` + `api-NN`, `email-NN`, `grupo-NN`) e esse código vai no nome da campanha do AC, no `callbackData`/`bulkId` da Infobip, no nome da ação do SendFlow e no slug do Switchy. Os coletores do n8n leem as ferramentas a cada poucos minutos, acham tudo que tem o código e gravam no livro sozinhos. Ninguém precisa avisar o sistema que um disparo saiu: ele vê na fonte.

## As 6 peças do back-end

| # | Peça | O que é | Situação |
|---|---|---|---|
| 1 | **Cadastro de projetos** (`projetos`) | Uma linha por evento: tag, datas, professor, planilha de leads, listas do AC, número da Infobip, campanha do SendFlow, links das lives, verba, metas | Hoje espalhado em `sobe_painel.py`, `PJS` e README. Vira tabela |
| 2 | **Livro de peças** (`livro_pecas`) | Uma linha por peça: código, projeto, canal, dia e hora, público, copy (Drive), arte, link, status | A criar. Fonte da tela. A planilha vira espelho gravado pelo n8n |
| 3 | **Coletores por ferramenta** | Infobip (webhook de entregas, já somado por código), AC (campanhas e automações pelo código no nome), SendFlow (ações pelo nome, 1 consulta a cada 3 min), Switchy (cliques por slug), Unnichat (broadcasts) | Infobip feito (`livro_entregas`). AC e SendFlow existem só no painel do Seminário: viram genéricos por projeto |
| 4 | **Coletor de leads** | Lê a planilha de inscritos de cada projeto e grava só contagens (por hora, origem) e o resumo do número | Existe no Seminário; vira genérico |
| 5 | **Conferência e alarme** | A cada 5 min: peça AGENDADA com hora passada sem envio na fonte = atrasada; template virou Marketing; entrega caiu; saldo baixo; coleta parada. WhatsApp só no urgente | Vigia e Error Workflow existem; ligar ao livro |
| 6 | **Espelhos** | n8n grava na planilha de mensageria (status, hora real, números, custo), na aba NOTAS e no histórico; backup de hora em hora | Backup feito; espelho a criar |

## O fluxo de uma peça, depois

1. **Planejar:** a peça entra no livro com status PROGRAMADO (pelo painel ou pela planilha, uma vez só).
2. **Agendar/enviar:** o script ou a ferramenta usa o código no nome. O coletor vê e muda para AGENDADO ou ENVIADO, com hora real.
3. **Métricas:** entregues, lidos, aberturas, cliques e custo chegam pelo código, sozinhos.
4. **Se não saiu:** a conferência marca NÃO ENVIADO ou ATRASADO e avisa.
5. **Planilha, NOTAS e painel** se atualizam a partir do livro.

O que continua manual: decidir a peça, aprovar a copy e dar a ordem de envio.

## Ordem de construção (sem mexer no que está no ar)

| Etapa | Entrega | Aceite |
|---|---|---|
| A | Cadastro de projetos com os projetos ativos (HT34, ALP, Seminário, Congresso THB) | Cada projeto com todos os IDs preenchidos |
| B | Livro de peças + carga das planilhas atuais | Toda linha das planilhas aparece uma vez no livro |
| C | Coletores AC e SendFlow genéricos (por tag + código) | Campanha criada com o código aparece no livro em até 5 min, sem ninguém registrar |
| D | Conferência + espelho na planilha | Disparo que falha fica vermelho e a planilha se preenche sozinha |
| E | Faixas de e-mail (em stand-by: [[mensageria/entregabilidade-email]]) | Números por faixa no livro |
| F | Front: a tela lê só o livro | A tela não lê mais a planilha |

Regra: tudo novo com prefixo `livro_`/`[LIVRO]`, separado do painel atual, até a etapa F.
