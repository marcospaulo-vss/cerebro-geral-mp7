---
tipo: plano
projeto: sem-atm-27-2026-10
canal: API (Infobip, número da Dra. Elaine, final 2976)
status: v2 (22/10 11h) · 2 disparos por dia, rascunho para aprovação do Marcos Paulo
atualizado: 2026-10-22
fonte: empresa/projetos/2026-10-atm-elaine-1/concepcao.md (reativação, by the way, 3 ao cubo); templates do ATM 1 na Infobip (sematm_out26_bytheway, sematm_evento_d1, sematm_out26_3aocubov3); planilha "Links e UTM's", aba Seminário ATM; empresa/mentores/elaine-montenegro.md; cerebros_referencias/Leandro_Ladeira/frameworks/05; cerebros_referencias/Erico_Rocha/frameworks/08
---

# Estratégia de API · reativação do ATM 2 da Dra. Elaine (22 a 27/10)

Voltar: [[projetos/grupo-participa/elaine/atm-2-2026-10/README|ATM 2 Elaine]]. E-mail: [[projetos/grupo-participa/elaine/atm-2-2026-10/planos/email|estratégia de e-mail]].

## 1. A estratégia em uma tela

| | |
|---|---|
| **Público** | L2 base quente (1.469) + L3 MQL (1.757) = **3.226 telefones**, na Infobip com as tags `[sem-atm-27-2026-10] L2 BASE QUENTE` e `[sem-atm-27-2026-10] L3 MQL` |
| **Ritmo** | **2 disparos por dia, um de manhã e um de noite**, de hoje (22) até o dia da reunião (27). 12 envios. O horário muda a cada dia para descobrir a melhor hora |
| **Manhã** | **O capítulo**: a história que gera valor e faz a pessoa lembrar da Dra. Elaine (o Rafael, o que ela não contou, o relógio da reforma, as três famílias). É a mensagem forte do dia |
| **Noite** | **O lembrete**: curto, uma frase da Dra. Elaine que retoma o capítulo da manhã + data, hora e o botão. É a mensagem barata do dia |
| **Regra** | Antes de **todo** envio, tirar quem já se inscreveu (lista 640 e planilha de leads), quem tocou em "Parar mensagens" e a blocklist. Só quem **não** se inscreveu recebe o link da página |
| **Teste** | **Horário** (12 horários diferentes) e **formato da arte** (quadrado, retangular, vertical com foto e vertical com texto, cada um 3 vezes, de manhã e de noite) |
| **Fases** (ATM 1) | Reativação 22 a 25 · By the way 23 (só L2, o vídeo do caso) · 3 ao cubo 26 e 27 |
| **Fora** | Copies de inscrição (onboarding) e a régua da hora da live ("falta 1 hora", "ao vivo"): ficam com você |

## 2. A programação (22 a 27/10)

