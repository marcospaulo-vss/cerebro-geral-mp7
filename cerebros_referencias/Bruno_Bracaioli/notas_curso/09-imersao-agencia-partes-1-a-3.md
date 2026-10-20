---
tipo: nota
curso: claude-code-architect
modulo: "Imersão AgêncIA, Partes 1 a 3 (F18 a F28)"
atualizado: 2026-10-20
---

# Imersão AgêncIA: Partes 1 a 3 (F18 a F28)

Voltar: [[cerebros_referencias/Bruno_Bracaioli/notas_curso/00-mapa-das-aulas|00-mapa-das-aulas]] · [[cerebros_referencias/Bruno_Bracaioli/notas_curso/08-imersao-aquecimento-mcp-e-ads|08 Aquecimento]] · [[cerebros_referencias/Bruno_Bracaioli/notas_curso/10-desafio-mvp15|10 Desafio MVP15]] · [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|índice do curso]].

Frameworks ligados: [[cerebros_referencias/Bruno_Bracaioli/frameworks/01-arquitetura-e-fundamentos|01 Arquitetura]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/02-configuracoes-e-settings|02 Configurações]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes|03 Skills]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes|04 Hooks]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp|05 Multi-agents e MCP]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development|06 SDD]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/07-meta-team-agents-trafego|07 Meta Team Agents]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo|08 Sessão]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites|09 Segurança]].

Estado em 2026-10-20: as 11 gravações lidas por relatório. Comandos e configurações são reconstruídos da fala (conferir na documentação atual); nada do zip, do spec, do starter pack ou dos MCPs do curso foi executado ou conectado. Nomes de alunos omitidos.

## Visão da imersão

- **Três dias ao vivo, cada um partido em vários arquivos** (confirmado pelo corte das frases):
  - **Parte 1** = F18 a F22, uma live só. F22 tem fala até cerca de 33 min; o resto é a gravação aberta sem ninguém falando.
  - **Parte 2** = F23 a F25. O autor recomeça o projeto do zero num diretório novo.
  - **Parte 3** = F26 a F28. F28 fecha a imersão.
- **Produto construído:** uma "agência de tráfego que trabalha sozinha", com times de agentes por função (criar, monitorar, analisar, otimizar), multi-cliente, operada por um painel e por um assistente de voz ("Sexta-feira", inspirado no "Ultron" do autor). Cada aluno parte de um **documento de spec** fornecido pelo curso.
- **Stack:** Supabase (banco, com RLS), Upstash (cache, fila, estado), Vercel (front, serverless), Fly.io (VM sempre ligada onde os agentes rodam o Claude Code), Cloudflare (R2, DNS, Turnstile), Resend (e-mail transacional), OpenAI e Gemini (imagem), ElevenLabs e Whisper (voz).
- **Ruído do transcritor:** muitos trechos em loop ou de silêncio, sobretudo em F22, F25, F26, F27 e F28. O conteúdo útil de F25 a F28 é de 25 a 40 minutos por arquivo.
- **O fio técnico:**
  1. Spec em ondas, com testes antes do código.
  2. `notes.md` e spec atualizados antes de cada `/compact`.
  3. Hook de Stop que lembra de atualizar as notas.
  4. `.claude/rules/` por área.
  5. Fazer a tarefa guiada, depois virar skill.
  6. Tudo que gasta nasce pausado, com confirmação.
  7. Front com function calling dispara `claude -p /skill` na VM.
- **O autor desmonta a própria segurança ao vivo:** commit sem `.gitignore`, deny do `.env` removido, hooks de segredo apagados, "sempre permitir". Tudo isso está em **Não adotar**.

---

## Parte 1 (F18 a F22)

### F18: abertura, ambiente e os seis pilares

**O que ensina**
- **Níveis de uso:** chat → app desktop → Claude Code no VS Code ou no terminal (WSL). "Não existe nada que você vai criar e não vai ter que cuidar."
- **Risco de plataforma:** um aluno teve a conta da Meta bloqueada "por excesso de automação" com um MCP feito por programador próprio. Diagnóstico: quem usa a API da Meta precisa ser Tech Provider; APIs "paralelas" (WhatsApp por QR Code e afins) geram bloqueio; o MCP oficial "raramente gera bloqueio"; conectores de relatório só leem.
- **Modelos:** Opus para planejar e refatorar ("não faz sentido usar Opus para responder WhatsApp"); Sonnet para codar; Haiku "não pode decidir nada, só realizar" (ele usa no bot de WhatsApp). Combinação "Opus planeja, Sonnet executa". Ele diz que subagente nasce "por padrão" em Haiku ("se não me engano"): conferir.
- **Anatomia:** `.claude/`, CLAUDE.md (carregado inteiro em toda sessão), `/init`, `settings.json` (permissões, modelo, memória, hooks), skills, hooks (SessionStart, PreToolUse, PostToolUse, Stop), subagentes, `.mcp.json`.
- **Global x projeto:** os dois carregam; em conflito, vale o mais próximo do projeto (global diz Python, projeto diz JavaScript: vale JavaScript). O mesmo para skills, hooks e agentes.
- **Skill nasce de processo feito:** fazer uma vez e pedir "padroniza e cria uma skill". O frontmatter carrega em toda sessão, o corpo sob demanda: "700 skills" é "um tiro no pé".
- **Hook para a regra que não pode falhar:** "só reembolsa abaixo de US$ 50" escrito no CLAUDE.md pode ser furado por prompt injection; um PreToolUse confere o valor e bloqueia. "O hook acontece independentemente da vontade do Claude."
- **Subagente:** pesquisar 10 sites e escolher 1 deixa os outros 9 no contexto ("mistura notícias"); o subagente devolve só o escolhido. "A especialidade está na skill, não no subagente."
- **Seis pilares:** CLAUDE.md, skills, hooks, subagentes, MCP e `.claude` versionado no GitHub.
- **Método:** "a stack certa é a decisão de antes do primeiro commit": Spec-Driven Development + **ADR** (justificar cada escolha de tecnologia) + Docs as Code.

