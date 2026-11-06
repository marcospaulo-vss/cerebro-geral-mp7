---
tipo: plano
atualizado: 2026-10-28
status: para revisão e aprovação
---

# Régua de mensageria dos CPLs 1, 2 e 3

> **Histórico da versão de 26/10. Versão atual (05/11): [[projetos/grupo-participa/elaine/pb-2026-11/planos/regua-completa|planos/regua-completa]], refeita com emoção e uma ação no final de cada peça, com 15 e-mails, tudo em revisão.**

> **28/10: a régua completa (contagem, ponte, CPLs, replay, treplay, carrinho e fechamento) está em [[projetos/grupo-participa/elaine/pb-2026-11/planos/regua-completa|planos/regua-completa]]**, gerada por `pecas/fonte/gera-regua-completa.py`, com os temas oficiais do roteiro (título da Transmissão 2: "Como evitar o inventário e proteger o seu patrimônio?") e a voz do conjunto. No Drive: pasta `MENSAGERIA COMPLETA · versão atual (28-10)` dentro da pasta da régua, e o doc `00 · RÉGUA COMPLETA`. As pastas 01 a 04 de fora são a versão de 26/10. Este arquivo fica como histórico da versão de 26/10.

Voltar: [[projetos/grupo-participa/elaine/pb-2026-11/README|Patrimônio Brasil]]. Continua a régua do [[projetos/grupo-participa/elaine/pb-2026-11/aquecimento/README|aquecimento]]. Os CPLs 4 e 5 (replay de 12/11 e treplay de 13/11) e o fechamento ficam para depois (pedido do Marcos Paulo em 26/10). Fonte das datas e da oferta: gp-operacoes, `projetos/2026-11-seminario-conjunto/concepcao.md`, seções 1, 3, 6, 13 e 14.

## No Drive (para revisão)

| O quê | Link |
|---|---|
| Pasta da régua (dentro de 01.4 - DISPAROS) | https://drive.google.com/drive/folders/15LqpXTirD28921vzrYesiUtnC1qa2oLi |
| Planilha mestra (status, links dos docs, métricas, custo) | https://docs.google.com/spreadsheets/d/116tJzjJpd5wB_q6VLWYk8nPqOMEKymUDD5AOcfzbSuU/edit |
| Versão com abas (LEIA-ME, RÉGUA, API, E-MAIL, GRUPO, MÉTRICAS, CUSTO) | `~/Downloads/pb-2026-11-regua-mensageria.xlsx` (gerada por `pecas/fonte/gera-planilha-regua.py`) |

Cada documento traz a ficha da peça, a **prévia** de como o lead recebe (balão do WhatsApp da API, mensagem no grupo, descrição do grupo ou e-mail aberto, com a arte), o link da arte em 1080 × 1350 e a copy. A planilha tem as colunas Prévia, Arte e uma miniatura (`=IMAGE`). Artes e prévias ficam no gist `e09793edc0d59dcf45f504d949a8b8b7` (`pb_cpl<n>_<momento>.jpg`, `previa_<código>.jpg`). Geradores: `gera-arte-live-dia.js` (artes, agora também `cpl1` a `cpl3`), `monta-previas.py` + `gera-previa.js` + `corta-previa.py` (prévias) e `gera-doc-html.py` (documentos).

Pastas: `01 · Aquecimento`, `02 · CPL 1 · seg 09-11`, `03 · CPL 2 · ter 10-11`, `04 · CPL 3 · qua 11-11 · abertura do carrinho`. Cada uma com `API`, `E-mail` e `Grupo`, um Google Doc por copy. Ids dos docs: `cpl/drive-ids.tsv`. As copies também ficam aqui em `cpl/cpl-<n>/<canal>/`, geradas por `pecas/fonte/gera-regua-completa.py` (antes `gera-regua-cpl.py`).

## Os três dias

| CPL | Data | Tema |
|---|---|---|
| 1 | seg 09/11, 19h30 | Será que a sua família precisa de estruturação patrimonial? |
| 2 | ter 10/11, 19h30 | Como evitar o inventário e proteger o que a sua família construiu [título exato a conferir na planilha de roteiro, aba CPL 2]. Calculadora O Número liberada na transmissão |
| 3 | qua 11/11, 19h30 | A ferramenta que protege o seu patrimônio de vez. Abre o carrinho (Sessão de Viabilidade, condição só do dia 11) |

