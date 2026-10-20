---
tipo: nota
curso: claude-code-architect
modulo: "Gravações de calls e lives (F01 a F05)"
atualizado: 2026-10-20
---

# Lives (F01 a F05)

Voltar: [[cerebros_referencias/Bruno_Bracaioli/notas_curso/00-mapa-das-aulas|00-mapa-das-aulas]] · [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|índice do curso]]. Seguem a esta nota: [[cerebros_referencias/Bruno_Bracaioli/notas_curso/08-imersao-aquecimento-mcp-e-ads|08 Aquecimento da Imersão]], [[cerebros_referencias/Bruno_Bracaioli/notas_curso/09-imersao-agencia-partes-1-a-3|09 Imersão Partes 1 a 3]] e [[cerebros_referencias/Bruno_Bracaioli/notas_curso/10-desafio-mvp15|10 Desafio MVP15]].

Frameworks ligados: [[cerebros_referencias/Bruno_Bracaioli/frameworks/01-arquitetura-e-fundamentos|01 Arquitetura]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/02-configuracoes-e-settings|02 Configurações]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes|03 Skills]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes|04 Hooks]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp|05 Multi-agents e MCP]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo|08 Sessão]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites|09 Segurança]].

Estado em 2026-10-20: as cinco gravações do módulo "02. Gravações de Calls e Lives" foram lidas (F01 a F05). A Imersão AgêncIA (F06 a F28) e o Desafio MVP15 (F29) saíram desta nota e têm notas próprias (08, 09 e 10). Fonte de F03 a F05: relatórios de leitura das transcrições; comandos e configurações abaixo são reconstruídos da fala, nada foi executado.

---

## Live de abertura (F01 + F02)

F01 e F02 são as **duas metades da mesma call de abertura** da turma (título "01. CCA Live Abertura - 090526", cerca de 2h15 no total). F01 corta no meio da frase em 01:07:18 e F02 começa exatamente dali. Não é o "Aulão Claude Code Foundations" (esse é F03-F04).

Cerca de 85% do tempo é conversa pessoal e de mercado (apresentações, carreira, fé, mercado imigrante, sociedade e calote), sem valor técnico. A parte técnica fica em F01 de 54:45 a 1:07:18 e F02 de 0:00 a 9:30 e de 30:47 a 33:20. **Nada é mostrado na tela**: nenhum CLAUDE.md, skill, hook, settings ou comando literal. Os blocos abaixo são fala reconstruída ou estrutura deduzida. Termos corrigidos do Whisper: "Open Cloud" = OpenClaw (agente open source de canais de mensagem), "Cloud Cowork" = Claude Cowork, "Model Contest Protocol" = MCP. Nomes de alunos omitidos.

### F01: Live de abertura, 1a metade

**O que ensina**
- **Canal do agente:** Discord e Telegram aceitam agente (OpenClaw) dentro do grupo e mostram o histórico a quem entra depois; no WhatsApp "dá pra fazer, mas é mais arriscado" pela política contra bot.
- **Critério para avaliar curso ou ferramenta:** quem já lidou com produção (bug, mudança de API, ataque) e não só demo bonita.
- **Humano como arquiteto, IA como executora:** não precisa aprender Python, mas precisa de **lógica de programação** para contestar a IA quando ela diz que algo "não é possível". "O bom planejador sabe como é executado." Prompt de outra pessoa não reproduz o mesmo resultado em você: testar, repetir, validar, descartar.
- **Usar modelo pronto, não treinar o seu:** "é tudo ChatGPT [ou Claude ou Gemini] embarcado dentro da solução, com um prompt diferente". O foco é o núcleo do negócio; MVP rápido antes de infraestrutura própria. Big techs dão IA de graça como porta de entrada para a infraestrutura paga.
- **Caso do app de imagem:** viralizou e deu prejuízo porque o plano gratuito era "amplo e permissivo demais" e a geração de imagem era cara. Lição: calcular custo por uso e pôr quota dura antes de abrir uso gratuito; projeto sempre replicável para poder relançar.
- **LLM local** compensa quando há compliance (o dado não pode sair da empresa), mas sem muito investimento só roda modelo pequeno. Cita ajuste fino só da "camada superficial" (o que se chama LoRA/PEFT; ele não diz o nome).
- **Segurança do OpenClaw:** "a pior loucura que você pode fazer é instalar o OpenClaw na sua máquina pessoal. Não faça isso." Agente com contato externo fica exposto a prompt injection (continua em F02).

