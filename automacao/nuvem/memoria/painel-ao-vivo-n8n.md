---
name: painel-ao-vivo-n8n
description: Painel ao vivo de mensageria hospedado no n8n (1º do seminário 07/12); página + dados por webhook, chave no link; modelo para outros projetos
metadata:
  type: project
---

Em 24/11/2026 o Marcos Paulo pediu "algo visual, tipo um sistema" para ver API por template, e-mail, grupo e link em tempo real. Está no ar em `https://n8n.grupoparticipa.app.br/webhook/painel-seminario#<chave>` (chave em `~/.config/painel/sem-07`), código em `projetos/grupo-participa/elaine/sem-07-2026-12/painel/`.

**Why:** o maior gargalo dele é saber o que saiu; artefato do claude.ai não lê o n8n ao vivo.
**How to apply:** projeto novo copia essa pasta. Só contagens; do lead, só o nome no "Acontecendo agora" (ordem de 25/11), nunca telefone ou e-mail. Não consultar o SendFlow em laço ([[sendflow-nao-consultar-em-laco]]); usar sendhook. n8n serve HTML com sandbox (sem localStorage; JSON com CORS `*` e POST form-urlencoded). Cada versão de template com `bulkId` próprio. Convites do WhatsApp: conferir do Mac (o servidor leva 429). Ver [[sem-07-elaine-dezembro]] e [[status-envio-na-hora]].

**Gosto dele (24/11/2026, v2):** Visão geral e Grupo aprovados, não mexer. API como fluxo de nós (gatilho, mensagem, botão ligado à próxima), e-mail em fluxo vertical tipo ActiveCampaign, agenda em calendário com diário de disparos. Cada disparo é metrificado na planilha (etapa PRÉ até 06/12) e vira cartão no painel; quer visual moderno e documentação sempre em dia.

**v3 (24/11/2026):** login no próprio n8n (scrypt, primeiro acesso e senha por e-mail do AC), disparos editáveis que gravam na planilha, cartões móveis, todos os grupos do SendFlow (ADM e link direto), verba. Quer tudo no Drive e documentado: lista, copy e arte com link em cada disparo. Visão geral: fluxograma com filtro de data, não tabelas.

**v4 (24/11/2026):** o sistema abre numa tela de projetos (ativos e antigos, logo e cores de cada um); só o Seminário tem painel ligado, os próximos entram por essa tela. Pastas e subpastas por clique (Recuperação, Faltam 5 a 1, CPL 1 a 5), liga/desliga no painel, análise do que deu certo e por quê, simulador livre. Ele quer ideias e insights prontos ("faça isso"), sempre com o motivo.

**v5 (24/11/2026), correções dele:** "pastas e subpastas" quer dizer fluxograma/caminho, nunca árvore de pastas. Gráfico de inscrições é linha tracejada. Tela de projetos minimalista: 2 cartões grandes no centro (logo, nome, mês), antigos pequenos no canto inferior esquerdo, sem logo do Grupo Participa e sem "novo projeto". Grupos abre em métricas. Pouca leitura, muita interação e sombra laranja. Marca oficial do Seminário no Drive 1yM_ho3Z9CCf3H5hDS0FB83yLf8eh13iF.

**v6 (24/11/2026):** v5 muito aprovada ("ficou surreal de bom"). Toda mensagem passa por aprovação no painel: 2 pessoas (ele e a Ana Vieira, sem nomear na tela), com aprovar, ajuste, reprovar, cancelar e observação; nada sai sem isso. Todos os canais seguem o modelo da API (Onboarding, Disparos por fase). Grupo: aquecimento não tem mensagem, mas tem faltam 5 a 1; grupos antigos recebem a mesma mensagem + link. Em todo envio real, atualizar também AC/AD dos antigos.

**v7 (25/11/2026):** ele quer todo lugar com fases no modelo de E-mail › Disparos (estações à esquerda, fluxograma à direita). Gostou muito da parte de cima da Aprovação e de Materiais. Aba Conteúdo lê roteiros dentro do painel. Aviso de leitura da Infobip vem sem bulkId: callbackData tem que ser o código do disparo. Ordem seguinte dele: construir as copies.

**25/11 tarde:** "Acontecendo agora" mostra o nome em inscrição, API e grupo (botão não). Formulário do seminário é na própria página: nunca pedir formulário em mensagem. Copies de e-mail vão para Aprovação com prévia no painel antes de ir ao AC.

**25/11 15h:** aquecimento tem disparo em API, e-mail E grupo (lives: hoje, falta 1 hora, começou; vídeos: 1), corrigindo a nota da v6. Ele quer interação no topo (subjanela por dia).

**v8 (25/11/2026, 17h):** Grupos abre em Mensagens (por fase), não em métricas (corrige a v5). Ele quer "Ver o grupo" como no WhatsApp: nome, foto, descrição editável, quem envia e ADMs. Peça ENVIADA continua visível na Aprovação. Conteúdo fica embaixo, acima de Pessoas. Verba: já gastou, agendado, vai gastar, com sobra de R$ 500 (CONFIG, linha SOBRA LIBERADA). Cliques por envio vêm do Switchy e incluem testes. E-mail só com a logo, sem foto da Dra. Elaine (exceto os de 25/11). Ordem no chat vira evento LIBERADO na tabela Revisao, sem forjar voto da Ana. CSS: nunca reusar `.vivo` (é o rodapé "ao vivo").

**26/11:** pediu na Visão geral um quadro pequeno "Histórico de envios" (feitos, agendados, pendentes do dia; filtro hoje/ontem/dia e canal). Feito com `historico()`; padrão para os outros projetos.

**26/11 tarde (v9):** quer visão geral limpa: topo só dias clicáveis + próxima live (sem inscritos por dia nem cartões), avisos numa linha que abre lista, Histórico só disparos (nunca automação), quadro "Cada lead" (inscrição→API→e-mail→grupo com linha cheia/tracejada), Acontecendo agora sem botões, Saúde clicável. Grupos: visual do WhatsApp para computador, só o grupo atual.

**Documentação (26/11):** o sistema mora em `automacao/sistema-mensageria/` (README, arquitetura, telas, dados, operacao, novo-projeto, versoes, ferramentas/). Toda mudança no painel atualiza versoes.md e o doc da parte mexida.

**26/11 (v14): HT34 no mesmo sistema.** Ordem dele: "tudo num sistema só". A tela é única (PJS por projeto); o cartão Holding Total abre o HT34 com tabela `ht34_painel`, fluxo `[holding-total-2026-12] PAINEL · dados` e cores do HT. Scripts em `projetos/grupo-participa/prof-marcio/holding-total-2026-12/painel/`. Outra sessão mexe na tela do Seminário ao mesmo tempo: sempre puxar a main antes de `sobe_painel.py` e testar com `usuario_teste.py cria <nome>` próprio.
