---
tipo: plano
dominio: mensageria
dono: Marcos Paulo
status: rascunho em execução
atualizado: 2026-10-19
fonte: gp-operacoes (projetos/2026-10-atm-marcio, 2026-09-imersao-holding-total, 2026-09-seminario-atm, playbook da Mensageria, marcas-e-publicos/holding-total-marcio.md), planilha "[THB ATIVOS] MENSAGERIA · LIVE SEGUNDA 19/10 19H30", cerebros_referencias/Leandro_Ladeira/frameworks/04-email.md
---

# ATM do Marcio · 21/10, 19h30 · plano de comunicação

Volta para [[mensageria/CONTEXT]]. Copies em [[mensageria/atm-marcio-21-10-copies]]. Base do método: [[mensageria/meteorico]].

Plano vivo: muda conforme os números de cada envio. Cada mudança entra no fim, em "O que mudou".

## 1. Em uma tela

| | |
|---|---|
| **O quê** | Live do Prof. Marcio, quarta 21/10, 19h30 (horário de Brasília). Projeto `atm-marcio-2026-10` no gp-operacoes |
| **Para quem** | **Ex-alunos**: quem já foi do Time Holding Brasil e do Holding Masters e saiu. O objetivo é trazê-los de volta para entenderem o cenário atual |
| **Objetivo da régua** | Fazer a pessoa **confirmar presença** e **estar na sala às 19h30**. Não vende |
| **Tema** | O modelo mudou: a Holding de 3 células saiu do Sistema. Quem estruturou pelo modelo antigo precisa entender o que muda em 2027 |
| **Canais** | E-mail (ActiveCampaign) e API de WhatsApp (Infobip). **Sem grupo, sem ligação, sem SMS** |
| **Não falar** | Oferta, preço, Implementação Assistida, escopo de entrega, Holding Masters como produto, Black Friday, acesso, vencimento, renovação, replay |
| **Janela** | De hoje, segunda 19/10, até quarta 21/10 às 19h30 |
| **Depois** | Replay em 22/10, 19h30, e triplay em 23/10, 17h: **internos, nunca anunciados** |

## 2. Por que Meteórico com ATM

| Vem do Meteórico | Vem do ATM |
|---|---|
| Motor de **novidade** (o modelo mudou), não de preço | Base própria, sem captação paga |
| Revelação com **dia e hora marcados** desde a primeira mensagem | Uma live só, direto ao ponto |
| "**É o mapa. Na live eu explico o caminho.**" A régua diz *que* mudou, nunca *como* | Reativação por entrega de conteúdo, sem oferta |
| Só número verdadeiro, gente responde, sem promessa de replay | Replay e triplay internos |

Fontes: `projetos/2026-09-imersao-holding-total/meteorico.md` e `projetos/2026-09-seminario-atm/concepcao.md`.

**O teste da régua:** depois de ler tudo, a pessoa entende que mudou e por que precisa saber, mas não sabe o que fazer com os clientes dela. Se souber, a copy entregou demais.

## 3. Riscos e como o plano responde

| # | Risco | Prova | Resposta |
|---|---|---|---|
| 1 | **Sem grupo**, falta o canal que mais vendeu | No Meteórico de setembro, o grupo fez 65% das vendas (`debriefing.md`) | **Compromisso por API**: botão "Confirmar presença". Quem confirma recebe a tag `atm21_confirmado` e o link da sala no dia |
| 2 | **Base cansada**: os vencidos já receberam a régua THB de hoje | Na régua de 19/10, os vencidos tiveram clique de 0,4% a 3,7% e 52% de entrega no Marketing (aba MENSAGERIA) | Ângulo novo (ex-aluno e "as holdings que você já montou"), poucas mensagens, Utility |
| 3 | **Segunda batida na mesma base** | O Meteórico 2 custou 119 vezes mais por venda que o 1 | Medir a confirmação na terça às 12h e cortar envio que não paga |
| 4 | **Colisão de agenda** | 19/10, 19h30: Black THB Antecipação. 20/10, 19h30: live de consultoria da Black | Nada sai depois das 18h na segunda nem na terça |
| 5 | **Janela curta** | Em setembro foram 3 dias de antecipação; aqui são 2 | A notícia sai terça às 8h. Os templates precisam estar aprovados na segunda |
| 6 | **Lembrete virar Marketing** | Em 18/10, o limite de Marketing da Meta derrubou a entrega | Cascata V1 a V5; Marketing só com ordem explícita |