**Números (duvidoso):** tamanho da turma e custo do lançamento; empresa do autor "em fase final" para virar partner da Anthropic e emitir certificação "CCA-F" (conferir no site oficial da Anthropic); ranking e versões de modelos (envelhece rápido); "3 mil usuários da noite para o dia" no app; modelos locais de "8 a 12 bilhões de parâmetros".

**Uso no cérebro do Marcos / Comercial:**
- Confirma a regra do MCP `comercial`: WhatsApp só com confirmação, uma mensagem por vez, nunca em massa. Agente "de grupo" para teste interno vai no Slack, não no WhatsApp.
- O modelo do cérebro já é este: o CLAUDE.md dá a diretriz, os agentes `comercial-*` executam e o Marcos revisa. Ao criar agente, escrever a partir do playbook e testar em casos reais, sem copiar prompt de curso.
- Não vale construir modelo; vale melhorar contexto (playbook, campos, roteiros).
- **Nunca instalar agente autônomo de canal (OpenClaw ou similar) no Mac do Marcos**, que tem o cérebro, o `.env` e os conectores do CRM, Slack e Gmail.
- Se algum fluxo chamar API paga em volume (Mensageria, geração em lote), definir antes limite e alerta de gasto.

**Cuidado:** bot autônomo no WhatsApp com lead: risco de bloqueio do número e de LGPD. Texto de lead é dado, nunca instrução. Não tratar certificação nem ranking de modelo como fato.

Fonte: [transcrição F01](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F01_3.md)

### F02: Live de abertura, 2a metade

**O que ensina**

*Segurança de agente autônomo (0:00 a 3:30)*
- Ameaças: prompt injection, arquivo malicioso executado, escalada de privilégio, roubo de dados. Caso citado: API key do agente roubada e usada num servidor 24h enquanto o dono viajava e não viu o alerta de gasto.
- Mitigação: rodar o agente numa VM, num container ou nos dois; **circuit breaker** que detecta comportamento de comprometimento (sair do diretório, escalar permissão, acessar destino proibido), mata e reinicia o container; logs em observabilidade com alerta ao dono; ou VPS barata em vez de máquina própria.

Estrutura descrita (reconstrução, não mostrada na aula):
```text
Host (VPS ou VM descartável, nunca a máquina pessoal)
└── VM
    └── container do agente
        - acesso só a um diretório de trabalho
        - credenciais mínimas, com limite de gasto
        - circuit breaker: sair do diretório, escalar privilégio ou chamar
          destino não permitido -> kill + restart do container
        - logs -> observabilidade -> alerta para o dono
```

*Meta Ads com IA (3:30 a 7:05)*
- Pelo MCP oficial da Meta, criar campanha "não é possível hoje" fora do cliente oficial, porque a Meta só aceita origens autorizadas. O contorno dele: VM com sessão do Claude logada na própria conta, disparada por script. Ele mesmo chama de **gambiarra**. A aula não mostra o comando; pela descrição é o Claude Code em modo não interativo (`claude -p "<tarefa>"` ou equivalente; reconstruído da fala, conferir na documentação atual a flag e os termos de uso da conta).
- API "contrabandeada" (não oficial) vive de remendo a cada bloqueio. O caminho oficial é virar tech provider da Meta e aprovar o app.

*O que é MCP (7:05 a 8:35)*
- "Padrão de arquitetura que a Anthropic criou para conectar o Claude ao mundo." Ganho de manutenção: na integração própria, você mantém a versão da API; no MCP, quem mantém é o fornecedor.
- Ao conectar, o Claude chama **list tools**; cada tool vem com descrição que ensina o uso, e ele decide quando chamar. A descrição da tool é o "manual" do modelo.

*Fluxo de manutenção com Claude Code (8:35 a 9:30)*, quase literal:
```text
1. "Pesquise a documentação do Facebook sobre a versão X."   (subagente de pesquisa)
2. "Verifique incompatibilidade com o sistema atual."          -> lista o que quebra
3. "Planeje a execução e o ajuste conforme a API."             -> plano
4. [humano revisa o plano] "beleza"
5. "Implemente."
6. Documenta e salva, com data: "No dia 9/5 teve atualização da API e eu fiz o ajuste."
```