| Dia | Hora | Peça | O que diz | Arte (formato) | Link encurtado |
|---|---|---|---|---|---|
| **qui 22** | **14h00** | M1 · capítulo 1 | Lembra de mim? A história do Rafael | `m1` (quadrado) | `atm1-rtv-api-infobip` |
| qui 22 | **20h00** | N1 · lembrete | Terça, 27/10, às 19h30 | `n1` (retangular) | `atm1-rtv-api-infobip` |
| **sex 23** | **09h00** | M2 · capítulo 2 (L3) | O que eu não contei no Seminário | `m2` (vertical, foto) | `atm1-rtv-api-infobip` |
| sex 23 | 09h00 | BTW · by the way (L2) | Um caso real, o vídeo | `btw` (vertical, foto) | `atm1-btw-api-infobip` |
| sex 23 | **19h30** | N2 · lembrete | Quem tem pouco não pode perder nada | `n2` (vertical, texto) | `atm1-rtv-api-infobip` |
| **sáb 24** | **10h00** | M3 · capítulo 3 | O relógio começou a correr (a reforma) | `m3` (quadrado) | `atm1-rtv-api-infobip` |
| sáb 24 | **18h00** | N3 · lembrete | A briga desperta. O imposto marca a hora | `n3` (retangular) | `atm1-rtv-api-infobip` |
| **dom 25** | **11h00** | M4 · capítulo 4 | Você vai só saber, ou vai fazer? (as três famílias) | `m4` (vertical, texto) | `atm1-rtv-api-infobip` |
| dom 25 | **20h30** | N4 · lembrete | O patrimônio não destrói as famílias | `n4` (vertical, foto) | `atm1-rtv-api-infobip` |
| **seg 26** | **08h00** | M5 · 3 ao cubo | Amanhã, 19h30 | `m5` (quadrado) | `atm1-3x3-api-infobip` |
| seg 26 | **19h00** | N5 · 3 ao cubo | Falta 1 dia. Uma noite só | `n5` (retangular) | `atm1-3x3-api-infobip` |
| **ter 27** | **09h00** | M6 · 3 ao cubo | É hoje, às 19h30 | `m6` (vertical, foto) | `atm1-3x3-api-infobip` |
| ter 27 | **13h00** | N6 · 3 ao cubo | Hoje à noite, 19h30 | `n6` (quadrado) | `atm1-3x3-api-infobip` |

Links completos: `https://o.guardioesdolegado.com.br/<slug>`. Teste no final 1203 de 15 a 10 minutos antes de cada envio.

**Hoje (22):** o envio das 14h depende de a Meta aprovar os templates a tempo (de minutos a horas). Se não der, o M1 sai às 20h e o N1 vira o lembrete de sexta de manhã.

**Agendamento:** a Infobip ignora o horário agendado pela API (`sendAt`). Os envios saem na hora certa por script, depois do teste no 1203.

## 3. Os textos

Template: cabeçalho de **imagem** (a arte do envio), botão de URL **"Quero participar"** (no BTW, **"Fazer inscrição"**) e resposta rápida **"Parar mensagens"**. Sempre na primeira pessoa da Dra. Elaine.

### Manhã (capítulos, Marketing)

| Peça | Template | Texto |
|---|---|---|
| **M1** · qui 14h | `sem_atm_27_2026_10_m1_mkt` | Lembra de mim? Aqui é a Dra. Elaine Montenegro, do Seminário de Estruturação Patrimonial da Família. Foi lá que eu contei a história do Rafael, que herdou o apartamento dos pais na Barra e perdeu quase metade dele no inventário. / Na terça-feira, 27/10, às 19h30 (horário de Brasília), eu faço uma reunião fechada pelo Zoom para mostrar uma nova oportunidade de proteger o patrimônio da sua família, antes que essa história se repita na sua casa. / Toque em Quero participar e faça a sua inscrição. É gratuita. |
| **M2** · sex 9h (L3) | `sem_atm_27_2026_10_m2_mkt` | Tem uma coisa que eu não contei no Seminário. Muitas das famílias mais ricas do Brasil nunca passaram por um inventário. Não foi sorte: elas organizaram tudo em vida. E isso não é privilégio de quem tem muito. / Na terça-feira, 27/10, às 19h30 (horário de Brasília), eu mostro como, numa reunião fechada pelo Zoom. / Toque em Quero participar e faça a sua inscrição. |
| **BTW** · sex 9h (L2) | `sem_atm_27_2026_10_btw_mkt` | Olá, aqui é a Dra. Elaine Montenegro. / Gravei um caso real que eu preciso que você veja: um jovem, filho único, que deveria herdar sozinho o apartamento dos pais e mesmo assim perdeu quase metade do valor só para ficar com o que já era dele. Não por falta de patrimônio, mas por falta de estrutura. / Assista, são poucos minutos 👇 https://s.guardioesdolegado.com.br/youtube / Na terça-feira, 27/10, às 19h30 (horário de Brasília), eu mostro ao vivo, pelo Zoom, como impedir que isso aconteça com a sua família. Toque em Fazer inscrição. |
| **M3** · sáb 10h | `sem_atm_27_2026_10_m3_mkt` | A reforma tributária mudou a regra do imposto sobre a herança: o ITCMD vai ficar progressivo e pode chegar a 21%. A briga da família desperta, mas é o imposto que marca a hora. / Na terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom, eu mostro o que dá para fazer agora, enquanto a regra antiga ainda vale. / Toque em Quero participar e faça a sua inscrição. |
| **M4** · dom 11h | `sem_atm_27_2026_10_m4_mkt` | Em todos esses anos eu conheci três tipos de família: as que ignoram, as que adiam ("depois eu vejo") e as que resolvem. O grupo que mais me preocupa é o das que adiam, porque o tempo e o imposto não esperam. / Na terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom, eu mostro o caminho de quem resolve. / Você vai só saber o que precisa ser feito, ou vai fazer? Toque em Quero participar. |
| **M5** · seg 8h | `sem_atm_27_2026_10_m5_mkt` | Amanhã, às 19h30 (horário de Brasília), eu faço a minha reunião fechada pelo Zoom com os Guardiões do Legado. / É uma noite só, sem juridiquês, para eu te mostrar uma nova oportunidade de proteger o patrimônio da sua família. / Toque em Quero participar. O link chega só para quem se inscreve. |
| **M6** · ter 9h | `sem_atm_27_2026_10_m6_mkt` | É hoje, às 19h30 (horário de Brasília), pelo Zoom: a minha Reunião com os Guardiões do Legado. / Você faria uma cirurgia sem diagnóstico? Então não organize o patrimônio da sua família sem antes entender o que está em jogo. É isso que eu te mostro hoje. / Toque em Quero participar e receba o link. |

