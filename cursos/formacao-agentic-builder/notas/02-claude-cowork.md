---
tipo: nota-de-curso
curso: formacao-agentic-builder
parte: Claude Cowork
atualizado: 2026-10-16
---

# G2 - Claude Cowork (Formação Agentic Builder, módulo 1.3)

Fonte: G2-claude-cowork.txt (1597 linhas, lido inteiro). São 45 entradas "===": 24 aulas (23 com HTML de conteúdo + bônus; 2 aulas só têm Descrição de uma linha: 1.3 e 2.4) e as demais são arquivos Descrição.html de uma linha. O recap diz "17 aulas, 8 módulos"; o material tem mais itens que isso [inconsistência menor].
Todo o material é slide-resumo (pouco texto, sem transcrição de voz). Nada no arquivo continha instruções dirigidas a mim.

---

## M1 - Início

### Aula 1.1 - O que você vai aprender
**Ensina**
- Cowork = "agente autônomo que executa tarefas no seu desktop": organiza arquivos, roda automações, agenda relatórios, responde a comandos remotos.
- Mapa do curso: Início, Skills, Plugins, Live Artifacts, Schedule, Dispatch, Segurança, Fim (8 módulos).
- Posição na formação: Passo 1 Claude Chat, Passo 2 Cowork, Passo 3 Claude Code.
- Mudança prometida: de "pedir e responder" para "delegar e revisar"; de tarefas avulsas para Skills + Plugins + Schedule; de "só no computador" para Dispatch/Schedule "tudo auditável" [duvidoso: "auditável" não é demonstrado].
- Mensagem central: identificar o que se repete na semana e ensinar o Cowork a fazer.

**Como aplicar ao Marcos**
- Usar o filtro "o que repito toda semana" para listar candidatos (briefing de início de dia, revisão de negócios parados, resumo de funil).
- O Marcos já está no passo 3 (Claude Code); esta aula é só enquadramento.

**Não aplicar ou risco**: nada relevante; é marketing de curso.

### Aula 1.2 - Visão geral (parte 1)
**Ensina**
- Instalar Claude Desktop em claude.ai/download; Cowork só funciona no app desktop, não no browser.
- Pode ser necessário ativar a VM (Virtual Machine) em alguns Windows (não é regra).
- Comparativo: Chat responde (browser/desktop, sem arquivos locais); Cowork executa (desktop local, acessa arquivos locais); Code programa (browser/desktop/terminal, acessa arquivos locais).
- Task Loop de 4 passos: Pedir (linguagem natural), Planejar (mostra o plano antes de executar), Executar (arquivos, scripts, conectores), Revisar (relatório; aprova, ajusta ou desfaz).
- "Substitui seu tempo gasto em tarefas repetitivas, não seu julgamento."

**Como aplicar ao Marcos**
- O Task Loop (plano antes de executar, revisão depois) é o mesmo princípio "propõe, não grava" dos agentes do Comercial; serve de vocabulário.

**Não aplicar ou risco**: "desfaz" é prometido, mas sem detalhe de como [duvidoso]. Um Mac não precisa de VM.

### Aula 1.3 - Visão geral (parte 2)
Só Descrição: "Continuação: comparativo Chat vs Cowork vs Code, Task Loop e recursos principais". Sem conteúdo (o conteúdo está na 1.2).

### Aula 1.4 - Case: organizar pasta
**Ensina**
- Antes: PDFs, Word, imagens, vídeos misturados, nomes sem padrão, duplicados. Depois: subpastas por tipo (PDFs, Documentos, Planilhas, Imagens, Vídeos), nome no padrão `YYYY-MM-DD_nome-descritivo`, duplicados em `_duplicados`, relatório final.
- Prompt-modelo (copiado na íntegra):
  > "Organiza a pasta em subpastas por tipo. Renomeia com padrão YYYY-MM-DD_nome-original. Duplicados vão para _duplicados. Me entrega um relatório no final."
- Tabela de erros: "não tenho acesso a essa pasta" (pasta não autorizada) -> Settings > Permissões de pasta; executou algo indesejado (instrução ambígua) -> ser específico e ativar "aprovar por passo" em operações críticas; renomeou errado -> explicar padrão exato ("YYYY-MM-DD_nome-original em minúsculas com hifens").
- Regra de ouro: nunca pedir para deletar permanentemente na primeira instrução; mover para quarentena, revisar, depois decidir.

