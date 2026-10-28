---
tipo: relatorio
dominio: mensageria
atualizado: 2026-10-28
---

# Limite de e-mail do ActiveCampaign (out/2026)

Volta para [[mensageria/CONTEXT|Mensageria]]. Fonte: API v3 do AC (`/campaigns`, todas as 1.884 campanhas), lida em 28/10/2026. Conta drmarciosa79109.

## O limite

- **900 mil envios por ciclo = 75 mil contatos do plano × 12.** É a regra de envio da AC por ciclo de cobrança. A conta tem 515.812 contatos, mas o plano é de 75 mil.
- **Travou em 27/10, 18h30 (Brasília)**, no `[BF26] Consultoria 27/10 · M15 falta 1h`. Dali em diante toda campanha para em 0 envio: BF26 M19 ao vivo (27/10), ATM Elaine E10 e reenvios (28/10) e PB Live 2 E3 (28/10).
- **Início do ciclo deduzido: 13/10.** Somando de 13/10 até a hora do bloqueio dá 895.623 envios de campanha. Com as automações e os transacionais, isso fecha nos 900 mil. Se o ciclo começasse em 01/10, o bloqueio teria vindo em 26/10 (983 mil). Se começasse em 12/10, também (935 mil).
- **Volta provável: 13/11/2026.** Isso é dedução. A API não mostra a data de cobrança. Confirmar em Configurações → Faturamento (Billing) do AC.

## Mês inteiro, de 28/09 a 28/10: 989.728 envios

| Projeto | Campanhas | Envios | % do total | Abertura | Clique | Clique/abertura | Descadastros |
|---|---:|---:|---:|---:|---:|---:|---:|
| ATM Elaine (27/10), `sem-atm-27` | 29 | 481.173 | 48,6% | 4,9% | 0,07% | 1,4% | 85 |
| SemATM Out (13/10), `SEMATMOUT` | 11 | 232.197 | 23,5% | 5,7% | 0,09% | 1,6% | 238 |
| Black Friday, `BF26` | 14 | 93.230 | 9,4% | 8,1% | 0,14% | 1,8% | 144 |
| Método Perfeito (Pilares), `MP` | 10 | 70.750 | 7,1% | 10,5% | 0,13% | 1,2% | 119 |
| ATM Marcio (21/10) | 24 | 56.734 | 5,7% | 10,4% | 0,39% | 3,7% | 60 |
| Patrimônio Brasil, `pb-2026-11` | 6 | 36.156 | 3,7% | 8,7% | 0,64% | 7,4% | 25 |
| THB renovação / Era da Holding | 22 | 10.694 | 1,1% | 12,6% | 0,92% | 7,3% | 9 |
| Clínica | 7 | 7.916 | 0,8% | 14,9% | 0,68% | 4,6% | 5 |
| Testes e transacionais | 4 | 878 | 0,1% | | | | 1 |

No ciclo (13/10 a 28/10) foram 896.007 envios. A ATM Elaine sozinha usou 53,7% do ciclo, e a SemATM Out 17,7%.

## Engajamento por tipo de público (mês)

| Público | Envios | Abertura | Clique |
|---|---:|---:|---:|
| Base fria em rodízio (`L1 RODIZIO`) | 477.444 | 4,8% | 0,06% |
| Ex-alunos (HM21, ex-alunos) | 64.982 | 11,1% | 0,23% |
| Inscritos | 2.965 | 12,6% | 1,11% |
| Demais | 444.337 | 7,3% | 0,20% |

## Leitura

- Metade da cota foi para base fria em rodízio, que abre 4,8% e clica 0,06%. Cerca de 480 mil envios trouxeram uns 300 cliques. É o que mais gasta e o que menos devolve.
- Quem tem relação com a marca (ex-alunos, inscritos, THB, PB) abre 2 a 3 vezes mais e clica 5 a 15 vezes mais, gastando pouco da cota.
- Uma abertura abaixo de 5% na base fria sugere caixa de spam ou base morta. Mandar mais volume para ela piora a reputação do domínio para todos os projetos.
- Para BF26, PB e as próximas ATMs, até o reset: e-mail só para inscritos, ex-alunos e quem abriu ou clicou nos últimos 90 dias. A base fria vai para a API ou o grupo. A cota de 900 mil é dividida por projeto antes de o ciclo começar.

Limitações: as automações e os transacionais não entram nesta soma, porque a API devolve o total acumulado delas e não o do período. As taxas usam aberturas únicas sobre envios.