## 4. Público e exclusões

| Lista | Quem é | Fonte | Contagem |
|---|---|---|---|
| **A · ex-alunos** | Ex-THB e ex-HM, fora da Implementação Assistida | Victor Hugo (tarefa 2 do ATM, `86aktf1r4`) | a preencher |
| Ponto de partida | Lista 630 do ActiveCampaign (vencidos, 350) e os 360 vencidos da régua THB de 19/10 | planilha THB Ativos | 350 e 360 |

**Sai sempre:** alunos ativos (já receberam a régua de hoje), quem comprou a Implementação, quem clicou Sair, blocklist da Infobip, bounce de e-mail e equipe. Chave de cruzamento: e-mail **ou** os últimos 8 dígitos do telefone. A conta fecha como base menos cada exclusão igual ao total final ([[mensageria/telefone-e-publico]]).

> **A confirmar com o Arthur:** a concepção do ATM diz "quem é do Time Holding Brasil e pode comprar a Implementação Assistida". Este plano segue a decisão do Marcos Paulo em 19/10: ex-alunos.

## 5. Checklist de ações, dia a dia

Status: ☐ a fazer · ⏳ agendado · ✅ saiu · ⛔ cortado.

### Segunda 19/10: montar (nada sai para a base)

| ☐ | Ação | Quem | Até |
|---|---|---|---|
| ☐ | Pedir a lista A com contagem e exclusões | Marcos Paulo → Victor Hugo | 19/10, 17h |
| ☐ | Revisar as copies ([[mensageria/atm-marcio-21-10-copies]]) | Isabela Teixeira | 19/10, 17h |
| ☐ | Aprovar as copies | Arthur Galvão | 19/10, 18h |
| ☐ | Submeter na Infobip os templates `atm21_*` (V1 a V5 de cada) e ficar com o que voltar Utility | Marcos Paulo / Jéssica Ferreira | 19/10, 18h |
| ☐ | Montar no ActiveCampaign as 7 campanhas, com 3 assuntos cada e a lista A | Jéssica Ferreira | 19/10, 21h |
| ☐ | Montar o fluxo do botão "Confirmar presença" (tag `atm21_confirmado` e resposta) e o do "Sair" | Marcos Paulo (n8n) | 19/10, 21h |
| ☐ | Gerar os links com UTM (`utm_campaign=atm-marcio-2026-10`, `utm_term=reativacao`) | Marcos Paulo | 19/10, 21h |
| ☐ | Uma arte por disparo (5 de API e 7 topos de e-mail) | Ana Vieira | 20/10, 7h |
| ☐ | Teste de ponta a ponta no número do Marcos Paulo, pelo mesmo caminho e com o mesmo agendamento | Marcos Paulo | 20/10, 7h30 |

### Terça 20/10: a notícia (3 e-mails e 2 APIs)

| ☐ | Hora | Canal | Peça | Para quem |
|---|---|---|---|---|
| ☐ | 08h | E-mail | **E1 · A notícia**: o modelo mudou (pede resposta) | Lista A |
| ☐ | 09h | API | **W1 · Atualização aos ex-alunos** | Lista A |
| ☐ | 12h | — | **Ponto de medição**: entregues, cliques, confirmados, Sair. Decidir se o resto do dia segue | Marcos Paulo |
| ☐ | 14h | E-mail | **E2 · Errado x certo**: começar 2027 no modelo antigo | Lista A menos confirmados |
| ☐ | 17h | E-mail | **E3 · "E as holdings que eu já montei?"** com a pauta | Lista A menos confirmados |
| ☐ | 17h | API | **W2 · Amanhã às 19h30** | Lista A menos confirmados |

### Quarta 21/10: dia da live (4 e-mails e 3 APIs)

| ☐ | Hora | Canal | Peça | Para quem |
|---|---|---|---|---|
| ☐ | 08h | E-mail + API | **E4 + W3 · É hoje** | Lista A inteira |
| ☐ | 15h | E-mail | **E5 · O que eu faria no seu lugar** | Lista A inteira |
| ☐ | 18h30 | E-mail + API | **E6 + W4 · Começa em 1 hora**, com o link da sala | Lista A inteira |
| ☐ | 19h30 | E-mail + API | **E7 + W5 · Estamos ao vivo**, com o link da sala | Lista A inteira |