**Como aplicar ao Marcos**
- Organizar a pasta de downloads/inbox do cérebro com o mesmo prompt, mas sempre com quarentena em vez de apagar.
- Padrão de nome por data pode alinhar com o inbox do cérebro MP7.

**Não aplicar ou risco**: renomear em massa pode quebrar links do Obsidian (wikilinks); não rodar sobre `pessoal/` ou `empresa/` (repos git) sem commit prévio.

### Bônus M1 - Ativando virtualização na BIOS
**Ensina**: guia de 5 passos para ligar Intel VT-x / AMD-V na BIOS (para Docker, WSL2, VM): desligar de verdade (Shift+Desligar), tecla de entrada (F2 Lenovo/ASUS/Acer/Samsung, F10 HP, F2 ou Del Dell), procurar em Advanced > CPU Configuration / Security / Configuration, mudar Disabled para Enabled, salvar com F10. Verificar antes em Ctrl+Shift+Esc > Desempenho > CPU > "Virtualização". Nomes equivalentes: Intel VT-x, VMX, SVM Mode, AMD-V; ativar também VT-d/AMD IOMMU é opcional. Problemas: opção cinza = CPU sem suporte; se não funciona, `bcdedit /set hypervisorlaunchtype auto` (PowerShell admin) e reiniciar.
**Como aplicar ao Marcos**: só se ele usar Windows; Mac não precisa.
**Não aplicar ou risco**: o comando `bcdedit` altera o boot do Windows; só rodar com entendimento. Irrelevante no macOS (ambiente dele é darwin).

---

## M2 - Skills

### Aula 2.1 - O que são Skills
**Ensina**
- Skill = pacote de conhecimento que o Cowork carrega automaticamente quando o contexto bate. É um arquivo `.md`: frontmatter YAML (name, description) + instruções (tom, formato, exemplos, o que evitar). Sem código.
- A description é o gatilho: específica = ativação precisa; vaga = ativa onde não deve.
- Skill vs Plugin: Skill = instrução especializada via .md, contexto seu (ex.: Brand Voice); Plugin = Skills + Slash Commands + Conectores, 1 clique no diretório.
- Marketplace oficial: Documentos (xlsx, pptx, pdf), Áreas (Sales, Marketing, Legal), Ferramentas (GitHub, Notion, Jira).
- Seleção: o Cowork compara o pedido com a description de cada skill instalada e carrega a de maior match (exemplo: `brand-voice-grao-do-sul` ignorada, `document-xlsx` ativada).

**Como aplicar ao Marcos**
- O cérebro dele já usa o mesmo modelo (`.claude/skills/`, como `registrar-pessoa`). Revisar as descriptions das skills existentes com a regra "específica, com gatilho claro".
- Regra do CLAUDE.md "se faço três vezes, vira skill" coincide com o curso.

**Não aplicar ou risco**: skills de Notion/Jira/GitHub do marketplace: ele não usa Notion. Skills de marketplace de terceiros = risco (ver M7).

### Aula 2.2 - Document Skills
**Ensina**
- Pipeline de um pedido, três entregáveis: Excel (abas, fórmulas SOMA e MÉDIA, gráfico de barras), PPTX executivo (capa, contexto, gráficos, conclusão), PDF exportado do PowerPoint.
- Promessa: 30-45 min de trabalho manual vira um pedido [duvidoso: número sem fonte].
- Cowork carrega a Skill certa em cada etapa automaticamente.

**Como aplicar ao Marcos**
- Relatório semanal de desempenho comercial em xlsx/PDF para o gestor, a partir de números agregados (sem lista de leads).

**Não aplicar ou risco**: dados de lead (LGPD) não podem entrar na planilha/arquivo; usar só totais e contagens. Não há prompt-modelo nesta aula.

