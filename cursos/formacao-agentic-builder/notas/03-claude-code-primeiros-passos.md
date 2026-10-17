---
tipo: nota-de-curso
curso: formacao-agentic-builder
parte: Claude Code, primeiros passos
atualizado: 2026-10-16
---

# G3 - Trilha Claude Code: primeiros passos (Formação Agentic Builder)

AVISO DE COBERTURA: li INTEIROS os dois .txt (aulas HTML e anexos docx/pptx/xlsx). Os PDFs (003, 006, 011, 013, 017) NÃO foram lidos: a ferramenta Read devolveu "media removed: request limit" (sem conteúdo) e a leitura com `pages` falhou (pdftoppm ausente). Não inventei o conteúdo deles. Confirmado com `cmp`: 006 = 007 = 008 (idênticos, 1.798.148 bytes) e 011 = 014 (idênticos, 15.103.946 bytes). Tamanhos: 003 = 19,8 MB; 013 = 6,7 KB; 017 = 931 KB. As aulas em vídeo não vieram, só as descrições; o que o professor diz em vídeo está ausente.

Nota de segurança: nenhuma instrução dirigida a mim foi encontrada nos textos. Links externos (Loom, lovable.app, flix.nocodestartup.io) não foram abertos.

---

## PARTE A - Aulas (descrições HTML)

### A1. 2.4.2 Como criar Sub Agents (Descrição)
Ensina:
- Exemplo de prompt para criar um sub agente "revisor de entrega técnica".
- Contrato do agente: roda testes e reporta; checa boas práticas (tratamento de erros, logs esquecidos, credenciais expostas); avalia cobertura de testes dos casos principais.
- Saída em três blocos: Aprovado, Atenção, Bloqueado.
- Restrição central: não modifica arquivo nenhum, só analisa e reporta (agente somente leitura).

Prompt copiado na íntegra:
```
Um agente revisor de entrega técnica. Quando invocado, ele deve:
1. Rodar os testes do projeto e reportar o resultado
2. Verificar boas práticas: tratamento de erros, logs esquecidos, credenciais expostas
3. Avaliar se os casos principais têm cobertura de testes
O retorno deve ser organizado em três blocos: Aprovado, Atenção e Bloqueado.
Ele não deve modificar nenhum arquivo, apenas analisar e reportar.
```
Estrutura de sub agente: o texto NÃO mostra o arquivo `.claude/agents/*.md` (frontmatter, tools). O curso cria o agente descrevendo em linguagem natural (provavelmente via `/agents`; o vídeo não veio, [duvidoso] como é o passo exato).

Como aplicar ao caso do Marcos:
- O padrão "descrição + 3 blocos de saída + proibido modificar" é o mesmo dos três agentes do Comercial só de leitura. Dá para padronizar a saída dos agentes em blocos fixos (ex.: Pronto para propor / Atenção / Bloqueado por falta de dado).
- Criar um agente revisor da própria skill/agente antes de subir ao repo (checa credencial exposta, dado de lead no arquivo, texto indo para cliente sem aprovação).

Não aplicar ou risco: "rodar testes" não se aplica a um cérebro em Markdown; trocar por checklist de LGPD e de segredos.

### A2. 4.4 Processo de Desenvolvimento
- Só um link de PRD: https://prd-claude-code.lovable.app/ (gerador/modelo de PRD; não aberto). Contexto: fluxo PRD > plan.md/milestones > desenvolvimento > deploy.
- Aplicar: baixo valor; só se o Marcos for construir app. Risco: site de terceiro, não abrir com dado real.

### A3. 1.3 Instalação Inicial (Windows, com vídeos Loom de apoio)
Ensina:
- Pré-requisitos: Windows 10 (1809+) ou 11; conta claude.ai Pro, Max, Team ou Enterprise.
- Passos: PowerShell como administrador; `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`; `git --version` (se faltar, git-scm.com/downloads/win, padrões); instalar com `irm https://claude.ai/install.ps1 | iex`; PATH `C:\Users\seu_usuario\.local\bin` via Win+R > sysdm.cpl > Variáveis de Ambiente; `claude --version`; `claude` e login pelo navegador.
- Erro mais comum: "claude não é reconhecido" = refazer o PATH e reabrir o PowerShell.
- Aula 1.3.1 repete o mesmo em versão enxuta (Terminal como administrador, instalar Git, PATH, `claude`, login).
Aplicar: nada (o Marcos usa Mac, Darwin). Risco: `irm ... | iex` executa script remoto; usar só o domínio oficial.

