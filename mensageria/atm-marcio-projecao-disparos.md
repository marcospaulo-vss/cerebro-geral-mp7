---
tipo: plano
atualizado: 2026-10-20
---

# Projeção e viabilidade dos disparos de API · live 21/10 e pitches

Volta para [[mensageria/atm-marcio-21-10]]. Números de 20/10 às 12h20. Custo por envio: Infobip Utility R$ 0,08 e Marketing R$ 0,49; Unnichat Utility cerca de R$ 0,05 e Marketing cerca de R$ 0,31 ([[mensageria/saude-do-numero-e-custo]]).

## 1. O que já aconteceu

| Disparo | Canal | Enviados | Entregues | Inscritos atribuídos | Inscritos por entregue | Custo | Custo por inscrito |
|---|---|---|---|---|---|---|---|
| 18/10 21h22 | Unnichat | 6.600 (lista 6.587) | 5.015 (81%) | ~57 (18/10 e 19/10 de dia) | 1,1% | R$ 330 se Utility, R$ 2.046 se Marketing (a confirmar) | R$ 5,80 a R$ 36 |
| R1 · 19/10 20h10 | Infobip 5211 | 6.545 | 6.064 (92,7%) | ~120 (80 nas 2 primeiras horas) | 2,0% | R$ 523,60 | **R$ 4,36** |
| R2 · 20/10 10h46 | Infobip 5211 | 6.774 | 5.775 (85,3%) | ~58 em 1h35, projeção ~100 | ~1,7% | R$ 541,92 | ~R$ 5,40 |
| E1 · 19/10 (assunto errado) | ActiveCampaign | 5.795 | 5.792 | ~13 | 0,2% | sem custo por envio | — |
| E1R · 20/10 12h12 | ActiveCampaign | 5.370 | — | 3 nos primeiros 10 min | — | — | — |

Leitura:
- **Inscritos únicos agora: cerca de 230.** O ritmo vem por onda: o grosso entra nas 2 primeiras horas depois de cada disparo e depois cai para 2 a 4 por hora.
- O Unnichat de 18/10 teve **84 cliques em "Parar mensagens" (1,7% dos entregues)**: é o sinal de cansaço da lista. A regra de saúde do número é "bloqueio subindo, parar".
- A Infobip converteu quase o dobro do Unnichat por entregue, com custo por inscrito de R$ 4 a R$ 6.
- O link agora tem `utm_campaign` por e-mail (hm21_e1r já aparece na planilha de leads). No WhatsApp ainda não: o botão usa o mesmo link curto.

## 2. Como a resposta cai a cada toque

Referência da live do THB de 19/10 ([[mensageria/meteorico]]): cliques por envio 20%, 16%, 11%, 12%, 4,5%, 7%, 1%. Em relação ao primeiro toque: 100%, 80%, 55%, 60%, 22%, 35%, 5%. Aqui o R1 foi o toque 1 desta lista na Infobip (o Unnichat de 18/10 foi o toque 0).

Regra usada na projeção: **cada novo disparo para quem não se inscreveu rende cerca de 60% do anterior**, e o "é hoje" e o "falta 1 hora" sobem um pouco porque têm prazo real.

## 3. Projeção de inscritos até a live (quarta 19h30)

| Momento | Para quem | Inscritos novos (faixa) | Acumulado provável |
|---|---|---|---|
| Agora | — | — | 230 |
| Resto do R2 (até a noite) | — | 30 a 50 | 270 |
| E-mails E1R, E2 (16h), E3 (20h) | lista de e-mail | 25 a 50 | 305 |
| **M1 · hoje 17h** | não inscritos (~6.650) | 50 a 80 | 370 |
| Extra · hoje 20h30 (opcional) | não inscritos | 20 a 40 | (400) |
| **M2 · qua 08h "é hoje"** | não inscritos | 40 a 70 | 425 |
| **qua 14h "hoje, 19h30"** | não inscritos | 25 a 45 | 460 |
| E-mails E4 a E7 (quarta) | lista de e-mail | 30 a 60 | 505 |
| L1 18h30 "falta 1 hora" para não inscritos (opcional) | não inscritos | 20 a 40 | (535) |

**Faixa realista na hora da live: 450 a 550 inscritos.** Os 800 só aparecem se a página for alinhada à mensagem (hoje ela fala de "Time Holding Brasil" e "oportunidade") e as imagens ganharem o gancho; mesmo assim, o teto provável fica perto de 650 a 700.

Presença ao vivo: em live gratuita, costuma entrar de 30% a 50% dos inscritos. Com 500 inscritos, **150 a 250 pessoas ao vivo**.

## 4. Calendário de disparos de API

Regras fixas:
- Quem se inscreve sai da lista de convite no disparo seguinte (cruzamento com a planilha de leads, como no R2).
- Lembrete de live para inscrito é Utility. **Mensagem de pitch (oferta, preço, link de compra) é Marketing**: não dá para disfarçar de Utility, e usar Utility para promoção pode custar a categoria da conta inteira.
- Cada disparo para a base inteira depende da saúde do número: se as falhas passarem de 10%, se o número ficar amarelo ou se um template levar pausa, o próximo disparo para a base é cortado.

### Ter 20/10 · véspera