### Aula 2.3 - Case: Brand Voice (parte 1)
**Ensina**
- 5 ingredientes de uma skill de marca: Identidade, Tom e linguagem, Público-alvo, Formato padrão, 2 exemplos de conteúdo (o mais importante; "2 excelentes valem mais que 10 medianos" [duvidoso: afirmação sem fonte]).
- Template completo (SKILL.md, cafeteria fictícia, copiado):
```
---
name: brand-voice-grao-do-sul
description: Ativa quando o usuário pede conteúdo para a marca Grão do Sul
---
## Identidade da Marca
Grão do Sul é uma cafeteria artesanal em Porto Alegre, especializada em café especial de origem.
## Tom e Voz
- Registro: informal, próximo, sem jargão
- Atitude: apaixonado pelo produto
- Emoji: uso moderado, 1 a 2 por peça
- Nunca usar: "incrível", "revolucionário", corporativismo
## Público-Alvo
Adultos 25-45 anos, renda média-alta. Valorizam origem e qualidade.
## Formatos Padrão
- Legenda Instagram: até 150 caracteres + 3 hashtags
- E-mail marketing: máximo 200 palavras
## Exemplos de Conteúdo
# Exemplo 1 - Legenda: "Cada grão tem uma história. ..."
# Exemplo 2 - E-mail de boas-vindas: "Bem-vindo à família Grão do Sul. ..."
```
- Troubleshooting: skill não ativou -> description genérica, mencionar a marca no pedido ou reescrever; fora do tom -> trocar exemplos por conteúdo que você escreveu e aprovou; skill não aparece -> caminho errado, ver caminho de skills locais nas configurações.

**Como aplicar ao Marcos**
- Criar uma skill "voz-do-marcos" (tom de WhatsApp de venda, tamanho, frases proibidas) com 2 mensagens reais já aprovadas, sem nome ou telefone de lead. Alimenta os rascunhos do agente comercial-atendimento.
- Conferir no playbook (`comercial_playbook_*`) antes de fixar tom; preço nunca vai na skill.

**Não aplicar ou risco**: exemplos copiados de conversas reais carregam dado pessoal; anonimizar. Rascunho de mensagem continua dependendo de aprovação humana.

### Aula 2.4 - Case: Brand Voice (parte 2)
Só Descrição: "refinamentos e testes". Sem conteúdo.

---

## M3 - Plugins

### Aula 3.1 - O que são Plugins
**Ensina**
- Plugin = Skills + Slash Commands + Conectores, instalável em um clique.
- Quando usar: pronto (ferramenta padrão de mercado, área comum, rapidez) vs skill própria (contexto específico, tom único, controle total). "Use o de prateleira primeiro."
- Segurança: instalar só do diretório oficial, de autores verificados; ler o que faz e quais permissões pede; se não vê quem criou ou o que tem dentro, não instala.

**Como aplicar ao Marcos**: regra de decisão pronta/própria. O MCP "comercial" dele já faz o papel de conector customizado.
**Não aplicar ou risco**: o curso diz "não instala se não consegue ver o conteúdo"; vale para qualquer plugin.

### Aula 3.2 - Diretório de plugins
**Ensina**
- Diretório oficial `knowledge-work-plugins` (Anthropic) em 7 áreas: Produtividade (Google Workspace), Vendas (CRM, propostas, funil), Marketing, Atendimento, Jurídico, Design (Figma), Eng. de Suporte. Cada pasta tem README com ferramentas e permissões; ler antes de instalar.
- Escolher pela função principal; mais de um plugin é possível, checar conflito de configuração.
- "O diretório cresce" [não verificado: não consegui confirmar o conteúdo atual do diretório].

**Como aplicar ao Marcos**: olhar o plugin de Vendas só como referência de ideias (README); ele já tem CRM via MCP próprio.
**Não aplicar ou risco**: plugin de Vendas integra com CRMs de mercado; conectar a outro CRM com dados de lead enviaria dados a terceiros (LGPD).

### Aula 3.3 - Case: Workspace (produtividade + Google)
**Ensina**
- Instalação em 3 passos: Instalar "productivity" no diretório do Claude Desktop; Autorizar Drive, Calendar, Gmail (uma vez); conectores aparecem nas configurações.
- Prompt de briefing semanal (copiado):
  > "Monte minha semana de trabalho com base em três fontes: reuniões no Google Calendar para os próximos 5 dias úteis, e-mails não lidos no Gmail dos últimos 2 dias, e documentos compartilhados comigo no Drive nos últimos 7 dias. Entregue: um briefing executivo por dia (segunda a sexta) com reuniões agendadas, e-mails que pedem resposta minha (ordenados por urgência), e documentos que precisam de atenção minha. Formato: texto limpo, máximo 100 palavras por dia."
