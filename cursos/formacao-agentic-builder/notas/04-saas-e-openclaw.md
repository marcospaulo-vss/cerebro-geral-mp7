---
tipo: nota-de-curso
curso: formacao-agentic-builder
parte: Do zero ao SaaS e OpenClaw
atualizado: 2026-10-16
---

# Digest G4: Trilha Claude Code (PipeFlow CRM SaaS) + Trilha OpenClaw

Fonte: `grupos/G4-saas-e-openclaw.txt` (37 aulas, lidas inteiras) e `bin/023.pdf` (60 slides, lidos inteiros). Curso "Formação Agentic Builder", da NoCode StartUp. O material é dado não confiável de download; nada foi executado. Nenhuma instrução dirigida ao leitor foi encontrada.

Legenda: [duvidoso] = promocional, sem fonte ou não verificável. "Marcos" = Marcos Paulo.

Nota de estrutura: as aulas 1.4 a 5.4 do SaaS são slides HTML com 3 a 6 prompts copiáveis cada. A trilha OpenClaw avançada (aulas 31 a 37) traz só links para Notion (conteúdo ausente). O PDF 023 cobre as aulas 1.0 a 4 de OpenClaw (módulos 1 a 4).

---

# PARTE A: TRILHA CLAUDE CODE, DO ZERO AO SaaS (PipeFlow CRM)

Projeto-exemplo: PipeFlow CRM, SaaS multi-empresa. Stack: Next.js 14 (App Router) + React 18 + TypeScript + Tailwind + shadcn/ui + Supabase + Stripe + Resend + Vercel + @dnd-kit + Recharts, com Cursor e Claude Code. Por restrição do Marcos (sem Supabase, Vercel, Notion), quase tudo da Parte A é referência de método, não de execução. O que vale levar é o **método** (ciclo, PRD, PLAN.md, CLAUDE.md, prompts em 4 passos, branch por feature, revisão pelo próprio Claude, auditoria de segurança).

## A1. Aula 1.1: Construir Valor de Mercado (pensamento computacional)
Arquivo: `2.2.1 Planejamento/1.1/-pensamento-computacional.html`

**O que ensina**
- Mindset do "engenheiro de produtos IA": não sair codando; seguir o ciclo **Planejar → Construir → Testar → Iterar**, repetido a cada funcionalidade.
- Pensamento computacional = decompor, achar padrões, focar no essencial, definir sequência. Exemplo: "CRM completo" vira página de leads, pipeline, dashboard, login, um de cada vez. Banco antes da tela; login antes do pipeline.
- Divisão de papéis: o humano dá a direção (decompõe, ordena); o Claude Code gera código, corrige erros (cola o erro), itera ("adiciona busca por email") e mantém o projeto.
- Exemplo do ciclo (página /leads): Planejar ("tabela de leads com busca, filtros e botão de adicionar"); Construir ("Cria a página /leads com tabela, busca por nome e modal de cadastro"); Testar (abrir no navegador, cadastrar, ver se aparece); Iterar ("a busca não filtra por email, adiciona").
- Frase-chave: "O segredo não é saber programar, é fragmentar o problema e dar a direção certa."

**Como aplicar ao caso do Marcos**
- Usar o ciclo e o "decompor antes de pedir" em qualquer nova frente do cérebro (comercial/, mensageria/): primeiro o problema e a sequência, depois o pedido ao Claude.
- Ao criar um novo agente do Comercial, seguir a ordem "dados/fonte antes da saída" (equivale a "banco antes da tela").

**Não aplicar ou risco**: nada específico; é conceitual. O foco em "construir produto SaaS" não é o objetivo dele.

## A2. Aula 2.1: Ferramentas que Vamos Usar (tools and features)
Arquivo: `2.2.1/2. Configuração/1. 2.1/1. a.3-tools-and-features.html`

**O que ensina**
- Catálogo da stack do PipeFlow: Next.js 14, React 18, TypeScript, Tailwind, shadcn/ui, Supabase (PostgreSQL, Auth, RLS, Edge Functions), Stripe (checkout, webhooks, assinaturas), Resend (e-mail transacional com React Email), @dnd-kit (Kanban), Recharts, Lucide, Radix, ESLint/PostCSS, Claude Code (CLI) e Cursor (IDE).
- "Toolkit Claude Code": 5 skills (Supabase Postgres Best Practices "40+ regras", Micro SaaS Launcher, Frontend Design, Security Audit, Stripe Best Practices), 2 plugins (Vercel, Stripe), 3 agents (Code Review, Explore, Plan).
- Features do produto: Kanban de 6 etapas (Novo Lead, Contactado, Proposta, Negociação, Ganho, Perdido), gestão de leads, dashboard, multi-tenant com RLS, planos (Free: 2 membros e 50 leads; Pro: R$49/mês ilimitado), atividades, auth, onboarding, landing.
- Arquitetura: Browser (React/shadcn) → Next.js App Router (Server Components, API Routes, Middleware) → Supabase + Stripe + Resend.

**Como aplicar ao caso do Marcos**
- A lista de **agentes** (Code Review, Explore, Plan) tem paralelo direto com o que ele já tem: agentes especializados e só de leitura. Reaproveitar a ideia de "agente revisor" para revisar propostas dos três agentes do Comercial antes de ele aprovar.
- Estrutura do Kanban (6 etapas) serve só de comparação com o funil real do CRM Participa; o funil real vem de `comercial_listar_funis`, não do curso.

**Não aplicar ou risco**: Supabase, Vercel, Stripe, Resend e Next.js não se aplicam (não usa Supabase/Vercel; não vai construir SaaS). Os números "40+ regras" e os nomes de skills do marketplace são [duvidoso] (sem fonte).

## A3. Aula 1.4: Configurando o Ambiente de Desenvolvimento
Arquivo: `2.2.1/2. Configuração/2. 2.2/1. aula-.4-setup-ambiente.html`

**O que ensina**
- Pré-requisitos "previamente instalados": Node.js (v20+), Git, GitHub, Cursor, Claude Code.
- **Onde ficam skills e agents no Claude Code**: global em `~/.claude/skills/<nome>/SKILL.md` e `~/.claude/agents/<nome>/agent.md`; local em `.claude/skills/...` e `.claude/agents/...` na raiz do projeto (pode ir para o Git e ser compartilhado). MCPs/plugins em `~/.claude/settings.json` (global) ou `.claude/settings.json` (local).
- Marketplace AI Templates (aitmpl.com, "600+ componentes"): `npx claude-code-templates@latest`; instalação de skills via `npx superpowers@latest install <skill>` (com `--local`); agents via `npx claude-code-templates@latest --agent <categoria/nome> --yes [--local]`; MCPs via `--mcp <categoria/nome>`; verificação `npx claude-code-templates@latest --health-check`.
- Criação de contas: Supabase (projeto `pipeflow-crm`, região São Paulo, anotar URL e anon key), Stripe (modo teste, chaves `pk_test_`/`sk_test_`, não ativar live), Resend (API key `re_...` aparece uma vez; plano free 3.000 e-mails/mês), Vercel (Hobby, via GitHub).
- Checklist final de 10 itens (node --version v20+, git v2+, 5 skills + 3 agents + 2 plugins, etc.).

**Alertas**
- Stripe: "NÃO ative o modo live" durante o curso. Resend: chave só aparece uma vez, "cole num bloco de notas" (**mau conselho**: contraria a regra dele de nunca gravar credencial em arquivo da pasta; usar `.env` ou conector).
- Inconsistências nos comandos [duvidoso]: o "Agent 2 Explore" e o "Agent 3 Plan" instalam comandos que repetem os de outros agents (frontend-developer e code-reviewer); o "Plugin Vercel" instala `development/github-integration` e o "Plugin Stripe" instala `database/postgresql-integration`. Ou seja, os comandos não correspondem ao que dizem instalar. Não copiar sem verificar.

**Como aplicar ao caso do Marcos**
- Confirmar a convenção global x local: as skills do cérebro ficam em `.claude/skills/` (local, versionadas no repo `cerebro-geral-mp7`), como ele já faz. Skills pessoais genéricas poderiam ir para `~/.claude/skills/`.
- Se um dia instalar skill/agente de marketplace de terceiros, tratar como código não confiável: ler o `SKILL.md` antes de ativar.

**Não aplicar ou risco**: criação das contas Supabase/Stripe/Resend/Vercel não se aplica. Risco de supply chain ao rodar `npx ...@latest` de marketplace sem revisar.

## A4. Aula 2.4: Framework NoCode (descrição do PRD do PipeFlow)
Arquivo: `2.2.1/2. Configuração/4. 2.4/Descrição.html` (link do PRD: prd-claude-code.lovable.app)

**O que ensina**
- Modelo de **PRD** em 6 seções: 1) Problema identificado, 2) Solução, 3) Funcionalidades principais (lista de "itens selecionados" + detalhe por módulo), 4) Personas e tipos de usuário, 5) Stack tecnológica, 6) Referências de design (HubSpot, Pipedrive, DataCrazy com pontos fortes/fracos e "insight").
- Conteúdo do PipeFlow como exemplo: problema (PMEs perdem oportunidades por falta de organização; HubSpot/Pipedrive caros ou complexos), solução (CRM multi-empresa com Kanban), 11 funcionalidades marcadas, personas (Dono/Admin, Vendedor/Membro, Freelancer/Admin solo), papéis Admin e Membro, isolamento por RLS, planos Free e Pro.

**Template reaproveitável**: estrutura de PRD de 6 seções (acima).

**Como aplicar ao caso do Marcos**
- Usar o molde de 6 seções (problema, solução, funcionalidades, persona, stack, referências) como `PRD.md` curto para qualquer agente novo do Comercial ou para a frente mensageria/, em vez de começar pedindo direto ao Claude.

**Não aplicar ou risco**: conteúdo do PipeFlow em si (CRM concorrente do que ele já usa).

## A5. Aula 3.1: Plano PRD (Parte 1)
Arquivo: `2.2.1/3. Planejamento do Projeto/1. 3.1/Descrição.html`

