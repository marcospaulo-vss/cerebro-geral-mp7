---
tipo: plano
projeto: sem-atm-27-2026-10
canal: API (Infobip, número da Dra. Elaine, final 2976)
status: rascunho para revisão do Marcos Paulo
atualizado: 2026-10-22
fonte: empresa/projetos/2026-10-atm-elaine-1/concepcao.md (as 4 etapas do ATM); templates do ATM 1 na Infobip (sematm_out26_bytheway, sematm_3c_dia1, sematm_evento_d1, sematm_out26_3aocubov3); planilha "Links e UTM's", aba Seminário ATM; empresa/mentores/elaine-montenegro.md; cerebros_referencias/Leandro_Ladeira/frameworks/05; cerebros_referencias/Erico_Rocha/frameworks/08
---

# Estratégia de API · ATM 2 da Dra. Elaine (22 a 27/10)

Voltar: [[projetos/grupo-participa/elaine/atm-2-2026-10/README|ATM 2 Elaine]]. E-mail é outro público e outro arquivo: [[projetos/grupo-participa/elaine/atm-2-2026-10/planos/email|estratégia de e-mail]]. O que o inscrito recebe: [[projetos/grupo-participa/elaine/atm-2-2026-10/onboarding|onboarding]].

## 1. Em uma tela

| | |
|---|---|
| **Público** | L2 base quente (by the way, quem foi ao pré-checkout): **1.469** · L3 MQL: **1.757**. Total **3.226** telefones, já na Infobip com as tags `[sem-atm-27-2026-10] L2 BASE QUENTE` (id 624) e `[sem-atm-27-2026-10] L3 MQL` (id 626), desde 22/10 10h40 |
| **Ferramenta** | Sempre a **Infobip**, número da Dra. Elaine (final 2976). O 1864 está FLAGGED: não usar para envio em massa |
| **Objetivo** | Inscrição na página. Quem se inscreve recebe o onboarding e o grupo |
| **Regra de ouro** | **Antes de todo envio, tirar quem já se inscreveu** (lista 640 do AC e planilha de leads), quem tocou em Sair e a blocklist. Só quem **não** se inscreveu recebe o link da página |
| **Fases** (modelo do ATM 1, gp-operacoes) | Reativação (22 a 25), By the way (23, só L2), 3 ao cubo (26 e 27 de manhã). A régua do dia da live ("falta 1 hora", "ao vivo") fica fora: você faz na hora da live |
| **Peças** | Toda mensagem leva **imagem**, na identidade da capa do grupo: a Dra. Elaine, a ação na arte e a data pequena embaixo |
| **Voz** | Primeira pessoa dela, "Aqui é a Dra. Elaine Montenegro" (o molde que passou como Utilidade no ATM 1) |

## 2. Linha do tempo

| Dia | Hora | Fase | Peça | Para quem | Formato da arte (teste) | Link (encurtado da planilha) |
|---|---|---|---|---|---|---|
| **qui 22/10** | 19h00 | Reativação | **C1** · Lembra de mim? | L2 + L3 | **Quadrado 1:1** | `o.guardioesdolegado.com.br/atm1-rtv-api-infobip` |
| **sex 23/10** | 10h00 | By the way | **BTW** · Um caso real (vídeo do caso) | só L2 | **Retangular 1,91:1** | `o.guardioesdolegado.com.br/atm1-btw-api-infobip` |
| **sex 23/10** | 10h00 | Reativação | **C2** · O que eu não contei no Seminário | só L3 | **Retangular 1,91:1** | `atm1-rtv-api-infobip` |
| **sáb 24/10** | 10h00 | Reativação | **C3** · O relógio começou a correr | L2 + L3 | **Vertical, foto grande** | `atm1-rtv-api-infobip` |
| **dom 25/10** | 18h00 | Reativação | **C4** · Você vai só saber, ou vai fazer? | L2 + L3 | **Vertical, texto grande** | `atm1-rtv-api-infobip` |
| **seg 26/10** | 10h00 | 3 ao cubo | **C5** · Amanhã, 19h30 | L2 + L3 | o formato que vencer (padrão: quadrado) | `o.guardioesdolegado.com.br/atm1-3x3-api-infobip` |
| **ter 27/10** | 09h00 | 3 ao cubo | **C6** · É hoje, 19h30 | L2 + L3 | o formato que vencer (padrão: quadrado) | `atm1-3x3-api-infobip` |