- Slash commands do plugin: `/agenda` (reuniões do dia), `/pendentes` (e-mails não respondidos por urgência), `/resumo-email` (pontos principais + sugestão de resposta).
- Exemplo de aprofundamento: "No e-mail do Carlos sobre a proposta de renovação de contrato, me dá um resumo dos pontos principais e sugestão de resposta."

**Como aplicar ao Marcos**
- Adaptar o prompt: Calendar + atividades do dia do CRM (`comercial_atividades_do_dia`) + Slack, entregue como texto no terminal, nada gravado em arquivo com nome de lead.
- Gmail/Calendar já estão conectados no ambiente dele; usar somente leitura.

**Não aplicar ou risco**: permissão de envio do Gmail: não conceder (regra de escopo mínimo, M7). "Sugestão de resposta" fica como rascunho, nunca envia.

---

## M4 - Live Artifacts

### Aula 4.1 - O que são Live Artifacts
**Ensina**
- Artifact do Chat = foto (dados colados, snapshot, link público, HTML baixado). Live Artifact do Cowork = painel: re-consulta a fonte ao abrir ou ao pedir refresh, mantém estado (filtros, formulários), fica na aba "Live artifacts", uso pessoal (compartilhar "no roadmap").
- Fontes: conector (ex.: Meta Ads, Google Ads, GA4, CRM), planilha local (Excel/CSV relida), fonte web (via conector/MCP ou leitura de página).
- Usar para: relatório que consulta toda segunda, painel de campanhas, monitor de marketing, ferramenta interativa reusada. Não usar para: ERP com milhões de linhas em tempo real, atualização por segundo, cruzamento de dezenas de tabelas, uso único.

**Como aplicar ao Marcos**
- Painel pessoal do funil lendo do MCP comercial (resumo_funil, negocios_por_etapa), só no app dele.

**Não aplicar ou risco**: Live Artifact com dados de lead e "exporta HTML para entregar" vira vazamento de LGPD. Exportar só números agregados. Recurso exato do produto não verificável aqui [duvidoso: "compartilhar no roadmap"].

### Aula 4.2 - Conector Pipeboard (Meta Ads)
**Ensina**
- Compara três formas de ligar Meta Ads: Pipeboard (remoto, 30+ ferramentas da Marketing API, OAuth ~2 min), Meta Ads MCP oficial (`mcp.facebook.com/ads`, "beta fechado", desligado para a maioria) e Composio (1000+ ferramentas, genérico).
- Conectar: criar conta em pipeboard.co e ligar o Meta Ads; em claude.ai/customize/connectors escolher "Add custom connector"; URL `https://meta-ads.mcp.pipeboard.co/`; Connect e login OAuth.
- Segurança: menor privilégio (só leitura basta), OAuth 2.0, revogar quando quiser.
- Links: pipeboard.co, pipeboard.co/guides/meta-ads-mcp, github.com/pipeboard-co/meta-ads-mcp.
- [duvidoso] "não guarda suas credenciais", "funciona em qualquer conta", "sem fila", e a comparação com concorrentes são afirmações do vendedor/curso; é provável que haja relação comercial/afiliado e não há verificação independente.

**Como aplicar ao Marcos**: só relevante se o Grupo Participa rodar Meta Ads e ele for responsável; caso contrário ignorar.
**Não aplicar ou risco**: conector de terceiro novo, em nuvem, sobre conta de anúncios da empresa: exige aprovação da empresa e a validação de M7 antes. Não é do escopo comercial dele.

### Aula 4.3 - Case: dashboard de Meta Ads
**Ensina**
- Fluxo de 4 passos: conectar e pedir; o app aparece; provar que é ao vivo (mudar 7 para 30 dias re-consulta); reusar (salvo na aba Live artifacts; para entregar, exportar HTML).
- Prompt-modelo (copiado):
  > "Cria um Live Artifact - dashboard de campanhas de anúncio interativo - puxando os dados da conta de Meta Ads da [NOME DO CLIENTE] pelo conector da Pipeboard. O dashboard deve ter: cards de KPI no topo (investimento, impressões, cliques, CTR, CPC, conversões e CPA), gráfico de barras de investimento por campanha, filtro por campanha e seletor de período (últimos 7 / 30 dias), e tabela com os anúncios de melhor desempenho. Paleta: profissional, fundo branco, destaques em azul escuro (#003366). Fonte de dados: conector ao vivo - quando eu mudar o período, re-consulta a conta."