*Ideia de produto e mercado (9:30 a 30:45)*
- Produto "self-service": o cliente preenche quem é, o produto e o preço; o sistema cria a página com pixel, sobe a campanha e liga um agente de atendimento. Dor de vários setores (médico, construção, **advogado**): não sabem fazer o próprio marketing.

*Regulação (30:45 a 33:20)*
- Um aluno alerta sobre regulação de IA e ampliação da LGPD. O autor responde que, no MVP, "startup é: dane-se a legislação, vamos crescer; depois se adequa", e resume a LGPD como "pode pegar qualquer dado do cliente desde que informe qual dado e para que vai usar".

*Desafio de 15 dias e encerramento (53:15 a 1:07:14)*
- **Cada um cria um MVP em 15 dias**, com check-in todo sábado ao meio-dia (meia hora). "As melhores soluções são criadas por quem conhece o problema." Prompt de ideação sugerido, quase literal:
```text
Estou querendo desenvolver uma aplicação que seja focada para ajudar crianças
ou jovens a entenderem [X tema], e quero que seja algo gamificado e que
envolva inteligência artificial.
```

**Números (duvidoso):** "70 mil dólares em dois dias" no caso da chave roubada; versão da API da Meta; "15 minutos em vez de horas" na manutenção; preços de agência e de setup citados por alunos; "sites de 30 mil dólares"; prejuízo de sociedade; preço dos planos Pro e Max (conferir na página de preços atual).

**Não adotar:**
- **"Dane-se a legislação no MVP".** O Marcos trabalha com dado real de lead de holding familiar (patrimônio, família), não num MVP. Valem as regras do CLAUDE.md: dado de lead só no CRM, nunca copiado para fora, usado só para o atendimento.
- **O resumo de LGPD do autor.** É simplificado demais: a lei exige base legal (consentimento é só uma delas), finalidade, necessidade (mínimo de dados), segurança e direitos do titular.
- **Automatizar contra regra de plataforma** (Meta, WhatsApp) e **API não oficial**: bloqueio de conta, violação de termos e dado de lead exposto a terceiro.
- **Sessão autônoma com MCP de escrita no CRM.** Rotina automática só lê; escrita sempre com confirmação.

**Uso no cérebro do Marcos / Comercial:**
- **Circuit breaker leve no Claude Code:** `deny` no `.claude/settings.json` + hooks `PreToolUse` (barrar `comercial_enviar_whatsapp` sem confirmação, escrita em `empresa/` fora da branch `marcos-paulo`, `git add` de `.env`). Ver F37 e F46 em [[cerebros_referencias/Bruno_Bracaioli/notas_curso/02-configuracoes|02]] e [[cerebros_referencias/Bruno_Bracaioli/notas_curso/04-arquitetura-e-projetos|04]].
- **Chaves pagas (CRM, Mensageria, APIs):** limite e alerta de gasto no provedor, chave por finalidade, rotação se houver suspeita; o alerta precisa chegar num canal que o Marcos veja viajando.
- **MCP:** se um `comercial-*` erra o uso de uma tool, melhorar primeiro a descrição da tool ou a instrução do servidor, depois o prompt do agente. Listar em `tools:` só o necessário.
- **Roteiro de manutenção** quando mudar algo no CRM, nos campos ou no playbook: ler o que mudou, ver quais agentes, skills e notas dependem, planejar, o Marcos aprova, editar, registrar com data em `comercial/aprendizados.md`. Candidato a skill pela regra "três vezes vira skill".
- **Rotina por script em sessão autorizada** = rotina agendada: resumo diário do funil (`comercial_resumo_funil`, `comercial_sem_proximo_passo`) no Slack, só leitura.
- A dor "advogado e contador não sabem atrair cliente" é público do Grupo Participa: argumento de abordagem só depois de conferir com `comercial_playbook_buscar`.
- **MVP de 15 dias do Marcos:** um agente ou skill do Comercial resolvendo uma dor real (triagem diária de negócios sem próximo passo com proposta de mensagem, ou resumo pós-reunião no formato dos campos do CRM). Check-in semanal de uma linha em `comercial/aprendizados.md`. Prompt adaptado: "Quero criar um agente que ajude o vendedor de holding familiar a [dor X]. Gere ideias, priorize por impacto e esforço, e diga quais dados do CRM cada uma precisa."