### A4. 3.1 Overview Cursor (conectar o Claude Code ao Cursor)
- Pré-requisito Node.js >= 18 (`node --version`, `npm --version`).
- `npm install -g @anthropic-ai/claude-code` [duvidoso: o instalador nativo da aula anterior é o caminho atual; o npm é o método legado, confirmar na doc oficial].
- Terminal integrado do Cursor (Cmd + ` no Mac), `cd projeto`, `claude`, `claude login`, teste `claude "explique o que esse projeto faz"`.
Aplicar: só se o Marcos usar Cursor; hoje ele usa terminal/Maestri. O `claude "pergunta"` serve como modo de uma linha.

### A5. 3.2 Primeiro Projeto Claude Code (prompts na íntegra)
Prompt 1 (preferência de comunicação salva na memória):
```
À medida que for executando cada etapa, me explique o que está fazendo como se eu tivesse 15 anos. Sou profissional não técnico e quero entender o fluxo de forma didática, sem jargões desnecessários. Além disso, sempre aplique as boas práticas de desenvolvimento no Claude Code e se comunique sempre em português. Salve isso na memória.
```
Prompt 2:
```
Crie um plano para desenvolver um dashboard em HTML sobre Bitcoin. Utilize APIs gratuitas e sem autenticação, como a CoinGecko API, e escolha uma stack simples e eficiente para front-end. Priorize simplicidade, boa visualização dos dados e fácil implementação para iniciantes. O dashboard deve incluir: Gráfico de variação semanal do preço, Gráfico de variação anual, visualização clara dos dados históricos, Seletor de período (datas) interativo Faça um arquivo plan.md e claude.md do projeto
```
Conceitos: pedir plano antes de código; gerar `plan.md` e `CLAUDE.md` do projeto; "salve na memória" para preferências.
Aplicar: o Marcos já tem CLAUDE.md e memória; o padrão "plano em plan.md antes de executar" vale para tarefas grandes (ex.: reorganizar frentes). Risco: nenhum relevante; é projeto didático.

### A6. 5. Lançamento Claude Design (2 prompts)
Prompt 1 (wireframe de CRM, resumido por tamanho, íntegra no arquivo-fonte): wireframe de baixa fidelidade de CRM com 4 telas (lista de contatos; perfil do contato; pipeline kanban com Contato/Proposta/Negociação e 3 KPIs; modal novo contato), só blocos cinzas, desktop 1280x800, anotando nome da tela, componentes e interações.
Prompt 2 (dashboard de vendas): cards Receita Total, Qtd. de Vendas, NPS Médio, Taxa de Reembolso; mín. 3 gráficos (linha, barras, barras empilhadas); filtros período/categoria/status; single-file .html sem backend; Chart.js por CDN; responsivo; "Use o Design System Formação Agentic Builder".
Aplicar: dashboard de funil do Marcos como HTML estático, mas só com dados agregados e fictícios no arquivo (LGPD). Risco: o Claude Design é produto novo [duvidoso: não verificável só pelo texto]; o design system citado é do curso e não existe para ele.

### A7. Skills 1.4 Diretórios de Skills prontas
Links: https://github.com/anthropics/skills ; https://www.skills.sh/ ; https://skillsmp.com/
Aplicar: consultar o repositório oficial da Anthropic como modelo de estrutura de SKILL.md. Risco ALTO: skills de diretórios de terceiros (skills.sh, skillsmp) podem conter instruções ou scripts maliciosos; ler o SKILL.md inteiro antes de instalar e nunca instalar nada que acesse o CRM ou envie mensagens sem revisão.

### A8. Skills 2.4 Routines - como deixar automações rodando sozinhas (prompt na íntegra)
Ensina: um prompt de routine = tarefa agendada com horário, fontes, tópicos, formato de saída e regras. Exemplo "Resumo diário de notícias sobre IA" às 7h. Pontos-chave: horário explícito, fontes listadas, formato de saída fixo, regra de "fail gracefully" (se uma fonte falhar, seguir), e restrição de efeitos ("não salvar arquivos, não fazer commits, não abrir PRs, apenas exibir no chat").
```
Resumo Diário de Notícias sobre IA
Todo dia de manhã às 7h, buscar as principais notícias de IA das últimas 24h e exibir um resumo em texto em português brasileiro.
FONTES
Acessar os dois sites:
https://news.ycombinator.com/newest
https://techcrunch.com/category/artificial-intelligence/
TÓPICOS DE INTERESSE
- Agentes e Multi-Agentes de IA
- Atualizações de empresas e modelos: Anthropic, OpenAI, Google Gemini, Meta AI
- Novos lançamentos e funcionalidades
- Tendências gerais de IA relevantes para builders
OUTPUT
Exibir o conteúdo diretamente no chat, em texto formatado em markdown, com a seguinte estrutura:
☀️ Novidades de IA — [Data por extenso em PT-BR]
[frase curta resumindo o tema dominante do dia]
---
🔥 DESTAQUES
**[Título traduzido]** — [Fonte]
[Resumo em 2-3 linhas em PT-BR]
🔗 [URL original]
(repetir para 3 a 5 destaques)
---
🗞️ MAIS NOTÍCIAS
- **[Título traduzido]** ([Fonte]) — [Resumo em 1-2 linhas] 🔗 [URL]
(repetir para demais notícias relevantes)
---
Fontes consultadas: Hacker News · TechCrunch
REGRAS
- Todo conteúdo original está em inglês — traduzir títulos e resumos para português brasileiro
- Fail gracefully: se um site falhar, continuar com os outros
- Não salvar arquivos, não fazer commits, não abrir PRs
- Apenas exibir o conteúdo no chat
```
Como aplicar ao caso do Marcos (foco principal):
- Routine "Agenda do dia" ao início da manhã: usar `atividades_do_dia` e `sem_proximo_passo` do CRM (só leitura) e mostrar no chat uma lista de quem precisa de contato, sem gravar nada e sem copiar lista para arquivo. Mesmo molde: horário, fontes (ferramentas), formato fixo, regras de "não gravar / não enviar".
- Routine semanal de revisão do funil (resumo_funil + desempenho), saída só no chat, com aviso "proposta, não executado".
- Routines com a skill/rotina do Maestri (`maestri-routines`) como alternativa local; routines de nuvem (skill `schedule`) rodam fora da máquina, então decidir se dado de lead pode trafegar para lá.

Não aplicar ou risco: routine que ENVIA WhatsApp ou grava no CRM sozinha viola a regra de aprovação humana. Limitar a routines read-only. A fonte HN/TechCrunch é irrelevante para ele (útil só como modelo). Requisitos técnicos da routine (plano, limites, se roda com o computador desligado) estavam no PDF 017, não lido: [lacuna].

### A9. Projeto Prático 2.2 Conectando o Supabase
Só link para formação rápida de Supabase (flix.nocodestartup.io). Não aplicar: o Marcos não usa Supabase.

### A10. Projeto Prático 1.2 Criação do PRD (Finanças Pessoais App)
PRD em 6 seções: 1) Problema identificado (qual dor real); 2) Solução (o que construir + diferenciais); 3) Funcionalidades principais (lista + detalhamento); 4) Persona e tipos de usuário (RLS: cada usuário vê só o seu); 5) Stack (Next.js 14+, React, TypeScript, Tailwind, shadcn/ui, Supabase Auth/PostgreSQL, Vercel, Recharts, Git/GitHub); 6) Referências de design. Texto igual ao docx PRD_FinancasPessoais_A (ver B6).
Aplicar: usar só o ESQUELETO de 6 seções para especificar uma skill ou agente novo (problema, solução, funcionalidades, quem usa, ferramentas, referências). Não aplicar a stack (Supabase/Vercel fora).

---

## PARTE B - Anexos (docx, pptx, xlsx)

### B1. Aula1_Git_GitHub.pptx (Versionamento)
- Versionamento = "máquina do tempo": cada commit é uma foto restaurável.
- Branch = cópia paralela para experimentar sem tocar na versão que funciona; depois merge.
- Git (local, histórico) vs GitHub (nuvem, backup/colaboração/deploy automático Vercel/portfólio).
- Comandos: init (inicia), add (seleciona), commit (salva versão com descrição), pull (baixa do GitHub), branch (cópia paralela), push (envia), merge (junta).
- "Claude Code faz o trabalho pesado por você."
Aplicar: já usa git (3 repos). Reforça a regra: commit no repo da pasta certa; branch `marcos-paulo` em `empresa/`. Branch por experimento de skill/agente novo antes de mesclar em main. Risco: push para GitHub público expõe conteúdo; manter repos privados.

### B2. Aula2_Git_Instalacao.pptx
`git --version`; instalar via git-scm.com ("Next, Next, Finish"); reabrir o Cursor; configuração `git config --global user.name "Seu Nome"` e `git config --global user.email "seu@email.com"` (conferir sem valor); teste: pasta teste-git, `git init`, `git add .`, `git commit -m "primeiro commit"`, `git log`.
Aplicar: nada novo; ele já tem user Marcos Paulo configurado. Atenção: o e-mail do git fica público em commits em repo público.

### B3. Prompt para Skill Dash.docx (Case 1 Dashboard automático) - íntegra
```
Quero criar uma Skill de automação para geração de Dashboard de Vendas em HTML.
Gatilho: Toda vez que eu enviar um arquivo .csv
e pedir um dashboard/relatório, essa skill deve ser ativada automaticamente.
Estrutura do CSV: As colunas são sempre as mesmas — apenas os dados mudam a cada relatório.
Métricas essenciais que o dashboard deve exibir:
Receita Total
Quantidade de Vendas
NPS médio
Taxa de Reembolso
Gráficos variados - de Linha ou Barras ou empilhadado
Funcionalidades desejadas:
Filtros interativos (a definir)
Visual: O dashboard deve seguir obrigatoriamente o Brand Guidelines da Ikigai, que está documentado em PDF na pasta skill Dash (cores, fontes, exemplos visuais).
Próximos passos:
Me faça perguntas uma a uma para planejarmos juntos os detalhes antes de criar a skill — filtros, layout, gráficos, comportamentos etc.
Pode começar?
```
Padrão ensinado (receita de criação de skill): (1) dizer o nome/objetivo; (2) definir GATILHO claro (tipo de arquivo + pedido); (3) fixar estrutura de entrada; (4) listar saídas obrigatórias; (5) apontar arquivos de referência na pasta da skill (brand guidelines em PDF); (6) pedir que o Claude FAÇA PERGUNTAS UMA A UMA antes de criar.
Aplicar: usar o padrão "gatilho + entrada + saída + referências + perguntas antes de criar" ao pedir novas skills (ex.: skill "preparar-ligacao" ou "resumo-do-dia"). Risco: dashboard a partir de CSV real de leads coloca dado pessoal em HTML/arquivo; só dados agregados.

### B4. compras_ecossistema.xlsx (dados de exemplo do Case 1)
Planilha de 100 vendas fictícias (VND-0001 a 0100). Colunas: ID Venda, Data da Compra, Produto, Preço (R$), Cupom, Desconto (%), Valor Final (R$), Forma de Pagamento, Parcelamento, Status Pagamento, Nome, E-mail, Estado (UF), Fonte de Aquisição, Canal de Origem, Status do Aluno, NPS. Produtos vistos: Formação Agentic Builder, Formação Agentes N8N, Formação Vibe Builder. Cupons: LANCAMENTO10, INDICACAO20, YOUTUBE15. Status: Aprovado, Reembolsado, Pendente. Dados fictícios (nomes/e-mails gerados), serve só de insumo.
Aplicar: nada. Observação: a extração perdeu a maior parte dos valores repetidos, então o conteúdo é incompleto.

### B5. resumo_reuniao (1).docx e (2).docx (Case 2 Proposta comercial)
Dois resumos de call fictícios da Ikigai (Matheus Castelo): (1) agência de marketing (João): leads sem qualificação, follow-up inconsistente, dados dispersos, foco topo/meio de funil; (2) e-commerce (Ana): atendimento manual no WhatsApp/Instagram, carrinho abandonado, pós-venda sem automação. Estrutura de cada resumo: Resumo (parágrafo) / Detalhes (bullets de dores e discussão) / Próximos passos (analisar, proposta personalizada, MVP, nova reunião, cronograma).
Aplicar: a estrutura Resumo / Detalhes / Próximos passos é um bom molde de nota de reunião do Marcos (já proposta pelo agente comercial-reuniao).

### B6. Prompt para Skill prop.docx (Case 2) - íntegra
```
Preciso que você crie uma Skill, o nome da skill é proposta-comercial.
O que ela faz:
Toda vez que eu jogar um arquivo .docx com o resumo de uma call de vendas e pedir uma proposta, a skill deve ser ativada automaticamente.
Ela vai gerar uma proposta comercial personalizada em PDF, com a identidade visual da Ikigai.
Fluxo da skill:
Ler o .docx com o resumo da call (dores, contexto, empresa, decisores)
Ler o arquivo proposta-generica.pdf da pasta da skill como base de estrutura e conteúdo
Ler o brand-guidelines.pdf da pasta da skill para aplicar a identidade visual
Gerar uma proposta 100% personalizada para o cliente, adaptando linguagem, dores, escopo e resultados esperados com base no que foi discutido na call
Entregar a proposta final em PDF, seguindo fielmente as cores, tipografia (Poppins) e estilo visual da Ikigai Booking
Arquivos de referência que estarão na pasta da skill:
proposta-generica.pdf — estrutura e conteúdo base da proposta
brand-guidelines.pdf — identidade visual da Ikigai Booking (cores, fontes, elementos)
resumo_reuniao (1) - exemplo de resumo da call gerada.
Gatilho da skill:
Ativar sempre que o usuário enviar um .docx de resumo de call e pedir proposta, proposta personalizada, gerar proposta ou variações.
Obs: O valor do investimento deve ser um numero e não uma faixa, o retorno pode ser uma faixa (de ganho ou economia)
Pode criar a skill completa com SKILL.md e todos os arquivos necessários? Me faça as perguntas que precisar
```
Estrutura de skill ensinada: pasta da skill com SKILL.md + arquivos de referência (proposta genérica, brand guidelines, exemplo de entrada). Regras de negócio embutidas no prompt (ex.: investimento = número único; retorno = faixa).
Aplicar: modelo para uma skill do Marcos que transforma a nota de uma reunião em RASCUNHO de proposta, sempre entregue para aprovação (nunca enviar). Preço: o playbook do CRM NÃO é fonte de preço; manter a regra "valor vem de tabela oficial da empresa, nunca inventado" (a regra "valor é um número" do curso só vale com preço oficial na pasta da skill).
Risco: dados de empresa/decisores da call são pessoais; a skill não deve gravar a proposta com dados de lead em repositório.

### B7. Mod2_Aula1_O_Que_Iremos (Projeto Prático: apresentação)
Projeto Gestão Financeira: dashboard, multiusuário, processo PRD > Milestones > Desenvolvimento > Deploy; stack Next.js + shadcn + Supabase + Vercel; tema escuro; "Claude Code constrói, você gerencia".
Aplicar: nada de stack. Só a ideia do processo (planejar antes, dividir em milestones). Supabase/Vercel fora do escopo dele.

### B8. Mod2_Aula2_Planejament (PRD)
PRD define funcionalidades, stack, design, regras de negócio, referências visuais, milestones. "Sem PRD o Claude Code não sabe o que construir"; "quanto melhor o PRD, melhor o resultado"; Claude transforma PRD em plan.md com milestones; framework NoCodeStartup (gerador de PRD) [duvidoso: promocional].

### B9. PRD_FinancasPessoais_A.docx
Mesmo PRD descrito em A10 ("Framework NoCodeStartup, PRD Otimizado para Claude Code", Aula 4, Trilha Engenheiro Agentíco IA). Inclui categorias fixas (Alimentação, Transporte, Moradia, Lazer, Saúde, Educação, Salário, Freelance, Outros), RLS por usuário, exportar CSV. Aplicar: só como modelo de PRD.

---

## PARTE C - PDFs

Todos NÃO LIDOS (conteúdo indisponível, ver aviso no topo). O que se sabe só por nome/tamanho/contexto:
- bin/003.pdf, slides "O Poder do Claude Code" (19,8 MB): [lacuna] conteúdo.
- bin/006.pdf (= 007 = 008, confirmado idênticos), Skills (1,8 MB): [lacuna] conteúdo. Esperado por contexto: conceito de skills, estrutura da pasta/SKILL.md, quando usar. Não confirmado.
- bin/011.pdf (= 014, idênticos), brand guideline de exemplo (15 MB): pela descrição das aulas, é o Brand Guidelines Ikigai/Ikigai Booking usado como referência visual nos cases 1 e 2 (cores, fontes Poppins, exemplos). Isto vem do texto dos prompts, não da leitura do PDF. Para o Marcos, serve só como exemplo de "arquivo de referência na pasta da skill".
- bin/013.pdf, proposta-padrão (6,7 KB): provavelmente a "proposta-generica.pdf" citada no prompt de proposta-comercial. Arquivo minúsculo (6,7 KB), pode ter só texto simples. [lacuna] conteúdo.
- bin/017.pdf, Claude Code routines (931 KB): [lacuna]. É o material que explicaria como configurar e os limites das routines; reler com `pdftotext` instalado ou outro leitor.

---

## Resumo do grupo (até 15 bullets)
1. Receita de criação de skill do curso: nome, gatilho (tipo de arquivo + pedido), formato de entrada, saídas obrigatórias, arquivos de referência na pasta da skill, e pedir ao Claude "perguntas uma a uma" antes de criar.
2. Skill = pasta com SKILL.md + arquivos de apoio (proposta genérica, brand guidelines, exemplo de entrada); ativação automática pelo gatilho descrito.
3. Regras de negócio entram no prompt da skill (ex.: investimento número único, retorno em faixa).
4. Sub agente de exemplo: revisor somente leitura, saída em 3 blocos (Aprovado / Atenção / Bloqueado), proibido modificar arquivos. Casa com os agentes do Comercial.
5. Routine = prompt agendado (horário + fontes + tópicos + formato de saída + regras). O exemplo roda às 7h e só exibe no chat.
6. Regra de segurança da routine do curso: "não salvar arquivos, não commitar, não abrir PRs", boa base para routines read-only.
7. "Fail gracefully": se uma fonte falhar, continuar com as demais e informar.
8. Preferências ("explique simples, em português, boas práticas") podem ser salvas na memória do Claude Code com o prompt.
9. Planejar antes de construir: PRD de 6 seções > plan.md com milestones > execução; CLAUDE.md do projeto.
10. Git: init/add/commit/push/pull/branch/merge; branch para experimentar sem quebrar a versão estável; GitHub como backup.
11. Instalação: instalador nativo (`claude.ai/install`), requer plano Pro/Max/Team/Enterprise; npm é o caminho antigo [duvidoso].
12. Diretórios de skills prontas existem (anthropics/skills é o oficial; skills.sh e skillsmp são de terceiros, risco).
13. O projeto prático do curso (Finanças, Next.js/Supabase/Vercel) não se aplica ao Marcos.
14. Há forte caráter promocional da NoCodeStartup / Formação Agentic Builder (gerador de PRD, design system do curso) [duvidoso].
15. Conteúdo dos PDFs, incluindo o de routines, não foi obtido; o núcleo técnico de routines e skills do curso ficou só nos prompts de exemplo.

## Artefatos reutilizáveis
- Prompt "criar skill" (B3/B6): adaptar para skills do Marcos (ex.: nota de reunião para rascunho de proposta, resumo do dia).
- Molde de prompt de routine (A8): horário, fontes (ferramentas do CRM read-only), tópicos, formato de saída, regras de "só exibir no chat / não gravar / não enviar".
- Prompt do sub agente revisor (A1) com saída Aprovado/Atenção/Bloqueado, adaptável a um revisor de LGPD e de envio ao cliente.
- Esqueleto de PRD de 6 seções (A10) para especificar skills/agentes novos.
- Estrutura de resumo de reunião: Resumo / Detalhes / Próximos passos (B5).
- Prompt de preferências na memória (A5, prompt 1).

## Lacunas
- PDFs 003, 006, 011, 013, 017 não lidos (limite de leitura de mídia e `pdftoppm` ausente). Prioridade: 017 (routines) e 006 (skills), que são o foco. Sugestão: instalar poppler (`brew install poppler`) ou pedir a outro agente/o dono para extrair o texto.
- Nenhum arquivo `SKILL.md` real nem arquivo de agente (`.claude/agents/*.md` com frontmatter) aparece nos textos; a estrutura exata de ambos não é mostrada.
- Vídeos das aulas não incluídos: faltam explicações sobre quando usar skill x sub agente x routine, limites de routines (nuvem x local, plano necessário) e comandos como `/agents`.
- Aulas sem descrição (sem texto) não aparecem: ex.: conceitos essenciais Parte I, hooks, MCP, etc., se existirem no curso.
- Planilha xlsx extraída de forma incompleta.

---

## ATUALIZAÇÃO (PDFs lidos via texto convertido em txt/*.pdf.txt)
Esta seção SUBSTITUI a "PARTE C" e o aviso de cobertura acima. Os PDFs são slides: a extração de texto traz títulos e legendas; muito do conteúdo (diagramas, prints, código de SKILL.md/agente) está em imagem e NÃO veio. Onde o texto não mostra, digo "não aparece no texto".

### C1. 017.pdf - "Routines no Claude Code" (módulo Automação, 9 páginas)
Texto da extração está quebrado em letras soltas, mas legível. O que ensina:
- Definição: rotina = tarefa salva que roda sozinha. Define-se uma vez: o que fazer, quando, onde entregar. Executa na INFRAESTRUTURA DA ANTHROPIC (nuvem), sem precisar do computador ligado.
- Componentes: (1) Prompt = instrução completa em linguagem natural; (2) Repositório = um ou mais repos do GitHub, o Claude clona, edita, faz commit e abre PR automaticamente; (3) Conectores = Slack, Notion, Gmail, Google Drive, Linear, qualquer MCP conectado; (4) Gatilho.
- 3 tipos de gatilho (combináveis na mesma routine): Schedule (horário fixo: diário, semanal, de hora em hora); API (HTTP POST, integra com sistema externo); GitHub Event (PR aberto, release, merge, label).
- Por que é poderoso: roda com laptop fechado (24/7); SEM prompts de permissão durante o run (100% autônomo, "nenhum prompt de permissão"); acessa e ESCREVE nas ferramentas via MCP; commits/PRs saem com sua identidade GitHub; "prompt é o código" (sem scripts/webhooks).
- Tabela comparativa (página 4):
  | | Routines | Desktop Tasks | /loop |
  | Roda em | Nuvem Anthropic | Sua máquina | Sua máquina |
  | Precisa PC ligado | Não | Sim | Sim |
  | Sessão aberta | Não | Não | Sim |
  | Sobrevive a restart | Sim | Sim | Não |
  | Arquivos locais | Não (clone) | Sim | Sim |
  | Permissões | Nenhuma (autônomo) | Configurável | Herda da sessão |
  | Intervalo mínimo | 1 hora | 1 minuto | 1 minuto |
- Cases do slide (todos escrevem em Slack/e-mail/Notion): relatório semanal de vendas (seg 8h, Google Sheets > Slack); deals esquecidos no CRM (diário, 9h em dias úteis, deals sem atividade >7 dias, DM ao dono no Slack); briefing de conteúdo (Notion); status report RAG para liderança (qui 17h, e-mail); boas-vindas a novos funcionários; alerta de contratos vencendo em 30 dias.
- Como criar (passo a passo, página 6): 1) abrir formulário: browser claude.ai/code/routines > Nova routine > Remote; ou terminal com `/schedule` (exemplo no slide: `/schedule daily briefing at 7am`); 2) escrever o prompt, "autocontido e explícito, sem contexto extra, sem aprovação humana durante o run"; estrutura base: QUANDO + ONDE BUSCAR + O QUE FAZER + ONDE ENTREGAR; 3) conectar repositório GitHub (obrigatório para routines em nuvem; o Claude clona, salva arquivos e abre PRs; pode criar repo dedicado, "só pra isso"); instalar o app em github.com/apps/claude; 4) gatilho (schedule/cron, API, GitHub event); 5) REVISAR OS CONECTORES: todos os MCP da conta aparecem por padrão, remover os desnecessários (menor privilégio); 6) Criar e testar com "Run now"; cada run vira uma sessão acompanhável em tempo real.
- Anatomia do prompt (página 7), exemplo "novidades-ia-diario": QUANDO (todo dia 7h) / ONDE BUSCAR (HN, TechCrunch) / O QUE FAZER (3-5 notícias, traduzir, resumo 2-3 linhas) / ONDE ENTREGAR (gerar arquivo novidades-YYYY-MM-DD.html, commit em branch claude/novidades-YYYY-MM-DD e abrir PR) / REGRAS (fail gracefully, tudo em PT-BR). Atenção: NESTE slide o destino é arquivo+PR, diferente do prompt da aula A8 (só chat); [duvidoso] qual vale, os dois aparecem.
- Limites (página 8): runs por dia: Pro 5; Max 15; Team 25; Enterprise 25. Recursos por run: 4 vCPUs, 16 GB RAM, 30 GB disco. Intervalo mínimo 1 hora. Tokens: cada run consome da cota normal da assinatura. ATENÇÃO do slide: o limite diário é COMPARTILHADO entre todas as routines da conta; começar com routines pequenas e focadas. [duvidoso] valores de limites podem mudar; conferir na doc oficial.
- Recap: Routines = Claude no piloto automático; prompt + repositório + gatilho.

Como aplicar ao caso do Marcos:
- Routine em nuvem NÃO serve para leads: exige repo GitHub, roda sem permissões e sem aprovação, e dados de lead passariam pela nuvem/repo (LGPD). Para o CRM, preferir `/loop` ou rotina local (Desktop Tasks / maestri-routines) rodando na máquina dele, só leitura, saída no chat.
- Se usar routine em nuvem, só para conteúdo SEM dado pessoal (ex.: resumo de novidades de IA, lembrete de revisar o cérebro). Antes de criar, remover do roteador TODOS os conectores (Slack, Gmail, CRM `comercial`, Clint) que não sejam estritamente necessários.
- Prompt-modelo a adaptar (agenda do dia): QUANDO 8h dias úteis / ONDE BUSCAR atividades do dia e sem próximo passo / O QUE FAZER listar e priorizar / ONDE ENTREGAR só no chat / REGRAS não gravar, não enviar, não criar arquivo.

Não aplicar ou risco:
- Autonomia total + MCP com escrita = pode enviar WhatsApp/gravar no CRM sozinha: proibido pela regra de aprovação humana. A routine do exemplo "deals esquecidos > DM ao dono no Slack" envia mensagem sem aprovação; só aceitável se for DM para ele mesmo.
- Commit/PR automático com dados de lead = vazamento em repo; nunca.
- Cota compartilhada: uma routine mal desenhada consome o plano inteiro.

### C2. 006.pdf (= 007 = 008) - "2.2 Skills" (17 páginas)
Texto curto (a maior parte é imagem). O que ensina:
- Skill = arquivo de instruções que ensina o Claude a trabalhar do seu jeito; escreve uma vez, o Claude segue automaticamente ("manual completo para um assistente no primeiro dia").
- Estrutura de uma skill (diagrama): SKILL.md (instruções gerais/prompt: regras, quando usar, exemplos); Arquivos Refs (materiais complementares: PDFs, planilhas, imagens); Scripts (executar código e funções, chamadas de API); Assets (templates, fontes, ícones).
- Para que serve: padronizar e automatizar processos; apoio no desenvolvimento de projetos; compartilhar com a equipe.
- "O agente decide quando ativar a skill (não sobrecarrega o system prompt)": progressive disclosure.
- Exemplos: agente Criador de Conteúdo com skill youtube-roteiro (SKILL.md: como criar títulos e roteiros; refs: lista de canais e PDF sobre copy YouTube; scripts: coletar notícias do X) e youtube-thumbnails (refs: exemplos e PDF de identidade visual); agente Desenvolvedor com skill supabase-backend (SKILL.md: boas práticas SQL e RLS; 34 arquivos de referência; sem scripts) e stripe-pagamentos (só SKILL.md); skill frontend-design (nome, conteúdo em imagem).
- "Quando usar cada ferramenta" (página 8): Skills para automações pontuais e setup rápido x (outra opção, provavelmente Claude Code) para automações integradas e projetos completos; o texto não nomeia a segunda coluna [lacuna].
- "Como instalar: Claude Cowork" (título; conteúdo em imagem).
- Criar do zero em 4 passos: 1 Preparação (exemplo Skill Dash: pasta com brand guidelines e dados), 2 Prompt, 3 Criação, 4 Melhoria contínua (ciclo Planejar > Criar > Testar > Iterar). O texto dos passos 2 e 3 está em imagem, mas os prompts correspondentes estão nos docx (B3 e B6 acima).
- Diretórios de skills prontas (página 17: "Fontes de Skills prontas"): links na aula A7.
- NÃO aparece no texto: conteúdo de um SKILL.md real, nem o frontmatter (name/description), nem pasta exata de instalação.

Como aplicar ao caso do Marcos:
- Já usa o padrão: `registrar-pessoa` = SKILL.md. Para novas skills, usar a estrutura SKILL.md + refs (playbook, tabela de preços oficial) + sem scripts de envio.
- Descrição da skill é o que o agente usa para decidir ativar: escrever gatilhos concretos ("quando o Marcos disser...") como na `registrar-pessoa`.
- Ciclo Planejar > Criar > Testar > Iterar com 3-5 casos reais fictícios antes de usar.

Não aplicar ou risco: scripts em skills de terceiros executam código na máquina dele; skill que lê CRM e arquivo de ref com preço desatualizado gera proposta errada.

### C3. 003.pdf - Slides "O Poder do Claude Code" (191 páginas)
Deck mestre da formação. Texto da extração são títulos; muitas páginas só imagem. Estrutura:
- págs 1-11: abertura, como aprender e tirar dúvidas, exemplos de "Organizações Agênticas" (humanos + agentes).
- 12-74: Módulo 1.1/2.x "Agentic Builder": mercado de IA e agentes (crescimento 30-40% ao ano; "maior que o mercado de SaaS", [duvidoso: afirmação promocional sem fonte nos slides]); conceito de Harness de agentes; pergunta "como orquestrar agentes"; citação de como a Anthropic usa o Claude Code (equipe de marketing de UMA pessoa não técnica automatiza tarefas repetitivas); "treinar agente = treinar novo colaborador que trabalha 24/7"; AI Business OS (contexto, dados, analytics, automações, desenvolvimento); pilares do Agentic Builder (negócio e técnica); formas de ganhar dinheiro (para donos de empresa e para profissionais) [duvidoso/promocional].
- 75-105: Fundamentos técnicos: frontend/backend, ciclo de desenvolvimento, IA/ML/Deep Learning/GenAI, modelos (GPT, Gemini, Claude Opus/Sonnet/Haiku, Grok), tokens de entrada e saída, stack recomendada, APIs, MCP (Model Context Protocol), versionamento (mesmos slides do pptx B1), gerador de PRD.
- 106-171: "Do Zero a Um Claude Code": ecossistema Anthropic; precificação por tokens e "sistema de janela de 5 horas"; como gastar menos tokens (texto em imagem); instalação; MODOS de trabalho (pág 120): fluxo recomendado pelo criador do Claude Code: começar no Plan Mode em projetos novos ou tarefas complexas, ajustar o plano, depois mudar para Auto-accept e deixar executar; no dia a dia o modo Normal basta; atalhos e comandos (em imagem); janela de contexto (6 páginas de imagem); ambientes (terminal, Claude Desktop, IDE); arquivos que guiam tudo: CLAUDE.md (tudo do projeto), plano, controle de versões, documentação.
- Pastas: `.claude/` dentro do projeto guarda o que é específico do repositório e É commitada no git para a equipe; `~/.claude/` na home guarda configurações pessoais, não se commita.
- Hooks (pág 146): gatilhos automáticos: "quando o Claude fizer X, execute Y automaticamente", sem pedir, garantido.
- Skills (págs 148-150): igual ao 006.
- settings.json (págs 151-153): "painel de controle": o que pode, o que está bloqueado, variáveis de ambiente, hooks; sem ele, configurações padrão sem restrições. (Slide diz "setting.json" no título: erro de grafia.)
- Agents e Sub Agents (págs 154-158):
  - O Claude Code é um agente, não assistente; age de forma autônoma e encadeada.
  - Sub-Agent = instância separada do Claude, contexto próprio e isolado, executa uma subtarefa e DEVOLVE APENAS O RESUMO. Benefícios: 1) contexto isolado e limpo; 2) paralelismo; 3) especialização; 4) controle de custos.
  - Sub agentes nativos (conteúdo em imagem).
  - Criar: Forma 1: digitar `/agents` > aba Library > Create new agent > descrever o que quer > o Claude gera o arquivo. Forma 2: criar manualmente um arquivo .md (o slide não mostra o conteúdo/frontmatter; está em imagem). Na aula A1 o prompt do revisor é o exemplo de descrição.
- Agent Teams (págs 159-162): várias instâncias do Claude Code coordenadas; uma sessão líder atribui tarefas e sintetiza; diferença para sub-agents: teammates CONVERSAM ENTRE SI, no sub-agent tudo passa pelo agente principal. Exemplos: investigação de bug com hipóteses paralelas (banco, rede, frontend); feature com 3 membros (backend/API, frontend, testes). Ativação, copiada na íntegra:
  ```
  {
    "env": {
      "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
    }
  }
  ```
  e depois pedir em linguagem natural: "Crie um agent team para revisar a entrega X / 3 revisores: um de segurança, um de performance, um de testes." [duvidoso: recurso experimental; custo de tokens multiplica].
- Segurança (págs 163-165): por padrão o Claude Code tem acesso total à máquina; sem permissões configuradas pode ler qualquer arquivo, executar qualquer comando e enviar dados para qualquer lugar (detalhes em imagem).
- Processo de desenvolvimento (166-171): checklist e "PDF completo com passos" (conteúdo em imagem/PDF separado, não incluído).
- 172-191: repete o PDF 006 (Skills) e acrescenta: Case 1 Dashboard (skill de dash), Case 2 Orçamento automático a partir de uma call, Case 3 Desenvolvimento (títulos; conteúdo nos docx/prompts B3, B6).

Como aplicar ao caso do Marcos:
- Sub agente: contexto isolado e só devolve resumo = bom para varrer conversa de WhatsApp longa sem poluir a sessão principal. Reforça a escolha de agentes de leitura do Comercial. Declarar tools mínimas (já fazem).
- `.claude/` do projeto é commitado: não pôr dado de lead, tokens nem notas pessoais nas skills/agentes; segredos em `.env`.
- settings.json: usar permissões (deny para leitura de `.env`, deny para as ferramentas de escrita/WhatsApp do MCP `comercial`, ask para o resto) e hooks para "garantir" regras (ex.: bloquear `enviar_whatsapp` sem confirmação). Hook = regra determinística, melhor que instrução no prompt para LGPD.
- Plan Mode para mudanças grandes no cérebro; modo normal no dia a dia; evitar Auto-accept em sessões com MCP de escrita.
- Agent Teams: não necessário; sub agentes bastam.

Não aplicar ou risco: Agent Teams experimentais gastam muito token; Auto-accept com CRM conectado; mercado/ganhar dinheiro/AI Business OS = marketing do curso.

### C4. 013.pdf - proposta-padrão (3 páginas, texto integral)
Documento "Proposta de Serviço - Implementação de Agentes de IA para Empresas", Versão 1.0, abril 2025, válida por 30 dias. É a "proposta-generica.pdf" do Case 2. Conteúdo:
- Visão geral (agentes autônomos, redução de custo, sem aumentar equipe); Prazo total 6 a 12 semanas; suporte pós-entrega 90 dias; ROI estimado 3x a 5x o investimento.
- Etapas: 01 Diagnóstico e Planejamento (1-2 sem); 02 Mapeamento de Processos (2-3 sem); 03 Desenvolvimento e Integração (4-6 sem); 04 Entrega e Capacitação (1-2 sem), cada uma com descrição.
- Stack: Claude Code/API/Sonnet; n8n, Make; Supabase, PostgreSQL; GitHub, Docker, AWS/GCP/VPS; REST, Webhooks, Slack, Notion, Google Workspace, WhatsApp Business API.
- Resultados esperados: redução de 60% a 80% de tarefas repetitivas; produtividade até 3x; 24/7; redução de erros >90%; economia mensal R$ 15.000 a R$ 80.000.
- Investimento R$ 25.000; retorno anual R$ 100.000+; payback 3 a 6 meses. Pagamento: à vista R$ 25.000 com desconto de 5% [inconsistente: o valor à vista mostrado não reflete o desconto]; 2x sem juros de R$ 12.500; até 6x de R$ 4.350 por mês (6 x 4.350 = 26.100, sujeito a análise). Escopo maior é orçado após diagnóstico gratuito. Incluso: diagnóstico, desenvolvimento, integrações, testes, treinamento, documentação, 90 dias de suporte. Contato: contato@suaempresa.com.br (placeholder).
- Todos os números (ROI, percentuais, economia) são [duvidoso: sem fonte, genéricos de exemplo].
Como aplicar ao caso do Marcos: só como modelo de ESTRUTURA de proposta (visão geral, etapas, resultados, investimento, condições, incluso, CTA). Os conteúdos do Grupo Participa vêm do playbook e da tabela oficial, nunca deste documento.
Não aplicar ou risco: números de ROI/economia inventados numa proposta real são promessa sem lastro; "valor do investimento deve ser um número" só com preço oficial.

### C5. 011.pdf (= 014) - brand guideline de exemplo
Extração de texto vazia nas 20 páginas processadas: o PDF é só imagem (15 MB). Pelos prompts das aulas é o "brand-guidelines.pdf" da Ikigai Booking (cores, tipografia Poppins, exemplos visuais), usado como arquivo de referência dentro da pasta da skill (Case 1 dashboard e Case 2 proposta: "seguir obrigatoriamente o Brand Guidelines"). Isto é inferência do texto das aulas, não leitura das páginas.
Aplicar: só como exemplo de colocar identidade visual na pasta da skill; irrelevante para o Marcos agora. Risco: marca de terceiro (Ikigai); não reutilizar.

---
## Resumo do grupo - ATUALIZAÇÃO (acrescenta ao anterior)
- Routines rodam na NUVEM da Anthropic, exigem repo GitHub, não pedem permissão e acessam todos os MCP da conta (reduzir conectores). Limites por dia: Pro 5, Max 15, Team 25, Enterprise 25; intervalo mínimo 1 h; cota compartilhada com o uso normal.
- Para uso local frequente: Desktop Tasks (1 min, máquina ligada, permissões configuráveis) e /loop (1 min, sessão aberta, não sobrevive a restart).
- Prompt de routine: QUANDO + ONDE BUSCAR + O QUE FAZER + ONDE ENTREGAR + REGRAS. Criar por claude.ai/code/routines ou `/schedule`; testar com "Run now".
- Sub agente: instância isolada que devolve só o resumo; criar com `/agents` (Library > Create new agent) ou arquivo .md manual (conteúdo não mostrado).
- `.claude/` do projeto vai para o git; `~/.claude/` é pessoal. settings.json controla permissões e hooks; hooks dão garantia determinística.
- Fluxo de modos: Plan Mode > ajustar > Auto-accept; dia a dia, modo Normal.
- Agent Teams (experimental) exigem `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` em settings.json.

## Artefatos reutilizáveis - ATUALIZAÇÃO
- Molde de prompt de routine: QUANDO / ONDE BUSCAR / O QUE FAZER / ONDE ENTREGAR / REGRAS (C1).
- Tabela comparativa Routines x Desktop Tasks x /loop (C1) para decidir onde rodar cada automação.
- Estrutura de skill: SKILL.md + refs + scripts + assets (C2).
- Descrição de sub agente via `/agents` e padrão revisor (A1, C3).
- Esqueleto de proposta (C4), sem os números.

## Lacunas - ATUALIZAÇÃO (substitui a lacuna dos PDFs)
- Os PDFs foram lidos só pelo texto convertido: diagramas, prints e código dentro das imagens (SKILL.md real, arquivo .md de sub agente, atalhos/comandos, janela de contexto, checklist de processo, segurança em detalhe, 011 inteiro) NÃO foram lidos. Se necessário, ver as páginas 120-122, 134-162 e 181-191 do 003 como imagem.
- 003 págs 170-171 referem um "PDF completo" de processo que não está no pacote.
- Não ficou claro o destino de saída do exemplo de routine (chat na aula A8, arquivo+PR no slide C1).
