---
tipo: spec
atualizado: 2026-12-15
status: em construção (ok do Marcos Paulo em 15/12; etapa A e C feitas em cima do vigia)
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

## Andamento (15/12, 2ª parte): construir em cima do vigia, não ao lado

Ao começar a etapa A, achei que metade do back-end já existe e roda no n8n: o **vigia de envios** ([[automacao/vigia-envios/README]]). Ele já lê a planilha de cada projeto, confere cada envio na ferramenta e grava status, números e custo de volta. Criar `livro_projetos`/`livro_pecas` ao lado duplicaria o vigia. Então:

| Peça do desenho | Onde ficou |
|---|---|
| 1 Cadastro de projetos | `automacao/vigia-envios/projetos.json` (já usado pelo vigia; ganhou o campo `tag`) |
| 2 Livro de peças | A própria planilha de mensageria (aba API, GRUPO, E-MAIL), uma linha por peça |
| 3 Coletores | Vigia (SendFlow, AC, Infobip, Switchy), a cada 5 min |
| **O buraco que faltava** | O vigia só confere a linha que tem **ID NA FERRAMENTA**, e esse id era colado à mão. Em 15/12: HT34 com 18 linhas ENVIADO/AGENDADO sem id; Seminário com 234 no GRUPO |
| Fecha o buraco | **`[vigia] casar peças com envios`** (n8n KZmvR5MTLE5TmDTT, a cada 15 min, código em `automacao/vigia-envios/casar/`): acha a ação do SendFlow ou a campanha do AC de cada peça e grava o id sozinho |

Como casa (só preenche célula vazia, nunca troca o que alguém escreveu):
- **Grupo:** ação do SendFlow até 15 min do horário da linha **e** com o link da linha (slug do Switchy) ou o começo do texto da mensagem. Teste no Contingência nunca casa. Várias ações (grupos atuais + antigos) entram juntas, separadas por vírgula.
- **E-mail:** campanha do AC com a tag do evento no nome e o código da peça (`ID DA PEÇA`, ex.: E057) no nome; sem código, só se houver uma única campanha da tag a até 15 min.
- **API:** fica com o script de envio, que já grava o bulkId (a Infobip não deixa achar envio por horário sem ler o log inteiro).

Primeira rodada (15/12 ~11h30): 7 peças do Seminário (GRUPO 309 a 316, 11/12) ganharam o id; testado à parte com o HT34 (GRUPO 220, 221, 222, 224, conferidas uma a uma: mesmo texto, mesmo horário). Consultas ao SendFlow: 1 de contas + 2 contas por rodada (12/h), somadas às 72/h do vigia ficam abaixo de 120/h.

### A regra do nome, para a equipe (aprovada em 15/12)

Todo envio leva o código da peça (a coluna `ID DA PEÇA` da planilha) no nome, na ferramenta:
- **AC:** `[<tag>] E-MAIL · <código> · <assunto curto>` (ex.: `[sem-07-2026-12] E-MAIL · E057 · DIA 5`). É assim que o casamento acha a campanha.
- **Infobip:** bulkId = código da peça.
- **SendFlow:** o link da peça na mensagem (cada peça tem o seu link curto, [[links-camuflados-por-canal]]). Sem link, o texto da planilha tem de ser o texto enviado.
- **Switchy:** um slug por peça e canal.

### O que falta

- Seminário: abas API e E-MAIL sem a coluna ID NA FERRAMENTA e fora do vigia (o painel do seminário cuida delas). Encerra hoje; não vale migrar.
- Congresso THB (15 a 17/01): entrar em `projetos.json` quando a planilha de mensageria dele existir. Webinário de 15/12 já está dentro da planilha do HT34.
- Etapa D (alarme de peça AGENDADA com hora passada e sem envio) e F (tela lendo o mesmo cadastro) seguem.
- Cabeçalhos das seções 2 e 3 do GRUPO do HT34 (linhas 46 e 56) não têm os títulos STATUS e ID NA FERRAMENTA; os dados estão alinhados ao cabeçalho da linha 6, que é o que o vigia e o casamento usam. Só cosmético.

## Como funciona a partir de 15/12 (HT34 no modelo)

A planilha de mensageria é o sistema: uma linha por peça. O que roda sozinho:

| O quê | Quando | Onde |
|---|---|---|
| Casar a linha com o envio na ferramenta (grava ID NA FERRAMENTA) | a cada 15 min | n8n `[vigia] casar peças com envios` |
| Conferir cada envio com ID: status, enviados, entregues, custo; sinal verde/vermelho na aba VIGIA | a cada 5 min | n8n vigia |
| PAINEL do evento (canais, custo, ativação, próximos disparos) | na hora (fórmula) | aba PAINEL |
| Doc no Drive de toda peça ENVIADA ou AGENDADA sem doc, link "abrir copy" na COPY | a cada 5 min (até 4 docs por rodada) | n8n vigia, função `docsDoProjeto` (projeto com `docs_pasta` no `vigia-envios/projetos.json`). Desde 15/12 não depende do Mac; o launchd antigo foi desligado e o `docs_das_pecas.py` ficou só para uso manual |
| Alarme de atraso: linha AGENDADO/PROGRAMADO que passou 30 min da hora sem envio na ferramenta (ou com ação que não rodou) | a cada 5 min, janela de 30 min a 6 h | n8n vigia: linha ATRASADO na aba VIGIA e aviso no WhatsApp de teste (1203), uma vez por peça |

O que continua na mão (na sessão, nunca sem ordem): criar a linha da peça e agendar na ferramenta. Regra do nome acima.
Limite: o doc de uma peça AGENDADA é feito com o texto da planilha naquela hora; se a copy mudar depois, atualizar o doc (não cria outro).
