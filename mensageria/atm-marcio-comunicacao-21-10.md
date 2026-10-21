---
tipo: plano
atualizado: 2026-10-21
---

# Comunicação de hoje (qua 21/10) · live 19h30 · três bases e grupo

Volta para [[mensageria/atm-marcio-21-10]]. Ontem: [[mensageria/atm-marcio-comunicacao-20-10]]. Controle de cada envio na planilha de controle (abas API, EMAIIL e COPIES).

Legenda: **FEITO** (já saiu) · **AGENDADO** (sai sozinho) · **A APROVAR** (precisa do seu ok) · **PENDENTE** (falta informação) · **SUSPENSO** (não vai sair).

| Base | Número API | Link API | Link e-mail | Lista AC | Tag Infobip |
|---|---|---|---|---|---|
| Ex-alunos | final 5211 | atm-marcio-1 | atm-marcio-4 | 633 | HT ATM - 19.10 - DISPAROS |
| Compradores Acelera | final 7946 | atm-marcio-2 | atm-marcio-5 | 636 | COMPRADORES ACELERA_v2 |
| Pré-checkout | final 7946 | atm-marcio-3 | atm-marcio-6 | 637 | PRE-CHECKOUT HM_v2 |

Links completos: `https://o.holdingtotal.com.br/atm-marcio-N`.

## Regras novas (desde 13h de 21/10)

1. **Nunca "Holding Masters"** em template, imagem ou e-mail. As pessoas não devem saber que vieram de lá. "Acelera Holding" pode, para o Acelera.
2. **Copy da API no padrão Ladeira, em 3 parágrafos** separados por linha em branco: (1) o fato e a data/hora, (2) o porquê / o que vai ser mostrado, (3) o CTA para o botão.
3. **Marcio sempre na imagem**, à direita, mensagem à esquerda. **Nada de fundo branco.**
4. Nunca usar "lembrete".

## 0. O dia em uma tela

| Hora | Canal | O quê | Para quem | Status |
|---|---|---|---|---|
| 09h48 | API | Teste dos 18 templates (h1/t1) | só o Marcos Paulo | FEITO · R$ 1,60 |
| 12h00 | API | H1 "é hoje" (u1) | 3 bases, sem os 334 inscritos | FEITO · 9.266 envios · **saiu com "Holding Masters"** |
| 12h03 | E-mail | "É hoje, às 19h30" | 3 listas | FEITO · 8.617 envios · **saiu com "Holding Masters" no cabeçalho** |
| 13h03 | E-mail | HTML dos e-mails de 14h, 18h30 e 19h30 trocado, sem "Holding Masters" | — | FEITO |
| 13h06 | API | 9 templates novos da tarde (t2) na Meta + teste no seu número | — | A APROVAR (seção 2) |
| 14h00 | API | ~~T1~~ (tinha "Holding Masters") | — | SUSPENSO |
| 14h00 | E-mail | "Hoje, 19h30: o acesso está aqui" | 3 listas | AGENDADO |
| 14h00 | API | **T2 "acesso na página"** (u1) | 3 bases, sem inscritos | PROGRAMADO · aprovado Utility 13h24 |
| 15h00 | Grupo | G2 | grupo | A APROVAR (seção 5) |
| 18h30 | E-mail | "Daqui a 1 hora eu entro ao vivo" | 3 listas | AGENDADO |
| 18h30 | API | L1 "falta 1 hora" | inscritos | APROVADO · falta o link do grupo |
| 18h30 | Grupo | Nome "FALTA 1 HORA" + G3 | grupo | A APROVAR |
| 19h20 | Grupo | Descrição com link + G4 "sala aberta" | grupo | PENDENTE · link da sala |
| 19h30 | E-mail | "Começou. Ainda dá tempo" | 3 listas | AGENDADO |
| 19h30 | API | L2 "estamos ao vivo" | inscritos | APROVADO · falta o link da sala |
| 19h30 | Grupo | Nome "AO VIVO AGORA" + G5 | grupo | A APROVAR |
| 19h45 | Grupo | G6 | grupo | A APROVAR |
| no pitch | API + grupo | Oferta (Marketing, R$ 0,49) | inscritos | PENDENTE · oferta e checkout |