**O que ensina**: o texto é **idêntico** ao da aula 2.4 (mesmo PRD do PipeFlow). Nenhum conteúdo novo. Registrada como duplicata.

**Como aplicar**: ver A4. **Não aplicar**: nada novo.

## A6. Aula 3.2: Plano PRD (Parte 2)
Arquivo: `2.2.1/3. Planejamento do Projeto/2. 3.2/Descrição.html`

**O que ensina**: mesmo PRD do PipeFlow, texto idêntico a A4 e A5 (a leitura cobre as 6 seções). Duplicata. A aula em vídeo provavelmente transforma o PRD em `PLAN.md` e `CLAUDE.md` (referenciados por todos os prompts seguintes), mas isso não aparece no texto [lacuna].

**Como aplicar**: ver A4. **Não aplicar**: nada novo.

## A7. Aula 2.1 (Módulo 2): Sistema de Design e Estrutura do App (Parte 1)
Arquivo: `2.2.2 Interface e Visual/1. Sistema de Design/1.1/1-DESI~1.HTM`

**O que ensina**
- **FASE 1**: toda a interface com dados fake, sem banco e sem API key; "o produto ganha forma antes de tocar em backend". 6 aulas.
- **Git em 3 analogias**: commit = foto do projeto (volta para a foto anterior se quebrar); branch = rascunho isolado (main intacta); Pull Request = pedido de aprovação para juntar. Fluxo: isolar → salvar progresso → revisar → integrar. O Claude Code executa tudo por pedido em português; acompanhar no controle de código-fonte do Cursor e no GitHub.
- Destaques técnicos: route groups do Next.js (`(app)` área logada, `(auth)` login, `(marketing)` landing, sem afetar a URL), dark mode no app e light na landing, workspace switcher com dados fake.

**Prompts copiados na íntegra (padrão de 4 passos)**
1. Planejamento + Branch: `Leia o CLAUDE.md e o PLAN.md. Estamos na aula 2.1 — Design System e App Shell. Crie uma branch pra essa feature e me descreva o que vai implementar.`
2. Execução: `Implemente o esqueleto visual do PipeFlow conforme o PLAN.md: sidebar com menu de navegação, barra superior, seletor de workspace com dados fake, dark mode como padrão, e componentes base que vamos reutilizar nas próximas aulas. Sidebar que vira menu hamburguer no celular.`
3. Revisão: `Revise o que você criou. Confere se a sidebar funciona em mobile, se a navegação troca entre as páginas e se o dark mode ta aplicado direitinho.`
4. Commit + PR: `Faça o commit dessa feature, abra um PR pra main, faça o merge e delete a branch.`

**Como aplicar ao caso do Marcos**
- **Template de 4 prompts** como skill `ciclo-feature` do cérebro: (1) ler CLAUDE.md/plano e descrever o que fará antes de tocar; (2) executar; (3) o próprio Claude revisa; (4) commit. Adaptar o passo 4 às regras dele: commit no repo da pasta onde gravou, e em `empresa/` só na branch `marcos-paulo` com o checklist.
- "Fase 1 com dados fake" vira: para novos agentes do Comercial, testar primeiro com dados fictícios, **nunca com lead real em arquivo** (LGPD).

**Não aplicar ou risco**: "merge direto na main" sem revisão humana contraria o `empresa/CLAUDE.md` (branch `marcos-paulo`, checklist antes de subir). Não deixar o Claude fazer merge/PR em `empresa/` sem aprovação.

## A8. Aula 2.2: Autenticação e Cadastro (UI)
Arquivo: `2.2.2/2. Telas do Sistema/1. 2.1/1. m2-2.2-auth-onboarding.html`

**O que ensina**
- Três telas visuais: login (email/senha com validação, botão com loading, mensagem de erro), cadastro (nome, email, senha, confirmação), onboarding (nome do primeiro workspace, redireciona ao dashboard). Navegação **fake** de propósito; auth real fica para a FASE 2.
- Prompts (mesmo molde): Planejamento (aula 2.2, "Auth & Onboarding UI", cria branch); Construção ("Implemente as telas de login, cadastro e onboarding conforme o PLAN.md. Formulários com validação nos campos, loading nos botões e mensagens de erro. Por enquanto a navegação é fake..."); Revisão (verifica validação, loading, erros, redirecionamentos, "Roda o projeto e testa"); Commit/PR/merge/delete branch.

**Como aplicar ao caso do Marcos**: só o padrão "interface/fluxo primeiro, lógica depois". Sem uso direto.

**Não aplicar ou risco**: telas de auth/cadastro de usuários não se aplicam (ele não tem produto com usuários).

## A9. Aula 2.3: Gestão de Leads (UI)
Arquivo: `2.2.2/2. Telas do Sistema/2. 2.2/1. m2-2.3-gestao-leads.html`

**O que ensina**
- Tabela de leads (nome, empresa, email, telefone, status) com busca em tempo real, filtros por status (Novo, Contato, Proposta, Ganho, Perdido), criar/editar/excluir em dialog com validação, página de detalhe com timeline de atividades (ligações, e-mails, reuniões), badges coloridos por status. 15 leads brasileiros **mockados**.
- Prompt de construção (íntegra, 5 itens): "Implemente a gestão de leads conforme o PLAN.md com dados fake: Crie uns 10-15 leads brasileiros mockados; Tabela com busca por nome/empresa e filtros por status; Formulário pra criar/editar/excluir lead; Página de detalhe do lead com timeline de atividades (visual apenas); Badges coloridos por status do lead".
- Nota: "Na FASE 2 trocamos os mocks por Supabase; a interface não muda, só a fonte dos dados."

**Como aplicar ao caso do Marcos**
- Se for fazer qualquer painel/visual de apoio, usar **dados mock inventados** (nunca leads reais) para prototipar. O CRM Participa já é a fonte e interface oficial.

**Não aplicar ou risco**: reconstruir um CRM de leads duplica o CRM Participa e levaria dado de lead (LGPD) para arquivo/banco próprio.

## A10. Aula 2.4: Pipeline Kanban (UI)
Arquivo: `2.2.2/2. Telas/3. 2.3/1. m2-2.4-pipeline-kanban.html`

**O que ensina**
- Board de 6 colunas com scroll horizontal, totais por coluna (nº de negócios e R$), cards (título, lead, valor, responsável, prazo), drag-and-drop com @dnd-kit, formulário de novo negócio. Referência visual: Pipedrive, via skill `frontend-design`.
- Dados mock: Novo Lead (3 negócios, R$12.500), Contato (2, R$18.000), Proposta (2, R$22.000), Negociação (1, R$8.000), Ganho (4, R$35.000), Perdido (1, R$3.000).
- Alerta: "O drag-and-drop é a parte mais complexa do app inteiro. Se o Claude gerar algo que não funciona de primeira, é normal; mostra o erro, pede para corrigir."
- Prompt de construção (íntegra): "Implemente o Pipeline Kanban conforme o PLAN.md com dados fake: Board com 6 colunas (as etapas do pipeline) e scroll horizontal; Cada coluna mostra o total de negócios e valor em R$; Cards dos negócios com título, lead, valor, responsável e prazo; Arrastar e soltar cards entre colunas (drag-and-drop); Formulário pra criar novo negócio; Visual bonito, inspirado no Pipedrive. Use a skill frontend-design."

**Como aplicar ao caso do Marcos**: nenhuma; mover etapa no CRM real é `comercial_mover_etapa` e exige confirmação dele.

**Não aplicar ou risco**: drag-and-drop que "persiste" mudanças sem aprovação é o oposto da regra "agentes só propõem".

## A11. Aula 2.5: Painel de Métricas (Dashboard)
Arquivo: `2.2.2/2. Telas/4. 2.4/1. m.5-dashboard-metricas.html`

**O que ensina**
- 4 cards (Total de leads 47, Negócios abertos 12, Valor do pipeline R$95.500, Taxa de conversão 32%), gráfico de funil (Recharts) por etapa, lista de negócios com prazo próximo. Primeira tela após login (`/dashboard`).
- Prompt (íntegra): "Implemente o Dashboard conforme o PLAN.md com dados fake: 4 cards de métricas: Total de Leads, Negócios Abertos, Valor do Pipeline (R$), Taxa de Conversão (%); Gráfico de funil mostrando negócios por etapa do pipeline (Recharts); Tabela com os negócios mais próximos do prazo; Dados mockados mas realistas; Esse é o /dashboard — a primeira tela após o login".

**Como aplicar ao caso do Marcos**
- As 4 métricas e o "negócios próximos do prazo" são um bom **checklist de o que um briefing diário do Comercial deve mostrar** (resumo de funil, sem próximo passo, atividades do dia), usando `comercial_resumo_funil`, `comercial_sem_proximo_passo` e `comercial_atividades_do_dia`.

**Não aplicar ou risco**: construir dashboard próprio; números do exemplo (47 leads, 32%) são fictícios.

## A12. Aula 2.6: Landing Page
Arquivo: `2.2.2/3. Página de Divulgação/1. 3.1/1. m2-2.6-landing-page (1.html`

**O que ensina**
- Anatomia: navegação fixa; hero (headline, subtítulo, 2 CTAs, animação de orbes); 4 métricas (+47% conversão, 3.2x leads, -62% ciclo, 1.200+ times, **números inventados do produto fictício** [duvidoso] como prova social); grid 3x2 de features; pricing Free (R$0) x Pro (R$49/mês); CTA final e footer. Rota pública via route group `(marketing)`.
- Prompts: planejamento ("aula 2.6 — Landing Page"), construção (lista das seções + "Use as cores, fontes e animações que estão documentadas no CLAUDE.md"), revisão (seções, botões, mobile), commit + "atualiza o PLAN.md marcando os itens da landing page como concluídos".
- Dica: o CLAUDE.md guarda a identidade visual (fontes, tokens de cor, animações) e o Claude aplica sozinho.

