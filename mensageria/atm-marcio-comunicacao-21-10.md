---
tipo: plano
atualizado: 2026-10-21
---

# Comunicação de hoje (qua 21/10) · live 19h30 · três bases e grupo

Volta para [[mensageria/atm-marcio-21-10]]. Ontem: [[mensageria/atm-marcio-comunicacao-20-10]]. Controle de cada envio na planilha de controle (abas API, EMAIIL e COPIES).

Legenda de status: **FEITO** (já saiu) · **AGENDADO** (vai sair sozinho) · **PROGRAMADO** (eu disparo na hora) · **A APROVAR** (precisa do seu ok) · **PENDENTE** (falta informação).

| Base | Número API | Link API | Link e-mail | Lista AC | Tag Infobip |
|---|---|---|---|---|---|
| Ex-alunos HM | final 5211 | atm-marcio-1 | atm-marcio-4 | 633 | HT ATM - 19.10 - DISPAROS |
| Compradores Acelera | final 7946 | atm-marcio-2 | atm-marcio-5 | 636 | COMPRADORES ACELERA_v2 |
| Pré-checkout HM | final 7946 | atm-marcio-3 | atm-marcio-6 | 637 | PRE-CHECKOUT HM_v2 |

Links completos: `https://o.holdingtotal.com.br/atm-marcio-N`.

## 0. O dia em uma tela

| Hora | Canal | O quê | Para quem | Status |
|---|---|---|---|---|
| 09h28 | API | 18 templates do dia enviados à Meta | — | FEITO · todos aprovados como Utility às 09h47 |
| 09h48 | API | Teste dos 18 templates (20 mensagens) | só o Marcos Paulo | FEITO · R$ 1,60 |
| 12h00 | API | H1 "é hoje" (u1) | 3 bases, sem os 334 inscritos | FEITO · 9.266 envios |
| 12h03 | E-mail | "É hoje, às 19h30" | 3 listas | FEITO · 8.617 envios |
| agora | Grupo | Troca de nome e descrição + mensagem G1 | grupo do ATM | A APROVAR (seção 5) |
| 13h50 | API | Refazer as listas sem os inscritos novos | — | PROGRAMADO |
| 14h00 | API | T1 "acesso na página" (u1) | 3 bases, sem inscritos | PROGRAMADO |
| 14h00 | E-mail | "Hoje, 19h30: o acesso está aqui" | 3 listas | AGENDADO |
| 15h00 | Grupo | G2 (pergunta para chegar preparado) | grupo | A APROVAR |
| 18h30 | E-mail | "Daqui a 1 hora eu entro ao vivo" | 3 listas | AGENDADO |
| 18h30 | API | L1 "falta 1 hora" | inscritos | PENDENTE · falta o link |
| 18h30 | Grupo | Nome "FALTA 1 HORA" + G3 | grupo | A APROVAR |
| 19h20 | Grupo | Descrição com o link + G4 "sala aberta" | grupo | PENDENTE · falta o link da sala |
| 19h30 | E-mail | "Começou. Ainda dá tempo" | 3 listas | AGENDADO |
| 19h30 | API | L2 "estamos ao vivo" | inscritos | PENDENTE · falta o link |
| 19h30 | Grupo | Nome "AO VIVO AGORA" + G5 | grupo | A APROVAR |
| 19h45 | Grupo | G6 "já comecei" | grupo | A APROVAR |
| no pitch | API + grupo | Oferta (Marketing, R$ 0,49) | inscritos | PENDENTE · falta oferta e checkout |

## 1. API · o que já saiu hoje

### H1 "é hoje" · 12h00 · FEITO
Template u1 de cada base. Listas: tag de cada base menos os 334 inscritos da planilha de leads; pré-checkout dividido nas mesmas metades A/B de ontem.

| Base | Template | Imagem | Enviados | Entregues (12h07) | Falhas | Custo |
|---|---|---|---|---|---|---|
| Ex-alunos | `hm21_h1_u1` | hm21_h1 | 6.667 | 5.026 (1.037 pendentes) | 599 | R$ 533,36 |
| Acelera | `atm_ace_h1_u1` | atm_ace_h1 | 253 | 212 | 31 | R$ 20,24 |
| Pré-checkout A | `atm_pre_h1_u1` | atm_pre_h1_a (rosto) | 1.174 | 834 | 146 | R$ 93,92 |
| Pré-checkout B | `atm_pre_h1_u1` | atm_pre_h1_b (comunicado) | 1.172 | 812 | 151 | R$ 93,76 |

Saldo Infobip: 12h00 R$ 18.918,74 → 12h06 R$ 18.247,10 (caiu R$ 671,64; estimado R$ 741,28).

> **u1 ex-alunos:** Agenda do Holding Masters: a reunião sobre a Holding de 3 células está agendada para hoje, quarta-feira, 21/10, às 19h30 (horário de Brasília). Confira mais informações abaixo.

No Acelera troca para "Acelera Holding"; no pré-checkout, "reunião" vira "apresentação". Nenhum texto ou imagem usa a palavra "lembrete".

