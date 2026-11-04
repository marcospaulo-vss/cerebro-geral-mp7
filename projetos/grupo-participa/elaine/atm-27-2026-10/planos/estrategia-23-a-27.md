---
tipo: plano
projeto: sem-atm-27-2026-10
status: v2 · estratégia + todas as copies de 23 a 27/10 num arquivo só · versão média · API e e-mail configurados em 23/10
atualizado: 2026-10-23
fonte: projetos/grupo-participa/prof-marcio/atm-2026-10/planos/atm-marcio-21-10.md e dias/2026-10-21.md (o modelo); Infobip, templates do 2976 lidos em 23/10 (textos abaixo são os aprovados); ActiveCampaign, lista 640 lida em 23/10; copy/email/_antigos/reativacao.md (E1 a E5; por peça em copy/email/1-reativacao/)
---

# ATM 2 da Dra. Elaine · estratégia e copies de 23 a 27/10

Voltar: [[projetos/grupo-participa/elaine/atm-27-2026-10/README|ATM 2 Elaine]]. Modelo: [[projetos/grupo-participa/prof-marcio/atm-2026-10/planos/atm-marcio-21-10|ATM do Marcio, 21/10]].

Este arquivo é a fonte de 23 a 27/10: **parte 1 é a estratégia, parte 2 são as copies de API, parte 3 os e-mails, parte 4 o grupo.** O que estiver diferente em `planos/api.md`, `planos/email.md` ou `copy/` vale o que está aqui.

## Índice

