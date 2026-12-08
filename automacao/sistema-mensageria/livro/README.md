---
tipo: spec
atualizado: 2026-12-08
---

# Livro de disparos (back-end novo, separado)

Pedido do Marcos Paulo em 08/12: refazer o back-end do sistema de mensageria **sem interferir no evento em andamento**. Plano: [[automacao/sistema-mensageria/plano-melhorias#Revisão de 08/12: back-end primeiro (pedido do Marcos Paulo)]].

**Regra de separação:** nada aqui altera fluxo ou tabela do painel do Seminário. O livro só LÊ a tabela `sem_07_entregas`. Tudo que é dele começa com `livro_` (tabelas) ou `[LIVRO]` (fluxos). Nada envia mensagem.

## Passo 1 (08/12, 15h15): entregas por contador ✅

| Peça | ID | O que faz |
|---|---|---|
| Fluxo `[LIVRO] entregas por disparo` | 2s85G1vJjqC2Jahq | a cada 1 min, pega só as entregas que mudaram desde o cursor, reconta os códigos tocados e grava uma linha por código |
| Tabela `livro_entregas` | iZ95VW1lfYijkFXk | código, enviadas, entregues, lidas, falhas, pendentes, custo, motivos, primeira e última, atualizado |
| Tabela `livro_estado` | peCgFrttYeg89YsG | cursor (último `updatedAt` lido) |

- Carga inicial pelo Mac: `python3 -I sobe_livro.py --carga` (69.669 linhas → 74 códigos, 08/12 15h15). Sem `--carga`, só atualiza o fluxo.
- Lote de 500 vira código com sufixo (`n2-B3-5`); a leitura (lida) chega sem `bulkId` e cai no código-base. A peça soma o código-base com os sufixos: sufixo `-N` sai só se o que sobra tem número (`api-62-1` → `api-62`; `api-61` fica).

## Próximos passos

2. `livro_pecas`: uma linha por peça (código, canal, público, hora, status, copy, arte, link), carga inicial da planilha pelo Mac (a planilha não ganha leitor novo no n8n: a cota do Google é a mesma do painel).
3. `registra.py`: porta única chamada por todo script de envio; grava livro, Drive, planilha, NOTAS e notas.md de uma vez; sem código não envia.
4. Página simples de leitura (lista por dia) para conferir o livro contra o painel atual.