| Hora | Peça | Para quem | Qtd. | Categoria | Custo |
|---|---|---|---|---|---|
| 17h | M1 "amanhã, 19h30" (`hm21_m1_u1`) | não inscritos | ~6.650 | Utility | R$ 532 |
| 20h30 (opcional) | extra "amanhã, 19h30" com outra imagem | não inscritos | ~6.600 | Utility | R$ 528 |

### Qua 21/10 · live e pitch

| Hora | Peça | Para quem | Qtd. | Categoria | Custo |
|---|---|---|---|---|---|
| 08h | M2 "é hoje" | não inscritos | ~6.550 | Utility | R$ 524 |
| 14h | "hoje, 19h30" | não inscritos | ~6.500 | Utility | R$ 520 |
| 18h30 | L1 "falta 1 hora" | inscritos | ~500 | Utility | R$ 40 |
| 18h30 (opcional) | L1 "falta 1 hora" | não inscritos | ~6.450 | Utility | R$ 516 |
| 19h30 | L2 "ao vivo agora" | inscritos | ~500 | Utility | R$ 40 |
| 19h50 (opcional) | "ainda estamos ao vivo" | inscritos | ~500 | Utility | R$ 40 |
| no pitch (~20h30) | pitch | inscritos | ~500 | **Marketing** | R$ 245 |

### Repitch e tripitch (datas a confirmar: 22/10 e 23/10?)

Mesmo molde para cada dia, só para inscritos (e quem pedir o link):

| Hora | Peça | Qtd. | Categoria | Custo |
|---|---|---|---|---|
| manhã ou tarde | "hoje tem de novo, 19h30" | ~550 | Utility | R$ 44 |
| 1 hora antes | "falta 1 hora" | ~550 | Utility | R$ 44 |
| ao vivo | "ao vivo agora" | ~550 | Utility | R$ 44 |
| durante (opcional) | "ainda estamos ao vivo" | ~550 | Utility | R$ 44 |
| no pitch | pitch | ~550 | **Marketing** | R$ 270 |

Se o repitch ou o tripitch também for para a base inteira (~6.400): cada lembrete Utility custa cerca de R$ 512 e cada pitch Marketing cerca de R$ 3.136.

## 5. Três cenários de investimento (de hoje 17h até o tripitch)

| Cenário | O que entra | Custo de API | Inscritos na live | Custo dos convites por inscrito novo |
|---|---|---|---|---|
| **A · Enxuto** | M1 hoje + M2 08h para a base; o resto só para inscritos (lembretes e pitch nos 3 dias) | **~R$ 2.190** | 420 a 480 | ~R$ 5 |
| **B · Recomendado** | A + quarta 14h e "falta 1 hora" também para a base + "ainda estamos ao vivo" nos 3 dias | **~R$ 3.350** | 470 a 550 | ~R$ 8 |
| **C · Máximo** | B + extra hoje 20h30 + pitch da quarta, repitch e tripitch para a base inteira (pitch Marketing para todos) | **~R$ 16.200** | 520 a 600 (com mais bloqueios) | acima de R$ 9, e o pitch para a base fria pesa R$ 3.136 por dia |

Já gasto: R$ 1.065,52 na Infobip (R1 + R2) mais o Unnichat de 18/10 (R$ 330 a R$ 2.046, a confirmar).

O custo do cenário B se divide em: convites para a base hoje e quarta R$ 2.092; lembretes para inscritos nos 3 dias cerca de R$ 472; três pitches Marketing para inscritos cerca de R$ 785.

## 6. Faz sentido investir?

Conta de equilíbrio: **o disparo se paga se (vendas que ele traz × valor da venda) for maior que o custo**. Com o cenário B (R$ 3.350 no total) e cerca de 500 inscritos, o custo é de uns R$ 7 por inscrito:
- se 1 em cada 100 inscritos comprar (5 vendas), cada venda custou cerca de R$ 670 de API;
- se 2 em cada 100 comprarem (10 vendas), cerca de R$ 335.

Para holding, com venda de quatro dígitos, os cenários A e B se pagam com 3 a 8 vendas. O C só faz sentido se a oferta for alta e a taxa de compra da base fria for comprovada, porque o pitch Marketing para 6 mil custa mais que todo o resto junto.

Pendências para fechar a conta: valor da oferta, meta de vendas, confirmar a categoria e o custo do Unnichat de 18/10, e as datas do repitch e do tripitch.

## 7. Como baixar o custo e subir o resultado

1. **Página alinhada à mensagem** (Holding Masters e 3 células; tirar "Time Holding Brasil" e "oportunidade"): é o que mais muda os números da seção 3.
2. **Imagem com o gancho** em cada envio, sem nova aprovação (a imagem vai no momento do envio).
3. **Base pelo Unnichat e inscritos pela Infobip:** o Utility do Unnichat sai cerca de 37% mais barato. Para a base fria, R$ 0,05 contra R$ 0,08 economiza cerca de R$ 200 por disparo.
4. **Tirar da base os números com erro de aparelho** (cerca de 400 por envio) e quem apertou "Parar mensagens": menos custo e menos risco para o número.
5. **Abrir conversa com quem se inscreveu** (resposta rápida que devolve o link): dentro da janela de 24h, os lembretes da live viram mensagem livre.
