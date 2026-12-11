---
tipo: historico
atualizado: 2026-11-26
---

# Versões

Detalhe técnico de cada versão no README do código: `projetos/grupo-participa/elaine/sem-07-2026-12/painel/README.md`.

| Versão | Data | O que entrou |
|---|---|---|
| v1 | 24/11 | Visão geral e Grupo ao vivo no n8n (aprovadas) |
| v2 | 24/11 | API como fluxo de nós, e-mail vertical, agenda em calendário, diário de disparos, métricas |
| v3 | 24/11 | login próprio, disparos editáveis gravando na planilha, cartões móveis, todos os grupos, verba |
| v4 | 24/11 | tela de projetos, liga/desliga, fases, análise, simulador |
| v5 | 24/11 | identidade oficial do Seminário; fluxo em vez de pastas; gráfico tracejado |
| v6 | 24/11 | Aprovação com 2 pessoas; canais no modelo da API; Materiais |
| v7 | 25/11 | fases em todo lugar; Conteúdo; leitura da Infobip por `callbackData` |
| v8 | 25/11 | "Ver o grupo", verba com sobra, cliques do Switchy, alerta de grupo suspenso, Pessoas |
| v9 | 26/11 manhã | Histórico de envios; e-mails mostram o que está no ar no AC; envios por dia |
| v10 | 26/11 tarde | Visão geral limpa (topo só dias, avisos em uma linha, caminho centralizado, gráfico acumulado); Cada lead dentro do Acontecendo agora; janela de nomes; efeito ao passar o mouse; Grupos no visual do WhatsApp; ações de nome e descrição do grupo na planilha |
| v11 | 26/11 tarde | Proteções: conferência automática com testes, trava de horário, cópia e volta na subida, alarme no WhatsApp (só urgente), confirmação escrita com prévia de quantos e quanto nas chaves liga/desliga |
| v12 | 26/11 tarde | Saúde do sistema abre as planilhas completas de inscritos, entregas da API, e-mail e grupo (busca e filtros); confirmação de e-mail acumulada |
| v13 | 26/11 tarde | Histórico de envios clicável (abre a peça na aba do canal); avisos com "Já vi", "Resolvido" e histórico de avisos |
| v14 | 26/11 tarde | API: tabela "Cada mensagem de API" com nome, data, cliques do Switchy e agrupada por tipo; fase com mais de um dia dividida por dia |
| v14 | 26/11 fim da tarde | **Mais de um projeto na mesma tela.** O HT34 (Holding Total, 18 a 20/12) abre pelo cartão da tela de projetos, com dados próprios (tabela `ht34_painel`, fluxo `[holding-total-2026-12] PAINEL · dados`), fases próprias (isca, recuperação do checkout, indicação, Meteóricos 1 a 3, pós-compra, recuperação da ativação, ativação, Dias 1 a 3) e as cores do HT. O Seminário não muda. Código do HT34 em `projetos/grupo-participa/prof-marcio/holding-total-2026-12/painel/` |
| v14 | 04/12 | Seminário: fases Faltam 5 e Faltam 4 tiradas da lista (pedido do Marcos; linhas CANCELADO na planilha). Faltam 3, 2 e 1 na Aprovação: peças F3/F2/F1-API e -GRUPO (grupo com GIF, campo `video`) e e-mails E092, E011 e E012, textos em `pecas/fonte/faltam3/` |
| v14 | 04/12 tarde | Disparo aberto: a Prévia ("como a pessoa recebe") fica ao lado do fluxo, aberta; Revisão embaixo (pedido do Marcos) |

## Próximos passos

- Evolution API para ler os administradores reais do grupo.
- Contador agregado de entregas antes de disparos de 10 mil ou mais.
- HT34: planilha de mensageria própria e coleta (hoje o plano vem do `plano.py`).