**Para o Marcos**
- **Regra crítica em hook, não em texto:** "nunca enviar WhatsApp em massa", "nunca enviar sem confirmação", "não disparar fora da janela de 24 h sem template", "não gravar dado de lead". Conferir se as escritas do MCP `comercial` (envio, mover etapa, preencher campos) têm trava em PreToolUse no `guard.js`, e não só instrução.
- **Auditar o custo das skills** (do projeto e dos plugins): cortar, fundir, encurtar descriptions.
- Conferir se `~/.claude/CLAUDE.md` contradiz o CLAUDE.md do cérebro ou o de `empresa/`.
- Subagente para ler muita conversa ou muito playbook e devolver só a síntese.

**Não adotar**
- Rodar o VS Code "como administrador" e "pede pro Claude executar" o script `.sh`/`.ps1` do zip do curso: é material de terceiro, só se lê.
- Automação de escrita em conta de anúncio ou WhatsApp sem limite de taxa e sem confirmação.

Fonte: [transcrição F18](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F18_20.md)

### F19: stack, segurança proporcional e o `notes.md` antes do `/compact`

**O que ensina**
- **Papel de cada peça:** cache corta requisições ao banco; Vercel serverless "escala a zero"; Fly.io é VM **sempre ligada** porque carrega a sessão do Claude Code (se desligar, autentica de novo); Upstash guarda o efêmero (cache, fila, estado do agente); Supabase persiste. **Isolamento de agente:** VPS só para a IA.
- **Segurança proporcional ao estágio:** "não adianta tecnologia nível Pentágono para uma ideia que você não sabe se vai virar". Mas a maior parte dos incidentes vem de **vazamento de credencial e falha humana**. Banco sem IP público. DevSecOps e **OWASP Top 10**, inclusive a versão para agentes de IA (prompt injection, cadeia de suprimentos, escalada de permissão).
- **Time com revisor:** projeto de correção automática de bug (erro detectado → agente corrige com testes → outro agente revisa e abre o PR → humano aprova).
- **Quatro times:** criar (sob pedido ou agenda), monitorar (a cada 4 h ou dias), analisar ("diagnóstico e não planilha"), otimizar. "No primeiro momento você ensina ele a fazer, depois ele faz para você."
- **Cada canal da Meta é uma API com permissões próprias** (pixel/CAPI, WhatsApp, Instagram, Messenger); segundo ele, o MCP oficial de anúncios não expõe o WhatsApp.
- **Hands-on:** ambiente virtual Python; `claude` em Plan Mode + ultrathink: "cria um spec-driven development em waves de implementação, baseado no arquivo [spec]; cria junto um `.env.local` para as credenciais". Às perguntas do plano: **template genérico primeiro, personalização depois**. Executar só a Wave 0.
- Alerta dele: alunos autorizavam sem ler porque o spec era conhecido. "Se você ganha algum documento desse da internet e vai autorizando, você pode comprometer seu projeto."
- **Lost in the middle → `notes.md` → spec → `/compact`:** "só o compact não serve". Prompt, com ultrathink: "crie um `notes.md` na raiz com os principais achados, descobertas e decisões da implementação, o status atual e o que achar útil; faremos isso porque em seguida usarei `/compact`; o objetivo é ter um registro confiável e persistente entre as waves, além do spec sempre atualizado". Depois conferir o spec, e só então compactar.

**Para o Marcos**
- **`notes.md` antes do `/compact`** em sessões longas (lote de transcrição, montagem de régua, organização do cérebro), como já fazem os `00_STATUS_*.md`.
- **"Primeiro ensina, depois automatiza"**, junto com "três vezes vira skill".
- **Checklist de canais Meta** antes de prometer atribuição de campanha ao Comercial: conversão vinda do WhatsApp exige API de conversões e permissões próprias.
- **Time de mensageria por função:** criar disparo (com revisão do Marcos antes da Infobip), monitorar entrega e custo (`registro-disparo-api`), analisar resposta no CRM, sugerir ajuste. Monitorar e analisar podem rodar por agenda, só lendo.
- Revisor separado para copy de template (regra Utilidade x Marketing).

**Não adotar**
- "Yes, and use auto mode" e "leia a spec e execute" com spec ou zip de terceiro.
- Secret key de serviço na tela ou no chat; "não é a forma mais segura, mas é segura" com dado de lead.
- VMs sempre ligadas e crons sem limite de gasto; MCP de terceiro no número de envio da empresa.

Fonte: [transcrição F19](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F19_21.md)

### F20: ritual do compact, `/exit` + `/resume`, auto memory e ondas paralelas

**O que ensina**
- **Ritual do compact, passo a passo:**
  1. Ao fim da onda: "atualize o `notes.md` com o que fizemos, insights e status atual; atualize também o spec, **pois vou compactar a conversa**". Dizer "pois vou compactar" faz o Claude salvar o que importa.
  2. Copiar a última resposta do Claude.
  3. `/compact`.
  4. Colar: "analise o `notes.md` e o spec, retome pela wave N; aqui está sua última mensagem: [...]" + ultrathink.
  5. Conferir com `/context` (na demonstração, de 125 mil para 48 mil tokens).