Todos sem os inscritos. Teste no final 1203 de 15 a 10 minutos antes de cada envio.

**Fim de semana:** o ATM de julho aprendeu "nunca disparar sexta nem fim de semana". Você pediu disparo todo dia, então sexta, sábado e domingo estão na régua. O C4 de domingo vai às 18h, horário em que a base 50+ costuma estar no celular. Se o sábado e o domingo entregarem pouco, a gente corta.

## 3. O teste de formato

Um formato por dia, sempre com a mesma identidade, para descobrir qual converte mais:

| Dia | Formato | Arte |
|---|---|---|
| qui 22 | **Quadrado 1:1** (o da capa do grupo: ela no círculo, frase com brilho embaixo) | `sem_atm_27_c1` |
| sex 23 | **Retangular 1,91:1** (frase à esquerda no preto, ela à direita) | `sem_atm_27_c2` (L3) · `sem_atm_27_btw` (L2) |
| sáb 24 | **Vertical 4:5, foto grande** (ela ocupa o quadro) | `sem_atm_27_c3` |
| dom 25 | **Vertical 4:5, texto grande** (a frase manda, ela menor) | `sem_atm_27_c4` |
| seg 26 e ter 27 | **O vencedor** | `sem_atm_27_c5`, `sem_atm_27_c6` (prontas em quadrado; refaço no vencedor) |

**Como medir:** cliques no link por envio (relatório da Infobip) e inscrições que chegam na planilha de leads com `utm_source=infobip` nas 3 horas seguintes, divididas pelos envios entregues. O link encurtado é o mesmo na fase inteira, então o corte é por horário. O dia e o horário também mudam de um envio para outro: é um teste direcional, não um A/B puro. Se quiser A/B puro, dividimos a base de cada dia ao meio, com dois formatos.

![[projetos/grupo-participa/elaine/atm-2-2026-10/pecas/artes/sem_atm_27_c1.jpg]]

## 4. Nomes para copiar

| Peça | Template Infobip (Marketing, a história) | Template Infobip (aviso, tenta Utilidade) | Disparo (bulk) |
|---|---|---|---|
| C1 | `sem_atm_27_2026_10_c1_mkt` | `sem_atm_27_2026_10_c1_u1` | `[sem-atm-27-2026-10] API · C1 · L2+L3 · v1` |
| BTW | `sem_atm_27_2026_10_btw_mkt` | `sem_atm_27_2026_10_btw_u1` | `[sem-atm-27-2026-10] API · BTW · L2 · v1` |
| C2 | `sem_atm_27_2026_10_c2_mkt` | `sem_atm_27_2026_10_c2_u1` | `[sem-atm-27-2026-10] API · C2 · L3 · v1` |
| C3 | `sem_atm_27_2026_10_c3_mkt` | `sem_atm_27_2026_10_c3_u1` | `[sem-atm-27-2026-10] API · C3 · L2+L3 · v1` |
| C4 | `sem_atm_27_2026_10_c4_mkt` | `sem_atm_27_2026_10_c4_u1` | `[sem-atm-27-2026-10] API · C4 · L2+L3 · v1` |
| C5 | `sem_atm_27_2026_10_c5_mkt` | `sem_atm_27_2026_10_c5_u1` | `[sem-atm-27-2026-10] API · C5 · L2+L3 · v1` |
| C6 | `sem_atm_27_2026_10_c6_mkt` | `sem_atm_27_2026_10_c6_u1` | `[sem-atm-27-2026-10] API · C6 · L2+L3 · v1` |

Todos com **cabeçalho de imagem** (a arte do dia), **botão de URL** "Quero participar" (no BTW, "Fazer inscrição") para o link encurtado da fase e botão de resposta rápida **"Parar mensagens"**.

## 5. Textos

A história é a do Rafael, que ela conta no Seminário, em capítulos: cada um gera valor sozinho e deixa um gancho para o próximo. A ordem segue a regra da base: **a briga da família desperta, o imposto marca a hora**.

