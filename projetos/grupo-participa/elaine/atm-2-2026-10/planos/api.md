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

## 3. Os textos e as artes

Todos em [[projetos/grupo-participa/elaine/atm-2-2026-10/copy/api/reativacao|copy/api/reativacao]], cada peça com a sua arte, o template, o horário e o link. As imagens ficam em `copy/api/imagens/`.

| Formato | Peças |
|---|---|
| Quadrado 1:1 | M1 (qui 14h) · M3 (sáb 10h) · M5 (seg 8h) · N6 (ter 13h) |
| Retangular 1,91:1 | N1 (qui 20h) · N3 (sáb 18h) · N5 (seg 19h) |
| Vertical 4:5, foto grande | M2 e BTW (sex 9h) · N4 (dom 20h30) · M6 (ter 9h) |
| Vertical 4:5, texto grande | N2 (sex 19h30) · M4 (dom 11h) |

## 4. Custo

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

## 5. Freios (para não queimar dinheiro nem o número)

- **Corte por resultado:** depois de cada envio, medir as inscrições com `utm_source=infobip` nas 3 horas seguintes. Se um horário de noite trouxer menos de 0,3% dos entregues, a noite do dia seguinte vira Utilidade ou é cortada.
- **Saúde do número 2976:** 12 mensagens em 6 dias é muito para uma base antiga. Se o "Parar mensagens" passar de 2% num envio, ou se a qualidade do número cair de HIGH, pausar a noite e avisar.
- **Fim de semana:** o ATM de julho ensinou a não disparar de sexta a domingo. Está na régua por pedido seu, e o resultado de sábado e domingo decide se a gente mantém.

## 6. Antes de cada envio

1. Tirar inscritos, quem parou mensagens e a blocklist.
2. Template aprovado e categoria conferida; arte e link certos; número 2976.
3. Teste no 1203, de 15 a 10 minutos antes.
4. Disparar, ler o saldo antes e depois, registrar com a skill `registro-disparo-api` (aba API + `notas.md`).