- **`/exit` + `claude` + `/resume`:** MCP recém-instalado não carrega na sessão aberta; sair e retomar a mesma conversa carrega o MCP sem perder o fio. Para ele, retomar é melhor que sessão nova (não remapeia arquivos).
- **MCP do Supabase:** no painel, Connect → MCP, colar o comando fora da sessão (cria o `.mcp.json`); na sessão, `/mcp` oferece "Use this MCP server" ou "Use this and all future MCP servers".
- **`claude -p` (não interativo):** executa sem perguntar; previsto para cron com uma skill de criação. Segundo ele, passa a ser cobrado como API (conferir).
- **Critério do ultrathink:** se você sabe o arquivo e o que fazer, não use; se o Claude precisa procurar ou decidir o caminho, use.
- **Settings do projeto:** pediu ao Claude "crie um `.claude/settings.json` com as melhores práticas" e acrescentou à mão, fora de `permissions`, `autoMemoryEnabled: true` (memória por projeto) e `autoDreamEnabled: true` (experimental: consolida o que aprendeu com o projeto parado). Em `env`, a variável experimental de agent teams; o nome tem de ser exato ou não ativa.
- **CLAUDE.md só com o permanente:** pediu a regra "sempre atualizar o `notes.md`" e tirou a spec dela, porque "nem sempre vai ter spec; nem tudo se bota no CLAUDE.md".
- **Ondas em paralelo:** "identifique quais waves podem ser feitas em paralelo; use worktree; você pode criar agentes para essas implementações" + ultrathink + Plan Mode. **"Os agentes não decidem nada, quem decide é o manager"**: o principal revisa e faz o merge. A primeira opção que o Claude oferece costuma ser a recomendada.
- Crítica ao n8n como "atravessador" em escala (ponto único de falha, latência).

**Para o Marcos**
- **Ritual completo** (notas → copiar última resposta → `/compact` → colar) em réguas, campanhas no ActiveCampaign e análise de funil, com o `notes.md` na pasta do tema.
- **`/exit` + `/resume`** depois de conectar ou reautenticar CRM, Slack, ClickUp ou ActiveCampaign.
- Ultrathink em "qual régua montar" ou "por que caiu a conversão"; não em "atualiza a planilha".
- Confirmar se `autoMemoryEnabled` está ligado no projeto; `autoDreamEnabled` só fora do cérebro principal.
- `claude -p` + cron + skill para resumo diário de funil ou de disparos, só leitura, depois de conferir o custo.

**Não adotar**
- **"Use this and all future MCP servers":** aprova qualquer MCP que apareça num `.mcp.json`, inclusive de repositório de curso. Aprovar um por um.
- Colar chaves no `.env.local` e pedir ao Claude para preencher ou ler.
- `git add .` sem olhar o `git status` (o cérebro tem logs soltos que não devem subir).
- Trocar o settings do cérebro (deny/ask, `guard.js`, `dado-nao-instrucao.js`) por um gerado "com as melhores práticas" sem revisão.
- `claude -p` em cron com MCP que escreve no CRM ou envia mensagem; migração de banco pelo MCP com dado real.

Fonte: [transcrição F20](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F20_22.md)

### F21: falha dos worktrees, `/rewind`, sessão limpa e a primeira campanha

**O que ensina**
- **MCP oficial da Meta pelo claude.ai:** Customize → Connectors → Add custom connector. No OAuth, "é muito importante que você escolha somente as [páginas e contas] que quer conectar, porque na hora de puxar ele vai puxar tudo".
- **O paralelo falhou:** os agentes rodaram no mesmo diretório e "competiam". Causa: projeto num HD externo, enquanto o worktree é criado no disco do usuário. Prevenção dele: cada worktree ligado a uma branch.
- **Protocolo de recuperação:**
  1. `/rewind` até o ponto anterior → "Restore code and conversation". Atenção: o rewind apagou chaves do `.env.local` (arquivo fora do git); ele recuperou com Ctrl+Z no editor.
  2. `/exit`, `claude`, `/resume`.
  3. Na sessão limpa: "verifique o status atual do projeto, onde estamos e o que falta fazer" + ultrathink. A sessão antiga "foi catastrofista"; a nova "sabe o status mais próximo da realidade".
  4. **Higiene de commits:** commitar só o que está pronto e sincronizar local com remoto.
  5. "Gerar testes locais para identificar bugs e testar usando localhost."
  6. "Crie um sub-spec de implementação do que falta" + Plan Mode, mirando um MVP viável.
- **Padrão bucket → URL pública → API:** a API da Meta exige URL pública; mandar a imagem direto vira Base64 e estoura o limite.
- **"Faz uma vez, funcionou, vira skill":** "eu peço para ele converter todos os aprendizados em uma skill" (criativos, tipo de campanha, qualquer fluxo repetido). Auto memory ajuda, "mas não é tão objetivo; até ele aprender o padrão você vai gastar muito dinheiro".
- **Precificação com o Claude:** "meu produto é X; analise o mercado, o preço médio, compare com o meu, diga se tenho diferencial". "O preço faz parte do posicionamento."
- Remotion para vídeo animado por código, sem custo de API.

**Números (duvidoso):** faturamento de alunos, quantidade de certificados no mundo, vagas do bônus, "sem risco de bloqueio".