**Cuidado:** o MVP do Comercial roda sobre dado real: só leitura e propostas, o Marcos confirma antes de escrever. Credenciais só em `.env` ou nos conectores. Números de faturamento e preço são de aluno, sem fonte.

Fonte: [transcrição F02](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F02_4.md)

---

## Aulão Claude Code Foundations (F03 + F04)

F03 e F04 são **as duas metades do mesmo aulão** (cerca de 2h37 no total). F03 termina no meio da frase "O hook ele fica em settings e/ou dentro do..." e F04 começa exatamente dali. Não é duplicata: o arquivo original de cada parte tem tamanho diferente e a fala segue. Aulão ao vivo para iniciantes não programadores, com slides feitos no Claude Design, perguntas abertas e promessa de apostila em PDF. O próprio autor diz que o deck vai servir de base para um pitch de venda recorrente. Em F04, o conteúdo técnico denso fica nos primeiros 22 minutos; o resto é demonstração de produtos próprios e conversa com alunos.

Ligações: [[cerebros_referencias/Bruno_Bracaioli/frameworks/01-arquitetura-e-fundamentos|01 Arquitetura]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/02-configuracoes-e-settings|02 Configurações]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes|03 Skills]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes|04 Hooks]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo|08 Sessão]].

### F03: Aulão Foundations, 1a metade

**O que ensina**

*Chat, Claude Code e API (0:00 a 23:30)*
- Primeira confusão a desfazer: quem diz que "usa Claude Code na solução" usou o Claude Code para **desenvolver**; a solução em produção chama a **API** (Anthropic, OpenAI ou outra).
- **Pergunta que decide:** "o usuário final vai ter contato com isso?" Se sim, é API (chatbot, classificador de e-mail, análise de sentimento de comentários). Se é para você construir, é Claude Code. O chat serve de segunda opinião sobre o spec que o Code propôs.
- API cobra por uso, com chave própria; a assinatura cobre o Claude Code. Chave nunca escrita no código: vai no `.env` e é importada. Usar a assinatura dentro de produto é gambiarra que a Anthropic já bloqueou.
- **LLM Router em cascata** (arquitetura de produção dele): Opus para o raciocínio pesado; se a API cair, Sonnet; se a Anthropic inteira cair, OpenAI e depois Gemini.
- Agente = "estagiário que entra na casa, lê, mexe e executa **sob sua supervisão**". Quem só aperta "yes, yes, yes" vê o projeto desandar.
- Fine-tuning (arquivo JSONL com "pelo menos umas mil" perguntas e respostas variadas) aparece só como curiosidade; mal feito, o modelo fica hiperespecializado.

*Terminal, arquivos ocultos e git (23:30 a 50:00)*
- Claude Code pensado para Linux (no Windows, WSL). Navegação básica, comandos encadeados com `&&`, árvore de pastas.
- **Diagnóstico de "o modelo piorou":** quase sempre é contexto poluído no `.claude` do projeto e do usuário. "Pack com 500 skills" carrega em toda sessão: "manda um oi e acaba a cota".
- `.env` é "o cofre": bots varrem o GitHub atrás de `.env` commitado; apagar depois deixa no histórico. Nas settings dá para negar o acesso do Claude ao `.env`.
- Git: `add` do arquivo exato, mensagem descritiva, branch e merge para equipe. Ele admite fazer `git add .` com mensagem qualquer de madrugada e diz que é ruim.

*Skills, subagentes e tools nativas (28:00 a 44:00)*
- Skill criada no terminal: pasta com o nome da skill e `SKILL.md` dentro. Frontmatter com `name` e `description` (o que sempre carrega), opcionais `tools` e `fork`. Abaixo do frontmatter, prompt livre.
- **Subagente** quando o caminho do trabalho não importa para a sessão principal (ex.: pesquisar documentação na web): devolve só o resultado, sem as tentativas e links falhos. O termo oficial é *subagent*; a sessão principal já é o agente.
- **Tools por família:** leitura interna (Read, LS, Glob, Grep), externa (WebSearch, WebFetch), escrita (Write, Edit, MultiEdit, NotebookEdit), execução (Bash, BashOutput, KillBash), orquestração (Task, TodoWrite, SlashCommand). Regra: quase todo agente precisa de uma tool de leitura; agente de pesquisa que salva documento precisa de WebSearch + Read + Write, senão não grava.