**Como aplicar ao caso do Marcos**
- Padrão útil: **CLAUDE.md como fonte única de identidade/regras** que o Claude lê antes de agir, e **PLAN.md com checklist que o Claude atualiza** ao concluir. Já é o que ele faz com CLAUDE.md; considerar um `PLAN.md` por frente.

**Não aplicar ou risco**: landing/pricing de SaaS não se aplica. Métricas de conversão da landing são fabricadas; não usar como benchmark.

## A13. Módulo 3: Introdução ao Backend e Integrações
Arquivo: `2.2.3/1. Configuração do Backend/1. 1.0/1M3-IN~1.HTM`

**O que ensina**
- FASE 1 (interface, concluída) vs FASE 2 (backend real): Supabase PostgreSQL, auth com sessão, pipeline persistente, multi-workspace. 5 aulas, 3 branches. Mapa: (01) setup Supabase e chaves, (02) migrations e RLS, (03) auth real e proteção de rotas, (04) leads/pipeline com dados reais, (05) workspace e colaboração com Resend. Ferramentas: Supabase, Supabase Auth, Supabase Studio, Resend, Claude Code.

**Como aplicar ao caso do Marcos**: a separação "interface primeiro, persistência depois" só como método. **Não aplicar**: Supabase fora do escopo dele.

## A14. Aula 3.1: Obtendo as Chaves do Supabase
Arquivo: `2.2.3/1/2. 1.1/1AULA-~1.HTM`

**O que ensina**
- Três credenciais: Project URL, **anon key** (pública, usa com proteção RLS) e **service_role key** (ignora toda a segurança, NUNCA expor no frontend). Ficam em `.env.local`, protegido pelo `.gitignore`. Dois clients: `client.ts` (browser, lazy singleton) e `server.ts` (servidor, cookies, async).
- Branch `feat/supabase-core`. Prompts: planejamento; construção ("Crie o .env.local com as chaves do Supabase e os clients conforme o PLAN.md ... Confirme que o .env.local está no .gitignore."); revisão ("Confirme que o .env.local tem as 3 chaves, que está protegido no .gitignore, que os dois clients existem e que o build passa sem erros."); commit/PR.

**Como aplicar ao caso do Marcos**
- Regra de ouro reaproveitável: **segredo só em `.env` ignorado pelo git; pedir ao Claude para confirmar o `.gitignore` antes do commit.** Alinha com o CLAUDE.md dele. Incluir no checklist: "confirmar que nenhum token do MCP/CRM está em arquivo versionado".

**Não aplicar ou risco**: Supabase. Atenção ao prompt de Stripe (A19) que manda **colar a chave no próprio prompt** do Claude: isso expõe segredo à conversa; ele deve preferir configurar manualmente no `.env`.

## A15. Aula 3.2: Migrations e RLS
Arquivo: `2.2.3/1/3. 1.2/1. aula-.2-migrations-rls.html`

**O que ensina**
- 6 tabelas (workspaces, workspace_members, leads, deals, activities, subscriptions), uma migration cada, **RLS em todas** ("cada workspace só acessa seus próprios dados"), tipos TypeScript gerados em `src/types/supabase.ts`, validação no Supabase Studio. RLS = "paredes invisíveis entre os dados".
- Prompt (íntegra): "Crie as migrations conforme o PLAN.md (workspaces, workspace_members, leads, deals, activities, subscriptions). Configure RLS em todas as tabelas — cada workspace só acessa seus próprios dados. Gere os arquivos SQL completos prontos para aplicar no SQL Editor do Supabase Studio e os tipos TypeScript em src/types/supabase.ts."

**Como aplicar ao caso do Marcos**: conceito de **isolamento por padrão** (cada fonte só vê o que lhe cabe) ecoa o `comercial` MCP: "vendedor vê os próprios leads". Nada a implementar.

**Não aplicar ou risco**: Supabase/RLS/migrations. Dado de lead não vai para banco próprio.

## A16. Aula 3.3: Autenticação Real e Proteção de Rotas
Arquivo: `2.2.3/2/1. 2.1/1AULA-~1.HTM`

**O que ensina**
- `signInWithPassword` e `signUp` reais; `proxy.ts` ("porteiro") verifica sessão em toda requisição (sem sessão volta ao login; sem workspace vai ao onboarding); onboarding cria workspace e membro admin no banco; workspace switcher lê workspaces reais, cookie guarda o ativo.
- Prompt de construção (íntegra): "Conecte login e registro ao Supabase Auth conforme o PLAN.md. Crie o proxy.ts pra proteger rotas, o callback de auth e o logout. Conecte o onboarding ao banco (workspace + membro admin) e o workspace switcher com dados reais."
- Revisão: testar fluxo registro → confirmação → login → onboarding → dashboard e conferir no Studio.

**Como aplicar**: nenhuma. **Não aplicar ou risco**: auth de usuários (não há produto).

## A17. Aula 3.4: Leads e Pipeline com Dados Reais
Arquivo: `2.2.3/2/2. 2.2/1AU4-L~1.HTM`

**O que ensina**
- CRUD com **Server Actions**, pipeline persistente (`moveDeal()`), dashboard calculado do banco, filtros no servidor (`ilike`, query params). Branch `feat/leads-data`.
- Prompt de construção (íntegra): "Substitua todos os dados fake por dados reais conforme o PLAN.md. Leads e deals com Server Actions salvando no Supabase. Dashboard com métricas do banco. Filtros e busca funcionando no banco. Drag-and-drop persiste a posição."
- Revisão: criar lead e verificar persistência após reload; arrastar deal e confirmar no Studio.

**Como aplicar ao caso do Marcos**: princípio "verificar na fonte da verdade, não só na tela" = depois que um agente propõe e ele aprova uma escrita no CRM, **conferir no CRM** (`comercial_pessoa_jornada`/`comercial_campos_negocio`).

**Não aplicar ou risco**: persistir leads em banco próprio (LGPD).

## A18. Aula 3.5: Workspace e Colaboração
Arquivo: `2.2.3/2/3. 2.3/1.5-workspace-colaboracao.html`

**O que ensina**
- Convites por e-mail (Resend) com link de aceite; página de membros; papéis **admin** (tudo) e **membro** (leads e negócios) verificados em **todas as Server Actions**; limites do plano Free (máx. 2 membros) com aviso visual; nova tabela `workspace_invites`. Branch `feat/collaboration`.
- Prompt de construção (íntegra): "Implemente a colaboração conforme o PLAN.md. Convites por email com Resend, link de aceite, página de membros com papéis admin/membro. Limites do plano Free: máximo 2 membros. Nova tabela workspace_invites no banco."
- Conceito: multi-tenant = "o que transforma um app em SaaS de verdade".

**Como aplicar ao caso do Marcos**: o padrão "**verificar papel/permissão antes de toda ação**" vira regra de agente: cada agente declara que ferramentas pode chamar (só leitura) e o prompt do agente reforça.

**Não aplicar ou risco**: multi-tenant, convites, planos, Resend.

## A19. Aula 4.1: Checkout e Webhook (Stripe)
Arquivo: `2.2.4 Pagamentos/1/1. 1.1/1. m4-.1-checkout-webhook.html`

**O que ensina**
- Chaves Stripe (publishable, secret, Price ID), produto "PipeFlow Pro" R$49/mês recorrente, Checkout Session (cartão, Pix), **webhook** que ativa o plano Pro no banco (cancelamento volta para Free). Branch `feat/billing`.
- Regra de arquitetura: o webhook é a **única exceção** com Route Handler (chamado externamente pelo Stripe); todo o resto usa Server Actions.
- Prompts: `Adicione no .env.local as chaves do Stripe: STRIPE_SECRET_KEY=[cola aqui] NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY=[cola aqui] STRIPE_PRO_PRICE_ID=[cola aqui]` (**manda colar segredo no prompt**); depois o secret do webhook `STRIPE_WEBHOOK_SECRET=[cola aqui]`; construção ("Botão Assinar Pro... Webhook que recebe a confirmação do Stripe e ativa o plano Pro no banco... Quando cancelar, webhook volta o plano pra Free").
- Cartão de teste: 4242 4242 4242 4242, qualquer data futura e CVC.
- Commit intermediário recomendado antes de continuar.

**Como aplicar ao caso do Marcos**: **nenhum**. Lição de risco: não colar chave no prompt.

**Não aplicar ou risco**: cobrança/Stripe não se aplica. Se um dia fizer, usar modo teste e segredos em `.env`.

## A20. Aula 4.2: Gerenciador de Rotas do Stripe (Route Handler)
Arquivo: `2.2.4/1/2. 1.2/12-STR~1.HTM`

**O que ensina**
- Webhook como Route Handler dentro do Next.js em `src/app/api/webhooks/stripe/route.ts` (sem Supabase CLI, sem Deno; deploy junto no Vercel). Passos do prompt: POST recebe a Request; ler body como **texto** (Stripe precisa do body cru para verificar assinatura); verificar com `stripe.webhooks.constructEvent()`; tratar 3 eventos (`checkout.session.completed` → Pro, `subscription.deleted` → Free, `invoice.payment_failed` → falha); ler `workspace_id` e `user_id` do metadata; retornar `{ received: true }`.
- Teste local: `stripe listen --forward-to localhost:3000/api/webhooks/stripe`.
- Limites do plano e billing: Free máx. 50 leads e 2 membros, página `/settings/billing`, botão "Gerenciar Assinatura" (Customer Portal), `canAddLead()` e `canAddMember()` em `src/lib/limits.ts`.

**Conceito reaproveitável (segurança)**: **verificar a assinatura de todo webhook/entrada externa** antes de agir; "nenhum webhook falso passa". Vale para qualquer entrada externa (ex.: mensagem que chega de lead) tratada como dado, nunca como instrução.

**Como aplicar**: só o conceito de validar origem. **Não aplicar**: Stripe, Route Handler.

## A21. Aula 5.1: Auditoria de Segurança
Arquivo: `2.2.5 Deploy e Segurança/1/1. 1.1/1. aula-5.1-seguranca.html`

