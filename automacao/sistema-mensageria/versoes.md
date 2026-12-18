---
tipo: historico
atualizado: 2026-12-18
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

| v15 | 15/12 | HT34 com tudo da planilha: a coleta lê as 3 abas inteiras (até a linha 420, antes parava na 150) e as etapas novas (Onda 1 e 2, Segredos, Vídeo, Ações, Webinário 2027, Ativação), sem LIGAÇÃO e SMS (abas apagadas; a coleta tinha parado às 11h33 por isso). Cada peça mostra o motivo de NÃO ENVIADO, "Conferido na ferramenta" (ID preenchido pelo casamento), o sinal do vigia e os custos estimado e real; o link do doc da peça ("Copy no Drive") já vem da coluna COPY. Subida só do fluxo da tela e da coleta do HT34 (sem regravar os fluxos do Seminário) |
| v16 | 15/12 | **Sem login, por ordem do Marcos (15/12, escolheu "aberto para qualquer um" depois do aviso de risco).** A página entra sozinha com o usuário "Acesso aberto" (administrador, sessão até 2100). Quem tiver o endereço vê tudo e usa as chaves que ligam envio. O token fica em `~/.config/painel/aberto` e entra na página na subida (marcador `%%ABERTO%%`). Para voltar a pedir senha: apagar as linhas `user:acesso-aberto@sistema.local` e a `sess:` dele na tabela de acesso |
| v17 | 15/12 | Só a Hostinger: página pública do n8n desligada (o fluxo da tela fica desligado e serve de fonte; `sobe_painel.py` e `patch_ativacao.py` não o religam). Endereço novo `mensageria.grupoparticipa.app.br` criado na Hostinger e já com a página; falta o DNS no Cloudflare. `publicar.py` publica nos dois endereços |
| v18 | 15/12 | **HT34 com menu enxuto (pedido do Marcos):** Visão geral, Ativação, Disparos (Grupo · API · E-mail), Automações (API · E-mail), Agenda, Verba. Disparos lê cada peça da planilha por canal, dia a dia (hoje e próximos abertos, dias passados fechados), com situação, enviados, entregues, lidos/abertos, cliques, custo, motivo e links Copy/Arte/Link, e filtro Todos/Enviados/Agendados/Não saíram. Automações: API = tabela da recuperação e pós-compra (recht) + fluxograma; E-mail = automações do ActiveCampaign. Verba (antes vazia no HT34) mostra verba de mensageria, gasto, agendado, livre, métricas dos envios por canal e cada gasto da API; a aba Métricas saiu. Saíram do menu do HT34: API, E-mail, Grupos, SMS, Ligação, Compradores, Evento, Meteórico, Métricas, Materiais, Pessoas e Atualização (o código ficou; o Seminário não mudou). Script `projetos/grupo-participa/prof-marcio/holding-total-2026-12/painel/patch_menu.py` (+ `menu_tela.js` e `menu_tela.css`) |

| v19 | 18/12 | **HT34: Disparos › Evento por dia (pedido do Marcos).** Primeira sub-aba de Disparos: Véspera, Dia 1, 2 e 3; em cada dia três colunas, API · Grupo · E-mail, um cartão por mensagem com horário, situação (saiu com aceitos, agendada, espera você avisar), a copy inteira e o GIF ou a imagem. Peça agendada vira "saiu" quando passa a hora; a próxima fica em destaque. Dados na chave `evt34` (`painel/sobe_evento.py`, rodar depois de cada envio), tela por `painel/patch_evento.py` (+ `evt_tela.js`, `evt_tela.css`) |
| v20 | 18/12 | **HT34: Disparos no modelo do Seminário (print do Marcos: "tudo de mensageria dessa forma").** API, Grupo e E-mail: fases à esquerda (Véspera, Dia 1, 2 e 3 e as anteriores) e o caminho de cartões ligados à direita (hora, peça, situação, números, custo), abrindo no Dia de hoje. "Dia em colunas" fica como opção. Coleta passou a ler as seções "DIA n · AO VIVO", "PRÉ-EVENTO", "MÉTODO PERFEITO" e "WEBINÁRIO 2027 · PITCH" (antes ficavam de fora). `canal_tela.js`, `patch_canal.py`, `patch_coleta_dias.py`. |
| v21 | 18/12 | **HT34: Disparos revisado ("não consigo clicar").** Clique nas fases e nos cartões consertado (no Seminário o handler trocava para a aba do canal; no HT34 fica em Disparos). Peça aberta mostra a mensagem fiel que saiu: chave msg34 (template da Infobip com botões, GIF/vídeo e legenda do SendFlow), gerada por painel/sobe_mensagens.py. "Sem conexão" só depois de 2 falhas seguidas de rede, nova tentativa em 3 s. |

## Próximos passos

- Evolution API para ler os administradores reais do grupo.
- Contador agregado de entregas antes de disparos de 10 mil ou mais.