**Para o Marcos**
- **Protocolo de recuperação** para edição grande no cérebro ou em skills, conferindo antes do `/rewind` se há arquivo fora do git que seria perdido.
- **Gatilho de skill "quando o resultado foi aprovado"**, somado ao "três vezes": régua de evento, registro de disparo, arte da mensageria, campanha no ActiveCampaign.
- **Escopo mínimo no OAuth** de cada conector (Meta, Google, Slack, ClickUp, Gmail): revisar os atuais.
- Sessão nova para auditar uma análise de funil que ficou confusa.
- Pesquisa de concorrentes para comparar a oferta de holding, conferindo fontes e sem inventar preço.

**Não adotar**
- "Always allow" nas tools de um MCP que gasta ou envia.
- **Mirar os EUA para contornar a exigência de anunciante no Brasil.**
- Paralelo com worktree sem verificar o isolamento; no cérebro, preferir sequencial ou subagentes só de leitura.
- Dicas tributárias ditas na live (tratar com contador).
- Agente em grupo de WhatsApp com API paga, sem teto de gasto.

Fonte: [transcrição F21](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F21_23.md)

### F22: fecho da Parte 1

Conteúdo real até cerca de 33 minutos: de 09:48 a 12:19 só "Obrigado" repetido (pausa) e de 33:27 ao fim só "Tchau" (gravação aberta sem fala).

**O que ensina**
- **Exigência de anunciante no Brasil:** a API ainda não tinha o campo. Contornos dele: criar a campanha como EUA e pausada para trocar à mão, ou criar à mão uma **campanha-modelo** completa e pedir ao Claude "duplique a campanha X" e "agora configure", virando skill.
- **Um passo isolado por vez:** "vou pedir para ele somente criar campanha da Meta; se der certo eu crio um padrão; se não, ajusto".
- Campanha criada; ativação é passo separado. Criativo genérico na primeira tentativa: "esse é o começo, depois a gente lapida".
- **Fallback entre geradores de imagem:** GPT e Gemini têm políticas de conteúdo diferentes (um barra o que o outro aceita); usar um como reserva do outro.
- Prompt de skill: "quero que você crie uma skill usando o padrão que identificamos aqui até agora", com ultrathink e Plan Mode, para o Claude perguntar o nome e os detalhes.
- Ondas do spec podem avançar sem as chaves de API, que entram depois.
- Memória de agentes do Claude Code existe, "você tem que habilitar, e a questão é depois gerenciar isso" (comparada a frameworks de agente de terceiros).

**Para o Marcos**
- **Modelo manual + duplicação** para campos que a API não cobre (ActiveCampaign, Infobip): manter um modelo bem preenchido e pedir para duplicar e ajustar.
- **Fallback de gerador** na `arte-mensageria` para quando a geração for barrada por política.
- "Crie uma skill com o padrão que identificamos" na mesma sessão em que o disparo ou o e-mail saiu certo, revisando antes de gravar em `.claude/skills/`.

**Não adotar**
- "Yes, don't ask me again" e "full all" para liberar permissões em bloco.
- Campanha configurada para outro país.
- Ferramentas de memória de terceiros guardando histórico de trabalho (risco de dado de lead sair do CRM).

Fonte: [transcrição F22](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F22_24.md)

---

## Parte 2 (F23 a F25)

### F23: recomeço limpo, vazamento de `.env`, spec just-in-time e `.claude/rules`

**O que ensina**
- **Onde fica o projeto:** no WSL, em `~/Projects/<nome>`, nunca no disco C nem em HD externo (lentidão e worktree quebrado).
- **Credenciais:** token da Cloudflare (Pages, Workers, DNS, R2...), Turnstile anti-bot (chave do front e do back), Resend (exige domínio verificado), Supabase (chave secreta e `DATABASE_URL` direta, que era o erro da véspera), senha forte gerada por comando no terminal. Banco novo por projeto "para não bagunçar a cabeça do Claude".
- **O vazamento:** baixou o spec, `git init`, `git add`, commit e push **sem `.gitignore`**: o `.env` foi para o GitHub. "É por isso que as grandes empresas são hackeadas: quase sempre é vazamento de credencial." Ele apagou o repositório, mas **não fala em revogar as chaves**.
- **Refazendo:** repositório privado; **`.gitignore` antes do primeiro commit** (`.env`, `.env*`, `.env.local`, `node_modules`, `venv`); conferiu o `.gitignore` do starter pack: "estranho, ele não colocou os arquivos de env; ainda bem que eu li".
- **Docker:** fim do "na minha máquina funciona"; container vira imagem igual à de produção. Um aluno contou que o Claude, com tudo liberado no settings, abriu o Docker sozinho, subiu o banco local, testou e migrou pelo MCP.
- **Spec em ondas com DAG:** "analise o documento e crie um spec-driven development em waves de implementação, identificando quais podem ser em paralelo e quais em ordem" (Plan Mode, ultrathink). Entregáveis: roadmap, **ADRs**, `docs/spec/`, **DAG de dependências**.
- **Just-in-time:** o caminho recomendado foi escrever a spec de implementação de uma onda por vez, no mesmo ciclo da implementação. "Plan mode serve para isso: discutir antes de implementar; depois de feito, resolver é mais BO."
- **Testes antes do código, como regra do CLAUDE.md:** "antes de implementar features, sempre defina e crie os testes que a implementação deve passar". O Claude devolveu teste de aceite primeiro e **Definition of Done executável**.
- **CLAUDE.md com seções fixas:** o que é o repositório, arquitetura, stack, comandos, convenções não óbvias, skills, hooks e **"o que não fazer"** (ex.: não dar `git push --force` na main; não adicionar dependência sem rodar o check), que cresce com o que deu errado.
- **`.claude/rules/`:** regras por área que **carregam sob demanda** (ao editar a API carrega a regra de API, não a de banco). "Forma de economizar espaço no CLAUDE.md."
- Limite do MCP oficial da Meta: só algumas contas da BM aparecem e não há eventos de conversão.

