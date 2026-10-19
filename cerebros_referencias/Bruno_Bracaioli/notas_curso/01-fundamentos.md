---
tipo: nota
curso: claude-code-architect
modulo: "Módulo 1 Fundamentos (F30 a F34)"
atualizado: 2026-10-19
---

# Módulo 1: Fundamentos (F30 a F34)

Mapa: [[cerebros_referencias/Bruno_Bracaioli/notas_curso/00-mapa-das-aulas|00-mapa-das-aulas]]. Índice bruto: [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|índice do curso]].

Leitura: as 5 transcrições inteiras (Whisper, com erros de termo corrigidos pelo contexto: "Cloud" = Claude, "Raico" = Haiku, "Ops Plane" = opusplan). Nada é mostrado em tela de forma legível; comandos e configurações abaixo são reconstruídos da fala. Nenhum comando, link ou repositório do curso foi executado ou aberto.

## Visão do módulo

- **Ideia central:** você deixa de "escrever prompt" e passa a ser arquiteto e gerente: define contexto, restrições e plano em arquivos, e os agentes executam por etapas sob supervisão.
- **Dois princípios que o autor repete no curso todo:** Docs as Code (documentar e planejar antes de codar) e DevSecOps (segurança e operação pensadas desde a base).
- **Regra de modelo:** comece com Sonnet, planeje com Opus e execute com Sonnet (`opusplan`), suba para Opus quando travar.
- **Higiene de sessão:** uma tarefa, uma sessão; `/clear` entre tarefas, `/compact` só dentro da mesma tarefa longa.
- Muito do F30 é autopromoção e oferta; o útil está em F32 e F34.

---

### F30: Introdução e Avisos (Importante Assistir)

**O que ensina**
- Promessa do curso: levar do zero a "Claude Code Architect" capaz de criar "qualquer tipo de projeto" (promessa de marketing).
- Estrutura: Módulo 1 nivela até instalar o programa, Módulos 2 e 3 sobem a complexidade, e há um projeto bônus (agência de tráfego pago com agentes na nuvem). Pede para não pular direto ao bônus.
- Curso "vivo", com conteúdo novo e comunidade em Discord, WhatsApp e Telegram.
- Autor: arquiteto de software, stack preferida TypeScript (front e back), Python/Flask, Supabase/Postgres, Terraform e GCP.
- Princípios: **DevSecOps** e **Docs as Code** (documentar antes de desenvolver, pré-requisito do desenvolvimento agêntico). Desenvolver "para vender" desde o início.
- Assuntos anunciados: spec-driven, plan mode (quando ligar e desligar), ultrathink, CLI, skills, hooks, subagentes manuais e automáticos.

**Números (duvidoso):** "mais de 10 anos" de experiência (autodeclarado); parceria com a Anthropic "em fase final"; "5 projetos simultâneos por semana"; valores e metas de venda dos produtos dele.

**Uso no cérebro do Marcos / Comercial:** pouco aproveitável. Guardar só os dois princípios, que já combinam com o CLAUDE.md da raiz (regras de segurança, "procure antes de criar", nota antes de agir).

**Cuidado:**
- Autopromoção e oferta (order bump do "Claude Bootstrap"). Não tratar credenciais nem faturamento do autor como fato.
- A aula cita o e-mail pessoal do autor; não foi copiado.
- Ele exibe disparo em massa de WhatsApp com IA para milhares de pessoas. **Não adotar** no Comercial: risco de LGPD e de bloqueio do número; a regra é uma mensagem por vez, com confirmação.

Fonte: [transcrição F30](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F30_32.md)

---

### F31: O Que Você Vai Aprender

**O que ensina**
- Mapa em três partes teóricas mais um bônus (agentes de Facebook Ads com o MCP oficial da Meta).
- Parte 1: forma de pensar, ecossistema Anthropic (Chat, Cowork, Code, Excel, Chrome, Design) e modelos.
- Parte 2: CLAUDE.md, `settings.json` x `settings.local.json`, skills, hooks e commands.
- Parte 3: agentes em paralelo, MCP, Spec-Driven Development (o "grande segredo") e Docs com ciclo de manutenção.
- Antecipa a regra de modelos: Opus é caro e lento, serve para planejar; Haiku é rápido, serve para mensagem curta de chat. Um modelo não é "degrau" do outro.