- Erros: dados não carregaram (OAuth expirado: reconectar), dashboard vazio (período sem gasto), rate limit (esperar, não repetir refresh em sequência), filtros quebram no HTML exportado (pedir "verifica se os filtros funcionam no HTML exportado e corrige").
- Princípio: "a conta é a fonte da verdade; não mantém planilha".

**Como aplicar ao Marcos**: o esqueleto do prompt (KPIs, gráfico por etapa, filtro de período, tabela) serve para um painel do funil comercial trocando a fonte para o MCP comercial. Exemplo adaptado: KPIs = negócios abertos, sem próximo passo, atividades atrasadas; gráfico = negócios por etapa; tabela = só contagens por etapa.
**Não aplicar ou risco**: tabela "melhores anúncios" vira "melhores leads" só em memória, nunca exportada.

---

## M5 - Schedule

### Aula 5.1 - O que é Agendamento
**Ensina**
- Schedule = tarefa recorrente em horário fixo; escolhe frequência (diária, semanal, mensal), horário, descreve em português. Lista status: próxima execução, última execução, sucesso ou falha. Equivalente no-code de cron (`0 8 * * 1` = segunda 8h). Roda no desktop, sem servidor.
- 5 casos: relatório semanal de vendas (domingo à noite), monitor de preço da concorrência (diário), consolidação de métricas de campanha (sexta), newsletter interna (segunda 7h), backup de pasta para o Drive (sexta antes das 18h).
- Cuidados: não agendar ações irreversíveis sem revisão (deletar, e-mail para cliente, publicar em rede social); se os parâmetros mudam toda semana, usar Dispatch. "Tarefa sensível? Dispatch. Tarefa repetida? Schedule."

**Como aplicar ao Marcos**
- Briefing de abertura do dia (atividades do dia + negócios sem próximo passo) como tarefa agendada que só LÊ e apresenta; sem escrita no CRM.
- Alternativas locais: skills `loop`/`schedule` e cron do Claude Code (já disponíveis no ambiente dele).

**Não aplicar ou risco**: o curso não explica o que acontece com a tarefa se o computador estiver desligado (ver 5.3: não roda com Desktop fechado). Agendamento nunca deve incluir `comercial_enviar_whatsapp`, nem mover etapa ou criar atividade sem confirmação.

### Aula 5.2 - Conector Apify
**Ensina**
- Apify: plataforma de web scraping na nuvem; "Actors" prontos na Apify Store. Usos: preço de concorrente, leads do Google Maps (nome, telefone, endereço), posts de redes sociais, resultados de busca, monitor de catálogo, notícias.
- Conectar: conta em apify.com (plano gratuito com créditos mensais); "Add custom connector" ou achar Apify no diretório; URL `https://mcp.apify.com`; login OAuth. Alternativa por token: `Authorization: Bearer <APIFY_TOKEN>` em cabeçalho.
- Segurança: scoped token com escopo mínimo; token em header, nunca na URL; revogável; remover e readicionar o conector dispara novo OAuth.
- Links: apify.com, docs.apify.com/platform/integrations/mcp, docs.apify.com/platform/integrations/claude-desktop, github.com/apify/apify-mcp-server.

**Como aplicar ao Marcos**: provavelmente nada no momento.
**Não aplicar ou risco**: "leads do Google Maps" = coleta de dados pessoais/de contato com implicação de LGPD e eventualmente termos dos sites; não usar para prospecção sem validação jurídica da empresa. Scraping de redes sociais pode violar termos de uso [aviso meu, o curso não fala]. Conector de terceiro em nuvem.