## Régua de cada dia

| Hora | API (Infobip 2976) | E-mail (AC) | Grupo (Sendflow, o Marcos Paulo posta) |
|---|---|---|---|
| 07h | | | 00 · nome e descrição do grupo |
| 08h | | 01 · é hoje (3 versões: no grupo → transmissão, fora MQL → grupo MQL, fora GERAL → grupo GERAL) | |
| 08h30 | 01 · é hoje (no grupo → transmissão) · 01G · é hoje (fora → grupo do seu público) | | |
| 09h | | | 01 · é hoje |
| 14h | 02 · o que vamos tratar hoje (todos → transmissão) | | 02 · vídeo do dia + link |
| 17h | | | 03 · prepare-se para a transmissão |
| 18h30 | 03 · falta 1 hora | 02 · falta 1 hora | 04 · falta 1 hora |
| 19h30 | 04 · começou, ao vivo | 03 · ao vivo | 05 · estamos ao vivo |
| 20h15 | 05 · transmissão em andamento, ainda dá tempo | | |
| 21h45 | | 04 · amanhã tem mais (CPL 3: carrinho aberto) | 06 · amanhã (CPL 3: carrinho aberto) |

Regra de público: no primeiro toque do dia, quem está fora do grupo recebe o link do grupo do seu público. Das 14h em diante, todos recebem o link da transmissão, porque no dia o objetivo é assistir. A oferta não vai por API, para não virar Marketing (~R$ 0,35 por envio).

## Templates a criar no 2976 (Utilidade, com imagem e botão Sair)

| Template | Variáveis | Botão |
|---|---|---|
| `pb_2026_11_cpl_hoje` | {{1}} nome · {{2}} dia · {{3}} transmissão · {{4}} tema | link da transmissão (base fixa: depende do link da transmissão) |
| `pb_2026_11_cpl_grupo` | {{1}} nome · {{2}} dia · {{3}} transmissão | `https://sndflw.com/i/{{1}}` |
| `pb_2026_11_cpl_tema` | {{1}} nome · {{2}} o que vamos tratar | link da transmissão |
| `pb_2026_11_cpl_1hora` | {{1}} nome · {{2}} transmissão · {{3}} tema | link da transmissão |
| `pb_2026_11_cpl_aovivo` | {{1}} nome · {{2}} transmissão · {{3}} tema | link da transmissão |
| `pb_2026_11_cpl_andamento` | {{1}} nome · {{2}} frase do dia | link da transmissão |

A base fixa da URL do botão entra no template na hora de submeter: se a transmissão for no YouTube, fica `https://www.youtube.com/watch?v={{1}}`, como no `aq_live`. Por isso o link da transmissão precisa sair antes da submissão.

## Custo (15 mil leads, ~90% com telefone válido, R$ 0,07)

| Versão | API por CPL | Envios nos 3 dias | Custo |
|---|---|---|---|
| Máxima (a régua acima) | 5 | ~202 mil | ~R$ 14.175 |
| Intermediária | 3 (é hoje, falta 1 hora, ao vivo) | ~122 mil | ~R$ 8.505 |
| Econômica | 2 (é hoje, ao vivo); o resto só por grupo e e-mail | ~81 mil | ~R$ 5.670 |

O PB não tem o teto de R$ 2.500 a R$ 3.000 (é dos ATMs): o orçamento é o que o Arthur aprovar. A aba CUSTO da planilha recalcula ao mudar os toques por dia.

## Falta para subir

1. Resolvido em 06/11: YouTube XpetEf8XO6k, M0UcF-x3Oy4 e qGWg8Djk2w4, um link rastreado por peça em `links-cpl.tsv` (`pecas/fonte/links-cpl.py`). Regerar a régua traz os placeholders de volta: rodar `--arquivos` em seguida.
2. `[LINK_CHECKOUT]`, valor da Sessão de Viabilidade no dia 11/11, pagamento e redação do bônus dos 50 primeiros (a palavra "manutenção" está em discussão).
3. Título exato do CPL 2.
4. Vídeo do dia para o grupo (as artes dos CPLs já estão prontas).
5. Revisão da Ana Vieira (marca) e aprovação do Marcos Paulo, peça por peça, na coluna Status da planilha.
6. Escolher a versão de custo.