**Uso no cérebro do Marcos / Comercial:** serve de checklist do próprio cérebro. Já existem CLAUDE.md, skills e agentes `comercial-*`. Faltam: permissões revisadas no `.claude/settings.json`, hooks e uma rotina de manutenção dos `CONTEXT.md`.

**Cuidado:** nada a executar.

Fonte: [transcrição F31](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F31_33.md)

---

### F32: Pense Como Arquiteto

**O que ensina**
- A pessoa é decisora, gerente e arquiteta; os agentes são os funcionários que codam e pesquisam.
- "Você não escreve prompt, você cria agentes": o agente é uma persona configurada, e o resultado depende dessa configuração.
- Sem saber arquitetura, pergunte ao próprio Claude os padrões adequados ao momento (MVP, meta de clientes, preço).
- Fluxo antigo: codar, iterar, documentar depois (ou nunca). Fluxo novo: documentar e planejar (spec), executar por etapas e supervisionar.
- **Erro mais comum:** pedir tudo "numa tacada só". Pelo limite da janela, o modelo trunca, resume ou adia partes sem avisar, e a qualidade cai no fim.
- **Poluição de contexto:** planejar e executar na mesma sessão faz o agente executar alternativas que ele mesmo descartou, porque continuam no contexto.
- Frase-síntese: "seu trabalho é capturar a intenção em arquivos que o agente possa ler, não digitar mais rápido".

**Passo a passo**
1. Definir contexto e restrições.
2. Escrever o spec (plano mestre) em arquivo.
3. Delegar por etapas.
4. Revisar, validar e mesclar.

**Gestão de sessão (reconstruído da fala, conferir na documentação atual)**
```text
/clear     -> limpa o contexto do zero; use ao trocar de tarefa
/compact   -> resume o contexto e continua; só dentro da MESMA tarefa longa
Trocou de tarefa (ex.: "tela de login" -> "banco de dados")? Sessão nova ou /clear, nunca /compact.
Planejamento numa sessão, plano salvo em arquivo, execução em sessão limpa.
```

**Números (duvidoso):** "Opus tem janela de 1 milhão de tokens, se não me engano"; "modelos menores 64 mil, 100 mil, 200 mil". Conferir na documentação atual.

**Uso no cérebro do Marcos / Comercial:**
- Uma sessão por lead ou por tarefa. Terminou um atendimento, `/clear` antes do próximo: evita misturar dados de duas pessoas (também questão de LGPD).
- Preparação de reunião (`comercial-reuniao`): o briefing vira texto de trabalho e o fechamento acontece em sessão nova, partindo dele (sem gravar dado de lead no repositório).
- Tarefas grandes do cérebro (ex.: reorganizar `comercial/`): plano em arquivo, depois execução por etapas.

**Cuidado:** sessão longa gasta mais tokens a cada mensagem; contexto poluído gera erro silencioso. Revisar a saída antes de qualquer escrita no CRM.

Fonte: [transcrição F32](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F32_34.md)

---

### F33: Ecossistema Anthropic: Claude Chat e Claude Code

