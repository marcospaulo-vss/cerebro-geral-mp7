---
tipo: fechamento
projeto: atm-marcio-2026-10
status: encerrado
atualizado: 2026-10-23
---

# Fechamento · ATM Marcio (live 21/10/2026, 19h30)

Voltar: [[projetos/grupo-participa/prof-marcio/atm-2026-10/README|ATM Marcio]]. Ações encerradas em 23/10/2026. Este arquivo é a apresentação do que foi feito, os números finais, o que deu certo, o que deu errado e o processo que fica para os próximos eventos.

## 1. A apresentação (em uma página)

Em três dias (19 a 21/10) a mensageria levou três bases para a live do Prof. Marcio sobre a atualização da Holding de 3 células. As bases eram ex-alunos, compradores Acelera e pré-checkout do HM. A comunicação usou três canais: API de WhatsApp (Infobip), e-mail (ActiveCampaign) e grupo (Sendflow).

- **Saíram 27 disparos de API**, com 55.881 mensagens enviadas e 45.275 entregues (81%), ao custo de **R$ 4.075,06**.
- **Saíram 21 campanhas de e-mail**, com 61.405 enviados, 5.801 aberturas únicas (9,4%) e 183 cliques.
- **Chegamos a 439 inscritos** no dia da live. A projeção era de 450 a 550. Cada inscrito custou cerca de **R$ 9,28 de API**; a projeção era de cerca de R$ 7,50.
- **A régua andou como planejado:** reativação e convite, depois o meteórico (amanhã, hoje 12h, hoje 14h). Na live, o falta 1 hora separou inscritos e não inscritos, e o ao vivo foi só para inscritos. A recuperação do grupo e a oferta de duas opções vieram no fim.
- **Os templates passaram como Utility.** O único que virou Marketing não foi usado.
- **Depois do evento, o histórico ficou padronizado:** uma linha por disparo na planilha, com copy, link, métricas e custo. Há uma pasta no Drive por canal e um padrão escrito em [[mensageria/padrao-registro-disparos]].

**O que custou caro:** a base de ex-alunos levou 72% do custo (R$ 2.919,47 em 6 disparos de ~6.600). O custo de API passou do teto de R$ 2.500 a R$ 3.000 por evento, que foi definido depois deste ATM.

## 2. Números finais

### API (Infobip) por etapa

| Etapa | Disparos | Enviados | Custo | Como o custo foi apurado |
|---|---|---|---|---|
| Reativação (R1, R2) · 19 e 20/10 | 2 | 13.319 | R$ 998,93 | **estimado** a R$ 0,075/msg (sem leitura de saldo) |
| Convite (C1, C2, A/B) · 20/10 | 6 | 5.985 | R$ 420,61 | saldo, rateado entre os disparos simultâneos |
| Meteórico (M1, H1, T2) · 20 e 21/10 | 9 | 25.197 | R$ 1.802,87 | saldo antes e depois |
| Live (L1 falta 1 hora, L2 ao vivo, L3 reforço) · 21/10 | 6 | 10.466 | R$ 782,24 | saldo; L1 rateado sem as msgs do P3 |
| Recuperação do grupo (G1, G2, G3) · 21/10 | 3 | 475 | R$ 36,40 | saldo |
| Oferta (O1, duas opções) · 21/10 | 1 | 439 | R$ 34,01 | saldo |
| **Total** | **27** | **55.881** | **R$ 4.075,06** | R$ 3.076,13 medido · R$ 998,93 estimado |

Entregues: 45.275 (81,0%). Falhas: 5.421. As métricas de 21/10 foram conferidas por bulkId no log da Infobip em 23/10. O log de 19 e 20/10 já tinha expirado, e esses números são os do dia.

O custo caiu de R$ 4.749,91 para R$ 4.075,06 na revisão de 23/10. Na janela das 18h30, o saldo da conta inteira incluía 8.160 mensagens do projeto P3, no valor de R$ 607,68, e elas tinham sido rateadas para o L1 do ATM. A estimativa de R1 e R2 também foi ajustada para a média medida. As mensagens do ATM não mudaram.