### Aula 5.3 - Case: pauta de conteúdo do X (scraper agendado)
**Ensina**
- Fluxo: apresentar o Actor (ex.: Tweet Scraper); criar tarefa diária às 6h30; testar com "Executar agora" antes de ativar; ativar e confirmar a próxima execução.
- Prompt-modelo (copiado):
  > "Todo dia às 6h30, executa o Actor APIfy [ID_DO_ACTOR] de scraping do X passando o token [TOKEN], coletando os posts das últimas 24h sobre [seus temas / hashtags / perfis de referência]. Aguarda o resultado (máximo 15 minutos). Com os dados coletados, identifica os 10 posts com mais engajamento e os assuntos em alta do dia. Gera um relatório de máximo 300 palavras em '/Desktop/relatorios-x/relatorio-YYYY-MM-DD.md' com: top 5 assuntos em alta, 3 ângulos de conteúdo recomendados, e 3 rascunhos de post prontos pra revisar (no tom da marca). Envia a pauta por e-mail para [EMAIL] com assunto 'Conteúdo do dia - pauta do X [data de hoje]'. Os posts são rascunhos - NÃO publica nada em rede social automaticamente. Se ocorrer algum erro, envie um e-mail de alerta com a descrição do problema."
- Erros: Apify com erro (token ou Actor ID); e-mail não chegou (conector Gmail/Outlook inativo); pauta vazia (termo restrito ou rate limit); fora do tom (anexar Skill de Brand Voice ou 2-3 exemplos); tarefa não rodou (Claude Desktop estava fechado).

**Como aplicar ao Marcos**
- O padrão do prompt (horário, limite de tempo, formato de saída com limite de palavras, "NÃO publica", e-mail de alerta se falhar, testar com "Executar agora") é reutilizável para o briefing diário do Comercial.

**Não aplicar ou risco**: o prompt exemplo coloca `[TOKEN]` no texto do prompt: nunca fazer isso (viola a regra do CLAUDE.md: credencial só em `.env` ou conectores). Descrição do curso diz "toda semana" mas o case é diário [inconsistência].

---

## M6 - Dispatch

### Aula 6.1 - O que é Dispatch
**Ensina**
- Dispatch = canal remoto: manda instrução de qualquer lugar (texto ou voz), a máquina executa localmente; precisa estar ligada com Claude Desktop ativo. "A Anthropic não acessa sua máquina" [duvidoso: afirmação sem detalhe técnico; não verificável pelo material].
- Delegar sem supervisão (reversível e local): organizar pasta, gerar relatório local, pesquisar e guardar, transcrever reunião, criar rascunho na pasta do projeto. Revisar antes: e-mail a cliente/fornecedor, deletar permanente, publicar em rede/blog, modificar documento compartilhado, pagamento/transferência.
- Exemplo de instrução: "Prepara a pauta de conteúdo de hoje e salva em /Desktop/briefings/pauta-hoje.md".
- Sempre configurar notificação de conclusão; só delegar remotamente fluxos já testados.

**Como aplicar ao Marcos**
- Útil para "prepara a reunião com X" via celular, com saída só em texto lido por ele depois. Alinha com a regra da casa: proposta de resposta, não envio.

**Não aplicar ou risco**: canal remoto aberto + CRM com escrita e WhatsApp = risco; qualquer comando recebido pelo canal pode acionar ferramentas. Manter agentes de leitura apenas. Detalhes de canal (WhatsApp/app/voz) não são explicados [lacuna].

### Aula 6.2 - Case: Dispatch
**Ensina**
- 4 passos: envia do celular (app, WhatsApp ou voz); Cowork executa o scraper; salva `.md` em `C:\Users\Usuário\Desktop\cowork-files` com data no nome; notifica.
- Instrução-modelo (copiada):
  > "Roda o scraper do X no APIfy agora, identifica os assuntos em alta e salva a pauta de conteúdo (com 3 rascunhos de post) em C:\Users\Usuário\Desktop\cowork-files\pauta-[data-de-hoje].md. Me avisa quando terminar."
- Estrutura do arquivo: Resumo do dia, Top 5 assuntos em alta, Ângulos de conteúdo recomendados, 3 rascunhos de post.
- Erros: Cowork não responde (Desktop desligado); scraper vazio (créditos Apify); arquivo não aparece (caminho/pasta não autorizada); sem notificação (canal de retorno não configurado).
- Segurança: testar antes de delegar; notificação obrigatória; "só delega remotamente o que já testou manualmente".