### Teste · 09h48 · FEITO
Os 18 templates (e as artes B do pré-checkout) só para o número do Marcos Paulo. 20 mensagens, R$ 1,60.

## 2. API · o que está programado e o que falta

### T1 "acesso na página" · 14h00 · PROGRAMADO
Às 13h50 eu releio a planilha de leads e tiro os inscritos novos. Às 14h disparo o u1 de cada base, com a arte da tarde. Estimativa: cerca de 9.200 envios, ~R$ 735.

> **u1 ex-alunos:** Agenda do Holding Masters: a reunião sobre a Holding de 3 células começa hoje, 21/10, às 19h30 (horário de Brasília). O acesso está na página abaixo.

Artes: [hm21_t1](https://gist.githubusercontent.com/marcospaulo-vss/7825241ec740ef3f1ca4a2026f15e5d7/raw/hm21_t1.jpg) · [atm_ace_t1](https://gist.githubusercontent.com/marcospaulo-vss/7825241ec740ef3f1ca4a2026f15e5d7/raw/atm_ace_t1.jpg) · [atm_pre_t1_a](https://gist.githubusercontent.com/marcospaulo-vss/7825241ec740ef3f1ca4a2026f15e5d7/raw/atm_pre_t1_a.jpg) · [atm_pre_t1_b](https://gist.githubusercontent.com/marcospaulo-vss/7825241ec740ef3f1ca4a2026f15e5d7/raw/atm_pre_t1_b.jpg)

### L1 e L2 para os inscritos · 18h30 e 19h30 · PENDENTE
Template novo precisa do link que vai no botão (grupo ou sala). Proposta de texto, no formato Utility que passa (confirmação com data e hora), 2 versões cada para ter reserva:

| Nome | Texto | Botão |
|---|---|---|
| `atm_insc_l1_u1` | Confirmação da sua inscrição: a reunião sobre a Holding de 3 células começa hoje, às 19h30 (horário de Brasília). O link da sala será enviado no grupo às 19h20. | Ver detalhes → link do grupo |
| `atm_insc_l1_u2` | Sua inscrição está confirmada para a reunião de hoje, 21/10, às 19h30 (horário de Brasília), sobre a Holding de 3 células. Acesse o grupo pelo botão abaixo. | Ver detalhes → link do grupo |
| `atm_insc_l2_u1` | A reunião sobre a Holding de 3 células começou agora, às 19h30 (horário de Brasília). Acesse a sala pelo botão abaixo. | Entrar na sala → link da sala |
| `atm_insc_l2_u2` | Sua reunião de hoje, 21/10, já está acontecendo (horário de Brasília). O acesso à sala está no botão abaixo. | Entrar na sala → link da sala |

Cada inscrito recebe pelo número da sua base. ~360 inscritos × 2 envios × R$ 0,08 ≈ R$ 58. A Meta aprovou em ~20 min hoje; para sair às 18h30, o template precisa subir até ~17h30.

### Pitch · durante a live · PENDENTE
Vai como Marketing (R$ 0,49): ~360 × R$ 0,49 ≈ R$ 176. Falta: oferta, valor e link do checkout. Só sai com ordem explícita.

## 3. Templates aprovados na Infobip

Todos com header de imagem, rodapé "Para parar de receber mensagens, aperte Sair.", botão 1 "Ver detalhes" (link da base) e botão 2 "Sair".

| Template | Número | Categoria | Uso hoje |
|---|---|---|---|
| `hm21_h1_u1` / `u2` / `u3` | 5211 | Utility | u1 saiu 12h; u2 e u3 são reserva |
| `hm21_t1_u1` / `u2` / `u3` | 5211 | Utility | u1 às 14h |
| `atm_ace_h1_u1` / `u2` / `u3` | 7946 | Utility | u1 saiu 12h |
| `atm_ace_t1_u1` / `u2` / `u3` | 7946 | Utility | u1 às 14h |
| `atm_pre_h1_u1` / `u2` / `u3` | 7946 | Utility | u1 saiu 12h (artes A e B) |
| `atm_pre_t1_u1` / `u2` / `u3` | 7946 | Utility | u1 às 14h (artes A e B) |

De dias anteriores, aprovados mas fora de uso hoje (falam em "amanhã" ou são Marketing): `hm21_m1l_u1/u3`, `atm_ace_c2_u1`, `atm_ace_c3_u1`, `atm_pre_c2_u1`, `atm_pre_c3_u1` (Utility) e os `atm_*_c1_*`, `atm_*_c2_u2` (Marketing, não usar).

Textos completos dos 18 de hoje: aba COPIES da planilha de controle (linhas 23 a 40).

## 4. E-mail (ActiveCampaign)

Remetente "Prof. Marcio Carvalho de Sá" (contato@advmais.com). Mesmo estilo dos anteriores: fundo branco, botão laranja, link da base. Arquivos em `pecas-hm21/emails/*_qua-*.html`. Os 12 testes foram para marcospaulo@advmais.com.

| Hora | Assunto | Ex-alunos (633) | Acelera (636) | Pré-checkout (637) | Status |
|---|---|---|---|---|---|
| 12h03 | É hoje, às 19h30 | 3592 · 5.773 env. · 90 aberturas · 3 cliques (12h37) | 3596 · 264 env. | 3600 · 2.580 env. · 31 aberturas | FEITO |
| 14h00 | Hoje, 19h30: o acesso está aqui | 3593 | 3597 | 3601 | AGENDADO |
| 18h30 | Daqui a 1 hora eu entro ao vivo | 3594 | 3598 | 3602 | AGENDADO |
| 19h30 | Começou. Ainda dá tempo | 3595 | 3599 | 3603 | AGENDADO |

Os e-mails vão para a lista inteira (inclusive inscritos); o PS diz "Se você já se inscreveu, está tudo certo: o link chega para você no grupo." O de 19h30 não tem PS.

Antes de hoje: ex-alunos receberam E1 (19/10, 3553), E1R (3571), E2 (3574) e E3 (3579); Acelera e pré-checkout, um e-mail cada (3576, 3577).

## 5. Grupo do ATM · plano de hoje · A APROVAR

Sem custo e sem regra da Meta: aqui cabe o tom mais quente, em 1ª pessoa do Marcio. Grupo só para admins enviarem. Nunca citar "Time Holding Brasil" nem usar "lembrete".

### Nome e descrição ao longo do dia

| Quando | Nome do grupo | Descrição |
|---|---|---|
| **agora** | 🔴 HOJE 19h30 · Holding de 3 células | Reunião ao vivo com o Prof. Marcio Carvalho de Sá. Hoje, quarta-feira, 21/10, às 19h30 (horário de Brasília). O link da sala chega aqui às 19h20. Deixe as notificações deste grupo ligadas. |
| 18h30 | ⏰ FALTA 1 HORA · Holding de 3 células | (mantém) |
| 19h20 | 🔴 SALA ABERTA · começa 19h30 | Reunião ao vivo com o Prof. Marcio Carvalho de Sá. A sala já está aberta: [LINK DA SALA] |
| 19h30 | 🔴 AO VIVO AGORA · Holding de 3 células | Estamos ao vivo. Entre pela sala: [LINK DA SALA] |
| fim da live | Holding de 3 células · reunião 21/10 | A definir com a data do repitch. |

### Mensagens

| Peça | Quando | Texto |
|---|---|---|
| **G1** | agora, junto com a troca de nome | Boa tarde! É hoje, às 19h30 (horário de Brasília). Eu vou mostrar ao vivo o que mudou na Holding de 3 células e o que isso muda nas estruturas que você já montou. O link da sala eu solto aqui às 19h20. Responde com um "eu vou" para eu saber quem vai estar. |
| **G1 áudio** (opcional) | logo depois da G1 | Áudio do Marcio, até 1 minuto: "Olha só… a 3 células saiu do Sistema. Isso muda a sua estrutura ou não muda? Eu não vou responder agora. Hoje, 19h30, você vai ver. Traz a sua dúvida." |
| **G2** | 15h | Uma pergunta para você chegar preparado hoje à noite: as holdings que você já estruturou no modelo anterior continuam valendo? Às 19h30 eu respondo ao vivo. Se tiver um caso específico, já deixa anotado. |
| **G3** | 18h30 | Falta uma hora. Às 19h20 o link da sala chega aqui. Separa esse horário sem interrupção. |
| **G4** | 19h20 (marcar todos) | A sala está aberta: [LINK DA SALA]. Começo às 19h30. |
| **G5** | 19h30 (marcar todos) | Estou ao vivo. Entra agora: [LINK DA SALA] |
| **G6** | 19h45 | Já comecei e estou mostrando o que mudou na Holding de 3 células. Ainda dá tempo: [LINK DA SALA] |
| **G7** | no pitch | PENDENTE: texto da oferta + link do checkout. |
| **G8** | fim da live | PENDENTE: agradecimento + próximo encontro (repitch). |

## 6. O que falta para fechar o dia

1. **Aprovar a seção 5** (nomes, descrições e mensagens do grupo). Quem opera o grupo e se é um grupo só ou um por base.
2. **Link da sala** (19h20) e **link do grupo**: sem eles, L1, L2, G4, G5 e G6 não saem.
3. **Aprovar os textos de L1 e L2** (seção 2) para eu subir até ~17h30.
4. **Oferta, valor e link do checkout** para o pitch (API Marketing + G7).
5. Página atm.holdingtotal.com.br ainda cita "Time Holding Brasil".

## 7. Custo do dia

| Item | Envios | Custo |
|---|---|---|
| Teste | 20 | R$ 1,60 |
| H1 (12h) | 9.266 | R$ 741 estimado (saldo caiu R$ 671,64) |
| T1 (14h) | ~9.200 | ~R$ 735 |
| L1 + L2 | ~720 | ~R$ 58 |
| Pitch (Marketing) | ~360 | ~R$ 176 |
| **Total previsto hoje** | | **~R$ 1.710** |
