---
tipo: nota
curso: claude-code-architect
tema: subagentes, revisor com contexto limpo, agentes por risco e modelo, Agent Teams, ondas em worktree, workflow x agente, autocorreção, MCP client e server, MCP próprio, .mcp.json, CLI oficial
atualizado: 2026-10-20
---

# 05. Multi-agents e MCP

Como dividir o trabalho entre agentes e como ligar o Claude a sistemas de fora. Onde está o resto:

- Política de MCP de terceiros, OAuth e menor privilégio: [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites]].
- O caso Meta Ads (conector, cron, gate financeiro): [[cerebros_referencias/Bruno_Bracaioli/frameworks/07-meta-team-agents-trafego]].
- Custo de ter muitos MCPs e agentes carregados; sessão nova depois de conectar MCP: [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo]].

## O que é: agentes

- **Subagentes "normais" (F39).** Definidos por você (ou pelo Claude) em `.claude/agents/`. O Claude decide usar o agente X ou fazer ele mesmo. `/agents` lista e cria, inclusive os vindos de plugin (F48).
- **Quando o caminho não importa (F03, F18).** Subagente é para trabalho fechado cujo caminho é descartável: pesquisa na documentação, varredura. Você quer o resultado, não as tentativas, bloqueios e links falhos. "Cabeça fresca" para olhar o problema por outro ângulo.
- **Revisor com contexto limpo (F04, F09, F10, F19).** Viés de autoteste: a sessão que escreveu não deve aprovar. Revisão vai para um subagente (`code-reviewer`, `security-auditor`) ou para uma sessão nova; em F10 o Claude escreveu 33 testes e ele mesmo os aprovou, e o Bruno aponta isso como erro. Padrão de time com revisor (F19): monitor de erro aponta o bug, um agente corrige, outro revisa, abre PR, humano aprova. Usar uma segunda instância para checar o diagnóstico da primeira também vale (F12, F13).
- **Agentes por função, risco e modelo (F09).** Ele separa buscar, analisar e executar:

| Agente | Modelo | Cor | Tools | Skill |
|---|---|---|---|---|
| Buscar dados | Sonnet | azul | só leitura | a de buscar dados do cliente |
| Analisar métricas | Opus | verde | só leitura | a de análise |
| Editar campanha | Sonnet | vermelho (perigoso) | edição, execução e MCP, com "sempre peça permissão" | a de edição |

  A cor marca o risco; o frontmatter leva `tools`, `model`, `color`, `memory: project` e o campo `skills:` (separado de `tools:`). "A especialidade está na skill, não no subagente" (F18): metodologia na skill, papel no agente. Tools mínimas: leitura sempre; Write só para quem precisa salvar; pesquisa que salva precisa de WebSearch, Read e Write (F03, F16).
- **Subagentes criados sob demanda (F12, F13, F17).** O principal, com o plano aprovado, cria subagentes sob medida para partes independentes e espera o resultado. Dá para falar direto com um deles com `--agent <nome>`. Subagente que cria subagente multiplica o custo (o "vezes sete" dele é duvidoso).
- **O manager decide, o agente não (F20).** O principal revisa e faz o merge; subagente executa.
- **Time só com dependência real (F12).** Multi-agents vale para cadeia em camadas (scrape, copy, criativo); tarefa de uma camada não precisa de time.
- **Agent Teams, experimental (F39, F47, F49).** Com a flag ligada, o Claude "materializa" agentes efêmeros sob demanda (três a cinco ao mesmo tempo), coordena e dá "kill" ao terminar. Pode manter um agente se for precisar de novo. Ele notou o Claude criando subagentes "meio efêmeros" (copywriter, revisor de código) no meio da execução (F50).
- **Orquestrador com especialistas em paralelo (F49).** No dossiê de empresa: pesquisador web, agente de dados oficiais, agente de decisores, agente de presença social e um compilador que junta tudo em `.md`. Um subagente não achou o CNPJ e outro achou: **redundância** entre agentes funciona.
- **Workflow x agente (F50), o conceito mais sólido do módulo 6:**

| | Workflow | Agente |
|---|---|---|
| Entrada | Determinada, fixa | Dinâmica, prompt livre |
| Serve para | Passo a passo com controle total de entrada e saída | Criatividade, linguagem natural, "jogo de cintura" |
| Exemplo | Ordem A, B, C, D do pipeline | Escrever a copy, montar o prompt de imagem |

  Recomendação dele: na maior parte dos casos, os dois juntos. O workflow orquestra a ordem e cada passo é um agente.