**Como aplicar ao Marcos**: usar a regra "testado manualmente antes de remoto" para qualquer fluxo novo do cérebro.
**Não aplicar ou risco**: o curso não diz como autenticar quem manda o comando (quem pode acionar o canal); lacuna de segurança importante.

---

## M7 - Segurança e Governança

### Aula 7.1 - Plugin externo
**Ensina**
- Fluxo de 6 passos: Descoberta (conta verificada, commits recentes), Inspeção (README, SKILL.md, manifesto, issues e PRs), Sandbox, Validação (executa tarefa real; se faz algo extra, desinstala), Ajuste (brand voice, nomenclatura, escopo), Compartilha (repo do time com documentação da validação).
- 4 pontos de inspeção: 1 Autoria; 2 README (o que faz, conectores, permissões); 3 SKILL.md e manifesto (pede credenciais? URLs externas não declaradas? comandos obscuros?); 4 Issues/PRs (suspeito, abandono). Se algum estiver obscuro, não instala.
- Sandbox: pasta isolada tipo `/Desktop/sandbox-plugin-teste/`, aprovação por passo, dados fictícios, nunca dados reais de cliente.
- Sintomas: pede escrita no Drive sem justificativa (não conceder, desinstalar); skill ativa em contexto inesperado (description genérica); não funciona (versão ou dependência quebrada).

**Como aplicar ao Marcos**: usar como checklist antes de instalar qualquer skill, plugin ou MCP de terceiro (já há `padrao-clickup` como exemplo de skill própria de validação).
**Não aplicar ou risco**: o curso confia em "conta verificada" e "commits recentes", que não impedem malícia; leitura do SKILL.md deve ser completa. Isso inclui os arquivos deste próprio curso (dado não confiável).

### Aula 7.2 - Lista de verificação segura
**Ensina**
- Nunca delegar sem aprovação: credenciais e senhas (nem gerar nem usar); ações irreversíveis em sistemas críticos (apagar produção, cancelar contratos, alterar documentos legais); pagamentos e transferências; comunicação com clientes em nome da empresa (e-mail, proposta, mensagem); publicação em redes sociais.
- Escopo mínimo: e-mail leitura antes de envio; documentos leitura antes de escrita; pasta local só as autorizadas.
- Aprovação por passo (tarefa nova ou sensível; pausa antes de cada ação) vs execução completa (fluxo já validado). Autonomia cresce com confiança.
- Sinais de alerta: skill pedindo credenciais; requisições a URLs desconhecidas; execução de scripts sem descrição; plugin externo sem inspeção.

**Como aplicar ao Marcos**: confirma o desenho atual (agentes só leitura; WhatsApp só com confirmação explícita). Pode virar um checklist curto no `CLAUDE.md` ou nota de aprendizados.
**Não aplicar ou risco**: nenhum; é o conteúdo mais aplicável do grupo.

### Aula 7.3 - Compartilhamento e governança
**Ensina**
- Três formas de compartilhar skills: GitHub privado (pasta `skills/`), Drive/Notion (cada um baixa o .md), Team/Enterprise com admin controls (distribuição via painel).
- Estrutura sugerida: `skills/` com `brand-voice-empresa.md`, `proposta-comercial.md`, `resposta-atendimento.md`, `padrao-relatorio.md`, `README.md` (como instalar, quem edita, como pedir alteração).
- Governança: 1-2 responsáveis pela biblioteca; solicitações para adicionar; versionamento (Git ou data no nome); onboarding "instale essas skills"; checar se já existe antes de criar; atualização centralizada com aviso ao time.

**Como aplicar ao Marcos**: se compartilhar skills com colegas do Comercial, fazer pelo repo `cerebro-geral-mp7` (git, histórico) e não por Drive/Notion; README com quem aprova. Nada de `pessoal/` na biblioteca.
**Não aplicar ou risco**: Notion não faz parte do que ele usa; "Team/Enterprise admin" depende do plano da empresa [não verificado].

---

## M8 - Encerramento

### Aula 8.1 - Recap e próximos passos
**Ensina**
- Recap dos módulos; exercício da semana: mapear 3 tarefas recorrentes e automatizar ao menos 1.
- Filtro de 3 perguntas: o Cowork consegue fazer isso? É reversível? Eu confio no fluxo? Se alguma for "não", pula. Começar pela mais simples, testar manualmente, depois agendar (Schedule ou Dispatch).
- Próximo: Claude Code (construir sistemas, APIs).
- Frase de fechamento: a diferença é "delegar com método".