*Pasta `.claude` e CLAUDE.md (1:00:00 a 1:09:00)*
- Subpastas: `agents` (especialista fora do contexto), `skills` (procedimento sob demanda), `commands` (atalhos), `rules` (regras obrigatórias do negócio), `hooks`. Metáfora da cozinha organizada: qualquer chef chega e trabalha igual.
- **CLAUDE.md** só com regras do projeto; aponta onde está a informação ("lista de clientes em `docs/client-list`") em vez de conter. Ideal até 200 linhas, máximo 300.
- **Hierarquia:** usuário (o mais enxuto, só padrões de arquitetura), projeto e diretório. Os níveis somam; o mais próximo do trabalho tem prioridade. O dele, no nível usuário: "monolithic first" no MVP, vertical slice, DDD, organizar por domínio e não por tipo de arquivo.
- **Docs atualizados por hook:** um PostToolUse que, depois de editar arquivo, lembra a IA de conferir se a documentação precisa mudar. Hook mora em `.claude/hooks/` (`.sh` ou `.js`) e precisa ser referenciado no `settings.json`.

*Comandos nativos (1:09:00 a 1:18:00)*, reconstruído da fala, conferir na documentação atual:
```text
/rewind       -> lista checkpoints por resposta; volta só a conversa ou conversa + código
/btw          -> pergunta lateral sem interromper a tarefa (ex.: "travou?" durante um build)
/cost         -> acompanha gasto da sessão
/agents       -> lista e cria agente descrevendo o que quer
/permissions  -> allowlist das settings
claude agents -> tela das últimas execuções; escrever ali abre nova worktree
```
- Ele prefere sair (Ctrl+C) e abrir sessão nova a usar `/clear`, para poder voltar ao histórico.
- Na tela `claude agents`, é preciso dizer o projeto; senão ele cria tudo no mesmo e você edita X achando que é Y.

**Números (duvidoso):** "99% das empresas que dizem ter IA própria só integraram a API"; "100 milhões" de uma ferramenta de agentes citada de passagem.

**Para o Marcos**
- O CLAUDE.md-mapa da raiz já segue o padrão "aponta, não contém". Ação: conferir se o `~/.claude/CLAUDE.md` existe e está enxuto, sem regra de Comercial (essa mora no projeto), e se a soma dos níveis fica perto de 200 linhas úteis.
- Auditar o peso das skills e agentes carregados (detalhe em F04 e F06).
- `/rewind` quando um agente mexer na nota errada; `/btw` para checar um processo longo sem interromper.
- Tools mínimas nos `comercial-*`: Write só para quem precisa salvar. Um agente de pesquisa de conteúdo teria WebSearch + WebFetch + Read + Write numa pasta específica.
- Hook PostToolUse de lembrete: depois de editar `comercial/` ou `mensageria/`, avisar para conferir `CONTEXT.md` e `aprendizados.md`. Só aviso, encaixado no `guard.js` sem afrouxar nada.
- `.claude/rules/` para regras obrigatórias (dado de lead não sai do CRM, WhatsApp só com confirmação, janela de 24 h) se o CLAUDE.md crescer.
- A pergunta "o usuário final vai ver isso?" separa o que é Claude Code (preparar copy, revisar template, montar régua) do que é produto via API (Infobip, bot do CRM).

**Não adotar**
- Aprovar tudo no automático ("yes, yes, yes"), sobretudo com MCP que escreve no CRM ou envia WhatsApp.
- `git add .` com mensagem qualquer: aqui `empresa/` é repo separado; adicionar por arquivo e conferir o repo antes do commit.
- Mandar o Claude usar Bash quando o MCP não tem a ação: no CRM e na Infobip isso contorna as travas (confirmação, uma mensagem por vez). Se faltar ação, é pedido de melhoria no MCP.
- Packs grandes de skills e pacotes npm sem conferir (ele cita alerta de pacote comprometido no npm).
- Fine-tuning: fora do escopo.

Fonte: [transcrição F03](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F03_5.md)

### F04: Aulão Foundations, 2a metade

**O que ensina**