**Para o Marcos**
- **`.claude/rules/` por área:** mensageria (janela de 24 h, Utilidade x Marketing, revisão antes da Infobip), CRM (confirmar antes de escrever, LGPD), ActiveCampaign. Saem de skills e memória espalhadas.
- **"O que não fazer" que cresce com o erro**, no CLAUDE.md ou em `comercial/aprendizados.md`: "não enviar template Marketing achando que é Utilidade", "não subir disparo sem link de imagem aprovado".
- **Critério de pronto antes de fazer:** antes de uma régua ou campanha, escrever o que precisa ser verdade (template aprovado como Utilidade, link testado, lista sem duplicado, custo estimado na planilha, horário de Brasília conferido). Cabe na `registro-disparo-api` ou numa skill de checklist.
- **Just-in-time** numa régua de evento com `arquiteto-claude-spec`: onda 1 convites, onda 2 lembretes, onda 3 replay, com um ADR curto ao escolher canal ou número.
- **Funil por etapa** do CRM (`comercial_resumo_funil`, `comercial_desempenho`) e do disparo (enviados → entregues → lidos → clique → resposta).

**Não adotar**
- **Tirar o deny de leitura do `.env`** "para ganhar tempo" (ele mesmo diz que não é boa prática).
- Liberar tudo e achar ótimo que o Claude subiu Docker e migrou banco sozinho.
- **Correção incompleta de vazamento:** chave vazada se revoga e troca primeiro. Vale para Infobip, ActiveCampaign e CRM.
- Tokens com "editar em quase tudo" e "acesso completo"; MCP de Obsidian que mistura regras da empresa com notas pessoais num RAG de terceiro.

Fonte: [transcrição F23](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F23_25.md)

### F24: hook de Stop de continuidade e a regra de quando compactar

**O que ensina**
- **Fechamento de onda:** gate verde → commit → "antes de seguir para a onda 1, vamos registrar com calma o que foi feito e o status atual" → `notes.md` → `/compact`.
- **O compact não salva sozinho no notes;** para gravar sempre, crie um hook.
- **Hook de Stop de continuidade.** Prompt, em sessão nova com Plan Mode: "crie um hook PostToolUse ou Stop que lembre o Claude de verificar se precisa atualizar o `notes.md` e/ou a spec de implementação após finalizar", atualizando o `settings.json`. "Verificar se precisa", porque um "oi" não pede atualização. Decisões aceitas:
  - **Bloqueante:** no Stop, retorna `decision: block` com um `reason`, o que dá ao Claude mais um turno para conferir antes de encerrar.
  - **Só com mudança real:** checa o `git status` e só age se houver arquivo alterado que não seja o próprio notes.
  - **Loop guard:** não bloqueia de novo na segunda rodada.
  - Fica silencioso quando não há pendência (funcionou ao vivo).
- **Regra de contexto que ele atribui à Anthropic:** terminou uma tarefa, `/compact` ou sessão nova (`/exit` ou `/clear`); se a tarefa ainda é longa, `notes.md` antes e então compact. "Quando chega em 200 mil eu já faço compact"; perto de 130 mil e perto do fim, mantém.
- **Pergunta sem Plan Mode, decisão com Plan Mode.** "O que é a onda 2, já temos spec, pode ser paralela?" só com ultrathink. Resposta: está no **caminho crítico** (0 → 1 → 2 → 3 → 8), então sequencial.
- **MCP do Google Ads ao vivo:** o Claude leu junto uma **skill de domínio** que manda não duplicar sem OK, e perguntou antes. Sequência que seguiu sozinho: raspar o site → termos → planejador de palavras-chave → títulos e descrições → extensões → campanha **inteira em pausa**. Esqueceu UTM.
- Funil de eventos da Meta pedido "como Artifact".
- **WhatsApp oficial:** aviso operacional como Utilidade (mais barato), divulgação como Marketing. "Por que não usa utilidade? Porque a Meta não é burra": aprovar marketing como utilidade gera punição e **reclassificação retroativa**. Olho na qualidade do número e no tier antes de lotes grandes. No lote dele, falharam números com DDI diferente de 55.

**Para o Marcos**
- **`notes.md` antes de compactar** na nota do tema (ex.: a do evento em `mensageria/`), respeitando "cada fato num lugar só".
- **Regra de contexto simples:** terminou (disparo registrado), `/clear`; passou de ~200 mil tokens no meio de algo, notas e depois compact.
- **Skill `whatsapp-template-utility`:** acrescentar a reclassificação retroativa, a qualidade do número e o tier antes de lotes grandes, e a conferência de DDI na lista.
- **Hook de Stop adaptado** (com `arquiteto-claude-hooks`): se o `git status` mostrar mudança em `mensageria/` ou `comercial/`, lembrar de conferir a nota do tema ou `comercial/aprendizados.md`. Filtro por pasta, loop guard, teste antes de ligar.
- Funil como página visual só com números agregados.
- Conferir se as skills do ActiveCampaign e da Infobip dizem "criar como rascunho ou agendado, nunca enviar sem OK".