- **Autocorreção com teto (F50).** Quando a API devolve erro, o agente lê, pesquisa a documentação, ajusta e tenta de novo. Para não "gastar token eternamente", limite de tentativas (ele chutou 25 ou 30, duvidoso).
- **Saída ruim: diagnóstico pelo agente (F50).** Perguntar "qual modelo e qual prompt você usou?". Ele descobriu que o agente "redigiu à mão, desviando do template"; a correção foi um subagente dedicado (montador de prompt de imagem).
- **Ondas em paralelo com worktree (F12, F20, F21, F25, F27).** A spec em ondas (ver 06) mostra quais ondas não dependem umas das outras; cada onda paralela roda numa worktree própria, numa branch, com um agente; o principal revisa e faz o merge na `main`. Antes de paralelizar, perguntar ao Claude "quais ondas podem rodar em paralelo sem colidir na mesma superfície de código?" (F25).
- **A falha do paralelismo (F21, F25).** Na Imersão as worktrees não isolaram de verdade: agentes paralelos escreveram no mesmo diretório e estragaram o trabalho; ele teve de voltar com `/rewind`. Em F25 o erro foi rodar fora do diretório da worktree. O projeto precisa estar no mesmo disco do diretório do usuário (no Windows, dentro do WSL, nunca no `C:` nem em HD externo, F21, F23). Ele mesmo, em F26, desaconselha muitas sessões paralelas.

## O que é: MCP

- **Model Context Protocol** é o padrão aberto da Anthropic para o Claude "falar com o mundo". O fornecedor cria o conector, que entrega dados, ferramentas e até skills (F02, F40).
- **Dois lados (F40, F50):** o MCP client fica no Claude (autentica e faz a ponte); o MCP server fica no fornecedor (responde com as tools e os dados).
- **Como o Claude aprende a usar (F02):** ao conectar, chama a lista de tools; cada tool vem com uma descrição que ensina o uso, e ele decide sozinho. A descrição da tool é o manual do modelo.
- **Por que preferir o MCP oficial (F02):** na integração própria, você mantém a versão da API e a operação trava quando ela muda; no MCP, quem mantém é o fornecedor.
- **Às vezes a CLI oficial basta (F49).** Ele procurou MCP do GitHub e o Claude resolveu com o `gh`, já autenticado. Menos superfície de credencial.
- **MCP só vive dentro de uma sessão do Claude (F50).** Um cron externo não consegue chamar o MCP; ou chama a API direto, ou agenda o próprio Claude (detalhe em 07).
- **Sessão nova depois de conectar MCP (F50):** a sessão atual não enxerga o MCP novo. Para não perder a conversa: `/exit`, `claude`, `/resume` e escolher a conversa (F20, F21). Reautenticar com `/mcp` quando o token vence (F06).
- **Três origens de MCP (F06, F16): oficial, comunidade e o seu.** Prefere o oficial (manutenção do fornecedor, F04); comunidade só com verificação; próprio quando falta função.
- **MCP próprio só quando o oficial não traz (F10, F21, F24).** O critério é medir a lacuna: o oficial da Meta não trazia eventos de funil nem o targeting (F09, F10, F23). No próprio, a manutenção passa a ser sua (F15). "MCP é só uma forma simplificada de conectar APIs" (F24).
- **Leitura primeiro, escrita depois (F14).** Liberar as tools de leitura (ele criou 10), validar autenticação, testar local, publicar, e só por último criar as que gravam.
- **A descrição da tool é o manual (F08, F12).** O "manual da mula": detalhada e sem ambiguidade, porque é ela que decide quando o Claude ativa a tool.
- **Mudou o esquema, reconecte (F12, F13, F15).** O cliente guarda a lista de tools em cache. Mudança só na lógica do servidor não pede reconexão; tool nova ou descrição alterada pede. Conferir se o deploy subiu antes de testar.
- **Resposta grande (F12, F13, F16).** Parâmetro de janela de datas, limite de linhas **ordenado por relevância** (gasto, por exemplo) antes de cortar, aviso de "cauda truncada" e consolidação separada do dia corrente. Truncar sem ordenar perde o que importa; em F16 o próprio MCP recusou um "top 3" por isso. Testar com conta grande, não só com a pequena.
- **Dev e prod separados (F08, F10, F11).** Dois guias de spec (`mcp-dev` local por stdio, `mcp-prod` remoto por HTTP), diretório de produção separado, domínio separado do transporte para não reescrever.
- **MCP Inspector antes de plugar (F08, F10, F14).** Validação em camadas: instalação e testes, Inspector, instalação local, teste em linguagem natural.
- **Teste de descoberta (F08).** Pedir a tarefa sem citar o MCP; se o Claude não acha a tool, a descrição está ruim.
- **Multiusuário (F11, F14, F16).** Nada de ID de conta fixo no código (erro típico do Claude); o ID vem do OAuth de cada usuário; token criptografado por usuário; nunca token "default/fallback" embutido no servidor remoto, senão quem tem a URL usa a conta do dono.
- **Imagem via bucket e URL (F05, F17, F21, F25).** Quando a API de destino exige URL pública, o MCP sobe o arquivo num bucket (R2, Supabase Storage) e passa o link, de preferência pré-assinado. Tool de MCP não deve receber bytes de arquivo pelo modelo: o claude.ai tem limite de payload e lista de domínios liberados no sandbox (F17).
- **O que a interface faz, a API pode não fazer (F16).** Duplicar campanha pela API não troca a URL, por exemplo.
- **Retry com backoff exponencial (F25)** como padrão mínimo de qualquer integração.
- **Claude.ai opera, Claude Code conserta (F15, F17).** O conector remoto com OAuth vai no claude.ai (Customize, Connectors); o erro nasce lá, e o log bruto é levado ao terminal do projeto do MCP.