### C1 · qui 22/10, 19h · Lembra de mim? (quadrado)

![[projetos/grupo-participa/elaine/atm-2-2026-10/pecas/artes/sem_atm_27_c1.jpg]]

**`_mkt`**
> Lembra de mim? Aqui é a Dra. Elaine Montenegro, do Seminário de Estruturação Patrimonial da Família. Foi lá que eu contei a história do Rafael, que herdou o apartamento dos pais na Barra e perdeu quase metade dele no inventário.
>
> Na terça-feira, 27/10, às 19h30 (horário de Brasília), eu faço uma reunião fechada pelo Zoom para mostrar uma nova oportunidade de proteger o patrimônio da sua família, antes que essa história se repita na sua casa.
>
> Toque em Quero participar e faça a sua inscrição. É gratuita.

**`_u1`**
> Olá! Aqui é a Dra. Elaine Montenegro, do Seminário de Estruturação Patrimonial da Família. Passando para avisar que a minha Reunião com os Guardiões do Legado está agendada para terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. Confira mais informações abaixo.

### BTW · sex 23/10, 10h · Um caso real (retangular, só L2)

![[projetos/grupo-participa/elaine/atm-2-2026-10/pecas/artes/sem_atm_27_btw.jpg]]

O by the way do ATM 1 (`sematm_out26_bytheway`), para quem já foi ao pré-checkout. Vídeo do caso: `https://s.guardioesdolegado.com.br/youtube` (o mesmo de 13/10: conferir se continua no ar).

**`_mkt`**
> Olá, aqui é a Dra. Elaine Montenegro.
>
> Gravei um caso real que eu preciso que você veja: um jovem, filho único, que deveria herdar sozinho o apartamento que os pais garantiram que seria só dele, e mesmo assim perdeu quase metade do valor só para conseguir ficar com o que já era dele. Não por falta de patrimônio, mas por falta de estrutura.
>
> Assista, são poucos minutos 👇
> https://s.guardioesdolegado.com.br/youtube
>
> Na terça-feira, 27/10, às 19h30 (horário de Brasília), eu vou mostrar ao vivo, pelo Zoom, como impedir que isso aconteça com a sua família. Toque em Fazer inscrição para não perder.

**`_u1`**
> Olá! Aqui é a Dra. Elaine Montenegro. Passando para avisar que a minha Reunião com os Guardiões do Legado é na terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. Antes, deixo um caso real para você assistir: https://s.guardioesdolegado.com.br/youtube

### C2 · sex 23/10, 10h · O que eu não contei no Seminário (retangular, só L3)

![[projetos/grupo-participa/elaine/atm-2-2026-10/pecas/artes/sem_atm_27_c2.jpg]]

**`_mkt`**
> Tem uma coisa que eu não contei no Seminário. Muitas das famílias mais ricas do Brasil nunca passaram por um inventário. Não foi sorte: elas organizaram tudo em vida. E isso não é privilégio de quem tem muito. Quem tem pouco é justamente quem não pode perder nada.
>
> Na terça-feira, 27/10, às 19h30 (horário de Brasília), eu mostro como numa reunião fechada pelo Zoom, com uma nova oportunidade para proteger o patrimônio da sua família.
>
> Toque em Quero participar e faça a sua inscrição.

**`_u1`**
> Olá! Aqui é a Dra. Elaine Montenegro. Passando para atualizar: a minha Reunião com os Guardiões do Legado é na terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. Confira mais informações abaixo.

### C3 · sáb 24/10, 10h · O relógio (vertical, foto grande)

![[projetos/grupo-participa/elaine/atm-2-2026-10/pecas/artes/sem_atm_27_c3.jpg]]

**`_mkt`**
> A reforma tributária mudou a regra do imposto sobre a herança: o ITCMD vai ficar progressivo e pode chegar a 21%. A briga da família desperta, mas é o imposto que marca a hora.
>
> Na terça-feira, 27/10, às 19h30 (horário de Brasília), na minha reunião fechada pelo Zoom, eu mostro o que dá para fazer agora, enquanto a regra antiga ainda vale.
>
> Toque em Quero participar e faça a sua inscrição.