**Não adotar**
- "Dá para tirar o 'cria pausado' no prompt e deixar tudo automático."
- Hook bloqueante sem loop guard e sem filtro (trava a sessão ou gasta turnos).
- Funil publicado com nome ou telefone de lead; `git push` liberado no meio do fluxo.
- Produto de WhatsApp de terceiro ou ferramenta não oficial.

Fonte: [transcrição F24](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F24_26.md)

### F25: ondas em paralelo, segurança de produção e campanha com imagem no bucket

Muito tempo de espera e trechos longos de transcrição em loop; conteúdo útil de 30 a 35 minutos.

**O que ensina**
- **Ferramenta por canal:** "você tem acesso ao Supabase por MCP; Fly.io e Vercel por comandos de CLI". O humano faz o login das CLIs.
- **Testes:** unitário com mock; o conector real só no aceite ponto a ponto. O aceite que "é um write" (campanha real) foi adiado.
- **Worktree com cuidado:** antes de paralelizar, perguntar "quais ondas podem ir em paralelo sem colidir?". O Claude respondeu que analytics compartilhava superfície com a onda 3, então ficaram só duas. Conflitos de instalação entre worktrees.
- **`/btw`:** "o que falta para testar localmente?" sem atrapalhar a sessão principal; ESC volta.
- **Observabilidade e carga:** monitor de erros; gargalos típicos em conexão de banco e cache; **retry com backoff exponencial** ("resolve a maior parte dos erros, não quebra a operação").
- **Segurança de produção (quadro):** só um serviço exposto à internet; microsserviços internos de responsabilidade única (um recebe retornos de WhatsApp, outro dispara, outro faz análise); banco só por túnel SSH; segredos num Secret Manager, "nunca em arquivo"; réplicas de leitura; sanitização de input, contador contra força bruta, CAPTCHA, circuit breaker; honeypot (arquivo falso tipo `.env` que, se acessado, dispara isolamento). OWASP Top 10 e pedido ao Claude para auditar o sistema contra a lista mais recente. "Uma medida de segurança nunca sozinha é boa; várias em camadas é boa."
- Um aluno pondera que é demais para MVP; ele concorda ("primeiro valida a ideia, depois compliance") e sugere um agente "OWASP Check" acionado por hook ou workflow a cada etapa.
- **"Cada cliente é uma skill":** template em que se trocam credenciais e a skill do cliente.
- Campanha Meta com imagem enviada a um bucket e URL passada ao MCP de anúncios: tudo criado pausado.
- "Demora bastante, porém é numa tacada só; evita retrabalho" (TDD, lint, segurança).

**Para o Marcos**
- **Retry com backoff exponencial** em scripts de disparo pela Infobip e chamadas ao CRM: esperar 1 s, 2 s, 4 s e registrar a falha, em vez de reenviar em massa (evita duplicado e queda de número).
- **Rascunho/pausado por padrão** escrito nas skills `email-activecampaign` e `registro-disparo-api`.
- **`/btw`** durante tarefas longas.
- **"Mexem nos mesmos registros?"** antes de rodar duas tarefas ou dois `comercial-*` ao mesmo tempo, para não haver duas escritas no mesmo negócio.
- Separar quem recebe retorno do WhatsApp de quem dispara: argumento para conversar com quem mantém o CRM.
- Skill de checagem de segurança ao criar MCP ou script novo (credencial em arquivo, input sanitizado).

**Não adotar**
- Criar campanha real por MCP de terceiro com orçamento; push liberado por "sim" no meio da live.
- Worktree fora do diretório do projeto ou em outro disco.
- **Honeypot `.env` no cérebro** (confundiria hooks e o próprio Claude): é para sistema exposto.
- "Segurança depois do MVP" com dado de lead de holding: LGPD não espera.

Fonte: [transcrição F25](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F25_27.md)

---

## Parte 3 (F26 a F28)

### F26: deploy, o hook de segredos que ele desliga, e CLAUDE.md x hook

**O que ensina**
- `claude --resume` para voltar à sessão anterior; "o que falta para finalizar o MVP" com ultrathink.
- **O Claude recusou ler o `.env.local`:** "os hooks deste projeto bloqueiam, por design; segredos nunca devem tocar o meu contexto". Propôs o padrão correto: **o humano roda o import com `!`** (a saída fica fora do contexto do Claude) ou cola os valores no painel da Vercel.
- **Baseline de hooks do starter pack** (nomes citados): `block-secret` (bloqueia leitura de segredo), `pre-bash-guard` (comandos perigosos), `pre-commit-secrets` (segredo em commit), `post-edit-format` (formata após editar), `stop-notes-reminder` (garante atualização das notas no Stop), mais `deny` de `Read` em arquivos `.env`.
- **CLAUDE.md x hook:** "o CLAUDE.md é aquilo que é enxuto e importante para o Claude saber em todas as sessões". "Sempre atualize as notas ao finalizar" no CLAUDE.md pode ser esquecido em contexto longo; como hook bloqueante, ele reabre uma rodada só para atualizar. "O hook sobrepõe a vontade da IA."
- **Causa raiz certa, solução certa:** o `.env.local` estava na raiz e o front lia de `web/`. O Claude recusou criar env por política e ofereceu fonte única ou cópia. O autor corrigiu: em produção o front lê da Vercel e precisa só de algumas chaves; criou `web/.env.local` à mão só com elas, no `.gitignore`.
- **`/goal`:** a IA testa e ajusta até atingir o objetivo. "Usar com muito cuidado, pode torrar seus tokens; tem que ser algo simples."
- **Commit seletivo:** "commit, push, merge **apenas do que você fez**", porque outra frente mexia em outro lugar.
- Contra tmux e muitas sessões: "uma worktree vai começar a pisar na outra".
- **Runner como espelho:** Claude Code autenticado na VM do Fly.io, "não mexo aqui; qualquer coisa que eu mexer vai dessincronizar".
- **Pasta de materiais de marca** (exemplos de anúncio, logos, fotos, mascote) para gerar imagem e anúncio.
- Supabase gratuito "dorme" e derrubou o app ao vivo.