## 1. API · o que já saiu hoje

### H1 "é hoje" · 12h00 · FEITO
Saiu antes da regra nova: ex-alunos e pré-checkout receberam "Agenda do Holding Masters: …" e arte com "COMUNICADO DO HOLDING MASTERS". Não dá para desfazer.

| Base | Template | Enviados | Entregues (12h07) | Falhas | Custo |
|---|---|---|---|---|---|
| Ex-alunos | `hm21_h1_u1` | 6.667 | 5.026 (1.037 pendentes) | 599 | R$ 533,36 |
| Acelera | `atm_ace_h1_u1` | 253 | 212 | 31 | R$ 20,24 |
| Pré-checkout A (rosto) | `atm_pre_h1_u1` | 1.174 | 834 | 146 | R$ 93,92 |
| Pré-checkout B (comunicado) | `atm_pre_h1_u1` | 1.172 | 812 | 151 | R$ 93,76 |

Saldo Infobip: 12h00 R$ 18.918,74 → 12h06 R$ 18.247,10 (caiu R$ 671,64; estimado R$ 741,28).

## 2. API · tarde · T2 "acesso na página" · A APROVAR

Substitui o T1 (suspenso). 9 templates Utility enviados à Meta às 13h06, 3 por base, todos em 3 parágrafos e sem "Holding Masters". Teste vai para o seu número assim que aprovar. Botão 1 "Ver detalhes" (link da base), botão 2 "Sair", rodapé "Para parar de receber mensagens, aperte Sair."

Depois do seu ok: refaço as listas sem os inscritos novos e disparo o u1 (ou a versão que você escolher). ~9.200 envios, ~R$ 735.

### Imagens

