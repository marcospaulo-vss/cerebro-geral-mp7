---
tipo: spec
atualizado: 2026-11-24
status: onda 2 feita para o seminário 07/12 (24/11); geral em standby
---

# Painel de mensageria: spec original (18/11/2026)

> Documento de origem, mantido como histórico. O sistema atual está no [[README]] desta pasta.

**24/11/2026:** a primeira tela no ar é a do seminário da Elaine, hospedada no n8n: `projetos/grupo-participa/elaine/sem-07-2026-12/painel/README.md`. Serve de modelo para os outros projetos.

Base de dados por trás da tela (proposta de 23/11/2026): [[automacao/sistema-mensageria/estrutura-planilhas|estrutura de planilhas ligadas]].

Pedido do Marcos Paulo em 18/11/2026, 16h40: "meu maior gargalo é saber o que está acontecendo e o que não está". Hoje são 3 planilhas de mensageria, uma por projeto. Objetivo: uma tela só com os projetos rodando, a última ação, o que foi enviado, o que está agendado, o que está pendente e o que não saiu.

Método: spec em ondas do Bruno ([[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development|Bruno 06]]). Painel no padrão do Matheus ([[cerebros_referencias/Matheus_do_Excel/MAPA_MENTAL#Decisões|Matheus: Decisões]]): uma linha por disparo, uma tela, destaque só no que exige ação. Infra mínima do Promovaweb: começar pelo que já existe (Sheets, n8n), sem stack própria.

## O que já existe

| Peça | Onde | Serve para |
|---|---|---|
| 3 planilhas de mensageria no mesmo modelo (abas API, E-MAIL, GRUPO, NOTAS; colunas A–J com STATUS) | PB `1lE29JOLNUyfqk8FaZxGtcQYPtm0UeTOoqnUZajB916M`, ATM 27 Elaine `1-Hiw6…` e a 3ª a confirmar | Fonte dos dados. Ver [[mensageria/padrao-registro-disparos]] |
| Aba DASHBOARD por Apps Script | `projetos/grupo-participa/elaine/atm-27-2026-10/pecas/fonte/painel/dashboard.gs` | Modelo de painel de um projeto (CSVs do n8n a cada 30 min) |
| Ponte local para o Sheets | `automacao/planilha-local/` | Ler e gravar planilha do terminal |
| Hook que lembra de atualizar a planilha | `hooks/status-envio-planilha.js` | Garante que todo envio vira linha |
| n8n (PB-CLAUDEMP7, CLIQUES · Switchy) | n8n.grupoparticipa.app.br | Coletas automáticas. **Em 18/11 o MCP do n8n não conectou (ENOTFOUND): conferir o servidor** |

## Problemas a resolver na base

1. As planilhas têm títulos de seção e cabeçalhos no meio dos dados: o painel precisa filtrar só linhas com data.
2. Status sem padrão (AJUSTE, APROVADO, REVISÃO, além dos oficiais). Lista fechada: PROGRAMADO, REVISÃO, AGENDADO, TESTE OK, ENVIADO, NÃO ENVIADO, CANCELADO.
3. O status depende de alguém atualizar. A onda 3 tira essa dependência.

## Ondas

| Onda | Entrega | Aceite |
|---|---|---|
| 0 · Definir (30 min) | O que a tela mostra, quais 3 planilhas, quem vê | Lista de cartões e filtros aprovada |
| 1 · Base central (1 dia) | Planilha "PAINEL DE MENSAGERIA": aba DISPAROS juntando as 3 planilhas (IMPORTRANGE + QUERY, coluna Projeto e Canal) e aba ÚLTIMAS AÇÕES juntando as NOTAS | Toda linha das 3 planilhas aparece uma vez; muda lá, muda aqui |
| 2 · Tela (1 a 2 dias) | Página web (artefato privado no claude.ai ou web app do Apps Script) lendo a base: cartões Hoje, Agendados, Não enviados, Atrasados (AGENDADO com hora passada), Última ação por projeto; filtro por projeto e canal; abre no celular; atualiza sozinha | Marcos abre no celular e responde "o que saiu e o que falta" sem abrir planilha |
| 3 · Status automático (2 a 3 dias) | Coletor (n8n ou script) que confirma na fonte: Infobip por bulkId, AC por campanha, SendFlow por ação; grava ENVIADO/NÃO ENVIADO e números na base | Um disparo que falha aparece vermelho sem ninguém digitar |
| 4 · Alerta e padrão | WhatsApp só no urgente (falhou, atrasado, número caiu); modelo de planilha para projeto novo já ligado ao painel | Projeto novo entra no painel no dia 1 |

## Decisões pendentes (Marcos Paulo)

- Quais são as 3 planilhas.
- Quem mais vê o painel (Arthur, Ana, equipe) e se é celular, computador ou os dois.
- Tela: começar pela planilha central (mais rápido) ou ir direto para a página web.

- 14/12/2026 · Acesso criado para Arthur Galvão (arthur@advmais.com), papel editor-revisor, a pedido do Marcos Paulo; senha definida por ele (não fica no repo). Login conferido.