**Para o Marcos**
- **Registrar como regra explícita: valor de segredo nunca no contexto.** Quando um deploy ou integração travar, a saída é o Marcos rodar o comando com `!` ou colar no painel, nunca abrir o `.env`.
- **Hook de Stop "lembrete de notas"** no lugar da instrução que se perde: ao fim de sessão que mexeu em `comercial/` ou `mensageria/`, conferir `comercial/aprendizados.md` ou a nota do disparo.
- **CLAUDE.md x hook como revisão do cérebro:** todo "sempre faça X" que falha às vezes (registrar disparo na planilha depois da API, conferir a branch `marcos-paulo` antes de `empresa/`) é candidato a hook.
- **`marca/` como pasta de referências** fixas para a `arte-mensageria` (criativos aprovados, logos, fotos).
- **Commit "apenas do que você fez"** quando há outros processos mexendo no repo (o `git status` costuma ter arquivos do processamento de cursos).
- `/goal` só em tarefa pequena e verificável, nunca em envio ou API paga.

**Não adotar**
- **Apagar os `deny` de `.env` e remover `block-secret` e `pre-bash-guard`** "para não perder tempo": é o maior risco da imersão. No cérebro, exporia as chaves do ActiveCampaign, da Infobip e do CRM ao contexto e a logs.
- "Não tem problema ele acessar, só printar": o valor no contexto pode ir para resumo, nota, commit ou subagente.
- Senha de admin criada dentro da conversa.
- "Se você insistir, o Claude consegue de outro jeito": quando ele recusa por política, primeiro entender a política.

Fonte: [transcrição F26](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F26_28.md)

### F27: ler antes de escrever, imagem de referência e a skill de campanha

Transcrição com grandes laços de alucinação (cerca de 14:47 a 42:48, 54:00 a 59:16 e 1:05 a 1:24); conteúdo real de 25 a 30 minutos.

**O que ensina**
- **"À mão primeiro, skill depois":** conduzir no chat, corrigir até ficar bom e só então pedir a skill, "porque eu vou ter ensinado o Claude a forma que eu quero".
- **Ler de ponta a ponta antes de escrever:** para a conta do cliente, o Claude propôs validar acesso, puxar pelo MCP campanhas e páginas atuais "para confirmar a leitura de ponta a ponta antes de qualquer escrita", e só depois clonar o modelo de cliente.
- **Dado inferido não vira escrita:** o classificador do modo automático de permissão **barrou o update** porque o ID da página tinha sido deduzido dos criativos, não confirmado pelo usuário. Só passou depois do "está correto, autorizo". Depois, registrou na memória do projeto que a conta estava ok.
- **Criativo:** só com prompt de texto ficou "uma bosta"; com **imagem de referência** salva em `materiais` ficou "bem melhor".
- **Prompt da skill:** "Agora quero que crie uma skill de criação de campanha de vendas para o cliente X, com todos os aprendizados que tivemos até agora, incluindo a geração de criativos que você usou para gerar as outras duas imagens, incluindo também as especificações para gerar as outras duas imagens com a mesma qualidade. Ultrathink."
- **Skill que depende de arquivo leva o arquivo junto:** "a skill precisa deles no disco para rodar" (na VM).
- **Ordem de uma função nova:** template → spec com ADR e migração → teste que prova a função → persistência no banco → script de funil. "Criação de campanha e análise, os dois pilares." Um run diário cobre todos os clientes.
- **Escopo cirúrgico:** pedido "commit, merge e deploy", o Claude parou e avisou que uma parte estava noutro worktree e que não tinha commitado nada, "aguardando seu OK"; ofereceu dry run.
- Design não se reproduz por spec: "vai gerar algo parecido, mas não igual".
- O Claude sugeriu MCP por token para o runner na nuvem; o autor manteve sessão logada na VM com `claude -p` (caminho frágil, ver [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites|09 Segurança]]).

**Para o Marcos**
- **Copiar o prompt da skill** depois de uma rodada boa de `arte-mensageria`, `email-activecampaign` ou `whatsapp-template-utility`: "com todos os aprendizados que tivemos, incluindo [o passo que deu certo] e as especificações para repetir com a mesma qualidade".
- **Ler antes de escrever:** listar números de envio, templates, listas e campos e conferir antes de qualquer envio ou gravação.
- **Dado inferido não vira escrita:** se o Claude deduzir número de envio, lista ou negócio, a confirmação tem de ser explícita. Vale para o `guard.js` ou para as instruções dos `comercial-*`.
- Referências aprovadas da arte dentro da pasta da skill, com o que fez a imagem boa.
- Um resumo diário único (negócios sem próximo passo, atividades atrasadas, resultado do disparo da véspera), só leitura, rodando na máquina dele.