**O que ensina**
- **Claude Chat** (navegador e app desktop): Web Search (rápido, menos de 1 min) e Research (5 a 50+ min, cruza fontes e resolve contradições).
- Data de corte: o modelo não sabe o que veio depois; a busca na web cobre a lacuna.
- **Skill x Connector:** a skill diz *como fazer* (ex.: como escrever o e-mail); o connector/MCP é *como acessar* um serviço (ex.: a caixa do Gmail).
- **Artifacts:** "cápsulas" isoladas (doc, PDF, site) que não se propagam para outros projetos.
- **Projects:** pasta de conversas com instruções compartilhadas, para não repetir contexto. Plano Team compartilha; Enterprise acrescenta governança.
- **Cowork:** "colega" no app desktop que roda tarefas agendadas via MCP (ex.: resumir e-mails toda manhã).
- **Claude Code:** foco em desenvolvimento; acessa projeto, máquina e pastas. Roda no terminal, no VS Code (Windows via WSL), no app desktop e no claude.ai/code (que ele não recomenda para projeto local).
- Outros citados: Claude Design, Claude for Chrome (preenche formulário e até compra, com permissão), Claude for Slack, Excel, PowerPoint, Word, e um produto de segurança "from scan to fix" só no Enterprise (nome mal transcrito; conferir).

**Comandos (reconstruído da fala, conferir na documentação atual: hoje a Anthropic indica instalador nativo e o npm pode estar desatualizado)**
```bash
npm install ...   # instalação do Claude Code (comando completo em F47)
cd meu-projeto
claude            # inicia na pasta do projeto
```

**Uso no cérebro do Marcos / Comercial:**
- A distinção skill x connector já existe: skills em `.claude/skills/`; connectors/MCPs são CRM Participa, Slack, ClickUp, Google. Ao criar algo novo, perguntar: é "como fazer" (skill) ou "acesso a sistema" (MCP)?
- Um Project no claude.ai com instruções do Comercial (playbook resumido, tom de voz) serve no celular, sem dados de lead.
- Rotina tipo Cowork de "resumo matinal" (atividades do dia, negócios sem próximo passo) pode virar tarefa agendada só de leitura.

**Cuidado:**
- Claude for Chrome com permissão de compra ou de formulário é risco alto; nunca com sessão logada no CRM sem supervisão.
- Project compartilhado no plano Team: sem dado de lead e sem credencial.

Fonte: [transcrição F33](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F33_35.md)

---

### F34: Modelos Opus, Sonnet e Haiku: quando usar cada um

**O que ensina**
- Três eixos: velocidade, raciocínio e preço.
- **Opus:** mais capaz e mais lento. Planejamento e spec, tarefas com muitos sub-passos, arquitetura, análise de bug, planejar refatoração, decisão, cibersegurança.
- **Sonnet:** meio da balança, bom executor (escrever, revisar, refatorar, testar, migrar API). "Default, comece por aqui."
- **Haiku:** o mais rápido, "não pensa muito". Chat com instruções diretas (agente de WhatsApp/Instagram), subagentes de pesquisa na web, hooks, geração em lote, atendimento em volume quando o custo pesa.
- **opusplan:** Opus para pensar (plan mode), Sonnet para executar.

**Passo a passo (regra prática dele)**
1. Comece com Sonnet.
2. Planeje com Opus e execute com Sonnet (`opusplan`).
3. Suba para Opus quando travar, para depurar ou quando a mesma tarefa ficar se repetindo sem sair do lugar.

**Configuração no agente (reconstruído da fala, conferir na documentação atual os valores aceitos, como `haiku`, `sonnet`, `opus`, `inherit`)**
```markdown
---
name: comercial-contato-historico
model: haiku
---
```

**Números (duvidoso):** ele cita um futuro modelo focado em segurança ("Claude Mythos"); sem fonte.

**Uso no cérebro do Marcos / Comercial:**
- A frontmatter dos agentes em `.claude/agents/` aceita `model:`. Sugestão: `comercial-contato-historico` (só leitura e resumo) em Haiku ou Sonnet; `comercial-atendimento` (objeção, tom) em Sonnet; `comercial-reuniao` em Sonnet, ou Opus numa negociação complexa.
- Pesquisas rápidas (playbook, Slack) em subagente Haiku para poupar a cota.

**Cuidado:**
- Opus em tudo esgota a cota semanal (ver F45 e F48).
- Haiku numa resposta a lead com objeção delicada pode errar o tom; revisar antes de enviar.

Fonte: [transcrição F34](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F34_36.md)
