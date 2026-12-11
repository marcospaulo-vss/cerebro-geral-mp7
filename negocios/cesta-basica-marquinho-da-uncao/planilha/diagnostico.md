---
tipo: diagnostico
atualizado: 2026-11-11
---

# Diagnóstico da planilha (11/11/2026)

Lida aba por aba pela ponte local. Nada foi alterado ainda.

## O que tem hoje (14 abas)

| Aba | Situação |
|---|---|
| Respostas ao formulário 1 | Entrada dos pedidos pelo Google Forms (data, cliente, produto, qtd, forma, valor, status). Tem linhas de teste ("testemp") |
| PEDIDOS | Base principal (mês, entrega, cliente, produto, qtd, preço, total, forma, pago, saldo, vencimento, dias, status, nº) |
| DADOS_PRODUTOS | 5 produtos base + 5 "Produto Extra" vazios + 20 combos gerados por soma |
| PRECIFICACAO | Simulação de margem 30 / 45 / 60% e desconto à vista de 13% |
| TAXAS_PGTO | Taxas por forma de pagamento (Pix, débito, crédito, VR, fiado 30d, cheque) |
| DADOS_CLIENTES | Cadastro com status (ativo / inadimplente / inativo) |
| INADIMPLENCIA | Filtro de pendentes vencidos (instrução de fórmula escrita na própria aba) |
| VENDAS | Resumo do ano, calculado de PEDIDOS |
| FINANCEIRO | Fluxo de caixa mensal |
| ESTOQUE | Quantidade, mínimo, reposição, status |
| HISTORICO_PRECOS | Só 1 linha de exemplo |
| CONFIGURACOES | E-mail, WhatsApp, token CallMeBot, meta mensal (R$ 30 mil), lista de automações do Apps Script |
| Página3 | Gastos reais de compras (jul–set), texto livre |
| Página4 | Vazia |

## Números que saltam (aba VENDAS e FINANCEIRO)

- 491 pedidos, faturado bruto R$ 177.291, **recebido R$ 41.712, pendente R$ 128.671**.
- Ticket médio R$ 361.
- Inadimplência acumulada no FINANCEIRO: R$ 126.341; com ela, o lucro líquido do ano fica em **–R$ 22.745**.
- O problema central do negócio hoje é receber, não vender.

## Problemas da planilha

1. **FINANCEIRO é falso**: os 12 meses têm o mesmo valor (R$ 26.100 entrada, R$ 16.965 compra), inclusive meses futuros. É estimativa repetida, não caixa real.
2. **Gastos reais estão soltos na Página3**, em texto livre ("Kit churrasco n1R$ 1.574,91", "RS 55,80"), sem categoria e sem ligar no FINANCEIRO.
3. **Produtos não batem com o que se compra**: a planilha tem 5 produtos, mas as compras mostram kit frango, kit frango GG, cesta n1, churrasco n1/n2, refrigerante, doces. Falta catálogo real (tamanhos e versões).
4. **20 combos automáticos** poluem a lista e não são produtos de verdade.
5. **Estoque parado em 25/05/2026** e o histórico de preços nunca rodou: as automações do Apps Script provavelmente não estão ativas.
6. **Duas entradas de pedido** (Formulário e PEDIDOS) sem regra clara de qual manda.
7. **Abas lixo**: Página4 vazia, linhas de teste no formulário, "Produto Extra 1–5".
8. **Segurança**: token do CallMeBot, e-mail e WhatsApp gravados em célula aberta. Tirar dali (Propriedades do Script).

## Proposta de estrutura (a validar com as respostas da concepção)

| Aba nova | Papel |
|---|---|
| PAINEL | Mês atual: vendido, recebido, a receber, vencido, lucro real, meta |
| PEDIDOS | Uma linha por pedido, com nº, cliente (ID), itens, forma, parcelas, vencimento, status |
| RECEBIMENTOS | Uma linha por pagamento recebido (permite pagamento parcial e fiado em parcelas) |
| COBRANCA | Vencidos e a vencer em 5 dias, com dias de atraso e última cobrança |
| CLIENTES | Cadastro com ID, bairro, origem, limite de fiado e score (paga em dia / atrasa) |
| CATALOGO | Produtos reais com tamanho, itens da cesta, custo, preço à vista e a prazo |
| COMPRAS | Substitui a Página3: data, fornecedor, item, categoria, valor |
| ESTOQUE | Entradas (COMPRAS) menos saídas (PEDIDOS), sem digitação manual |
| FINANCEIRO | Caixa real do mês, puxado de RECEBIMENTOS e COMPRAS |
| CONFIG | Taxas, margens e desconto. Sem token nem contato |