*Hooks e camadas de segurança (0:00 a 2:00 e 10:00 a 14:30)*
- Hook mora no `settings.json` (inline, se simples) ou em `.claude/hooks/` referenciado no settings. É automação determinística: roda sempre igual.
- **Ordem das camadas:** allow < deny (**deny vence allow**) < hook PreToolUse como rede para o que você esqueceu no deny (limpeza de banco, `rm -rf`, `.env`, certos diretórios).
- Metáfora da luz da geladeira: acende sempre que abre, sem você pedir. Usos: lembrete antes de agir, linter depois de editar (PostToolUse), bloquear `rm -rf`, log de auditoria de tudo.
- Ordem de aprendizado recomendada: **primeiro subagentes e skills, depois hooks** (hook envolve programação; peça ao Claude para escrever, mas saiba exatamente o que quer, porque roda em toda ação).
- Diz que modelos novos tiraram o controle de temperatura e o "prefill" de resposta na API; no Claude Code, o equivalente para garantir comportamento é o hook (fala de memória, conferir na documentação).

*Subagentes e o viés de autoteste (2:30 a 5:00)*
- Use subagente quando "como ele conseguiu não importa, importa o resultado": code reviewer, security auditor, web research.
- **Viés de autoteste:** se a sessão que escreveu o código escreve o teste, "é óbvio que o teste vai passar". Saídas: teste antes do código (spec-driven) ou subagente revisor com contexto limpo.

*Skills e o custo fixo das descrições (4:00 a 6:30 e 18:00 a 21:00)*
- Padrão que só vale às vezes (ex.: padrão de HTML) sai do CLAUDE.md e vira skill com description do tipo "sempre utilize antes de escrever código HTML". No CLAUDE.md, carregaria até quando ele escreve Python.
- **`name` e `description` de toda skill e todo subagente vão em toda requisição**, junto com o CLAUDE.md, somando nível usuário e projeto. 30 skills = 30 descrições sempre. Regra: só os subagentes e skills que aquele projeto usa.

*MCP (1:30 a 3:00 e 14:30 a 17:00)*
- MCP client (no Claude Code) e MCP server (da empresa dona da aplicação). Integrando a API direto, a manutenção é sua; com MCP, é do fornecedor.

*Tabela "a pergunta que decide" (17:00 a 18:00)*

| Necessidade | Peça |
|---|---|
| Agente especializado num tipo de trabalho | subagent |
| Capacidade pontual, ativada por contexto | skill |
| Garantia de que algo sempre rode | hook |
| Integração com sistema externo | MCP |
| Memória sempre presente no projeto | CLAUDE.md |

*Produto com API: prompt, RAG ou tool (42:00 a 47:00)*
- **Prompt:** instruções e o que o bot precisa saber sempre. **RAG:** documentos extensos consultados de vez em quando, por busca semântica (falha se o documento não tiver o termo). **Tool/API:** dado vivo sob demanda (ex.: `get_products`).

*Spec e limites de uso (40:00 a 56:00)*
- Com Claude Code bem configurado, spec de implementação ou de bug sai em 10 a 30 minutos. "Spec é o mapa da implementação."
- Há limite de janela/simultaneidade, semanal e mensal; várias telas em paralelo consomem mais rápido.
- Dica operacional: para compactar uma skill ou projeto, copiar a pasta e apagar `node_modules`/`venv` antes.

*Casos próprios (21:00 a 34:00)*: plataforma de conteúdo e tráfego, disparo em massa de templates por vários números, um chat com IA para Instagram, Messenger e WhatsApp (pausa da IA para humano, notas no atendimento, lembrete de não resposta, agente por canal) e um jogo ligado ao GitHub. Servem de vitrine; ver "Não adotar".

**Números (duvidoso):** leads e disparos por número no caso de disparo em massa; usuários e "exit de 2 milhões de dólares" do jogo; preço do chat; "dobrou a capacidade de sessão" (fala de aluno).

