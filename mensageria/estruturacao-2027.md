---
tipo: plano
atualizado: 2026-12-18
---

# Estruturação da mensageria para 2027

Pedido do Marcos Paulo em 18/12/2026: deixar a mensageria inteira redonda, projeto por projeto, como processo que qualquer pessoa toque sem depender dele, com tudo centralizado num banco (previsto × real × economia por projeto e canal) e o ano mapeado.

Base: levantamento de 18/12 no Slack (#toda-a-empresa-advmais), neste repositório, no gp-operacoes (homologação e branch arthur-galvao) e nos cérebros de referência.

## 1. Diagnóstico

### O que já existe
- **Processo da casa:** `empresa/departamentos/marketing/areas/mensageria/playbook.md` (v2, "em validação com Marcos Paulo" desde outubro): papéis, 20 regras, 2 jornadas, cascata V1–V5 até Utilidade, colunas do log, controle de números, metas N1/N2/N3, 14 erros, 22 pontos abertos. Seis processos em `processos/` aguardando validação. Molde novo de processo: `empresa/modus-operandi/padrao-de-processo.md` (14/12). 17 modelos de projeto: `empresa/projetos/modelos-de-projeto.md`.
- **Banco da casa:** Supabase, schema `mkt_mensageria` (disparos). A migração planilha → banco (plano de 09/10) não foi feita; a rotina do SendFlow falha. Quem mexe: Victor e JP.
- **Do nosso lado:** vigia de envios no n8n (status, métricas, custo), casar peças, cliques do Switchy, sistema de mensageria (painel multiprojeto), ponte de planilhas, gerador de modelo de planilha, skills (registro, grupo, template utility, e-mail, arte), travas (hooks).
- **Calendário 2027:** Slack, Arthur, 07/12 e 17/12 (#toda-a-empresa-advmais). 8 Holding Total, ~14 semanas de ATM, 6 lançamentos Acelera (CPL + carrinho), 6 Seminários Elaine, 6 encontros Diamante, Black Friday MP (04/10–14/11), live MP 08/11. Fora do calendário: Patrimônio Brasil, ALP, webinários.

### O que falta
1. Nenhuma base central: cada evento tem sua planilha; custo espalhado nos `notas.md`; só 2 projetos com `fechamento.md`.
2. Grupo e e-mail sempre com custo R$ 0 (não há rateio de assinatura nem de número).
3. Nenhum registro sistemático de economia.
4. Custo mensal das ferramentas não levantado (AC, LigueLead, n8n/Hostinger, Switchy, ManyChat, SendFlow — plano pago não registrado).
5. Operação presa ao Mac e às contas do Marcos (chaves em `~/.config`, agendamento de API por script local porque a Infobip ignora `sendAt`, gist pessoal, ponte na conta dele, painel na Hostinger dele).
6. ~595 scripts copiados de projeto em projeto (`gera.js` ×10, `pecas.py` ×9…).
7. Regras que só estão nas memórias do Claude, não num procedimento.

### Gasto registrado em 2026 (repositório)

| Projeto | Total registrado | Observação |
|---|---|---|
| ATM Marcio (out) | R$ 4.075 | R$ 9,28 por inscrito |
| ATM Elaine 27 (out) | ~R$ 3,1 mil | teto R$ 3 mil |
| Patrimônio Brasil (out–nov) | R$ 49.988 | verba R$ 50 mil (API 45,2 mil + ligação 4,8 mil) |
| Live 09/11 | R$ 13.102 | teto R$ 16 mil |
| HT33 (nov) | não consolidado | soma só no DASHBOARD da planilha |
| Seminário 07/12 | ~R$ 7,35 mil | verba R$ 6,5 mil (estourou) |
| HT34 (dez) | R$ 12.241 até 15/12 | verba R$ 16 mil |
| Congresso THB | ~R$ 760 | convites avulsos |
| ALP (JRP) | ~R$ 1 mil estimado | real não registrado |
| Webinário Segredos | não registrado | dentro da planilha do HT34 |

Soma conhecida: cerca de **R$ 92 mil**, sem HT33, sem assinaturas. No gp-operacoes ainda há Seminário de setembro (R$ 14 mil contra R$ 10 mil), Seminário de junho (R$ 8,6 mil) e Black Friday (R$ 13 mil até 27/10).

### Os 10 problemas que mais se repetiram
1. Número banido ou desconectado no SendFlow.
2. Template aprovado ou reclassificado como Marketing.
3. Planilha desatualizada depois do envio.
4. Envio duplicado (28 envios a um contato, 5.989 em dobro no HT34: R$ 1.537).
5. Chave do SendFlow bloqueada por consulta em excesso.
6. Cota do ActiveCampaign (campanhas com 0 envios até janeiro).
7. Log da Infobip expira em ~48 h (custo vira estimativa).
8. Teste que confere aceite e não entrega.
9. Link errado e lista suja.
10. Verba estourada ou crédito acabando no meio do envio.

## 2. Princípios (conselho de especialistas, adaptado à casa)

1. Modelo de evento que se copia (Érico): pasta, planilha e código do evento iguais em todo projeto.
2. Checklist por fase e escala de plantão (Érico, Ladeira).
3. Trava automática no lugar da memória (Bruno, Promovaweb): Marketing, inscrito na lista, link do público, teto de custo.
4. Todo envio: prévia → confirmação → nasce pausado → ID → log (Bruno).
5. Verba pela meta, de trás para frente (Érico); real e economia comparados depois.
6. Base com uma linha por registro, listas fechadas, preço e teto em célula própria (Matheus).
7. Medir pela ação esperada e pelo CRM: custo por inscrito, presente, reunião, contrato (Érico, Ladeira; reunião de 14/12: show-up de MQL).
8. Presença medida: link rastreado por canal e os 3 grupos pós-live (Promovaweb).
9. Rotina fixa no n8n; agente só para julgamento (Bruno).
10. Régua recorrente = automação; carrinho = campanha com data (Ladeira, Érico).
11. Calendário fechado no início do ano com verba por evento.
12. Revisão pós-evento com histórico e uma variável por vez (Érico).

A casa prevalece sobre os cursos: só Utilidade, envio só com ordem, sem "aula", tirar inscritos, múltiplo de 3, teste 5 min antes.

## 3. Banco central (proposta)

Uma planilha mestra "MENSAGERIA 2027 · CENTRAL" (depois espelhada no `mkt_mensageria` do Supabase com o Victor e o JP). Uma linha por registro, abas:

| Aba | Uma linha por | Colunas principais |
|---|---|---|
| CALENDARIO | evento de 2027 | código (`nome-aaaa-mm`), modelo de projeto, especialista, datas, CPL/carrinho, responsável, link da planilha do evento, status |
| VERBA | evento × canal | previsto (pela meta), teto, real, diferença, % |
| DISPAROS | envio | código do evento, peça, canal, ferramenta, número, público, enviados, entregues, lidos, cliques, ação esperada, resultado, custo estimado, custo real, ID na ferramenta, categoria (Utilidade/Marketing) |
| ECONOMIA | ação que economizou | evento, tipo (Utilidade no lugar de Marketing, grupo/e-mail no lugar de API, janela 24 h, tirar inscritos, corte de ferramenta), base de cálculo, valor |
| FERRAMENTAS | ferramenta × mês | plano, custo, dono do acesso, rateio por evento |
| NUMEROS | número | ferramenta, uso, situação (ativo/banido/aquecendo), grupos, capacidade diária |
| RESULTADO | evento | inscritos, presentes, MQL, reuniões, vendas; custo por inscrito/presente/reunião/venda; comparação com a edição anterior |
| PAINEL | — | uma tela: verba × real por evento, economia acumulada, custo por resultado |

Regras de cálculo da economia (proposta):
- Utilidade no lugar de Marketing: envios × (0,47 − 0,08).
- Grupo ou e-mail no lugar de API: alcance do canal × 0,08.
- Janela 24 h: mensagens × (0,08 − 0,051) ou × 0,08 quando é gratuita.
- Tirar inscritos/duplicados: removidos × preço do canal.
- Corte de ferramenta: mensalidade × meses.

Alimentação: o vigia do n8n já grava DISPAROS por evento; acrescentar o espelho para a CENTRAL. Custo real: log da Infobip em até 48 h (já no vigia), fatura mensal de Infobip, LigueLead e Unnichat como fonte oficial (decisão da casa de 27/09).

## 4. Plano do recesso (21/12 a 06/01)

Atenção: o HT de 08–10/01 tem tráfego a partir de 19/12 e o Congresso THB pode ser 15–17/01. A mensageria desses dois precisa estar pronta antes da volta.

| Semana | Entrega |
|---|---|
| 21–23/12 | Fechar o HT34 (custo real, fechamento.md). Criar a CENTRAL com CALENDARIO e VERBA de 2027. Consolidar 2026 (DISPAROS, RESULTADO, HT33 incluído). Levantar custo das ferramentas. |
| 28–30/12 | Validar e atualizar o playbook da casa com o que já se pratica (vigia, painel, teste, Utilidade, múltiplo de 3, custo na planilha). Um checklist de mensageria por modelo de projeto (HT, ATM, Seminário, Acelera, Diamante, Black). Resolver os conflitos (tamanho do grupo, folga, meta de ingresso). |
| 04–06/01 | Tirar a dependência do Mac: agendamento de API no n8n, imagens fora do gist, chaves num cofre da empresa, ponte de planilhas e painel em conta da empresa. Uma biblioteca única no lugar dos scripts copiados. Réguas recorrentes (confirmação, recuperação, semi-inscrito, pós-compra) como automação. Montar o HT de janeiro já no modelo novo. |

## 5. Decisões pendentes (Marcos Paulo)

1. Banco: começar pela planilha CENTRAL e migrar depois para o Supabase, ou já ir direto com o Victor e o JP?
2. Rateio de grupo e e-mail: rateio da assinatura por evento ou continuar R$ 0?
3. Verba de mensageria por tipo de evento em 2027 (referência: HT34 R$ 16 mil; ATM R$ 3 mil).
4. Congresso THB: 15–17/01 ou 26–28/02 (confirmar com o Arthur).
5. Quem é a segunda pessoa que toca a mensageria (dono reserva de cada ferramenta).
6. ClickUp sai em 31/12: onde ficam as demandas de mensageria.