### Quinta 22/10 e sexta 23/10

Replay e triplay **internos**: nada é anunciado à base. Fechar o relatório de cada canal até 22/10, 12h.

**Totais:** 5 disparos de API e 7 e-mails. Antes de cada lote: tirar Sair, blocklist e bounce. Quem confirmou deixa de receber os convites (E2, E3 e W2) e passa a receber só os lembretes do dia.

## 6. Regras de copy

**Marca** (`marcas-e-publicos/holding-total-marcio.md` e playbook da Mensageria, seção 4):
- Remetente "Prof. Marcio Carvalho de Sá". "Marcio" sem acento. "Time Holding Brasil" por extenso, nunca a sigla.
- Sem travessão, sem emoji, sem caixa alta gritada. Nunca "blindagem" nem "blindar". Nunca prometer resultado, retorno nem replay.
- Fecho: "Forte abraço, Prof. Marcio".

**API** ([[mensageria/template-utility]] e régua THB de 19/10):
- Cascata V1 a V5 em busca de Utility. Abertura impessoal ("Atualização do Time Holding Brasil:"), data e hora com "horário de Brasília".
- Texto de 194 a 236 caracteres, para não cair no "Ler mais". Arte única por disparo.
- Antes do dia: resposta rápida "Confirmar presença" e "Sair". No dia, a partir das 18h30: botão de **link** direto para a sala, mais "Sair".

**E-mail** (Ladeira, `04-email.md`):
- Um e-mail, um objetivo, um link, sempre em linha própria e depois de "clique abaixo para…".
- Parágrafos de até 5 linhas, idealmente 1 a 2. O primeiro e-mail pede resposta. História curta como quebra de objeção. Tom de conversa.
- Assuntos A (direto, com data e hora), B (curiosidade ou nome) e C (dor ou benefício), com pré-cabeçalho.

**Fluxo de aprovação:** Isabela revisa, Jéssica sobe, Arthur aprova (regra de 14/10/2026).

## 7. Métricas por envio

| Peça | Enviados | Entregues | Abertura (e-mail) | Cliques | Confirmados | Sair | Custo |
|---|---|---|---|---|---|---|---|
| E1 | | | | | | | |
| W1 | | | — | | | | |
| E2 | | | | | | | |
| E3 | | | | | | | |
| W2 | | | — | | | | |
| E4 + W3 | | | | | | | |
| E5 | | | | | | | |
| E6 + W4 | | | | | | | |
| E7 + W5 | | | | | | | |
| **Live** | pico na sala: | presentes da lista A: | | | | | |

Referências da régua THB de 19/10 (base ativa, não ex-alunos): o convite em Utility teve 20% de clique; os vencidos, de 0,4% a 3,7%. Abertura de e-mail entre 4,6% e 13%. Alarme do Ladeira: abertura abaixo de 15%, clique abaixo de 3% ou descadastro acima de 3%. Quando a plataforma não informar, registrar `n/d`, nunca zero.

## 8. Pendências

| # | O quê | Quem decide |
|---|---|---|
| 1 | Público: ex-alunos (decisão de 19/10) ou "Time Holding Brasil que pode comprar a Implementação" (concepção) | Arthur Galvão |
| 2 | Link da sala de 21/10 (Zoom ou obv.io) | Gabriel Sales |
| 3 | Destino do botão "confirmar presença" no e-mail: página de inscrição (tarefa do Iromar, `86aktf1tc`) ou link de agenda | Marcos Paulo |
| 4 | Lembretes do dia como Marketing, se a Meta reclassificar: só com ordem | Marcos Paulo / Arthur |
| 5 | Registrar no gp-operacoes (`projetos/2026-10-atm-marcio/`) a mudança de público e de canais, na branch `marcos-paulo` | Marcos Paulo |
| 6 | As etapas "by the way" e "3 ao cubo" da concepção ficaram fora (sem ligação e sem grupo) | Arthur Galvão |

## 9. O que mudou

| Data e hora | Mudança | Por quê |
|---|---|---|
| 19/10 | Plano criado | Pedido do Marcos Paulo |