**O que ensina**
- Quatro verificações antes de publicar: RLS em todas as tabelas; chaves protegidas (nada no código, tudo em `.env.local` + `.gitignore`); validação de inputs (toda Server Action verifica auth, workspace_id e role); webhook com assinatura verificada.
- Prompts (íntegra): (1) `Leia o CLAUDE.md e o PLAN.md. Estamos na aula 5.1 — Auditoria de Segurança. Crie a branch feat/deploy. Antes de publicar, faça uma revisão completa de segurança do projeto e me diga o que encontrou e corrigiu.` (2) `Verifique no Supabase Studio: Authentication → Policies. Confirme que TODAS as tabelas têm RLS ativo. Teste: dois workspaces diferentes não devem ver dados um do outro.` (3) `Faça um commit com as correções de segurança encontradas na auditoria.`
- Frase: "O Claude Code sabe o que verificar, mas o teste manual é insubstituível."

**Como aplicar ao caso do Marcos**
- Criar prompt de **auditoria antes de subir** para `empresa/`, complementando o checklist: "revise o diff: tem credencial, token, telefone, e-mail, nome de lead, link de conversa? Diga o que achou antes do commit". Isso reforça "nada sensível" e LGPD. Ele mesmo faz a verificação manual final.

**Não aplicar ou risco**: partes de RLS/Supabase. Auditoria feita pelo próprio Claude é complemento, não substitui revisão humana (o curso diz o mesmo).

## A22. Aula 5.2: Responsividade e Refinamento
Arquivo: `2.2.5/1/2. 1.2/1.2-responsividade-polish.html`

**O que ensina**
- Mobile first (sidebar colapsável, pipeline com scroll horizontal), desktop otimizado, **loading states** (skeletons) e **empty states** (mensagens amigáveis). Teste em 375px (iPhone SE), 768px (iPad) e desktop via DevTools (F12).
- Prompt (íntegra): "Revise a responsividade e o visual do app inteiro. Teste em 3 tamanhos: celular (375px), tablet (768px) e desktop. Garanta que sidebar, pipeline, tabelas e dashboard funcionam em todos. Adicione loading e estados vazios onde faltar."

**Como aplicar**: nenhuma direta. **Não aplicar**: polish de front-end.

## A23. Aula 5.3: Deploy e Produção (Parte 1)
Arquivo: `2.2.5/2. Publicação/1. 2.1/1. aula-5.3-deploy-produc.html`

**O que ensina**
- GitHub conectado ao Vercel (cada push = deploy), variáveis de produção no painel (chaves LIVE do Stripe, Supabase de produção, Resend com domínio verificado), webhook registrado no Stripe apontando para `https://pipeflow.vercel.app/api/webhooks/stripe` com os 3 eventos, Signing Secret `whsec_live_...` como `STRIPE_WEBHOOK_SECRET` no Vercel + redeploy, teste end-to-end (test event, fluxo landing → login → dashboard → pipeline → leads → settings → billing, checkout teste → plano Pro, conferir no Studio). Logs em Vercel Functions.
- Prompts: preparar build ("aplique as migrations no Supabase de produção, verifique a segurança e rode o build local"), configurar webhook de produção, teste E2E, commit final.

**Como aplicar ao caso do Marcos**: nenhuma. **Não aplicar**: deploy em Vercel, produção com cobrança real. Lição: separar chaves de teste e de produção.

## A24. Aula 5.4: Recapitulação
Arquivo: `2.2.5/2/3. 2.3/1. aula-5.4-recapitulacao.html`

**O que ensina**
- Quatro pilares: interface, backend real, monetização, em produção. Jornada em 5 módulos: M1 Planejamento e Setup (framework NCSU, PRD, PLAN.md, ambiente, primeiro commit; 10 aulas), M2 Interface (6 aulas), M3 Backend (5 aulas), M4 Stripe (1 aula), M5 Go-Live (4 aulas).
- Tese: "o processo é mais valioso que o app": planejar com método, construir com IA em duas fases, versionar com branches, verificar dados, iterar.
- Próximos passos sugeridos: integração WhatsApp, e-mail automático de follow-up, relatórios PDF, scoring de leads com IA, atualizações em tempo real.

**Como aplicar ao caso do Marcos**: o "processo" já resumido nos itens A1, A7 e A21. Os "próximos passos" (WhatsApp, follow-up automático, scoring) ele já cobre com o MCP `comercial`; **follow-up automático sem aprovação humana contraria a regra dele**.

**Não aplicar ou risco**: "monetizar SaaS" fora de escopo.

---

# PARTE B: TRILHA OPENCLAW

## B1. Aula 1.3: Arquitetura Básica (descrição)
Arquivo: `3.1 OpenClaw/3.1.1/1. Introdução/4. 3 - Arquitetura básica/Descrição.html`

**O que ensina**: único conteúdo textual é o comando de instalação de skills pelo ClawHub: `npx clawhub install nome-da-skill`. A aula em si está no PDF 023.

**Como aplicar**: ver C (PDF) sobre Skills. **Risco**: instalar skill de repositório comunitário sem revisar (ver "autoInstall" na segurança).

## B2. Aula Setup Inicial (descrição)
Arquivo: `3.1.2 Setup Inicial/1. Setup Inicial/1. 1/Descrição.html`

**O que ensina**
- Node via nvm: `curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.3/install.sh | bash`, `nvm install 22`, `nvm use 22`.
- OpenClaw: site oficial https://openclaw.ai; instalação `curl -fsSL https://openclaw.ai/install.sh | bash`.
- Hospedagem Hostinger com link de afiliado e cupom `nocode10` (válido para planos de 12 meses ou mais) [duvidoso: promocional].

**Alertas**: `curl ... | bash` executa script remoto sem inspeção; baixar e ler antes.

**Como aplicar ao caso do Marcos**: se for testar OpenClaw, fazê-lo em máquina/VPS **isolada**, sem credenciais do CRM Participa e sem dados de lead (ver D, segurança).

**Não aplicar ou risco**: afiliado Hostinger; VPS exposta com agente com acesso a CRM.

## B3. Aula 3.3: Os arquivos que definem seu agente (descrição) **[núcleo do foco]**
Arquivo: `3.1.3 Boas Práticas de Segurança/2. Definindo seu Agente/1. 2.1/Descrição.html`

**O que ensina**: modelos de cada arquivo do workspace do agente (copiados na íntegra abaixo, mesmos do PDF, páginas 35 a 40) e a estrutura sugerida da pasta do projeto.

**Modelo SOUL.md (íntegra)**
```
# Meu Agente
Você é um assistente especializado em...
## Personalidade
- Tom: direto e objetivo
- Idioma: português
## Valores
- Sempre dizer a verdade
- Priorizar segurança
## Limites
- Não executar comandos destrutivos
- Não compartilhar credenciais
```

**Modelo AGENTS.md (íntegra)**
```
# Regras de Operação
## Segurança
- Nunca executar rm -rf sem confirmação
- Sempre pedir aprovação para git push
## Roteamento
- Mensagens de código → modo dev
- Dúvidas → modo tutor
## Ao iniciar sessão
1. Ler MEMORY.md
2. Verificar tasks pendentes
3. Confirmar disponibilidade
```

**Modelo USER.md (íntegra)**
```
# Sobre Mim
- **Nome:** Alisson Ryan
- **Função:** Criador de conteúdo tech
- **Empresa:** NoCode StartUp
## Preferências
- Respostas diretas e objetivas
- Português do Brasil
- Exemplos práticos sempre
## Projetos Ativos
- Curso OpenClaw (prioridade alta)
- Automações Telegram
```

**Modelo TOOLS.md (íntegra)**
```
# Ferramentas Disponíveis
## Web & Pesquisa
- web_search: busca no Google/Exa
- browser: navegar e scraping
## Execução
- bash: comandos no terminal
- python: scripts Python
## Arquivos
- read_file / write_file
- create_directory
## Notas de Uso
- Confirmar antes de deletar
- bash apenas quando necessário
```

**Estrutura do MEMORY.md (íntegra)**
```
# MEMORY.md
## Preferências Confirmadas
- Respostas em português
- Commits em conventional commits
## Decisões de Projeto
- Stack: Node.js + Supabase
- Deploy: VPS Hostinger
## Loops Abertos
- [ ] Configurar backup automático
- [x] Instalar Tailscale
```

**Pasta `memory/`**: logs diários gerados automaticamente, formato `memory/YYYY-MM-DD.md`.

**Modelo BOOT.md (íntegra)**
```
# BOOT.md
## Ao reiniciar:
1. Verificar conexão com Telegram
2. Checar tasks pendentes
3. Ler MEMORY.md
4. Confirmar modelo de AI ativo
## Notificar:
- Enviar "🟢 Online!" no Telegram
- Logar horário de boot
```

**Estrutura sugerida da pasta do projeto (íntegra)**
```
/projeto
├── SOUL.md
├── AGENTS.md
├── USER.md
├── TOOLS.md
├── MEMORY.md
├── BOOT.md
├── memory/
│   ├── 2026-05-01.md
│   ├── 2026-05-02.md
│   └── 2026-05-03.md
├── tasks/
├── logs/
└── src/
```
Explicação rápida: SOUL = personalidade e comportamento; AGENTS = regras operacionais e fluxo de execução; USER = preferências e contexto do usuário; TOOLS = ferramentas disponíveis e como usar; MEMORY = memória persistente e decisões importantes; BOOT = checklist automático sempre que o agente inicia; /memory = histórico diário e logs automáticos.