### E-mail (ActiveCampaign)

| | |
|---|---|
| Campanhas | 21 (3553 a 3621) |
| Enviados · entregues | 61.405 · 61.350 |
| Aberturas únicas | 5.801 (9,4%) · 1.889 verificadas, sem robô nem Apple (3,1%) |
| Cliques | 183 (0,3%) |
| Bounces · descadastros | 55 · 65 |
| Melhor e-mail em inscrição | E1R (3571), reenvio para quem não abriu, 20/10 |

### Grupo (Sendflow)

O SendFlow foi operado pelo Marcos Paulo no painel e ficou sem métricas aqui: o MCP espera a aprovação do dono da conta. Foram 15 artes, a copy G1 a G9 e a G8 (oferta de duas opções) em [[projetos/grupo-participa/prof-marcio/atm-2026-10/copy/grupo/grupo|grupo.md]].

### Inscritos ao longo da régua

| Momento | Inscritos (tirados do disparo) |
|---|---|
| R2 · 20/10 10h46 | 155 |
| M1 · 20/10 17h27 | 244 |
| H1 · 21/10 12h00 | 334 |
| T2 · 21/10 14h00 | 365 |
| L1 · 21/10 18h30 | 419 |
| L3 · 21/10 19h54 | 439 |

## 3. O que deu certo

1. **Separar inscritos e não inscritos no dia da live.** O inscrito recebeu o link da sala e o não inscrito recebeu a página. O ao vivo foi só para inscritos, e o L2, o L3 e a O1 custaram cerca de R$ 34 cada.
2. **Os templates passaram como Utility** (3 parágrafos, data e hora, sem "lembrete"), em todas as levas. A aprovação levou de 15 a 20 minutos.
3. **O teste no número final 1203** de 15 a 10 min antes, desde as 19h15 de 21/10, pegou o ponto do link antes do volume.
4. **A recuperação do grupo** teve custo baixo (R$ 36,40 para 475 mensagens) e uma correção rápida quando o link do Sendflow falhou.
5. **O e-mail de reenvio para quem não abriu (E1R)** foi o que mais inscreveu.
6. **O A/B de arte no pré-checkout** e a troca para as listas _v2 derrubaram a falha de 26% para cerca de 11%.

## 4. O que deu errado e a regra que ficou

| Data | O que aconteceu | Regra |
|---|---|---|
| 19/10 | O E1 saiu com o assunto da BF26 (campanha copiada) | Ler assunto e pré-cabeçalho antes de enviar campanha copiada |
| 20/10 | O E1R saiu 12h12 em vez de 13h | O AC está no fuso de Chicago: +2 h para Brasília |
| 20/10 | O saldo caiu R$ 830,48 sem disparo do ATM | O saldo é da conta inteira: contar no log todas as mensagens da conta na janela |
| 20/10 | 26% de falha no convite do pré-checkout | Limpar a lista (_v2) antes do volume |
| 21/10 | H1 e e-mails das 12h saíram com "Holding Masters" | Lista do que não pode aparecer no briefing; ler a peça final |
| 21/10 | O link do grupo do Sendflow falhou na recuperação das 18h13 | Abrir o link no celular antes; a Meta não aceita link do WhatsApp em botão, ele vai no texto |
| 21/10 | E-mails das 18h30 e 19h30 saíram com a página, anotados como Zoom | Abrir o link do botão no HTML final, não confiar na anotação |
| 21/10 | O AC recusou a 3620 por falta de endereço | Campanha nova via API leva `addressid=1` |
| 22/10 | Custo de R1 e R2 sem leitura de saldo | Ler o saldo antes e depois de cada disparo; um público por vez |
| 23/10 | O custo do L1 parecia o dobro: o P3 disparou pelo 7946 na mesma janela | Antes de ratear, contar as mensagens de todos os projetos na janela |
| 19 a 21/10 | O log da Infobip some em ~48 h | Levantar as métricas no dia seguinte |