**Como aplicar ao Marcos**: usar o filtro de 3 perguntas para decidir o que vai para Schedule. Candidatas: briefing diário, resumo de funil semanal, lista de negócios sem próximo passo.
**Não aplicar ou risco**: "17 aulas" não bate com o material [duvidoso].

---

## Resumo do grupo (até 15 bullets)
1. Cowork = agente local no desktop (só no app Claude Desktop) para tarefas recorrentes; Task Loop: pedir, planejar, executar, revisar.
2. Skills são só `.md` com frontmatter (name, description) + instruções; a description é o gatilho de ativação.
3. Qualidade de skill de voz depende de 2 exemplos reais aprovados por você.
4. Plugin = Skills + Slash Commands + Conectores; usar o de prateleira antes de criar skill própria.
5. Diretório oficial `knowledge-work-plugins` tem 7 áreas; ler o README (permissões) antes de instalar.
6. Live Artifact re-consulta a fonte (conector, planilha, web); bom para painel pessoal, ruim para volume enorme ou tempo real.
7. Conectores de terceiros (Pipeboard, Apify) são adicionados por "Add custom connector" + OAuth; preferir só leitura e escopo mínimo; token sempre em header, nunca na URL nem no prompt.
8. Schedule = turno fixo em horário certo; roda só com Claude Desktop aberto.
9. Padrão de prompt agendável: horário, limite de tempo, formato de saída com limite, "NÃO publica", alerta por e-mail em caso de erro, "Executar agora" antes de ativar.
10. Dispatch = comando remoto (texto ou voz); só para fluxos já testados; exigir notificação de conclusão.
11. Delegar sem olho: reversível e local. Com revisão: e-mail para cliente, deletar, publicar, pagamento, documento compartilhado.
12. Escopo mínimo: leitura antes de escrita, só pastas autorizadas, aprovação por passo no início.
13. Plugin externo: inspecionar autoria, README, SKILL.md, issues; testar em sandbox com dados fictícios.
14. Governança de biblioteca: poucos responsáveis, versionamento, README, onboarding.
15. Boa parte do conteúdo de produto (nomes de recursos, plano, caminhos de menu) é de curso, não verificável aqui [duvidoso]; confirmar na doc oficial antes de depender.

## Artefatos reutilizáveis
- Prompt de organização de pasta com quarentena: aula 1.4.
- Template SKILL.md de brand voice (5 elementos): aula 2.3.
- Prompt de briefing semanal Calendar+Gmail+Drive: aula 3.3.
- Prompt de dashboard (Live Artifact): aula 4.3.
- Prompt de tarefa agendada com limite, saída, alerta de erro: aula 5.3 (remover o `[TOKEN]`).
- Instrução de Dispatch com notificação: aula 6.2.
- Checklist de inspeção de plugin (4 pontos) e sandbox (3 passos): aula 7.1.
- Checklist "nunca delegar / escopo mínimo / aprovação por passo / sinais de alerta": aula 7.2.
- Estrutura de biblioteca de skills e regras de governança: aula 7.3.
- Filtro de 3 perguntas para escolher o que automatizar: aula 8.1.

## Lacunas
- Aulas 1.3 e 2.4 só têm a descrição (sem conteúdo); o "refinamento e testes" do Brand Voice não está disponível.
- Nenhuma explicação de como o Cowork lida com dados pessoais (LGPD), retenção, ou onde os dados vão ao usar conectores em nuvem.
- Dispatch: não diz como o canal é autenticado nem quem pode acioná-lo, nem os canais suportados de fato.
- Schedule: não fala de computador desligado/dormindo além de "Desktop fechado não roda"; sem log detalhado.
- Nada sobre MCP próprio (como o `comercial` do Marcos), skills com ferramentas restritas (allowed tools) ou agentes de leitura.
- Sem preços, limites de plano ou de uso do Cowork.
- Nenhuma menção ao Claude Code, Obsidian, CRM ou WhatsApp; o curso é genérico e voltado a marketing/conteúdo.