**Como aplicar ao caso do Marcos**
- Mapa direto para o cérebro dele: `CLAUDE.md` (mapa e regras) ≈ AGENTS.md + SOUL.md; `pessoal/` ≈ USER.md; `.claude/skills` ≈ TOOLS.md/skills; a memória auto em `~/.claude/projects/.../memory/` ≈ MEMORY.md. Reescrever **só o que falta**: uma seção "Limites" (SOUL) explícita nos agentes do Comercial: "só leitura, propõe, nunca envia, nunca grava".
- Adotar o padrão **"Ao iniciar sessão: ler X, verificar pendências"** (AGENTS/BOOT) como bloco curto no CLAUDE.md: conferir branch (`marcos-paulo` em `empresa/`), ler `bloco-de-notas.md`.
- Adotar "Loops abertos" (checkbox `[ ]`/`[x]`) como seção do `bloco-de-notas.md` para pendências.

**Não aplicar ou risco**: USER.md aqui é pessoal; **nunca** colocar dados de lead ali. TOOLS.md com `bash` e `python` liberados, sem restrição, é permissivo demais para o caso dele; o modelo diz só "confirmar antes de deletar". Os modelos são genéricos e curtos (exemplos, não padrão oficial) [duvidoso quanto a ser o formato canônico do OpenClaw].

## B4. Aula 3.4: Memória do agente (descrição, prompt dream-cycle) **[núcleo do foco]**
Arquivo: `3.1.3/2/2. 2.2 - Memória do agente/Descrição.html`

**O que ensina**: prompt pronto para configurar a memória em 2 camadas e o cron `dream-cycle`. Prompt copiado **na íntegra** (formatação compactada):

```
Prompt Organizado — Sistema de Memória em 2 Camadas (OpenClaw)
Configure este workspace OpenClaw para replicar um sistema de memória em 2 camadas igual a um setup de produção já validado.

Quero que você EXECUTE a configuração, não apenas explique.

Objetivo do sistema:
• usar memory/YYYY-MM-DD.md como log bruto diário (append-only)
• usar MEMORY.md como memória curada, curta e útil
• criar um cron recorrente chamado dream-cycle para revisar os daily logs e consolidar apenas fatos duradouros em MEMORY.md

Implemente isso agora seguindo estas regras:

1. Estrutura do Sistema
Estruture o workspace para que:
• tudo que acontece no dia vá para memory/YYYY-MM-DD.md
• MEMORY.md guarde apenas:
  - contexto duradouro
  - preferências estáveis
  - decisões relevantes
  - fatos de longo prazo
• MEMORY.md deve:
  - permanecer curto
  - não ter duplicações
  - não conter ruído
  - remover ou substituir informações obsoletas

2. Arquivos Necessários
Crie ou adapte os arquivos necessários para esse padrão funcionar.
Incluindo, se necessário:
• AGENTS.md
• MEMORY.md
• HEARTBEAT.md
• pasta memory/

3. Cron Dream-Cycle
Crie um cron chamado:
dream-cycle
Configuração do cron:
• Frequência: 2x por semana
• Dias: segunda e quinta
• Horário: 04:00
• Timezone: America/Sao_Paulo

4. Função do Dream-Cycle
O dream-cycle deve:
• ler os daily logs recentes em memory/
• extrair apenas fatos duradouros
• atualizar MEMORY.md
• remover duplicações
• substituir contexto obsoleto por contexto mais atual
• manter MEMORY.md enxuto (máximo ~150 linhas)
• registrar um pequeno resumo da curadoria no daily log do dia

5. Execução
Não pare na análise.
Execute tudo que for necessário no workspace e já deixe o cron criado.

6. Resposta Final
Ao finalizar, me entregue apenas:
• o que foi criado ou alterado
• o nome do cron criado
• a confirmação de que o dream-cycle ficou ativo

Regras Importantes
• use o formato REAL de cron do OpenClaw
• não use YAML fictício
• não exponha segredos
• não transforme MEMORY.md em log bruto
```

**Pontos de atenção**
- Camada 1 = log bruto append-only por dia; camada 2 = MEMORY.md curado (~150 linhas). O ciclo de consolidação ("dream-cycle") roda **2x/semana (segunda e quinta, 04:00, America/Sao_Paulo)**. O slide do PDF (página 46) mostra variante diferente: cron **noturno às 2h**, modelo `haiku`, em `cron-config.yaml`. Há conflito entre as duas versões; o prompt diz "não use YAML fictício" e o próprio slide usa YAML, então o formato do slide provavelmente é ilustrativo [duvidoso].
- O dream-cycle **reescreve** MEMORY.md sozinho, removendo "entradas antigas ou duplicadas". Risco de perder fato importante ou de gravar dado sensível.

**Como aplicar ao caso do Marcos**
- Reproduzir o padrão de 2 camadas **no cérebro dele, em modo proposta**: log do dia em `inbox`/`bloco-de-notas.md` (já existe, "inbox, aprendizados, links") e um ritual semanal em que o Claude **propõe** o diff de consolidação para o arquivo curado (aprendizados/Home), e o Marcos aprova. Isso é o "dream-cycle com aprovação humana".
- Manter a regra "máx. ~150 linhas" e "não transformar o arquivo curado em log bruto" como critério de limpeza do `bloco-de-notas.md`.
- Dica de custo: consolidar com modelo barato (o slide usa haiku).

**Não aplicar ou risco**: rodar o ciclo sem supervisão; **nunca** deixar o log diário capturar dado de lead (nome, telefone, conteúdo de conversa), porque o log é arquivo e a consolidação o promove a memória durável (LGPD). Definir "o que nunca entra no log" no AGENTS.md.

## B5. Aula 4 (Case 01): Newsletter Diária (descrição com prompt)
Arquivo: `3.1.4 Case Iniciante/1. Cases Iniciantes/2. Case 01/Descrição.html`

**O que ensina**: enviar um prompt ao agente (pelo Telegram) para ele mesmo editar `SOUL.md` e `HEARTBEAT.md` e configurar uma newsletter diária. Prompt copiado na íntegra:

```
Quero que você configure uma rotina de newsletter diária para mim. Para isso, faça as seguintes alterações nos seus arquivos de workspace:

**1. Edite o arquivo SOUL.md**
Adicione ao final do arquivo exatamente o seguinte bloco:
---
## Newsletter Diária

Toda vez que o HEARTBEAT te acionar, execute esta rotina sem precisar ser solicitado:

**Etapa 1 — Busca**
Faça a busca em duas frentes:

**Fontes específicas (acesse cada site e extraia as principais novidades do dia):**
- https://techcrunch.com
- https://news.ycombinator.com
- https://www.producthunt.com

**Temas para busca geral na web:**
- Automação e no-code
- Agentes de IA e OpenClaw
- Novidades do mercado de tecnologia

Priorize o conteúdo dos sites específicos. Use a busca geral para completar se necessário.

**Etapa 2 — Seleção**
Selecione exatamente 5 notícias relevantes.
Para cada uma, prepare:
- Título curto e direto
- Resumo de 2 a 3 linhas explicando o que aconteceu e por que importa
- Link da fonte (se disponível)

**Etapa 3 — Envio**
Monte a mensagem seguindo EXATAMENTE este formato e envie no canal do Telegram:

[EMOJI_DIA] Bom dia! [DIA_DA_SEMANA], [DATA]
Seu briefing de hoje:
[EMOJI] #1 — [TÍTULO]
[Resumo 2-3 linhas]
→ [link]
(... repete #2 a #5 no mesmo formato)
[Frase de encerramento animada] 🙌

**Regras obrigatórias:**
- Idioma: sempre português brasileiro
- Tom: objetivo, informativo e levemente animado
- Um emoji por notícia, use com moderação
- Nunca invente notícias — se não encontrar 5, envie as que encontrou
- Nunca envie fora do formato acima
---

**2. Edite o arquivo HEARTBEAT.md**
Adicione ao final do arquivo exatamente o seguinte bloco:
---
## Newsletter Matinal
interval: 1440
quiet_hours: "22:00-08:30"
channel: telegram
---

Após fazer as duas edições, me confirme:
- O que foi adicionado em cada arquivo
- Que a rotina está configurada e vai disparar automaticamente
```
(Os blocos #2 a #5 foram abreviados nesta cópia; no original repetem exatamente o formato de #1.)

**Personalizar**: trocar os "Temas de busca geral" e as "Fontes específicas" (exemplos: mit.edu/news, wired.com, theverge.com, olhardigital.com.br, startups.com.br); pode usar só sites, só temas ou ambos. Saída de exemplo: briefing de segunda, 07 abr 2026, com 5 itens e links.

**Padrão HEARTBEAT.md (PDF p.52)**: campos `interval` (minutos; 1440 = 24h), `task` (instrução), `quiet_hours` (período silencioso, opcional), `channel` (canal de envio). Observação: o bloco do Case 01 **não tem `task`** (a tarefa está em SOUL.md) e usa `interval: 1440` (a cada 24 h **a partir do disparo**, não "às 9h" fixo): para horário fixo, o correto seria cron. O slide diz "Todo dia às 9h" enquanto a janela silenciosa só abre às 08:30 [inconsistência: ambiguidade entre intervalo e horário].

**Como aplicar ao caso do Marcos**
- Reaproveitar a **estrutura de prompt de rotina** (Etapa 1 busca, 2 seleção, 3 envio, regras obrigatórias com "nunca invente" e "nunca envie fora do formato") para um **briefing matinal do Comercial**: atividades do dia, negócios sem próximo passo, leads com janela de 24 h perto de fechar. Mas em Claude Code, como rotina Maestri/cron local que **gera o texto para ele ler**, e não que envia a cliente.
- Regra "Nunca invente; se não achar, diga que não achou" é ótima cláusula anti-alucinação para os agentes do Comercial.

**Não aplicar ou risco**: entrega em Telegram por agente 24/7 numa VPS. Qualquer rotina que leia o CRM e mande o conteúdo para canal externo (Telegram) leva **dado de lead (LGPD) para terceiros**. Usar só com dados agregados ou sem identificação.

## B6. Aula 4 (Case 02): Apify + Instagram (descrição)
Arquivo: `3.1.4/1/3. Case 02/Descrição.html`

**O que ensina**: apenas um link para material no Notion ("Materiais Curso OpenClaw"). O conteúdo vem do PDF (C, páginas 55 a 60). **Conteúdo do Notion ausente.**

**Não aplicar ou risco**: Notion fora do escopo dele (não usa).

## B7. Aula Resolução Automática de Tarefas (descrição)
Arquivo: `3.2 Avançado/3.2.1 Agente 24-7/3. Controle e Governança/2. 3.2/Descrição.html`

**O que ensina**: só link Notion "Módulo 1 Aula 5 Prompt Auto Resolver". **Conteúdo ausente.** Pelo título, trata de prompt para o agente resolver tarefas sozinho [lacuna].

**Não aplicar ou risco**: "auto resolver" sem aprovação humana conflita com a regra "nada sai para cliente sem aprovação".

## B8. Aula Pipeline de Mercado (descrição)
Arquivo: `3.2.1/4. Aplicação Prática/1. 4.1/Descrição.html`

**O que ensina**: só link Notion "Aula 1.5 Case 1.6 Pipeline de Mercado". **Conteúdo ausente.** [lacuna]

**Não aplicar**: sem conteúdo.

## B9 a B12. Aulas "Ferramentas e Habilidades", "ClawHub", "Criando sua Própria Habilidade", "MCPs Essenciais para o Agente"
Arquivos: `3.2.2 Habilidades, MCPs e ClawHub/...` (4 aulas)

**O que ensina**: as quatro apontam para o **mesmo link Notion** "Módulo 2 Skills, MCPs e ClawHub". **Conteúdo ausente.** Só os títulos informam o tema: quando usar skill x MCP, ClawHub (repositório de skills), criar a própria skill, MCPs essenciais. [lacuna]

**Como aplicar ao caso do Marcos**: o conceito de skill do OpenClaw (arquivo Markdown que "não dá permissão, ensina como usar ferramentas") é o mesmo das skills do Claude Code que ele já mantém em `.claude/skills/`. Para a regra "se faço algo 3 vezes, vira skill", nada a acrescentar.

**Não aplicar ou risco**: ClawHub (comunidade): skills de terceiros podem ser maliciosas (o próprio curso alerta, ver D).

## B13. Aula Agente Pesquisador na Prática (descrição)
Arquivo: `3.2.2/2/2. 2.2/Descrição.html`

**O que ensina**: **arquivo vazio** (cabeçalho sem conteúdo). [lacuna]

---

# PARTE C: PDF `bin/023.pdf` "O poder do OpenClaw (O que é, comparativo, exemplos de uso)"

60 slides, lidos todos (p.1 a p.60). Marca NoCode StartUp. Organizado em aulas 1.0 a 4.

## C1. Aula 1.0: O que você irá aprender (p.2 a p.4)
- Objetivos do módulo: configurar OpenClaw do zero em uma VPS; conectar canais (Telegram); acesso seguro via Tailscale; criar Second Brain funcional; automatizar com Cron e Heartbeats; usar Sub-Agentes para paralelismo; debugar e otimizar custos.
- "Poderá fazer": entender a documentação técnica, corrigir erros (ler e arrumar um erro), casos de uso do dia a dia.

## C2. Aula 1.1: Visão Geral (p.5 a p.9)
- **Coding agent = IA que AGE, não só conversa**: assistente autônomo que executa tarefas no computador; roda comandos, lê/escreve arquivos, navega na web, agenda tarefas; memória persistente entre sessões.
- Tabela chatbot x coding agent: responde texto x executa ações; esquece após fechar x memória permanente; você faz o trabalho x ele faz por você; nuvem x "roda no SEU servidor".
- Comparativo OpenClaw x Claude Code x Cursor: onde roda (VPS 24/7 x computador x computador); acesso mobile (Telegram/WhatsApp x não x não); open-source MIT gratuito x pago x pago; agentes múltiplos (Sub-Agents x "Limitado" x não); cron nativo x não x não; foco (Automação + Vida x Código x Código). **[duvidoso]**: a tabela é do vendedor do curso, e "Claude Code: Cron não / Mobile não / agentes limitado" não condiz com o que o próprio ambiente do Marcos já tem (rotinas Maestri/`CronCreate`, subagentes). Tratar como marketing.
- "Open-source e roda local": MIT, ~R$25/mês de custo [duvidoso: o slide 16 diz ~R$44/mês na Hostinger; inconsistência]; "Nenhuma empresa acessa seu histórico" [duvidoso: o histórico vai ao provedor do modelo (Anthropic/OpenAI etc.) a cada chamada, salvo modelo local].

## C3. Aula 1.2: Arquitetura Básica (p.10 a p.14)
- **Gateway** = núcleo central ("cérebro"): recebe mensagens de todos os channels, decide o modelo, gerencia memória e contexto, roda em `ws://127.0.0.1:18789`, controla Skills, Crons e Sub-Agents.
- **Channels**: Telegram (principal, setup 5 min, múltiplos bots), WhatsApp (QR code, conta existente), Discord (equipes, sub-agents em threads), Slack e outros (Signal, iMessage, Google Chat, Teams, Mattermost, "+10 canais").
- **Models**: Claude (recomendado), GPT-5.2 (popular), Gemini (tier gratuito), OpenRouter (100+ modelos), Local (Ollama, LM Studio: dados nunca saem; exige GPU/VPS forte). Dica do slide: "iniciantes comecem com planos coding chineses, mais barato" [duvidoso: sem fonte; também implica enviar dados a provedor de outra jurisdição].
- **Skills**: arquivos Markdown que ensinam comportamentos; "não dão permissão, ensinam como usar ferramentas"; instalar com `npx clawhub install nome-da-skill`; exemplos: navegador web, calendário (Google Calendar), e-mail (lê e responde automaticamente), Second Brain, gerador de áudio (ElevenLabs), BlogWatcher (RSS).
- Os "Nodes" aparecem no título da aula 1.2 (Gateway, Nodes, Channels, Skills) mas **não são explicados** [lacuna].

**Como aplicar ao caso do Marcos**
- Entender o desenho Gateway + channel + model + skills como equivalente ao que ele monta com Claude Code + MCP `comercial` + Slack + skills. O ganho do OpenClaw seria **estar sempre ligado** e **responder por chat**; o custo é superfície de ataque.
- "E-mail: lê e responde automaticamente" e "Telegram/WhatsApp" para falar com leads **violam** a regra de aprovação humana. Se usar, só no sentido Marcos → agente.

## C4. Aula 2.1: Setup Inicial e Configurações Base (p.15 a p.17)
- Requisitos: Node.js 22+ (`node --version`, `nvm install 22`, `nvm use 22`) e VPS Ubuntu 24.04 LTS (2 vCPUs, 8 GB RAM, 50 GB SSD, ~R$44/mês Hostinger, link de afiliado [duvidoso]).
- Instalação "1 comando": `curl -fsSL https://openclaw.ai/install.sh | bash` ou `npm install -g openclaw`. Depois: wizard interativo, escolher modelo (Claude recomendado), configurar primeiro canal (Telegram), gateway sobe em `ws://127.0.0.1:18789`.

## C5. Aula 2.2: Conectando o Telegram (p.18 a p.20)
- Passos: abrir @BotFather → `/newbot` → escolher nome e username (ex.: "Meu Agente", `meuagente_bot`) → copiar token (formato `123456:ABC...`).
- Config `openclaw.json` (íntegra):
```
{
  "channels": {
    "telegram": {
      "enabled": true,
      "botToken": "SEU_TOKEN_AQUI",
      "allowedUsers": []
    }
  }
}
```
- **Alerta**: `allowedUsers` vazio = qualquer pessoa pode usar; adicionar seu ID depois.
- **Boas práticas de segurança (slide p.20, íntegra)**
  - FAÇA: usar Tailscale para acesso remoto; adicionar seu ID no allowedUsers do Telegram; manter o Node.js atualizado; fazer backup do openclaw.json regularmente; usar bind loopback durante desenvolvimento.
  - NÃO FAÇA: não expor bind 0.0.0.0 sem firewall; não compartilhar seu botToken publicamente; não rodar como root na VPS; não deixar allowedUsers vazio em produção; não ignorar atualizações de segurança.
  - Resumo: "Tailscale + allowedUsers configurado = agente seguro e acessível de qualquer lugar".
- Observação: o token vai em `openclaw.json` em texto puro, no exemplo; o checklist de nível 2 (p.30) manda usar `.env`. Inconsistência a resolver na prática: segredo em variável de ambiente, não no JSON versionado.

## C6. Aula 2.3: Interfaces (p.21 a p.23)
- 5 formas de falar com o agente: **terminal direto** (`openclaw chat`), **TUI** (interface de texto, logs em tempo real), **Control UI** (painel web local, "porta 3000"; gerenciar skills e config), **WebChat** (chat web embutido), **Channels** (Telegram/WhatsApp/Discord, uso real).
- Regra: "use o Telegram para tudo; os outros para configurar e debugar." Tabela situação x opção: dia a dia → Channels; instalar skill → Control UI; logs em tempo real → TUI; testar sem celular → WebChat; teste rápido → terminal direto; debug grave → TUI + Control UI. Todas convivem ao mesmo tempo.
- Nota: a porta 3000 da Control UI x a 18789 do gateway; não fica claro como se relacionam [lacuna].

## C7. Aula 3.1: Segurança e Acesso Remoto (p.24 a p.27)
- **Por que importa (p.25)**: "42.665 instâncias OpenClaw abertas na internet, sem senha" (fonte citada: Shodan scan e comunidade Reddit r/ClawHub, março 2026) **[duvidoso: não verificável; números de "US$400 a US$2.000 em uma noite" também sem fonte]**. Riscos citados: bots invadem o agente (executam ações em seu nome), roubo de API keys (invasor lê o config e usa a chave), contas explosivas.
- **3 erros comuns (p.26, íntegra)**
  1. `gateway.bind: "0.0.0.0"` (porta aberta para o mundo) → trocar por `"127.0.0.1"` (só local) ou `"100.x.x.x"` (só Tailscale).
  2. `telegram.allowedUsers: []` (qualquer usuário aceito) → adicionar seu ID, ex.: `allowedUsers: ["123456789"]`, obtido com @userinfobot.
  3. `skills.autoInstall: true` (skills desconhecidas instaladas sem confirmação; "skill maliciosa do ClawHub") → `autoInstall: false` e instalar skills manualmente via CLI.
- **Bind modes (p.27)**: `127.0.0.1` loopback (recomendado, agente local); `100.x.x.x` Tailscale (recomendado para remoto, exemplo `bind: "100.64.0.5"` porta 18789); `0.0.0.0` ("NUNCA USE": bots, ataques, comandos 24/7).
- Inconsistência: os slides citam `config.yaml` (p.26) e `openclaw.json` (p.19/20); formato do arquivo não é uniforme [duvidoso/ambíguo].

## C8. Aula 3.2: Instalando e configurando o Tailscale (p.28 a p.30)
- VPN privada em 4 passos: (1) na VPS `curl -fsSL https://tailscale.com/install.sh | sh` e `sudo tailscale up`; (2) instalar no celular e logar; (3) modo tailnet no OpenClaw: `openclaw gateway stop` e `openclaw gateway --tailscale serve`; (4) opcional `tailscale serve https / 3000` gera URL tipo `https://minha-vps.ts.net`. "Criptografado ponta a ponta; nenhuma porta aberta na internet."
- **Checklist de Segurança (p.30, íntegro)**
  - Nível 1 Obrigatório (10 min): `bind: "127.0.0.1"` ou IP Tailscale, nunca 0.0.0.0; `allowedUsers` com seu Telegram ID; `dmPolicy: "block"`; `autoInstall: false`; senha forte no painel web (se habilitado).
  - Nível 2 Recomendado (20 min): Tailscale na VPS e no celular; `bind` apontando para IP Tailscale (100.x.x.x); porta 18789 fechada no firewall da VPS; API keys em variáveis de ambiente (`.env`).

## C9. Aula 3.3: Os arquivos que definem seu agente (p.31 a p.42) **[núcleo do foco]**
Os modelos de SOUL, AGENTS, USER, TOOLS, MEMORY e BOOT são idênticos aos de B3 (copiados lá). Acréscimos do PDF:
- Os arquivos são **injetados em toda sessão** a partir de `~/.openclaw/workspace/` (texto puro; edição reflete na próxima sessão). **Ordem de injeção (p.33 e p.41)**: 1 SOUL.md (personalidade e identidade), 2 AGENTS.md (sub-agents/regras), 3 USER.md, 4 TOOLS.md, 5 MEMORY.md. Resultado: "agente com identidade, regras, contexto, ferramentas e memória prontos".
- **BOOTSTRAP.md (p.34)**: ritual de primeira execução, criado no primeiro `openclaw setup`, injetado, faz perguntas e gera SOUL.md, AGENTS.md, USER.md e IDENTITY.md; **roda uma única vez e é deletado** ao concluir.
- **SOUL.md (p.35)**: primeiro injetado; define quem o agente É: personalidade (tom, humor), valores, **limites (o que se recusa a fazer)** e continuidade da identidade.
- **AGENTS.md (p.36)**: segundo; define como se COMPORTA: políticas de segurança (permitido ou bloqueado), roteamento de mensagens, scope e permissões, procedimentos de sessão (iniciar/encerrar).
- **USER.md (p.37)**: terceiro; "o agente aprende sobre você a cada sessão": perfil profissional, objetivos, preferências, contexto de projetos.
- **TOOLS.md (p.38)**: quarto; web (busca, scraping, navegação), execução de código, sistema de arquivos, integrações (APIs, webhooks).
- **MEMORY.md (p.39)**: quinto; fatos duráveis, preferências confirmadas, decisões importantes, loops abertos; pasta `memory/` com logs diários `memory/YYYY-MM-DD.md` gerados automaticamente.
- **BOOT.md (p.40)**: "executado toda vez que o gateway reinicia"; checklist de inicialização, confirma integrações, pode enviar mensagem de boot.
- **HEARTBEAT.md**: aparece no `ls` da p.45 e no case (p.52); define quando e com que frequência o agente executa tarefas automaticamente (campos `interval`, `task`, `quiet_hours`, `channel`). Não está na ordem de injeção dos 5 arquivos nem tem slide dedicado à parte do case [lacuna: não está claro como o HEARTBEAT é lido].
- **IDENTITY.md** aparece na lista da p.45 e é gerado pelo BOOTSTRAP (p.34), mas **não tem slide próprio** [lacuna].
- Próximos passos (p.42): criar SOUL.md (personalidade e valores), configurar USER.md, popular MEMORY.md.

## C10. Aula 3.4: Memória do Agente (p.43 a p.46) **[núcleo do foco]**
- **MEMORY.md (p.44)**: exemplo com Preferências (responde em português; prefere respostas curtas; horário ativo 8h-22h), Projetos ativos (loja de tênis no Instagram; curso de tráfego em abril), Lembretes (reunião João quinta 15h; renovar domínio 15/04). Funcionamento: **lido em TODA conversa** no início da sessão (mantenha limpo); você edita manualmente `~/.openclaw/workspace/MEMORY.md`; o **agente também atualiza sozinho** "quando julgar relevante".
- **Árvore de arquivos (p.45)**: `~/.openclaw/` com SOUL.md, IDENTITY.md, AGENTS.md, USER.md, TOOLS.md, HEARTBEAT.md, MEMORY.md e `memory/`; dentro de `memory/`: `core/`, `episodic/` (com `2026-03-23.md`, `2026-03-22.md`) e `semantic/`. Exemplo de SOUL: "# Identidade Nome: Dara; Tom: Direto, sem rodeios; Idioma: Português; # Regras permanentes: Confirmar ações críticas; Nunca guardar credenciais". **Observação**: a tríade core/episodic/semantic não é explicada em nenhum slide nem aula [lacuna] e difere da estrutura simples `memory/YYYY-MM-DD.md` da aula em texto.
- **Memória em 2 camadas, "padrão de produção" (p.46)**: conversa do dia → log automático em `memory/2026-03-23.md` → **cron noturno às 2h** revisa os logs e extrai o que vale lembrar → consolida em MEMORY.md "limpo, só o essencial, sem ruído". Config mostrada (YAML do slide, íntegra):
```
cron-config.yaml
- name: "memory-consolidation"
  schedule: "0 2 * * *"
  model: "haiku"
  prompt: "Revise os logs de hoje em memory/ e atualize MEMORY.md com informações relevantes. Remova entradas antigas ou duplicadas."
```
  Benefício declarado: evita que MEMORY.md vire arquivo gigante. "Usado por quem roda OpenClaw há mais de 3 semanas sem degradação" [duvidoso: sem fonte]. Versão alternativa e mais completa (dream-cycle 2x/semana, ~150 linhas): ver B4.

**Como aplicar ao caso do Marcos (C9 e C10)**
- Adotar a **separação em duas camadas** no cérebro: camada 1 bruta (diário/inbox, append-only) e camada 2 curada (aprendizados, memória). Consolidação semanal por **proposta de diff aprovada por ele**.
- Escrever um `LIMITES` explícito (SOUL) em cada agente do Comercial: "só leitura; propõe; não grava; não envia; dado de lead não vai para arquivo".
- Registrar no log só **IDs/links do CRM** (ex.: id de negócio), nunca nome, telefone ou texto de conversa.

**Não aplicar ou risco**: memória que o agente atualiza "sozinho quando julga relevante" + cron de consolidação automático = pode gravar dado de lead e vazar para contexto de futuras sessões. Evitar HEARTBEAT que reage a mensagens externas.

## C11. Módulo 4: Cases Iniciantes (p.47 a p.60)
- **Case 1: Newsletter Diária (p.48 a p.54)**: fluxo HEARTBEAT 09:00 → web search → LLM resume e filtra (5 a 10 destaques) → Telegram. SOUL.md define temas, horário, formato, fontes e tom; HEARTBEAT.md define `interval`, `task`, `quiet_hours`, `channel`. Exemplo de HEARTBEAT (p.52, íntegro):
```
# HEARTBEAT
## Newsletter Matinal
interval: 1440
# (1440 minutos = 24 horas)
task: |
  Busque as principais notícias
  sobre automação e IA do dia.
  Resuma em 5 bullet points e
  envie no Telegram. Use emojis.
quiet_hours: "22:00-08:00"
channel: telegram
```
  Exemplo de SOUL.md do case (p.51): "# Meu Agente OpenClaw; Você é meu assistente pessoal de produtividade e curadoria de conteúdo; ## Newsletter Diária: Todo dia às 09:00, busque notícias sobre: Automação e no-code; OpenClaw e agentes de IA; Novidades do mercado tech. Envie um resumo com 5 destaques, em bullet points, no canal Telegram. Tom: objetivo e animado." Benefícios declarados: zero esforço, curado, "economiza 30+ min por dia" [duvidoso], links das fontes, fácil de pausar. Variações: Morning Brief (notícias + clima + agenda), Market Pulse (cripto/ações), Niche Watch, Weekly Global (domingo). Canal alternativo: Telegram, WhatsApp, Discord (webhook). Dica: começar simples (1 tema, 5 bullets) e refinar.
- **Case 2: Apify + Instagram (p.55 a p.60)**: Apify é um marketplace de scrapers ("Actors"); ranking (Instagram Scraper 179k usuários, rating 4.6; Google Maps 270k; TikTok 91k; Web Scraper 95k; Website Crawler 86k): números de popularidade sem fonte [duvidoso]; plano Free "$5/mês, ~300 posts grátis". **MCP** (Model Context Protocol): o Claude usa ferramentas externas; fluxo: pedido em linguagem natural → agente escolhe o Actor → MCP executa → dados (JSON) voltam → agente responde com insights. Setup em 3 passos (<10 min): conta Apify → Settings → Integrations → API tokens; pedir ao agente para inserir o MCP; reiniciar o gateway e testar ("Busque posts do @natgeo"). Config MCP (íntegra):
```
// settings.json do OpenClaw
{
  "mcpServers": {
    "apify": {
      "url": "https://mcp.apify.com",
      "headers": { "Authorization": "Bearer <TOKEN>" }
    }
  }
}
```
  Exemplos de comandos: "Analise os últimos 20 posts do @concorrente"; "Qual hashtag tem mais engajamento em #nocode?"; "Compare o engajamento de 3 perfis concorrentes"; "Me dê 5 ideias de posts baseadas nos virais de #automação". Próximos passos: monitor diário de concorrentes, trend radar, **lead finder**, content ideas, análise de reviews (Google Maps), digest matinal com trending. "MCP Apify tem mais de 1.500 actors" [duvidoso]. Outros Actors citados: Google Maps, TikTok, **LinkedIn (leads B2B)**, Twitter/X, Amazon, Web Scraper.

**Como aplicar ao caso do Marcos**
- O **conceito de MCP** ele já usa (comercial, clint). Reforça: dar ao agente **só os MCPs de leitura** necessários.
- Se quiser **inteligência de mercado/concorrência** (posts de concorrentes, tendências do nicho de holding/jurídico), o Apify pode servir **sem dado pessoal de lead**: apenas perfis corporativos públicos, agregados.

**Não aplicar ou risco**
- "Lead Finder", scraper de LinkedIn e coleta de perfis individuais = **dado pessoal (LGPD)**; raspagem pode violar termos de uso das plataformas [risco jurídico, sem fonte no curso]. O token do Apify entra em `settings.json` em texto: **não versionar**.
- A imagem de "demo" mostra números de engajamento fictícios; não é evidência.
- Newsletter com envio automático a canal externo, sem revisão, não deve usar dado do CRM.

---

# D. CHECKLIST DE SEGURANÇA CONSOLIDADO (OpenClaw), copiado e unificado

Fonte: PDF p.20, 26, 27, 30.
**Nível 1, obrigatório (10 min)**
- `bind: "127.0.0.1"` ou IP Tailscale, nunca `0.0.0.0`
- `allowedUsers` com seu Telegram ID (obter com @userinfobot)
- `dmPolicy: "block"`
- `autoInstall: false`
- Senha forte no painel web (se habilitado)

**Nível 2, recomendado (20 min)**
- Tailscale instalado no VPS e no celular
- `bind` apontando para IP Tailscale (100.x.x.x)
- Porta 18789 fechada no firewall do VPS
- API keys em variáveis de ambiente (`.env`)

**FAÇA (p.20)**: Tailscale para acesso remoto; ID no allowedUsers; Node.js atualizado; backup regular do `openclaw.json`; bind loopback no desenvolvimento.
**NÃO FAÇA (p.20)**: expor `0.0.0.0` sem firewall; compartilhar `botToken` publicamente; rodar como root na VPS; deixar `allowedUsers` vazio em produção; ignorar atualizações de segurança.

**Lacunas do checklist do curso (a cobrir por conta do Marcos)**: não fala de **prompt injection** (mensagem de lead/e-mail/página web tentando dar ordem ao agente), de limitar o que o agente pode escrever, de **LGPD**, de revisar skills do ClawHub antes de instalar (só manda desligar `autoInstall`), de rotação de tokens, nem de logs/retenção de dados.

---

# RESUMO DO GRUPO (até 15 bullets)

1. G4 = 24 aulas de SaaS (PipeFlow CRM com Next.js, Supabase, Stripe, Resend, Vercel) + 13 aulas OpenClaw (das quais 8 são só links para Notion, 1 vazia) + PDF de 60 slides com o conteúdo real de OpenClaw módulos 1 a 4.
2. Para o Marcos, o valor da Parte A é o **método**, não a stack: ciclo Planejar → Construir → Testar → Iterar; PRD de 6 seções; CLAUDE.md + PLAN.md; **4 prompts por feature** (planejar e criar branch; executar; Claude revisa o próprio trabalho; commit/PR).
3. Interface/fluxo primeiro com **dados fake**, persistência depois: serve para prototipar sem dado de lead real.
4. Segurança do SaaS repete uma regra transferível: segredo só em `.env` ignorado pelo git; verificar permissão/papel antes de toda ação; validar assinatura de entrada externa; auditoria pedida ao Claude **mais** teste manual do humano.
5. Maus conselhos do curso: guardar chave "num bloco de notas" e **colar segredo dentro do prompt** do Claude (Stripe); merge direto na main sem revisão. Contrariam as regras dele.
6. OpenClaw = agente 24/7 em VPS, com Gateway (`ws://127.0.0.1:18789`), canais (Telegram principal), modelos à escolha, skills em Markdown, cron e heartbeat, sub-agentes.
7. **Arquivos que definem o agente** (injeção em toda sessão, nesta ordem): SOUL (identidade, valores, **limites**) → AGENTS (regras de operação, segurança, roteamento, rotina de sessão) → USER → TOOLS → MEMORY. Extras: BOOTSTRAP (ritual de 1ª execução, deletado depois), BOOT (checklist a cada restart), HEARTBEAT (agendamento), IDENTITY (gerado), pasta `memory/`.
8. **Memória em 2 camadas**: log bruto diário append-only + MEMORY.md curado (~150 linhas). O **dream-cycle** (cron 2x/semana seg e qui 04:00 America/Sao_Paulo; variante noturna 2h com haiku) consolida só fatos duradouros e remove duplicação/obsoleto. Padrão forte, mas deve rodar com revisão humana no caso dele.
9. **Rotinas**: HEARTBEAT (`interval` em minutos, `task`, `quiet_hours`, `channel`) e cron. O case "newsletter" mostra um prompt de rotina bem estruturado (busca, seleção, envio, regras "nunca invente", formato rígido). Há ambiguidade entre `interval: 1440` e "às 9h".
10. **Segurança OpenClaw**: bind loopback ou Tailscale (nunca `0.0.0.0`), `allowedUsers` preenchido, `dmPolicy: "block"`, `autoInstall: false`, não rodar como root, porta 18789 fechada, chaves em `.env`. O dado "42.665 instâncias abertas" não é verificável.
11. Skills no OpenClaw = Markdown que ensina uso de ferramentas (sem conceder permissão): mesmo conceito das skills do Claude Code; ClawHub é comunitário e traz risco de skill maliciosa.
12. MCP com Apify (scraping) é fácil de plugar, mas "lead finder" e coleta de perfis pessoais batem em **LGPD** e termos de plataforma.
13. As comparações do slide (OpenClaw x Claude Code x Cursor) são promocionais e parcialmente incorretas frente ao ambiente atual dele (ele já tem rotinas/cron, subagentes, MCPs, agentes só de leitura).
14. Conteúdo avançado de OpenClaw (auto-resolver, pipeline de mercado, skills/MCPs/ClawHub, agente pesquisador, Case 2) **não está no material**: só links para Notion (que ele não usa).
15. Conclusão prática: **não instalar OpenClaw para o Comercial agora**; reaproveitar padrões (arquivos de identidade com limites, memória em 2 camadas com aprovação, rotina de briefing em formato fixo, checklist de segurança) dentro do cérebro e do Claude Code, mantendo "só propõe, humano aprova".

---

# ARTEFATOS REUTILIZÁVEIS

1. **Template de 4 prompts por feature** (A7): planejar e criar branch → executar → Claude revisa o próprio trabalho → commit. Adaptar o passo 4 às regras de `empresa/` (branch `marcos-paulo`, checklist, sem merge automático).
2. **Estrutura de PRD de 6 seções** (A4) para novos agentes/frentes.
3. **Modelos SOUL/AGENTS/USER/TOOLS/MEMORY/BOOT** (B3) como base do bloco "Limites" e "Ao iniciar sessão" dos agentes do Comercial.
4. **Prompt de memória em 2 camadas e dream-cycle** (B4), na íntegra, a adaptar para modo "propõe diff".
5. **Prompt de rotina estruturada "Etapa 1 busca, 2 seleção, 3 envio, regras obrigatórias"** (B5) para briefing do Comercial.
6. **Checklist de segurança OpenClaw nível 1 e 2** (D), útil mesmo sem OpenClaw (bind local, allowlist de usuários, não instalar skill automaticamente, segredos em `.env`).
7. **Prompt de auditoria pré-commit** (A21), adaptado para detectar credencial/dado de lead antes de subir `empresa/`.
8. **Campos de HEARTBEAT** (`interval`, `task`, `quiet_hours`, `channel`) como modelo para rotinas Maestri/cron locais.
9. **Regra "nunca invente; se não achar, diga"** (B5) como cláusula padrão dos agentes.

---

# LACUNAS

- Aulas 31 a 37 (auto-resolver, pipeline de mercado, skills x MCPs, ClawHub, criar skill, MCPs essenciais, agente pesquisador): só links Notion ou vazio; conteúdo inexistente neste material. Também falta "Sub-Agentes", "Cron" detalhado, "Debug" e "otimização de custos" (prometidos na p.3) no PDF.
- Aulas M1 do SaaS (framework NCSU, PRD detalhado, PLAN.md, CLAUDE.md do PipeFlow, primeiro commit) são citadas na recapitulação (10 aulas) mas só aparecem 3 aulas de planejamento aqui; o conteúdo dos arquivos `PLAN.md` e `CLAUDE.md` **não está** no material.
- Não há explicação de "Nodes", da tríade `core/episodic/semantic`, de IDENTITY.md, de como HEARTBEAT.md é lido nem da relação entre porta 3000 (Control UI) e 18789 (gateway).
- Formato real do cron do OpenClaw não é mostrado (o prompt exige "formato REAL", o slide usa YAML).
- Nada sobre prompt injection, LGPD, retenção de logs ou permissões finas de ferramentas.
- Não há evidências verificáveis para estatísticas (42.665 instâncias, US$400 a 2.000 em uma noite, 179k usuários do Apify, "30+ min/dia", métricas de landing).
- PDF: imagens dos slides foram lidas via texto extraído; elementos puramente gráficos (ícones, cores) não afetam o conteúdo.