| Base | Imagem |
|---|---|
| Ex-alunos | ![hm21_t2](https://gist.githubusercontent.com/marcospaulo-vss/7825241ec740ef3f1ca4a2026f15e5d7/raw/hm21_t2.jpg) |
| Acelera | ![atm_ace_t1](https://gist.githubusercontent.com/marcospaulo-vss/7825241ec740ef3f1ca4a2026f15e5d7/raw/atm_ace_t1.jpg) |
| Pré-checkout A (grafite) | ![atm_pre_t2_a](https://gist.githubusercontent.com/marcospaulo-vss/7825241ec740ef3f1ca4a2026f15e5d7/raw/atm_pre_t2_a.jpg) |
| Pré-checkout B (laranja) | ![atm_pre_t2_b](https://gist.githubusercontent.com/marcospaulo-vss/7825241ec740ef3f1ca4a2026f15e5d7/raw/atm_pre_t2_b.jpg) |

Links: [hm21_t2](https://gist.githubusercontent.com/marcospaulo-vss/7825241ec740ef3f1ca4a2026f15e5d7/raw/hm21_t2.jpg) · [atm_ace_t1](https://gist.githubusercontent.com/marcospaulo-vss/7825241ec740ef3f1ca4a2026f15e5d7/raw/atm_ace_t1.jpg) · [atm_pre_t2_a](https://gist.githubusercontent.com/marcospaulo-vss/7825241ec740ef3f1ca4a2026f15e5d7/raw/atm_pre_t2_a.jpg) · [atm_pre_t2_b](https://gist.githubusercontent.com/marcospaulo-vss/7825241ec740ef3f1ca4a2026f15e5d7/raw/atm_pre_t2_b.jpg)

Todas com o Marcio à direita e a mensagem à esquerda. Cabeçalho: "Prof. Marcio Carvalho de Sá · HOLDING DE 3 CÉLULAS" (Acelera mantém "COMUNICADO DO ACELERA HOLDING"). O teste A/B do pré-checkout agora é grafite × laranja, as duas com o Marcio.

### Textos · ex-alunos (`hm21_t2_*`, 5211) e pré-checkout (`atm_pre_t2_*`, 7946)

**u1**
> A reunião ao vivo sobre a Holding de 3 células é hoje, quarta-feira, 21/10, às 19h30 (horário de Brasília).
>
> O Prof. Marcio Carvalho de Sá vai mostrar o que mudou no método e como fica a estruturação das próximas holdings.
>
> O acesso à reunião está na página do botão abaixo.

**u2**
> Atualização da agenda: reunião ao vivo hoje, 21/10, às 19h30 (horário de Brasília).
>
> Tema: o que mudou na Holding de 3 células, com o Prof. Marcio Carvalho de Sá.
>
> Para participar, acesse a página do botão abaixo.

**u3**
> Faltam poucas horas para a reunião de hoje, 21/10, às 19h30 (horário de Brasília).
>
> O Prof. Marcio Carvalho de Sá apresenta ao vivo a atualização da Holding de 3 células.
>
> Confira o acesso na página do botão abaixo.

### Textos · Acelera (`atm_ace_t2_*`, 7946)
Os mesmos três, com o filtro de público na primeira linha: "Aos participantes do Acelera Holding: a reunião ao vivo sobre a Holding de 3 células é hoje…" (u1), "Aos participantes do Acelera Holding: atualização da agenda…" (u2), "Aos participantes do Acelera Holding: faltam poucas horas…" (u3).

## 3. API · inscritos · L1 e L2 · APROVADOS (13h33), falta o link

Mesmo padrão de 3 parágrafos. Nomes finais: `hm21_insc_l1_u1/u2`, `hm21_insc_l2_u1/u2` (5211) e `atm_insc_l1_u1/u2`, `atm_insc_l2_u1/u2` (7946), todos Utility. O botão é variável: `https://o.holdingtotal.com.br/{slug}`, então o link do grupo e o da sala entram na hora do envio (ex.: `atm-marcio-grupo`, `atm-marcio-sala`). Artes: [atm_l1](https://gist.githubusercontent.com/marcospaulo-vss/7825241ec740ef3f1ca4a2026f15e5d7/raw/atm_l1.jpg) (falta 1 hora) e [atm_l2](https://gist.githubusercontent.com/marcospaulo-vss/7825241ec740ef3f1ca4a2026f15e5d7/raw/atm_l2.jpg) (ao vivo). Teste no número do Marcos Paulo às 13h33.

| Nome | Texto | Botão |
|---|---|---|
| `atm_insc_l1_u1` | Sua inscrição na reunião de hoje está confirmada: quarta-feira, 21/10, às 19h30 (horário de Brasília).<br><br>O Prof. Marcio Carvalho de Sá começa em 1 hora, e o link da sala será enviado no grupo às 19h20.<br><br>Acesse o grupo pelo botão abaixo. | Ver detalhes → grupo |
| `atm_insc_l1_u2` | Falta 1 hora para a reunião de hoje, 21/10, às 19h30 (horário de Brasília).<br><br>Tema: a atualização da Holding de 3 células, com o Prof. Marcio Carvalho de Sá.<br><br>Confira o acesso pelo botão abaixo. | Ver detalhes → grupo |
| `atm_insc_l2_u1` | A reunião sobre a Holding de 3 células começou agora, às 19h30 (horário de Brasília).<br><br>O Prof. Marcio Carvalho de Sá já está ao vivo na sala.<br><br>Acesse pelo botão abaixo. | Entrar na sala → sala |
| `atm_insc_l2_u2` | Sua reunião de hoje, 21/10, já está acontecendo (horário de Brasília).<br><br>O Prof. Marcio Carvalho de Sá está apresentando a atualização da Holding de 3 células.<br><br>Entre na sala pelo botão abaixo. | Entrar na sala → sala |

Imagem: a mesma do T2 de cada base, até sair a arte "falta 1 hora" / "ao vivo". ~360 inscritos × 2 × R$ 0,08 ≈ R$ 58.

**Pitch** (durante a live): Marketing, ~360 × R$ 0,49 ≈ R$ 176. Falta oferta, valor e link do checkout. Só sai com ordem explícita.

## 4. Templates na Infobip

| Template | Número | Categoria | Uso |
|---|---|---|---|
| `hm21_t2_u1/u2/u3` | 5211 | Utility aprovado 13h24 | tarde, u1 às 14h |
| `atm_ace_t2_u1/u2/u3` | 7946 | Utility aprovado 13h24 | tarde, u1 às 14h |
| `atm_pre_t2_u1/u2/u3` | 7946 | Utility aprovado 13h24 | tarde, u1 às 14h (artes A e B) |
| `hm21_insc_l1/l2_u1/u2`, `atm_insc_l1/l2_u1/u2` | 5211 / 7946 | Utility aprovado 13h33 | inscritos 18h30 e 19h30 (botão variável) |
| `atm_ace_h1_*`, `atm_ace_t1_*` | 7946 | Utility aprovado | sem "Holding Masters"; t1 é reserva do Acelera |
| `hm21_h1_*`, `hm21_t1_*`, `atm_pre_h1_*`, `atm_pre_t1_*` | 5211 / 7946 | Utility aprovado | **NÃO USAR** (têm "Holding Masters") |
| `hm21_m1l_*`, `atm_*_c2_u1`, `atm_*_c3_u1` | — | Utility | não usar (falam "amanhã"; os de ex/pré têm "Holding Masters") |
| `atm_*_c1_*`, `atm_*_c2_u2` | — | Marketing | não usar |

## 5. E-mail (ActiveCampaign)

Remetente "Prof. Marcio Carvalho de Sá" (contato@advmais.com). Fundo branco, botão laranja, link da base. Arquivos em `pecas-hm21/emails/*_qua-*.html`.

Às 13h03 o HTML dos e-mails ainda não enviados de ex-alunos e pré-checkout foi trocado (verificado na API): o cabeçalho virou "REUNIÃO AO VIVO · HOLDING DE 3 CÉLULAS" e o rodapé "Você recebe este e-mail porque já estudou holding com o Prof. Marcio" (pré-checkout: "se cadastrou para estudar holding com o Prof. Marcio"). Acelera não tinha "Holding Masters".

| Hora | Assunto | Ex-alunos (633) | Acelera (636) | Pré-checkout (637) | Status |
|---|---|---|---|---|---|
| 12h03 | É hoje, às 19h30 | 3592 · 5.773 env. | 3596 · 264 env. | 3600 · 2.580 env. | FEITO (ex e pré com "Holding Masters") |
| 14h00 | Hoje, 19h30: o acesso está aqui | 3593 | 3597 | 3601 | AGENDADO · corrigido |
| 18h30 | Daqui a 1 hora eu entro ao vivo | 3594 | 3598 | 3602 | AGENDADO · corrigido |
| 19h30 | Começou. Ainda dá tempo | 3595 | 3599 | 3603 | AGENDADO · corrigido |

Corpo dos agendados:
- **14h:** "%FIRSTNAME%, a reunião sobre a Holding de 3 células começa hoje, às 19h30 (horário de Brasília). Eu vou mostrar o que mudou, por que mudou e como fica o trabalho com os seus clientes daqui para frente. O acesso está na página do botão abaixo." PS: "Se você já se inscreveu, está tudo certo: o link chega para você no grupo."
- **18h30:** "Às 19h30 (horário de Brasília) começa a reunião sobre a atualização da Holding de 3 células. Separe esse horário. Clique no botão abaixo para participar."
- **19h30:** "A reunião sobre a Holding de 3 células começou agora. Clique no botão abaixo e entre."

## 6. Grupo do ATM · plano de hoje · A APROVAR

Sem custo e sem regra da Meta: tom mais quente, em 1ª pessoa do Marcio. Grupo só para admins enviarem. Nunca "Holding Masters", "Time Holding Brasil" ou "lembrete".

### Nome e descrição ao longo do dia

| Quando | Nome do grupo | Descrição |
|---|---|---|
| **agora** | 🔴 HOJE 19h30 · Holding de 3 células | Reunião ao vivo com o Prof. Marcio Carvalho de Sá. Hoje, quarta-feira, 21/10, às 19h30 (horário de Brasília). O link da sala chega aqui às 19h20. Deixe as notificações deste grupo ligadas. |
| 18h30 | ⏰ FALTA 1 HORA · Holding de 3 células | (mantém) |
| 19h20 | 🔴 SALA ABERTA · começa 19h30 | Reunião ao vivo com o Prof. Marcio Carvalho de Sá. A sala já está aberta: [LINK DA SALA] |
| 19h30 | 🔴 AO VIVO AGORA · Holding de 3 células | Estamos ao vivo. Entre pela sala: [LINK DA SALA] |
| fim da live | Holding de 3 células · reunião 21/10 | A definir com a data do repitch. |

### Mensagens (3 parágrafos, mesmo padrão)

| Peça | Quando | Texto |
|---|---|---|
| **G1** | agora | Boa tarde! É hoje, às 19h30 (horário de Brasília).<br><br>Eu vou mostrar ao vivo o que mudou na Holding de 3 células e o que isso muda nas estruturas que você já montou.<br><br>O link da sala eu solto aqui às 19h20. Responde com um "eu vou" para eu saber quem vai estar. |
| **G1 áudio** (opcional) | logo depois | Áudio do Marcio, até 1 minuto: "Olha só… a 3 células saiu do Sistema. Isso muda a sua estrutura ou não muda? Eu não vou responder agora. Hoje, 19h30, você vai ver. Traz a sua dúvida." |
| **G2** | 15h | Uma pergunta para você chegar preparado hoje à noite.<br><br>As holdings que você já estruturou no modelo anterior continuam valendo? Às 19h30 eu respondo ao vivo.<br><br>Se tiver um caso específico, já deixa anotado. |
| **G3** | 18h30 | Falta uma hora.<br><br>Separa esse horário sem interrupção: vale a pena ver do começo.<br><br>Às 19h20 o link da sala chega aqui. |
| **G4** | 19h20 (marcar todos) | A sala está aberta.<br><br>Começo às 19h30 em ponto.<br><br>Entra por aqui: [LINK DA SALA] |
| **G5** | 19h30 (marcar todos) | Estou ao vivo.<br><br>Já estou mostrando o que mudou na Holding de 3 células.<br><br>Entra agora: [LINK DA SALA] |
| **G6** | 19h45 | Já comecei.<br><br>Ainda dá tempo de pegar a parte principal.<br><br>Entra aqui: [LINK DA SALA] |
| **G7** | no pitch | PENDENTE: texto da oferta + link do checkout. |
| **G8** | fim da live | PENDENTE: agradecimento + próximo encontro (repitch). |

## 7. O que falta para fechar o dia

1. **Aprovar o T2** (seção 2): imagem e versão (u1, u2 ou u3) de cada base. Teste chega no seu número quando a Meta aprovar.
2. **Aprovar o grupo** (seção 6). Quem opera e se é um grupo só ou um por base.
3. **Link da sala** e **link do grupo**: sem eles, L1, L2, G4, G5 e G6 não saem.
4. **Oferta, valor e link do checkout** para o pitch.
5. Página atm.holdingtotal.com.br ainda cita "Time Holding Brasil".

## 8. Custo do dia

| Item | Envios | Custo |
|---|---|---|
| Testes | ~30 | ~R$ 2,40 |
| H1 (12h) | 9.266 | R$ 741 estimado (saldo caiu R$ 671,64) |
| T2 (tarde) | ~9.200 | ~R$ 735 |
| L1 + L2 | ~720 | ~R$ 58 |
| Pitch (Marketing) | ~360 | ~R$ 176 |
| **Total previsto hoje** | | **~R$ 1.710** |
