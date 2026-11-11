---
tipo: plano
dominio: mensageria
status: aguardando decisões
atualizado: 2026-11-10
---

# SendFlow: conta em toda campanha e nossos números como admin em todos os grupos

Plano de 10/11/2026, depois dos banimentos do 3994 e do 2536 e de 56 campanhas ficarem sem conta associada. Os gargalos são dois: campanha sem conta aparece desativada, e grupo sem número nosso como admin fica fora do nosso controle.

## O que já foi feito em 10/11

- Modo seguro de criação (`groupCreationMode: safe`) ligado nas 100 campanhas listadas (71 ativas e 29 arquivadas).
- Os 5 números conectados (0541, 5975, 1203, 1410 e 9725) foram associados às 71 campanhas ativas.
- O 9725 é criador em 25 campanhas. A criação automática de grupos está desligada em 69 das 71. Só as duas do PB (MQL e GERAL) continuam criando grupos, e só pelo 5975.
- Como cada campanha agora tem 5 contas, todo envio em grupo usa uma conta indicada (`accountsFrom: "accounts"`). Mandar por "todas as contas da campanha" duplica a mensagem.

## Inventário (10/11)

- 1.074 grupos em 71 campanhas ativas, com cerca de 118 mil pessoas. 403 estão cheios e 2 suspensos.
- Quase metade dos grupos está em três campanhas: Marcio - Grupos Antigos Leads (191), Seminario Grupos Antigos - Marcio (125) e Antigos - Seminário de Estruturação Patrimonial (120). Depois vêm Grupos Alunos AURUM 2026 (148 grupos pequenos) e Holding Total - Antigos (69).
- Os campos `admins` de `get-release-groups` repetem as contas associadas e as da configuração da campanha. Por isso não mostram quem é admin de verdade. Exemplo: no Holding Total, o 5975 aparecia como admin e o diagnóstico mostrou que ele nem estava no grupo. O status real só vem de `check-account-release-compatibility`.

## Frente 1: nunca deixar campanha sem conta (guardião no n8n)

A cada 30 minutos, aos :15 e aos :45 (longe da outra automação, que usa a chave aos :01 e aos :31):

1. Ler as contas (GET /accounts) e as campanhas (GET /releases). São duas leituras por rodada.
2. Colocar nas campanhas ativas os números conectados que estiverem faltando, com uma alteração por campanha e só onde for preciso.
3. Conferir que cada campanha tem uma conta criadora conectada e que a criação automática continua desligada onde deve estar.
4. Avisar no WhatsApp só em caso urgente: número que caiu ou foi banido, ou campanha sem nenhuma conta conectada.
5. Consultar `/rate-limit/status` antes de cada rodada e parar se a chave estiver bloqueada.

O guardião não tira número caído das campanhas. Quando alguém apaga um número no painel, o SendFlow já o tira sozinho.

## Frente 2: nossos números como admin em todos os grupos

**Etapa 0, diagnóstico real.** Rodar `check-account-release-compatibility` para cada número em cada campanha: 71 campanhas × 5 números, cerca de 355 checagens, com no máximo 1 por minuto por campanha (umas 2 a 3 horas). O resultado é uma planilha grupo × número (admin, participante ou fora). Não altera nada.

**Etapa 1, classificar os grupos.**

| Tipo | Situação | Saída |
|---|---|---|
| A | Pelo menos um número nosso já é admin | Os outros entram pelo link e esse número os promove |
| B | Nosso número está no grupo, mas não é admin | Algum admin atual precisa promover. Provavelmente os números da equipe que estão fora do SendFlow: 6264, 0186, 9362, 1153 e 6209 |
| C | Nenhum número nosso no grupo | Só um admin atual consegue colocar. Se não houver nenhum, migrar as pessoas para um grupo novo |

**Etapa 2, executar em ondas.**
- Em cada grupo, o número entra pelo link (`join-groups-action`) e depois é promovido (`make-group-admin`) por um número que já é admin. Nunca adicionar alguém direto.
- Uma conta por ação, com os GIDs listados. Nunca usar "todas as contas" nem "todos os grupos".
- No máximo 30 entradas e 30 promoções por número por dia, com intervalo entre elas. O 5975, que é novo, começa com 10 por dia.
- Ordem: primeiro as campanhas em uso (Holding Total 21/11 e PB), depois as três grandes de grupos antigos, depois o resto.
- Antes de cada onda, tirar os grupos com convite quebrado, porque um único link ruim derruba a ação inteira.
- Número que der "Connection Closed" fica parado por 24 h.
- Conferir uma onda antes de começar a próxima.
- Meta em duas fases: primeiro pelo menos 3 números nossos como admin em todo grupo, depois os 5 em todos.

**Etapa 3, manutenção.**
- Grupo novo é criado com uma pessoa só, e os outros entram pelo link.
- Toda semana, o guardião diagnostica uma amostra de grupos e avisa quando algum tiver menos de 3 admins nossos.

## 11/11/2026: 2536 de volta

O 2536 foi reconectado pelo Marcos Paulo e associado às 72 campanhas não arquivadas (das 101), só em `accountIds`, uma por vez com 12 s de intervalo, sem erro e sem bloqueio da chave. **Não é criador** em nenhuma (pedido dele). O 1203 sumiu da lista de contas do SendFlow nesse dia (desconectado).

## Decisões pendentes (com o Marcos Paulo)

1. Escopo: os 1.074 grupos, ou só as campanhas em uso mais as grandes de leads antigos?
2. Meta: começar com 3 números por grupo e depois chegar a 5?
3. Conectar no SendFlow algum número da equipe que hoje está fora (6264, 0186, 9362, 1153 ou 6209)?
4. Ritmo: 30 operações por número por dia, ou mais devagar?
5. Liberar o guardião no n8n e o diagnóstico?

## Custo de número no SendFlow (pesquisado em 10/11)

Planos publicados em sendflow.com.br, com 6 meses de acesso: Lite, 1 número, R$ 1.500; Standard, 3 números, R$ 3.000; Black, 5 números, R$ 5.000 (ou 6x de R$ 969,08). Lite e Standard não aceitam conexão adicional. O Black aceita, mas o site não mostra o preço por número extra, e o valor sai com o consultor da SendFlow. A página de Black Friday já mostrou o Black por R$ 5.000 com 12 meses de acesso. Conferir a oferta e o plano atual da conta no painel.

Ligações: [[mensageria/licoes-e-incidentes]], [[mensageria/n8n-mensageria]].