**Não adotar**
- Clicar "Yes / Auto Mode" em série e dizer "autorizo" sem ler.
- Sessão logada da assinatura numa VM como base de produção; MCP de terceiro autenticado numa VM com dado de cliente.
- Fixtures de teste com números reais da conta (dado real no repositório).
- Merge e deploy para main por prompt curto.

Fonte: [transcrição F27](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F27_29.md)

### F28: voz → function calling → VM → `claude -p /skill`, e o fechamento

Transcrição com laços longos (cerca de 08:15 a 18:18, 24:54 a 39:48, 57:22 ao fim); conteúdo útil de uns 30 minutos.

**O que ensina**
- **A cadeia, "não é nada mágico, é tudo tecnologia, passo a passo"** (reconstrução do que ele descreve):

```text
Voz (navegador) -> STT -> LLM do front com tools
  -> function calling "criar_campanha(cliente*, informações)"
     -> requisição -> runner na VM (Fly.io), fila de jobs com status no banco
        -> claude -p "/skill-campanha-cliente-X"
           -> Claude Code + MCP oficial da Meta -> campanha criada PAUSADA
              -> status volta ao painel
LLM do front -> texto "falável" -> TTS -> avatar
```
- **Prompt da função:** "crie uma function calling para a IA do front-end poder disparar a criação de campanha quando eu pedir para ela criar uma campanha de vendas para o cliente X. A function deve ter o parâmetro obrigatório de nome do cliente e informações para disparar os agentes na máquina virtual. Ultrathink, plan mode." Antes, mandou o Claude **não** disparar o job de teste.
- **A descrição diz quando ativar:** "quando o usuário pedir para criar a campanha de vendas para o cliente X, ative a function Y".
- **Separação de poder:** o assistente do front não lê dado de campanha; só enfileira ações para o runner. A análise é outra skill e outra fila. Ao ser perguntado por voz, ele mesmo respondeu que não tinha essa ferramenta.
- **Confirmação no diálogo:** o assistente resume (cliente, tipo, Meta, status pausado, orçamento) e pergunta "posso confirmar a criação? É só me dar o sinal"; depois "nascerá pausada, você ativa quando quiser". O reconhecimento de voz falhou e ele repetiu a confirmação mais de dez vezes.
- **Roteiro por cliente novo:** sessão local → pedir → "a IA vai perguntar, vai errar, você vai ajustar" → "crie uma skill" → deploy da skill na VM → function no front para ativar por voz. "O Ultron é só uma interface, ele só ativa o que acontece no back-end."
- **Texto para fala:** o TTS lê o texto bruto ("a IA não sabe o que está falando"); ajustar o prompt que gera o texto falado para evitar travessões e símbolos.
- Subiu direto para produção porque o captcha impediu o teste local. "Nunca vai ficar bom de primeira, você tem que lapidar."

**Para o Marcos**
- **"Resumo + posso confirmar? + nasce pausado"** para Infobip e ActiveCampaign: lista, template, quantidade, custo estimado e horário; criado como rascunho ou agendamento desligado; ativa só com o sim. É o formato que o MCP `comercial` já exige no WhatsApp.
- **Quem conversa não escreve:** confirma o desenho dos `comercial-*` (só leem ou preparam); a escrita é uma skill específica com gatilho claro.
- **Gatilho explícito nas descriptions** de `registro-disparo-api`, `email-activecampaign` e `arte-mensageria` ("quando o Marcos pedir X, use esta skill").
- Áudio para WhatsApp com TTS (lembrete, convite de live): texto próprio para fala, sem emoji, travessão, link nem abreviação.
- Roteiro de cinco passos adaptado: primeiro disparo do evento à mão, ajuste, skill ou checklist, só depois automatizar.

**Não adotar**
- Runner headless na nuvem com poder de criar campanha ou disparar mensagem.
- **Confirmação de envio por voz** com reconhecimento falho: para envio real, confirmação escrita.
- Testar direto em produção (com CRM ou Infobip, produção é o cliente real recebendo).
- Orçamento entendido pela voz; nome e imagem de personagem com marca registrada num produto.

Fonte: [transcrição F28](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F28_30.md)

---

## Resumo para aplicar

| Técnica | Gravação | Onde aplicar no cérebro |
|---|---|---|
| Regra crítica em hook (teto, envio em massa, janela de 24 h) | F18, F26 | `guard.js` e escritas do MCP `comercial` |
| `notes.md` + spec antes do `/compact`; copiar e colar a última resposta | F19, F20, F24 | sessões longas; `00_STATUS_*`; nota do evento |
| Compactar ao fim da tarefa ou perto de 200 mil tokens | F24 | todas as sessões |
| Hook de Stop bloqueante, com filtro por `git status` e loop guard | F24, F26 | lembrete de `aprendizados.md` e nota do tema |
| `.claude/rules/` por área e "o que não fazer" no CLAUDE.md | F23 | mensageria, CRM, ActiveCampaign |
| Testes ou critério de pronto antes de fazer | F23, F25 | checklist de disparo |
| `/rewind` + sessão limpa + commit só do que está pronto | F21 | edições grandes no cérebro |
| Feito à mão, aprovado → "crie uma skill com todos os aprendizados" | F21, F22, F27, F28 | skills de mensageria |
| Ler antes de escrever; dado inferido não vira escrita | F27 | `comercial-*`, Infobip, ActiveCampaign |
| Resumo + confirmação + nasce pausado | F24, F28 | Infobip, ActiveCampaign |
| Segredo nunca no contexto: `!` ou painel | F26 | qualquer integração que travar |
| Retry com backoff exponencial | F25 | scripts de disparo |