1. [Estratégia](#parte-1-estratégia)
2. [Copies de API](#parte-2-copies-de-api-infobip-2976)
3. [E-mails](#parte-3-e-mails-activecampaign)
4. [Grupo](#parte-4-grupo)
5. [O que falta](#parte-5-o-que-falta)

---

# Parte 1 · Estratégia

## Como vai funcionar

O mesmo desenho do ATM do Marcio, esticado para os 4 dias que faltam:

1. **Reativação (sex 23 a dom 25):** um toque por dia na API com a pauta da reunião (o Rafael, o assunto novo, o ITCMD), um e-mail por dia com a história em capítulos. Sem oferta.
2. **Meteórico (seg 26 e ter 27):** "é amanhã", "é hoje", "hoje às 19h30" e "falta 1 hora".
3. **Dia da live (ter 27):** a régua se divide. **Inscrito recebe sempre o link da sala; não inscrito recebe sempre a página.** "Falta 1 hora" vai para os dois públicos, cada um com o seu link, em lotes separados; "ao vivo" e oferta vão só para inscritos.
4. **Medir ao meio-dia** de segunda e terça e cortar o horário que não pagou (menos de 0,3% dos entregues inscritos em 3 h).

## Em uma tela

| | |
|---|---|
| **Live** | Terça, 27/10, 19h30 (horário de Brasília), pelo Zoom |
| **API** | Infobip, número 2976 (Elaine Montenegro). L2 + L3 = 3.216 celulares, ~3.100 por envio depois de tirar inscritos e quem saiu |
| **E-mail** | ActiveCampaign, L1 (94.344) + e-mails da L2 e da L3. Remetente Elaine Montenegro · apoio@advmais.com |
| **Grupo** | `https://sndflw.com/i/sematmout2` |
| **Destino** | Não inscrito: página `/ak1` pelos links curtos `o.guardioesdolegado.com.br/atm1-rtv-*` (reativação) e `atm1-3x3-*` (meteórico). Inscrito: o grupo e, no dia, a sala |
| **Categoria** | Tudo Utilidade (R$ 0,05 por toque). Marketing só a oferta, com ordem do Marcos Paulo |
| **Versão** | **Média** (~R$ 1.510 no evento todo) |
| **Já gasto** | M1 R$ 160,75 + N1 R$ 156,45 + onboarding ~R$ 5 = **~R$ 322** |

## Linha do tempo

Antes de todo lote de API: tirar inscritos (lista 640 + planilha de leads), quem tocou em Sair (`sem_atm_27_sairam`) e a blocklist. Teste no 1203 de 15 a 10 min antes. bulkId = `sem-atm-27-<peça>`. Saldo lido antes e depois.

| Dia | Hora | Fase | API · não inscritos | API · inscritos | E-mail | Grupo |
|---|---|---|---|---|---|---|
| **sex 23** | 12h13 | Reativação | **R2** assunto novo (adiantado) | | | |
| sex 23 | 18h00 | Reativação | | | **E1** Lembra do Rafael? | |
| sex 23 | 19h30 | Reativação | | | | G1 boas-vindas fixada |
| **sáb 24** | 09h00 | Reativação | | | **E2** O que eu não contei | |
| sáb 24 | 10h00 | Reativação | **R3** o inventário do Rafael | | | G2 áudio |
| **dom 25** | 17h00 | Reativação | | | **E3** O relógio | |
| dom 25 | 20h00 | Reativação | **R4** o ITCMD | | | |
| **seg 26** | 08h00 | Meteórico | | | **E4** Amanhã, às 19h30 | |
| seg 26 | 12h00 | Medição | corte | | | |
| seg 26 | 17h00 | Meteórico | **A1** é amanhã | **REC1** recuperação do grupo | | G3 é amanhã |
| seg 26 | 19h30 | Meteórico | | **V1** véspera | | |
| **ter 27** | 08h00 | Meteórico | **H1** é hoje | **H1-I** é hoje | **E5** É hoje | G4 é hoje |
| ter 27 | 12h00 | Medição | corte | | | |
| ter 27 | 14h00 | Meteórico | **H2** hoje às 19h30 | **REC2** recuperação do grupo | **E6** A decisão | |
| ter 27 | 18h30 | Live | **F1** falta 1 hora → página | **F1-I** falta 1 hora → sala | **E7** falta 1 hora (duas campanhas) | G5 falta 1 hora |
| ter 27 | 19h20 | Live | | | | G6 sala aberta |
| ter 27 | 19h30 | Live | | **L1-I** ao vivo → sala | **E8** comecei (só inscritos) | G7 ao vivo |
| ter 27 | 19h50 | Live | | **L2-I** ainda dá tempo → sala | | G8 cadê você |
| ter 27 | no pitch | Oferta | | **O1** oferta | E9 oferta (rascunho) | G9 oferta |

**Fim de semana:** o ATM de julho ensinou a não disparar sexta a domingo. Aqui é um toque só por dia, e o corte do meio-dia de segunda diz se o R3 e o R4 se pagaram.

## Custo (três versões)

R$ 0,05 por toque (Utilidade). Não inscritos ~3.000 por envio; inscritos estimados em ~300 na terça. Se o preço real for o medido no ATM do Marcio (R$ 0,08), a média vai a ~R$ 2.100, ainda dentro do teto.

| | Alta | **Média (em uso)** | Baixa |
|---|---|---|---|
| Não inscritos | 10 envios: ~R$ 1.500 | 7 envios (R2, R3, R4, A1, H1, H2, F1): **~R$ 1.050** | 4 envios (R2, A1, H1, F1): ~R$ 600 |
| Inscritos | ~R$ 280 (com última chamada Marketing) | **~R$ 140** | ~R$ 90 |
| Já gasto | R$ 322 | R$ 322 | R$ 322 |
| **Total do evento** | **~R$ 2.100** | **~R$ 1.510** | **~R$ 1.010** |

## Regras (do ATM do Marcio + base da Elaine)

- **Inscrito x não inscrito** em todo envio do dia 27, nunca no mesmo lote.
- **Um público por lote e saldo lido entre lotes.**
- **Abrir todo link curto antes** e conferir o destino (no ATM do Marcio dois e-mails saíram com a página no lugar do Zoom).
- **A Dra. Elaine sempre na imagem**, identidade branca da foto de perfil (`referencias/perfil_27-10.png`, gerador `pecas/fonte/gera-artes-v7.js`).
- Template de Utilidade: aviso, data, hora, onde, pauta. Sem convite, urgência, oferta, emoji. Nunca "lembrete".
- Base da Elaine: sem holding, blindagem, aula, aluno, professor; **nunca falar em replay**; sem travessão; "Marcio" sem acento.

## Configuração (23/10, 11h30 a 12h)

| Peça | Onde | Situação |
|---|---|---|
| R2 (adiantado de 19h30 para 12h13, pedido do Marcos Paulo) | Infobip 2976, `r2_u2` + `sem_atm_27_r2.jpg` | **FEITO** 23/10 12h13: teste no 1203 e envio para L2+L3 − 22 inscritos − 176 saíram = **3.090 aceitos, 0 rejeitados**, bulkId `sem-atm-27-r2`. Saldo antes R$ 13.492,18. ~R$ 155 |
| R3 sáb 10h · R4 dom 20h | Infobip 2976, `r3_u2` / `r4_u2` | **AGENDADOS** (`agenda_dia.sh`, com data): teste no 1203 às 9h45 e 19h45, lista refeita na hora. ~R$ 150 cada. Mac ligado |
| A1, H1, H2, F1 | Infobip 2976 | mesmo script, agendar na segunda |
| Templates novos `t1`, `f1`, `v1`, `h1i`, `f1i`, `l1i` (`_u1`) | Infobip 2976 | submetidos como Utilidade, **em análise na Meta**. `f1i` e `l1i` com botão de URL variável `o.guardioesdolegado.com.br/{{1}}` (o link curto da sala entra no envio) |
| Lista `[sem-atm-27-2026-10] L2+L3 EMAIL` | AC, lista **643** | 3.176 e-mails da L2 e da L3 (da Infobip People), sem os inscritos; 2.720 ativos no fim da importação |
| L1 em lotes de 20 mil | AC, listas **645** a **649** `[sem-atm-27-2026-10] L1 LOTE 1` a `LOTE 5` (20 mil × 4 + 14.334) | CSV do Victor recebido 23/10 11h55: 94.344 linhas (Marcio 44.254 · Elaine 40.657 · os dois 9.433), 94.334 sem inscritos. Todos já eram contatos do AC: o total da conta foi de 512.593 para 512.606 com 29 mil importados. A lista 644 (primeira tentativa, 26.635) não é usada |
| E1 sex 18h | AC campanha **3639** | AGENDADA · listas 643 + 645 a 649 · teste A/B/C (20% cada, vencedor por abertura em 2 h). Teste enviado para marcospaulo@advmais.com |
| E2 sáb 9h · E3 dom 17h · E4 seg 8h · E5 ter 8h · E6 ter 14h | AC **3640 · 3641 · 3642 · 3643 · 3644** | AGENDADAS · listas 643 + 645 a 649 · mesmo teste A/B/C |
| E7-N ter 18h30 | AC **3645** | RASCUNHO · listas 643 + 645 a 649 · tirar os inscritos antes de soltar |
| E7-I, E8 | | geram quando vier o link da sala: `node pecas/fonte/gera-email-reativacao.js copy/email/html <link-da-sala>` |

HTML de todos: `copy/email/html/` (gerador `pecas/fonte/gera-email-reativacao.js`). Na API v1 do AC, `sdate` é lido em **horário de Brasília** (a tela mostra Chicago, 2 h a menos).

---

# Parte 2 · Copies de API (Infobip 2976)

Molde de todos: cabeçalho de imagem, texto abaixo, botão de URL **Ver detalhes** (ou resposta rápida, quando indicado) e resposta rápida **Sair**. Rodapé: "Para parar de receber mensagens, aperte Sair." Imagens hospedadas em `https://gist.githubusercontent.com/marcospaulo-vss/f22793ba25f3bd9b0c353f39130e44ac/raw/<arquivo>` e guardadas em `copy/api/imagens/`.

## Não inscritos (página)

### R2 · sex 23, 19h30 · assunto novo

| Template | Categoria | Arte | Link |
|---|---|---|---|
| `sem_atm_27_2026_10_r2_u2` | UTILITY, aprovado | `sem_atm_27_r2.jpg` ("Um assunto que eu nunca abri no Seminário.") | `atm1-rtv-api-infobip` |

> Olá! Aqui é a Dra. Elaine Montenegro.
>
> Aviso de agenda: a minha Reunião com os Guardiões do Legado acontece na terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. Pauta: um assunto que não foi abordado no Seminário.
>
> Confira mais informações abaixo.

### R3 · sáb 24, 10h · o inventário do Rafael

| Template | Categoria | Arte | Link |
|---|---|---|---|
| `sem_atm_27_2026_10_r3_u2` | UTILITY, aprovado | `sem_atm_27_r3.jpg` ("Quase metade. Foi o que ficou no inventário.") | `atm1-rtv-api-infobip` |

> Olá! Aqui é a Dra. Elaine Montenegro.
>
> Aviso de agenda: a minha Reunião com os Guardiões do Legado acontece na terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. Pauta: o inventário no caso do Rafael.
>
> Confira mais informações abaixo.

### R4 · dom 25, 20h · o ITCMD

| Template | Categoria | Arte | Link |
|---|---|---|---|
| `sem_atm_27_2026_10_r4_u2` | UTILITY, aprovado | `sem_atm_27_r4.jpg` ("Esperar ficou mais caro.") | `atm1-rtv-api-infobip` |

> Olá! Aqui é a Dra. Elaine Montenegro.
>
> Aviso de agenda: a minha Reunião com os Guardiões do Legado acontece na terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. Pauta: o ITCMD depois da reforma tributária.
>
> Confira mais informações abaixo.

### A1 · seg 26, 17h · é amanhã

| Template | Categoria | Arte | Link |
|---|---|---|---|
| `sem_atm_27_2026_10_m5_u1` | UTILITY, aprovado | `sem_atm_27_m5.jpg` | `atm1-3x3-api-infobip` |

> Olá! Aqui é a Dra. Elaine Montenegro.
>
> Aviso: a minha Reunião com os Guardiões do Legado é amanhã, terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom.
>
> Confira mais informações abaixo.

### H1 · ter 27, 8h · é hoje

| Template | Categoria | Arte | Link |
|---|---|---|---|
| `sem_atm_27_2026_10_m6_u1` | UTILITY, aprovado | `sem_atm_27_m6.jpg` | `atm1-3x3-api-infobip` |

> Olá! Aqui é a Dra. Elaine Montenegro.
>
> Aviso: a minha Reunião com os Guardiões do Legado é hoje, terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom.
>
> Confira mais informações abaixo.

### H2 · ter 27, 14h · hoje às 19h30 (novo)

| Template | Categoria | Arte | Link |
|---|---|---|---|
| `sem_atm_27_2026_10_t1_u1` | a submeter | `sem_atm_27_n6.jpg` | `atm1-3x3-api-infobip` |

> Olá! Aqui é a Dra. Elaine Montenegro.
>
> Atualização de agenda: hoje, terça-feira, 27/10, às 19h30 (horário de Brasília), acontece a minha Reunião com os Guardiões do Legado, pelo Zoom. Pauta: o caso do Rafael e o que as famílias organizadas fazem ainda em vida.
>
> Confira mais informações abaixo.

### F1 · ter 27, 18h30 · falta 1 hora → página (novo)

| Template | Categoria | Arte | Link |
|---|---|---|---|
| `sem_atm_27_2026_10_f1_u1` | a submeter | `sem_atm_27_f1.jpg` (a criar: "Falta 1 hora") | `atm1-3x3-api-infobip` |

> Olá! Aqui é a Dra. Elaine Montenegro.
>
> Aviso: a minha Reunião com os Guardiões do Legado começa em 1 hora, hoje, às 19h30 (horário de Brasília), pelo Zoom. O acesso é enviado para quem faz a inscrição.
>
> Confira mais informações abaixo.

## Inscritos (grupo e sala)

### REC1 e REC2 · seg 26, 17h e ter 27, 14h · recuperação do grupo

Para inscritos que não estão no grupo. Usa o fluxo do onboarding no n8n (toque em Entrar no grupo → Mensagem 1 e Mensagem 2 com o link).

| Template | Categoria | Arte | Botões |
|---|---|---|---|
| `sem_atm_27_2026_10_insc_u2` | UTILITY, aprovado | `sem_atm_27_insc.jpg` | resposta rápida **Entrar no grupo** e **Sair** |

**REC2 pausado** em 26/10 15h35 a pedido do Marcos Paulo (o GRP1 saiu para os 92 fora do grupo às 15h30).

> Olá! Aqui é a Dra. Elaine Montenegro.
>
> Aviso: inscrição registrada na minha Reunião com os Guardiões do Legado, terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom.
>
> Confira mais informações abaixo.

### GRP1 · disparo único · recuperação do grupo com link (novo, 26/10)

Para inscritos que não estão no grupo. Link no corpo e no botão, sem depender do fluxo do n8n.

| Template | Categoria | Arte | Botões |
|---|---|---|---|
| `sem_atm_27_2026_10_grp1_u1` | UTILITY, aprovado 26/10 14h56 | `sem_atm_27_grupo.jpg` | URL **Entrar no grupo** (`sndflw.com/i/sematmout2`) e resposta rápida **Sair** |

> Olá! Aqui é a Dra. Elaine Montenegro.
>
> Aviso para inscritos: a Reunião com os Guardiões do Legado é na terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. O link da sala é enviado no grupo dos inscritos.
>
> Caso ainda não tenha entrado no grupo, o acesso é por aqui: https://sndflw.com/i/sematmout2

### V1 · seg 26, 19h30 · véspera (novo)

| Template | Categoria | Arte | Link |
|---|---|---|---|
| `sem_atm_27_2026_10_v1_u1` | a submeter | `sem_atm_27_m5.jpg` | grupo `sndflw.com/i/sematmout2` |

> Olá! Aqui é a Dra. Elaine Montenegro.
>
> Aviso para inscritos: a Reunião com os Guardiões do Legado é amanhã, terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. O link da sala é enviado no grupo dos inscritos.
>
> Confira mais informações abaixo.

### H1-I · ter 27, 8h · é hoje (novo)

| Template | Categoria | Arte | Link |
|---|---|---|---|
| `sem_atm_27_2026_10_h1i_u1` | a submeter | `sem_atm_27_m6.jpg` | grupo `sndflw.com/i/sematmout2` |

> Olá! Aqui é a Dra. Elaine Montenegro.
>
> Aviso para inscritos: a Reunião com os Guardiões do Legado é hoje, terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. O link da sala é enviado no grupo dos inscritos.
>
> Confira mais informações abaixo.

### F1-I · ter 27, 18h30 · falta 1 hora → sala (novo)

Botão de URL **variável** (o link da sala entra no envio), para não depender do Zoom na aprovação.

| Template | Categoria | Arte | Link |
|---|---|---|---|
| `sem_atm_27_2026_10_f1i_u1` | a submeter | `sem_atm_27_f1.jpg` | sala (Zoom, a receber do Arthur) |

> Olá! Aqui é a Dra. Elaine Montenegro.
>
> Aviso para inscritos: a Reunião com os Guardiões do Legado começa em 1 hora, hoje, às 19h30 (horário de Brasília). O acesso à sala está no botão abaixo.
>
> Confira mais informações abaixo.

### L1-I e L2-I · ter 27, 19h30 e 19h50 · ao vivo → sala (novo)

Mesmo template nos dois horários; muda a arte (L1-I "Ao vivo agora", L2-I "Ainda dá tempo").

| Template | Categoria | Arte | Link |
|---|---|---|---|
| `sem_atm_27_2026_10_l1i_u1` | a submeter | `sem_atm_27_l1.jpg` / `sem_atm_27_l2.jpg` (a criar) | sala (variável) |

> Olá! Aqui é a Dra. Elaine Montenegro.
>
> Aviso para inscritos: a Reunião com os Guardiões do Legado está acontecendo agora, pelo Zoom. O acesso à sala está no botão abaixo.
>
> Confira mais informações abaixo.

### O1 · ter 27, no pitch · oferta

Texto, arte e link dependem da oferta e do checkout do dia (no ATM do Marcio saiu como Utilidade com o botão "Ver opções"). Escrito quando o Arthur passar o link. Marketing só com ordem do Marcos Paulo.

---

# Parte 3 · E-mails (ActiveCampaign)

Remetente: Elaine Montenegro · apoio@advmais.com. HTML no padrão do onboarding (a Dra. Elaine num canto do cabeçalho, botão laranja grande e repetido no fim). Botão: **QUERO PARTICIPAR DA REUNIÃO →**, link `https://o.guardioesdolegado.com.br/atm1-rtv-email` (E1 a E3) e `atm1-3x3-email` (E4 a E7 não inscritos). Lista de exclusão em toda campanha de não inscritos: 640. No AC, agendar 2 h antes (a tela mostra Chicago). Nome: `[sem-atm-27-2026-10] E-MAIL · <peça> · v1`.

## E1 · sex 23/10, 18h · Lembra do Rafael?

- Assuntos: A "Lembra do Rafael?" · B "%FIRSTNAME%, lembra de mim?" · C "A história que eu conto no Seminário"
- Pré-cabeçalho: Terça, 27/10, às 19h30, eu faço uma reunião fechada. Antes, quero te lembrar de uma história.

> %FIRSTNAME%, aqui é a Dra. Elaine Montenegro.
>
> Talvez você se lembre de mim do Seminário de Estruturação Patrimonial da Família. Talvez não lembre de tudo. Mas eu aposto que você lembra do Rafael.
>
> O Rafael herdou dos pais um apartamento na Barra da Tijuca. Um imóvel quitado, construído com uma vida inteira de trabalho. Quando os pais faleceram, começou o inventário: imposto, cartório, advogado, certidões, demora. E uma conta que ninguém tinha feito: para pagar tudo isso, a família precisou de um dinheiro que não tinha.
>
> No fim, o Rafael perdeu quase metade do que os pais construíram. Não por briga, não por erro dele. Por falta de organização.
>
> Eu sempre digo: o patrimônio não destrói as famílias. O que destrói é a falta de organização.
>
> Na terça-feira, 27/10, às 19h30 (horário de Brasília), eu faço uma reunião fechada pelo Zoom com os Guardiões do Legado, para mostrar uma nova oportunidade de proteger o patrimônio da sua família.
>
> **[QUERO PARTICIPAR DA REUNIÃO →]**
>
> É gratuita e é uma noite só. Amanhã eu te conto uma coisa que eu não contei no Seminário.
>
> Um beijo no coração de cada um de vocês. Fiquem com Deus.
> Dra. Elaine Montenegro

## E2 · sáb 24/10, 9h · O que eu não contei

- Assuntos: A "O que eu não contei no Seminário" · B "%FIRSTNAME%, isso não é sorte" · C "Por que os bilionários não fazem inventário"
- Pré-cabeçalho: E não é privilégio de quem tem muito.

> %FIRSTNAME%, ontem eu te lembrei do Rafael. Hoje eu quero te contar o que eu não contei no Seminário.
>
> Odebrecht. Antônio Ermírio de Moraes. Roberto Marinho. Samuel Klein. Essas famílias têm uma coisa em comum: os herdeiros não passaram por inventário.
>
> Não foi sorte. As grandes famílias não transferem o patrimônio. Elas transferem o acesso ao patrimônio, e organizam isso em vida, com a chave na mão de quem construiu.
>
> E aqui está o ponto: isso não é privilégio de quem tem muito. Quem tem pouco é justamente quem não pode perder nada.
>
> Na terça-feira, 27/10, às 19h30 (horário de Brasília), na minha reunião fechada pelo Zoom, eu mostro, sem juridiquês, uma nova oportunidade para fazer isso pela sua família.
>
> **[QUERO PARTICIPAR DA REUNIÃO →]**
>
> Amanhã eu te conto por que isso ficou urgente agora.
>
> Um beijo no coração. Fiquem com Deus.
> Dra. Elaine Montenegro

## E3 · dom 25/10, 17h · O relógio

- Assuntos: A "O relógio que começou a correr" · B "%FIRSTNAME%, a regra mudou" · C "A briga desperta. O imposto marca a hora."
- Pré-cabeçalho: Terça, às 19h30, eu mostro o que dá para fazer agora.

> %FIRSTNAME%, eu prometi te contar por que isso ficou urgente.
>
> A reforma tributária mudou a regra do imposto sobre a herança. O ITCMD vai deixar de ser fixo e passar a ser progressivo, e a alíquota máxima pode sair de 8% para até 21%.
>
> Política muda, governo muda, mas existe uma coisa que não muda: a necessidade de arrecadação. E a herança virou o lugar onde essa conta vai ser cobrada.
>
> A briga da família desperta. O imposto marca a hora.
>
> Na terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom, eu mostro o que dá para fazer agora, enquanto a regra antiga ainda vale.
>
> **[QUERO PARTICIPAR DA REUNIÃO →]**
>
> Um beijo no coração. Fiquem com Deus.
> Dra. Elaine Montenegro

## E4 · seg 26/10, 8h · Amanhã

- Assuntos: A "Amanhã, às 19h30" · B "%FIRSTNAME%, é amanhã" · C "Uma noite só"
- Pré-cabeçalho: A minha reunião fechada com os Guardiões do Legado é amanhã, pelo Zoom.

> %FIRSTNAME%, é amanhã. Terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom, eu abro a minha reunião fechada com os Guardiões do Legado.
>
> Nesses últimos dias eu te contei a história do Rafael, o que as grandes famílias fazem e por que a reforma mudou a hora de agir. Amanhã eu junto tudo e te mostro, sem juridiquês, uma nova oportunidade para proteger o patrimônio da sua família.
>
> **[QUERO PARTICIPAR DA REUNIÃO →]**
>
> O link chega só para quem se inscreve.
>
> Um beijo no coração. Fiquem com Deus.
> Dra. Elaine Montenegro

## E5 · ter 27/10, 8h · É hoje

- Assuntos: A "É hoje, às 19h30" · B "%FIRSTNAME%, hoje à noite" · C "Você faria uma cirurgia sem diagnóstico?"
- Pré-cabeçalho: A reunião fechada com os Guardiões do Legado é hoje, pelo Zoom.

> %FIRSTNAME%, é hoje. Às 19h30 (horário de Brasília), pelo Zoom.
>
> Você faria uma cirurgia sem diagnóstico? Então não organize o patrimônio da sua família sem antes entender o que está em jogo. É isso que eu vou te mostrar hoje.
>
> **[QUERO PARTICIPAR DA REUNIÃO →]**
>
> Um beijo no coração. Fiquem com Deus.
> Dra. Elaine Montenegro

## E6 · ter 27/10, 14h · A decisão (não inscritos)

- Assuntos: A "Hoje, 19h30: o que eu faria no seu lugar" · B "%FIRSTNAME%, uma hora da sua noite" · C "Depois vira nunca"
- Pré-cabeçalho: Uma hora hoje à noite, das 19h30 às 20h30.

> %FIRSTNAME%, se eu estivesse no seu lugar, separaria uma hora hoje, das 19h30 às 20h30 (horário de Brasília).
>
> "Depois eu vejo" foi o que a família do Rafael disse durante anos. A conta chegou antes do depois.
>
> **[QUERO PARTICIPAR DA REUNIÃO →]**
>
> Um beijo no coração. Fiquem com Deus.
> Dra. Elaine Montenegro

## E7 · ter 27/10, 18h30 · Falta 1 hora (duas campanhas)

- Assuntos: A "Falta 1 hora" · B "Começo às 19h30" · C "%FIRSTNAME%, falta pouco"
- Pré-cabeçalho: Às 19h30 eu abro a sala.

**E7-I (inscritos, lista 640, botão para a sala):**
> %FIRSTNAME%, daqui a uma hora eu começo a Reunião com os Guardiões do Legado. O seu acesso está aqui embaixo. Chegue uns minutinhos antes.
>
> **[ENTRAR NA SALA →]**
>
> Dra. Elaine Montenegro

**E7-N (não inscritos, sem a 640, botão para a página):**
> %FIRSTNAME%, daqui a uma hora eu começo a Reunião com os Guardiões do Legado. Ainda dá tempo de se inscrever e receber o acesso.
>
> **[QUERO PARTICIPAR DA REUNIÃO →]**
>
> Dra. Elaine Montenegro

## E8 · ter 27/10, 19h30 · Comecei (só inscritos)

- Assuntos: A "Comecei" · B "Estou ao vivo agora" · C "%FIRSTNAME%, já comecei"
- Pré-cabeçalho: Entre agora, a sala está aberta.

> %FIRSTNAME%, já comecei. Entre agora.
>
> **[ENTRAR AGORA →]**
>
> Dra. Elaine Montenegro

## E9 · ter 27/10, no pitch · oferta (só inscritos)

Rascunho. Sai quando o Marcos Paulo mandar, com o link do checkout do Arthur.

---

# Parte 4 · Grupos antigos

Frente Grupo (SendFlow), disparada pelo Marcos Paulo **nos grupos antigos dos Seminários** (as pessoas já estão lá e já participaram; não é boas-vindas). Objetivo: inscrição na página, nunca o link da sala. **Régua completa, com as copies e o link `o.guardioesdolegado.com.br/atm1-grupo`, em [[projetos/grupo-participa/elaine/atm-27-2026-10/copy/grupo/regua|copy/grupo/regua]] e na aba GRUPO da planilha** (23/10, 17h55). Sem `@all`, sem renomear os grupos.

| Peça | Quando | O quê |
|---|---|---|
| GA1 | sex 23, 19h30 | Volta ao grupo + convite |
| GA2 | sáb 24, 10h | O Rafael (texto; sem áudio) |
| GA3 | dom 25, 18h | Enquete: a família saberia o que fazer? |
| GA4 | dom 25, 20h15 | O relógio (ITCMD) |
| GA5 | seg 26, 17h | É amanhã |
| GA6 | ter 27, 8h | É hoje |
| GA7 | ter 27, 14h | Hoje às 19h30 |
| GA8 | ter 27, 18h30 | Falta 1 hora |
| GA9 | ter 27, 19h30 | Começou, ainda dá tempo |

O grupo novo (`sndflw.com/i/sematmout2`) recebe só os inscritos: a boas-vindas fixada ([[projetos/grupo-participa/elaine/atm-27-2026-10/copy/onboarding/grupo|copy/onboarding/grupo]]) e, no dia, o link da sala.

---|---|---|
| G1 | sex 23, 19h30 | Boas-vindas fixada |
| G2 / G2-T | sáb 24, 10h | Áudio da Dra. Elaine (ou texto de reserva) |
| G3 | dom 25, 18h | Enquete: a família saberia o que fazer? |
| G4 | dom 25, 20h15 | O relógio (ITCMD) |
| G5 | seg 26, 17h | É amanhã |
| G6 | ter 27, 8h | É hoje + nome do grupo |
| G7 | ter 27, 18h30 | Falta 1 hora + nome do grupo |
| G8 | ter 27, 19h20 | Sala aberta (link da sala) |
| G9 | ter 27, 19h30 | Ao vivo (link da sala) |
| G10 | ter 27, 19h45 | Cadê você? (link da sala) |
| G11 | no pitch | Oferta (link do checkout) |

---|---|---|
| G1 | sex 23, 19h30 | Boas-vindas fixada (onboarding) |
| G2 | sáb 24, 10h | Áudio da Dra. Elaine (até 1 min): quem ela é, o caso do Rafael em 3 frases, "terça eu te mostro o que dá para fazer antes". **Gravar com ela** |
| G3 | seg 26, 17h | "Guardiões, é amanhã! Terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. O link da sala sai aqui no grupo amanhã, às 19h20. Separe uma hora sem interrupção." |
| G4 | ter 27, 8h | "É hoje, guardiões! Às 19h30 (horário de Brasília), pelo Zoom. O link sai aqui às 19h20." |
| G5 | ter 27, 18h30 | Nome do grupo: "FALTA 1 HORA". Texto: "Falta 1 hora. Às 19h20 eu deixo o link da sala aqui." |
| G6 | ter 27, 19h20 | Descrição com o link + "A sala está aberta: <link da sala>. Entre agora para pegar um bom lugar." |
| G7 | ter 27, 19h30 | Nome: "AO VIVO AGORA". Texto: "Começamos! <link da sala>" |
| G8 | ter 27, 19h45 | "Cadê você? A Dra. Elaine já está falando do caso do Rafael. <link da sala>" |
| G9 | no pitch | Oferta, com o link do checkout |

---

# Parte 5 · O que falta

| O quê | Quem | Trava |
|---|---|---|
| Link da sala (Zoom) do dia 27 | Arthur | F1-I, L1-I, L2-I, E7-I, E8, G6 a G8 |
| Oferta e link do checkout | Arthur | O1, E9, G9 |
| Ligar a automação 630 no construtor do AC | Marcos Paulo | e-mail de onboarding |
| Áudio da Dra. Elaine (G2) | Marcos Paulo / Elaine | G2 |
| Artes novas: `f1`, `l1`, `l2` | Claude | F1, F1-I, L1-I, L2-I |
