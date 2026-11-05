---
tipo: curso
nome: Formação Agentic Builder (NoCode StartUp)
origem: Formacao_Agentic_Builder_NoCode_StartUp-001.zip.001, em ~/Downloads
recebido: 2026-10-16
estado: lido
atualizado: 2026-10-16
---

# Formação Agentic Builder

## Em uma frase

Um curso para quem não programa aprender a construir e orquestrar agentes de IA: do Claude Chat ao Claude Code, passando por skills, sub agentes, rotinas e um agente 24 horas (OpenClaw).

## O que veio e o que não veio

| Veio | Não veio |
|---|---|
| 144 textos das aulas (HTML e Markdown), 5 Word, 4 PowerPoint, 1 planilha, 1 CSV e 7 PDFs únicos | Os vídeos |
| Prompts e modelos de arquivo em quase todas as aulas | O conteúdo que o curso deixou em Notion (8 aulas da trilha avançada de OpenClaw) |
| | O `PLAN.md` e o `CLAUDE.md` do projeto de exemplo, e a maior parte das imagens dos 191 slides do deck mestre |

Só o volume `.001` do zip estava em `Downloads`, e abriu inteiro.

## Mapa

| Módulo | Conteúdo | Valor para mim |
|---|---|---|
| Claude Chat | Prompt, projetos, conectores, artefatos e pesquisa | Baixo |
| Claude Cowork | Skills, plugins, agendamento, dispatch, segurança e governança | Médio (segurança e governança) |
| Claude Code, primeiros passos | Skills, sub agentes, hooks, `settings.json`, rotinas e Git | **Alto** |
| Do zero ao SaaS | CRM de exemplo com Supabase, Stripe e Vercel | Só o método |
| OpenClaw | Agente 24 horas num servidor | Alto no conceito, não para instalar |

## O que levar para o meu caso

1. **Travas fixas** no `settings.json`: permissões (liberar, perguntar, bloquear), hooks e sandbox. Regra do sistema vale mais que instrução no texto.
2. **Agentes:** bloco de limites, "nunca invente, diga que não achou", saída em blocos fixos e `model` por agente.
3. **Skills:** a receita do curso (processo sem Claude, gatilho, referências, 1 a 3 exemplos reais, plano antes de criar, iterar). Candidatas: voz do Comercial, preparar ligação, resumo do dia e uma para criar skills.
4. **Memória em duas camadas:** log bruto por dia mais arquivo curado de até 150 linhas, atualizado toda semana em modo proposta, com o meu ok.
5. **Rotinas locais só de leitura** (Maestri), nunca na nuvem.
6. **Governança:** README em `.claude/` com quem edita e a checagem de 4 pontos antes de instalar algo de fora (autoria, README, `SKILL.md`, issues).

Estado: o plano está guardado e **adiado** a pedido do Marcos (16/10/2026).

## O que fica de fora, e por quê

- **A trilha de SaaS (Supabase, Stripe, Vercel):** não uso essas ferramentas. Só o método vale (planejar, construir, testar, iterar; PRD de 6 seções).
- **Instalar o OpenClaw:** exige servidor e abre superfície de ataque. Os padrões (arquivos de identidade, memória, segurança) eu reaproveito no cérebro.
- **Apify e coleta de leads:** risco de LGPD e de termos de plataforma.
- **Agent Teams e Dispatch:** o primeiro é experimental e gasta muito token, e o segundo não explica como autentica quem manda o comando.

## Correção: arquivos `unknown_video` não eram vídeos

Em 16/10/2026 percebi que quatro arquivos que eu tinha tratado como vídeos ausentes são **scripts de instalação**, e li todos (sem executar):

| Arquivo | O que é | Conferência |
|---|---|---|
| Instalação inicial (2 cópias) | Instalador do Claude Code para Windows (PowerShell) | **Idêntico** ao oficial (`claude.ai/install.ps1`) |
| Setup inicial, 16 KB | Instalador do nvm v0.40.3 | **Idêntico** ao oficial |
| Setup inicial, 108 KB | Instalador do OpenClaw | Versão antiga: difere do atual (169 KB), mas usa os mesmos domínios e sem código ofuscado |

O instalador do OpenClaw instala o Node, instala o `openclaw` pelo npm (ou clona o repositório), cria a pasta `~/.npm-global` e **edita o `~/.bashrc` e o `~/.zshrc`**. Aceita `--dry-run`. Comparar com o oficial mostra consistência, não prova que é inofensivo.

## Links de GitHub do curso

`anthropics/skills`, `anthropics/knowledge-work-plugins`, `n8n-io/n8n`, `apify/apify-mcp-server`, `pipeboard-co/meta-ads-mcp`, `openclaw/openclaw`, e, dentro dos scripts, `nvm-sh/nvm`, `Homebrew/install` e `charmbracelet/gum`. Análise de cada um em [[cursos/github-dos-cursos]].

## Cuidados

- O curso aconselha **colar chave dentro do prompt**, guardar chave "num bloco de notas" e fazer **merge direto na `main`**. Todos contrariam as minhas regras.
- Instala marketplace de terceiros com `npx @latest` e `curl | bash` sem ler antes.
- Não trata de **LGPD**, de **prompt injection** nem do risco das rotinas na nuvem (rodam sem pedir permissão, enxergam todos os conectores da conta e exigem repositório).
- Promessas sem fonte: "42.665 instâncias abertas", "30 minutos por dia", comparação do OpenClaw com o Claude Code (incorreta para o meu ambiente).

## Lacunas

- Sem vídeos, o que o professor diz não está aqui.
- Skills x sub agente x rotina: o curso não explica quando usar cada um.
- O arquivo `.md` real de um sub agente e de uma skill só aparece em imagem.

## Onde estão os arquivos

- Zip original: `~/Downloads/Formacao_Agentic_Builder_NoCode_StartUp-001.zip.001`
- Material extraído: `material/` (vazio por enquanto; só no Mac, fora do git)
- Notas completas, aula por aula, com os prompts e modelos copiados:
  - [[cursos/formacao-agentic-builder/notas/01-inicio-e-claude-chat]]
  - [[cursos/formacao-agentic-builder/notas/02-claude-cowork]]
  - [[cursos/formacao-agentic-builder/notas/03-claude-code-primeiros-passos]]
  - [[cursos/formacao-agentic-builder/notas/04-saas-e-openclaw]]