### Noite (lembretes curtos, aviso para tentar Utilidade)

O molde é o do ATM 1, que passou como Utilidade ("Olá! Aqui é a Dra. Elaine Montenegro. Passando para avisar..."). A frase de efeito fica na **arte**; o texto é só o aviso.

| Peça | Template | Texto |
|---|---|---|
| **N1** · qui 20h | `sem_atm_27_2026_10_n1_u1` | Olá! Aqui é a Dra. Elaine Montenegro, do Seminário de Estruturação Patrimonial da Família. Passando para avisar que a minha Reunião com os Guardiões do Legado é na terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. Confira mais informações abaixo. |
| **N2** · sex 19h30 | `sem_atm_27_2026_10_n2_u1` | Olá! Aqui é a Dra. Elaine Montenegro. Passando para lembrar que a minha Reunião com os Guardiões do Legado é na terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. Confira mais informações abaixo. |
| **N3** · sáb 18h | `sem_atm_27_2026_10_n3_u1` | Olá! Aqui é a Dra. Elaine Montenegro. Passando para avisar: faltam 3 dias para a minha Reunião com os Guardiões do Legado, terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. Confira mais informações abaixo. |
| **N4** · dom 20h30 | `sem_atm_27_2026_10_n4_u1` | Olá! Aqui é a Dra. Elaine Montenegro. Passando para lembrar que a minha Reunião com os Guardiões do Legado é nesta terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. Confira mais informações abaixo. |
| **N5** · seg 19h | `sem_atm_27_2026_10_n5_u1` | Olá! Aqui é a Dra. Elaine Montenegro. Passando para avisar que a minha Reunião com os Guardiões do Legado é amanhã, terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. Confira mais informações abaixo. |
| **N6** · ter 13h | `sem_atm_27_2026_10_n6_u1` | Olá! Aqui é a Dra. Elaine Montenegro. Passando para avisar que a minha Reunião com os Guardiões do Legado é hoje, às 19h30 (horário de Brasília), pelo Zoom. Confira mais informações abaixo. |

Se a Meta mandar algum `_u1` para Marketing, ele sai como Marketing (com a sua ordem) ou é cortado.