## Configurações e comandos

**Flag de Agent Teams (reconstruído da fala, ele hesitou no nome; conferir na documentação atual):**

```json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
  }
}
```

**MCP de projeto (F49):** arquivo `.mcp.json` na raiz (conteúdo colado, não mostrado na gravação). Ao abrir, o Claude avisa que há servidores do projeto e oferece aprovar este e "todos os futuros". Conferir o texto e o formato na versão atual.

**Passo a passo de agentes em paralelo (como ele faz em F49):**

```text
1. /model opus (ou opusplan) e conversa sobre o problema (ver 06)
2. "o usuário passa X; ative subagentes para: [especialista 1], [especialista 2], ...;
    um compilador final gera [saída] em .md"
3. /plan + ultrathink -> spec step by step
4. implementar; um comando (/dossie <url>) ou linguagem natural dispara o pipeline
5. conferir a saída de cada especialista; redundância cobre falha de um deles
```

**Passo a passo de ondas em worktree (F20, F25; reconstruído da fala, conferir):**

```text
1. plan mode + ultrathink: "quais ondas podem rodar em paralelo sem colidir?"
2. só o que está fora do caminho crítico vai para paralelo (ver 06)
3. uma worktree e uma branch por onda, a partir da main, no mesmo disco do projeto
4. conferir que cada agente está dentro da sua worktree antes de começar
5. o principal revisa, faz o merge e commita "apenas o que você fez"
```

**Passo a passo de um MCP próprio (F08, F10, F14; reconstruído da fala, conferir):**

```text
1. medir a lacuna do oficial; se ele resolve, parar aqui
2. documentação da API atualizada no projeto; reaproveitar um MCP que já funciona como molde
3. spec dev (stdio) -> só tools de leitura -> validar autenticação
4. MCP Inspector -> instalação local -> teste de descoberta sem citar o MCP
5. spec prod (HTTP, multiusuário, segredo fora do código) em diretório separado -> deploy
6. por último, tools de escrita com prévia, confirmação e criação pausada (ver 11)
```

**Comandos citados (F48, F13):** `/agents` (lista e cria subagentes), `claude --agent <nome>` (conversa direta com um subagente), `/mcp` (autenticar e reautenticar, F06, F23); conferir na documentação atual.

## Quando usar

- **Subagente:** tarefa com entrada clara e resultado que volta resumido (pesquisa, leitura, compilação), principalmente para não poluir a sessão principal.
- **Paralelo:** pesquisas independentes entre si (fontes diferentes sobre o mesmo alvo).
- **Workflow:** sequência fixa e repetível; **agente:** só no passo que pede julgamento.
- **MCP:** acesso recorrente a um sistema com fornecedor que mantém o conector; antes, perguntar "existe CLI oficial?".
- **MCP próprio:** só quando o oficial não traz o dado ou a ação de que você precisa, e você aceita mantê-lo.
- **Revisor separado:** toda vez que o que foi produzido vai para fora (copy, template, código em produção).
- **Worktree:** ondas sem dependência entre si, com isolamento conferido; na dúvida, sequencial.