**`_u1`**
> Olá! Aqui é a Dra. Elaine Montenegro. Passando para avisar: terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom, é a minha Reunião com os Guardiões do Legado. Confira mais informações abaixo.

### C4 · dom 25/10, 18h · Você vai só saber, ou vai fazer? (vertical, texto grande)

![[projetos/grupo-participa/elaine/atm-2-2026-10/pecas/artes/sem_atm_27_c4.jpg]]

**`_mkt`**
> Em todos esses anos eu conheci três tipos de família: as que ignoram, as que adiam ("depois eu vejo") e as que resolvem. O grupo que mais me preocupa é o das que adiam, porque o tempo e o imposto não esperam.
>
> Na terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom, eu mostro o caminho de quem resolve.
>
> Você vai só saber o que precisa ser feito, ou vai fazer? Toque em Quero participar.

**`_u1`**
> Olá! Aqui é a Dra. Elaine Montenegro. Passando para lembrar que a minha Reunião com os Guardiões do Legado é nesta terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. Confira mais informações abaixo.

### C5 · seg 26/10, 10h · Amanhã, 19h30 (3 ao cubo)

![[projetos/grupo-participa/elaine/atm-2-2026-10/pecas/artes/sem_atm_27_c5.jpg]]

**`_mkt`**
> Amanhã, às 19h30 (horário de Brasília), eu faço a minha reunião fechada pelo Zoom com os Guardiões do Legado.
>
> É uma noite só, sem juridiquês, para eu te mostrar uma nova oportunidade de proteger o patrimônio da sua família.
>
> Toque em Quero participar e faça a sua inscrição. O link chega só para quem se inscreve.

**`_u1`**
> Olá! Aqui é a Dra. Elaine Montenegro. Passando para avisar que a minha Reunião com os Guardiões do Legado é amanhã, terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. Confira mais informações abaixo.

### C6 · ter 27/10, 9h · É hoje, 19h30 (3 ao cubo)

![[projetos/grupo-participa/elaine/atm-2-2026-10/pecas/artes/sem_atm_27_c6.jpg]]

**`_mkt`**
> É hoje, às 19h30 (horário de Brasília), pelo Zoom: a minha Reunião com os Guardiões do Legado.
>
> Você faria uma cirurgia sem diagnóstico? Então não organize o patrimônio da sua família sem antes entender o que está em jogo. É isso que eu te mostro hoje.
>
> Toque em Quero participar, faça a sua inscrição e receba o link.

**`_u1`**
> Olá! Aqui é a Dra. Elaine Montenegro. Passando para avisar que a minha Reunião com os Guardiões do Legado é hoje, terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. Confira mais informações abaixo.

## 6. Custo (Infobip cobra por envio)

| Cenário | Envios (7 peças, sem descontar inscritos) | Total |
|---|---|---|
| Tudo Marketing (a história inteira) | ~19.400 × R$ 0,49 | ~R$ 9.500 |
| **Recomendado:** C1 a C4 e BTW Marketing (a história) + C5 e C6 aviso (Utilidade) | ~12.900 × R$ 0,49 + ~6.450 × R$ 0,08 | **~R$ 6.840** |
| Tudo aviso (Utilidade, sem história) | ~19.400 × R$ 0,08 | ~R$ 1.550 |

O total cai à medida que a base se inscreve. Os `_u1` são para Utilidade, mas a Meta decide: conferir a categoria final antes de cada envio e só soltar Marketing com a sua ordem. Referência: o ATM Marcio gastou ~R$ 4.100 de API, ~R$ 7,50 por inscrito.

## 7. Antes de cada envio (checklist)

1. Baixar os inscritos (lista 640 + planilha de leads) e tirar da tag do dia. Também quem tocou em Parar mensagens e a blocklist.
2. Conferir: template aprovado e categoria, imagem certa, link encurtado da fase, número 2976.
3. Teste no final 1203, de 15 a 10 minutos antes.
4. Disparar, ler o saldo antes e depois e registrar com a skill `registro-disparo-api` (aba API da planilha + `notas.md`).