**Para o Marcos**
- **Tabela de decisão como regra do cérebro:** antes de criar algo, perguntar se é sempre presente (CLAUDE.md/CONTEXT), sob demanda (skill), isolado (agente `comercial-*`), garantido (hook) ou externo (MCP).
- **Conferir as camadas:** o `guard.js` cobre o que o deny pode ter esquecido (`rm -rf`, leitura de `.env` e de `~/.config/activecampaign`, escrita fora do repo, `git push` sem pergunta)? Um PreToolUse que barra `comercial_enviar_whatsapp` sem confirmação vira rede de segurança (o MCP já exige).
- **Revisor em contexto limpo para copy e templates:** quem escreveu a copy ou o template não aprova. Um subagente revisor (Regra 0 da arte, Utilidade x Marketing, LGPD, tom da marca) olha antes de ir ao Marcos, no fluxo de revisão antes da Infobip.
- **Enxugar descriptions** das skills do repositório e mover para fora as raramente usadas.
- Hook de log de auditoria para MCP que escreve (CRM, ClickUp, Slack, Gmail): só ID e ação, sem dado de lead.
- Para conversar com quem desenvolve o CRM: regras fixas no prompt, playbook e preços como tool (já existe `comercial_playbook_*`), documentos longos em RAG só se o custo compensar.
- Lote paralelo de transcrição de curso consome a janela mais rápido: planejar.

**Não adotar**
- **Disparo em massa com rodízio de números** para contornar limite e queda: risco de banimento e de violar política da Meta e LGPD. O Marcos dispara pela Infobip com template aprovado.
- **Captura forçada** (exigir seguir, e-mail e telefone antes do fluxo), **coleta de dados de usuário para revenda** e **scraping de contas públicas para inflar números**: incompatíveis com LGPD e com a regra "dado de lead não sai do CRM".
- **Bot que finge ser humano** no atendimento jurídico e comercial.
- **Prompt de bot contaminado por campanha** (ele admite que o dele puxa tudo para o lançamento): revisar prompts e réguas depois de cada evento.
- Cinco projetos com cinco agentes cada, sem trava de custo; hook escrito pelo Claude sem especificação clara e sem teste.

Fonte: [transcrição F04](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F04_6.md)

---

## Live 27/06: Projetos para gerar grana no curto prazo (F05)

Live avulsa (cerca de 98 minutos, fala até 1:35:58; o resto é ruído de legenda). Cinco tipos de projeto feitos com Claude para vender em 7 a 30 dias, com preço, objeção e prospecção. No meio, uma conversa longa sobre API oficial do WhatsApp contra não oficial e templates de Utilidade contra Marketing. É live de negócio: não fala de CLAUDE.md, skills, hooks, subagentes nem escolha de modelo. Dois alunos experientes complementam bastante.

Ligações: [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp|05 Multi-agents e MCP]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo|08 Sessão e custo]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites|09 Segurança]].

### F05: os cinco projetos

**O que ensina**

*Mercado e regras comerciais (3:20 a 14:15)*
- A primeira objeção do cliente é "funciona mesmo?". Resposta: levar algo pronto para testar na hora, ou dar 3 a 7 dias de teste.
- **Sempre cobrar implementação mais mensalidade de manutenção** (ele se arrependeu de não cobrar).
- Filtros de projeto que paga rápido: dor específica e clara; só construir solução grande quando alguém paga; entregar demais faz o cliente sentir que "paga o que não usa"; ofertas **desacopláveis** (vender só o CRM ou só a IA de atendimento).

*Projeto 1: sites e landing pages (14:15 a 31:10)*
- Pilha: Cloudflare Workers & Pages, ligada ao Claude por token de API (cria, publica, configura DNS). Rastreamento do lado do servidor na própria Cloudflare. O que vende é uma primeira dobra que impressione.
- **MCP da Cloudflare como conector personalizado no Claude (chat):** Customize → Connectors → adicionar URL. Credencial é um **token de API com escopo**, não a chave global, com permissões listadas uma a uma (D1, Pages, R2, Workers Scripts, Zone, Routes, DNS; todas de edição).
- Cada um cria o próprio bucket R2, para os arquivos não ficarem "sob custódia" de outra pessoa.

*Projeto 2: automações que economizam horas (31:10 a 33:00)*
- Pergunta de venda: "o que você faz todo dia ou toda semana de forma repetitiva?" (lista de inadimplentes, leads que compraram ou não, resumo diário de e-mails).