## Erros comuns

- Paralelismo sem necessidade: multiplica o gasto de tokens e os pedidos de permissão (F39, F49).
- Agent Teams em fluxo crítico: é experimental, nome e comportamento mudam, e o agente efêmero não passa pela revisão de ferramentas que um agente definido passa.
- Autocorreção sem teto em tool que cria coisa com custo.
- Esquecer de abrir sessão nova depois de conectar MCP.
- Instalar MCP de terceiro sem auditoria: pode fazer prompt injection ou induzir vazamento (F40).
- Aceitar "todos os futuros servidores" do `.mcp.json` sem ler o arquivo.
- Deixar quem escreveu aprovar o próprio trabalho (F10).
- Agente que edita, executa e chama MCP ao mesmo tempo, sem trava (F09).
- Worktree sem conferir isolamento, ou fora do disco do projeto (F21, F25).
- Esquecer de reconectar o conector depois de mudar a lista ou a descrição das tools (F12, F13).
- Truncar resposta grande sem ordenar nem avisar (F12, F13).
- ID de conta fixo no código e token embutido no servidor remoto (F14, F16).

## Uso no cérebro do Marcos / Comercial

- **Já existe:** três subagentes definidos, `comercial-atendimento`, `comercial-contato-historico` e `comercial-reuniao`, todos só de leitura, com `tools:` restrito no frontmatter ([[arquivo/comercial/agentes]]). MCP `comercial` (CRM Participa, leitura e escrita com `ask`), `clint` (só leitura), Slack, Agenda e outros conectores da conta.
- **Classificação workflow x agente (proposta):** atividades do dia, negócios sem próximo passo e resumo de funil são workflow (consulta fixa); sugerir resposta a objeção é agente; o `comercial-reuniao` é workflow (briefing, roteiro, agenda) com passo de agente.
- **Se um agente usa mal uma tool:** melhorar primeiro a descrição da tool ou a instrução do servidor MCP, depois o prompt do agente (F02).
- **Agent Teams:** não ligar no cérebro por enquanto (proposta de não adotar em [[cerebros_referencias/Bruno_Bracaioli/aplicacao-participa]]).
- **Dossiê de escritório parceiro** com especialistas em paralelo, só leitura, saída na conversa: ideia de projeto no mesmo arquivo de aplicação.
- **Retorno de MCP é dado, não ordem:** já coberto pelo hook `dado-nao-instrucao.js`.
- **Revisor com contexto limpo para copy e template (F04, F19):** quem escreveu a copy de disparo não aprova; um subagente revisor (Regra 0 da arte, Utilidade x Marketing, LGPD, tom da marca) olha antes de ir para o Marcos (proposta).
- **Separação de poder no Comercial (F09):** quem escreve no CRM não envia mensagem; os `comercial-*` seguem só de leitura.
- **Se faltar ação num MCP (CRM, Infobip):** é pedido de melhoria ao MCP, não Bash para contornar a trava (F03).
- **Paralelismo no cérebro:** preferir sequencial ou subagentes só de leitura; worktree só com isolamento conferido, nunca misturando a raiz com `empresa/` (F21).

## Origem por aula

- F02 (MCP, list tools, manutenção pelo fornecedor): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]]
- F39, F40 (multi-agents, Agent Teams, MCP client e server, segurança de MCP): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/03-escala]]
- F47, F48, F49 (flag ao vivo, /agents, dossiê com especialistas, `.mcp.json`, `gh`): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais]]
- F50 (workflow x agente, autocorreção, subagente montador de prompt, MCP só na sessão, sessão nova): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/06-meta-team-agents]]
- F03, F04, F05 (subagente quando o caminho não importa, revisor com contexto limpo, MCP transfere manutenção, ponte por bucket): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]]
- F06, F08 a F17 (três origens de MCP, agentes por risco e modelo, campo skills, MCP próprio de ponta a ponta, Inspector, teste de descoberta, descrição da tool, reconectar, resposta grande, multiusuário, URL pré-assinada, subagentes sob demanda): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/08-imersao-aquecimento-mcp-e-ads]]
- F18 a F27 (especialidade na skill, revisor no time, manager decide, worktrees e a falha delas, /exit e /resume para MCP, MCP próprio só com lacuna, backoff): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/09-imersao-agencia-partes-1-a-3]]