**Nome do disparo (bulk) na Infobip:** `[sem-atm-27-2026-10] API · <peça> · <lista> · v1` (ex.: `[sem-atm-27-2026-10] API · M1 · L2+L3 · v1`).

## 4. As artes

Na identidade da capa do grupo: fundo claro que vira preto, círculo e telhado laranja, a Dra. Elaine recortada em alta resolução, frase branca com brilho, a ação ("Toque em Quero participar") e a data pequena embaixo. Arquivos em `pecas/artes/sem_atm_27_<peça>.jpg`, gerador `pecas/fonte/gera-artes.js`.

| Formato | Peças |
|---|---|
| Quadrado 1:1 | M1 (qui 14h) · M3 (sáb 10h) · M5 (seg 8h) · N6 (ter 13h) |
| Retangular 1,91:1 | N1 (qui 20h) · N3 (sáb 18h) · N5 (seg 19h) |
| Vertical 4:5, foto grande | M2 e BTW (sex 9h) · N4 (dom 20h30) · M6 (ter 9h) |
| Vertical 4:5, texto grande | N2 (sex 19h30) · M4 (dom 11h) |

![[projetos/grupo-participa/elaine/atm-2-2026-10/pecas/artes/sem_atm_27_m1.jpg]]

## 5. Custo

A Infobip cobra **por envio**: Marketing ~R$ 0,49, Utilidade ~R$ 0,08 (preço medido no ATM Marcio, conferido pelo saldo antes e depois). São **12 envios × 3.226 = ~38.700 mensagens** (o número cai à medida que a base se inscreve).

| Cenário | Conta | Total |
|---|---|---|
| Tudo Marketing | 38.700 × R$ 0,49 | ~R$ 18.970 |
| **Recomendado: manhã Marketing (capítulo) + noite Utilidade (aviso)** | 19.350 × R$ 0,49 + 19.350 × R$ 0,08 | **~R$ 11.030** |
| Tudo Utilidade (sem história no texto, só na arte) | 38.700 × R$ 0,08 | ~R$ 3.100 |

**O resto da ação:**
- Artes e copy: R$ 0.
- E-mail no ActiveCampaign: R$ 0 a mais, porque já está na assinatura.
- Onboarding dos inscritos pelo Unnichat: ~R$ 45 (300 inscritos × template + 2 mensagens livres).

**Total da reativação no cenário recomendado: ~R$ 11.100.**

**O que esperar (estimativa):** 6% a 10% da base inscrita em 12 toques dá **~190 a 320 inscritos pela API**. Isso sai a **~R$ 35 a R$ 58 por inscrito** no cenário recomendado. O ATM Marcio saiu a ~R$ 7,50, mas com base de 6 mil e menos toques. A base aqui é pequena e o número de toques é alto: o custo por inscrito sobe.

## 6. Freios (para não queimar dinheiro nem o número)

- **Corte por resultado:** depois de cada envio, medir as inscrições com `utm_source=infobip` nas 3 horas seguintes. Se um horário de noite trouxer menos de 0,3% dos entregues, a noite do dia seguinte vira Utilidade ou é cortada.
- **Saúde do número 2976:** 12 mensagens em 6 dias é muito para uma base antiga. Se o "Parar mensagens" passar de 2% num envio, ou se a qualidade do número cair de HIGH, pausar a noite e avisar.
- **Fim de semana:** o ATM de julho ensinou a não disparar de sexta a domingo. Está na régua por pedido seu, e o resultado de sábado e domingo decide se a gente mantém.

## 7. Antes de cada envio

1. Tirar inscritos, quem parou mensagens e a blocklist.
2. Template aprovado e categoria conferida; arte e link certos; número 2976.
3. Teste no 1203, de 15 a 10 minutos antes.
4. Disparar, ler o saldo antes e depois, registrar com a skill `registro-disparo-api` (aba API + `notas.md`).