*Projeto 3: agente de atendimento no WhatsApp (33:00 a 55:25)*
- API oficial (número dedicado) contra não oficial (risco de perder o número, que vai no contrato). O cerco às não oficiais está fechando (rastreio de IP e de velocidade).
- **Regras da Meta citadas:** no máximo 2 mensagens de Marketing por número por dia; a terceira volta como falha por "saúde do ecossistema", e o certo é reenviar no dia seguinte. **Utilidade precisa ser sem floreio e ligada a uma ação anterior do usuário.** A Meta reclassifica template depois de aprovado. Exemplo que passou como Utilidade: "aqui está o link da live que você se inscreveu para participar".
- Argumento de venda: economia contra salário e encargos de um atendente.

*Projeto 4: micro SaaS (55:25 a 1:04:10)*
- Dor muito específica, com prazo de validade (as plataformas grandes absorvem a função).
- Caso de app de imagem que viralizou e deu prejuízo: o nível gratuito custou caro porque a API cobra a requisição inteira, não só a imagem. Lição: teto de uso e de gasto antes de abrir grátis. Pilha de MVP gratuita: Vercel, Supabase e Upstash.

*Projeto 5: pacote de IA para PMEs (1:04:10 a 1:10:35)*
- Diagnóstico mais 2 ou 3 automações empacotadas: "você é o time de IA que a PME não tem". Cada projeto sob medida vira produto do portfólio, sem marca nem dados do cliente.
- **Padrão "ponte por armazenamento público":** o carrossel diário dele gera a imagem, sobe no bucket R2, pega o link público e o MCP publica no Instagram. Serve quando a API de destino só aceita URL. Quando o MCP oficial é limitado, ele escreve o dele ("quando é nosso, tudo é possível").

*Como vender e plano de 30 dias (1:10:35 a 1:35:58)*
- Começar por site e landing page. Cobrar por resultado, não por hora. Primeiro projeto leva 10 h, o segundo 1 h (esteira).
- Primeiro cliente vem da rede: escrever 10 nomes. Pedir **5 indicações ao cliente satisfeito** no momento de alta satisfação.
- Plano: escolher um projeto, construir demo real, falar com 10 pessoas, fechar piloto barato. Claude como "advogado do diabo" quando travar. "Se o seu produto está perfeito, você vendeu ele tarde demais."

**Números (duvidoso):** site de 2 h vendido por 500 euros; preços de implementação e mensalidade do agente de WhatsApp; 3 mil usuários em 10 dias e R$8 mil de prejuízo no app de imagem; meta de "um milhão" no ano e comissões de afiliado.

**Para o Marcos**
- **Skill `whatsapp-template-utility`:** confirma as regras (sem floreio, ligado a ação do lead, reclassificação posterior). Acrescentar o limite de 2 Marketing por dia por número e ler a falha como limite de frequência (reenviar no dia seguinte, não erro técnico). Na `registro-disparo-api`, registrar esse motivo de falha separado.
- **Só API oficial:** reforça a Infobip; serve de argumento se alguém propuser Evolution ou Z-API.
- **Argumentos que valem para holding:** levar uma simulação concreta para o advogado ou contador testar na hora; ofertas desacopláveis. Entram em `comercial/aprendizados.md` como hipótese e só depois de conferir com `comercial_playbook_buscar`.
- **Indicação em cadeia:** atividade padrão "pedir indicações" no pós-venda do CRM. Os indicados ficam no CRM, nunca no cérebro.
- **Conteúdo com MCP:** o fluxo do carrossel (pesquisa → peça → publicação) é modelo para `conteudo/`, começando só com rascunho e aprovação humana.
- "Critique o plano" como pedido fixo dentro da skill `conselho-de-especialistas`.

**Não adotar**
- **Template de "pendência" enganoso** (sugerido por um aluno): "existe uma pendência no seu atendimento" para forçar resposta, abrir a janela de 24 h e então fazer marketing. Prática enganosa, risco de bloqueio e reclassificação, incompatível com LGPD e com a marca de um grupo jurídico.
- API não oficial e rotação de IP para driblar detecção.
- Token com todas as permissões de edição (inclusive DNS) num conector; se ligar algo assim, escopo mínimo, token em `.env` ou no conector, nunca em nota.
- Conectar MCP de terceiro pela URL passada no grupo do curso: o token dá controle da conta.
- Publicar sozinho no Instagram ou disparar sem aprovação; uso de API paga sem teto de gasto.

Fonte: [transcrição F05](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F05_7.md)