## 5. O processo (o que fazer em todo evento)

O processo detalhado está em [[mensageria/setup-de-evento]] (antes), [[mensageria/fluxo-de-disparo]] (durante) e [[mensageria/padrao-registro-disparos]] (depois). Este é o caminho que o ATM seguiu, em ordem:

**Antes (D-3 a D-1)**
1. Ler o projeto e a estratégia anterior no gp-operacoes. Montar a projeção de custo e de inscritos em 3 versões.
2. Mapear as bases: lista no AC, tag na Infobip, número de envio e link por base e por canal (API ≠ e-mail).
3. Montar a régua: reativação, convite, meteórico (amanhã, hoje 12h, hoje 14h), live (falta 1 hora, ao vivo), recuperação do grupo e oferta.
4. Escrever as copies em primeira pessoa (API em 3 parágrafos) e as artes com o especialista à direita, guardadas em `copy/<canal>/` e `pecas/`.
5. Submeter os templates como Utility, em várias versões, e só usar os aprovados Utility.

**Durante (todo disparo)**
6. Tirar os inscritos do público. O inscrito recebe o link da sala e o não inscrito recebe a página.
7. Testar no número final 1203 de 15 a 10 min antes e esperar o ok.
8. Ler o saldo da Infobip antes, disparar um público por vez e ler o saldo depois. Guardar o bulkId.
9. Registrar na hora: aba API/EMAIL da planilha e `notas.md` (hora, ação, resultado, status).
10. Responder no formato ✅ Feitos → ⏰ Agendados → ⏳ Pendentes, sempre com o custo.

**Depois (D+1 e D+2)**
11. Puxar as métricas finais: Infobip por bulkId (antes de 48 h) e AC v3 com as aberturas verificadas.
12. Apurar o custo: saldo por disparo e, quando houve simultâneos, rateio pelas mensagens de **toda a conta** na janela.
13. Organizar a planilha: uma linha por disparo, nome `Lista · Etapa · Código · Peça`, linha TOTAL e bloco "não enviados".
14. Montar a pasta do Drive `Mensageria <projeto>` (API, E-mail, Grupo, LEIA PRIMEIRO).
15. Escrever o fechamento (este arquivo) e passar as lições para [[mensageria/licoes-e-incidentes]].

## 6. Onde está tudo

| O quê | Onde |
|---|---|
| Planilha de mensageria (abas API e EMAIIL, com custo e métricas) | Drive, "ATM - Black Friday" → "[atm-marcio-2026-10] MENSAGERIA · LIVE QUA 21/10 19H30" |
| Docs por canal | Drive, "ATM - Black Friday" → "Mensageria ATM 19 a 21-10" (API, E-mail, Grupo, LEIA PRIMEIRO) |
| Linha do tempo de cada ação | [[projetos/grupo-participa/prof-marcio/atm-2026-10/notas\|notas.md]] |
| O que cada lista recebeu | [[projetos/grupo-participa/prof-marcio/atm-2026-10/controle/api\|controle/api]] · [[projetos/grupo-participa/prof-marcio/atm-2026-10/controle/email\|controle/email]] |
| Copies e artes | `copy/` e `pecas/` |

## 7. O que ficou em aberto

| O quê | Com quem |
|---|---|
| Métricas do grupo (Sendflow) | MCP aguarda a aprovação do dono da conta |
| Vendas da oferta (Hotmart, sck por canal) | Ainda não levantadas: sem elas não há ROI |
| A queda de R$ 830,48 no saldo em 20/10 | Infobip, ou conferir se outro projeto disparou na janela |
| Doc "Custos · API" no Drive com os valores antigos | Decidir se apaga |
| Propriedade da planilha para o Victor Hugo | À mão, pela conta jonathan |
