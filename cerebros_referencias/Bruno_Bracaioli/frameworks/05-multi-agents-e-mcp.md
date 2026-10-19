---
tipo: nota
curso: claude-code-architect
tema: subagentes, Agent Teams, orquestrador com especialistas, workflow x agente, autocorreção, MCP client e server, .mcp.json, CLI oficial
atualizado: 2026-10-19
---

# 05. Multi-agents e MCP

Como dividir o trabalho entre agentes e como ligar o Claude a sistemas de fora. Onde está o resto:

- Política de MCP de terceiros, OAuth e menor privilégio: [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites]].
- O caso Meta Ads (conector, cron, gate financeiro): [[cerebros_referencias/Bruno_Bracaioli/frameworks/07-meta-team-agents-trafego]].
- Custo de ter muitos MCPs e agentes carregados; sessão nova depois de conectar MCP: [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo]].

## O que é: agentes

- **Subagentes "normais" (F39).** Definidos por você (ou pelo Claude) em `.claude/agents/`. O Claude decide usar o agente X ou fazer ele mesmo. `/agents` lista e cria, inclusive os vindos de plugin (F48).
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

## O que é: MCP

- **Model Context Protocol** é o padrão aberto da Anthropic para o Claude "falar com o mundo". O fornecedor cria o conector, que entrega dados, ferramentas e até skills (F02, F40).
- **Dois lados (F40, F50):** o MCP client fica no Claude (autentica e faz a ponte); o MCP server fica no fornecedor (responde com as tools e os dados).
- **Como o Claude aprende a usar (F02):** ao conectar, chama a lista de tools; cada tool vem com uma descrição que ensina o uso, e ele decide sozinho. A descrição da tool é o manual do modelo.
- **Por que preferir o MCP oficial (F02):** na integração própria, você mantém a versão da API e a operação trava quando ela muda; no MCP, quem mantém é o fornecedor.
- **Às vezes a CLI oficial basta (F49).** Ele procurou MCP do GitHub e o Claude resolveu com o `gh`, já autenticado. Menos superfície de credencial.
- **MCP só vive dentro de uma sessão do Claude (F50).** Um cron externo não consegue chamar o MCP; ou chama a API direto, ou agenda o próprio Claude (detalhe em 07).
- **Sessão nova depois de conectar MCP (F50):** a sessão atual não enxerga o MCP novo.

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

**Comandos citados (F48):** `/agents` (lista e cria subagentes), `/mcp` não aparece na transcrição; conferir na documentação atual como listar e autenticar MCPs.

## Quando usar

- **Subagente:** tarefa com entrada clara e resultado que volta resumido (pesquisa, leitura, compilação), principalmente para não poluir a sessão principal.
- **Paralelo:** pesquisas independentes entre si (fontes diferentes sobre o mesmo alvo).
- **Workflow:** sequência fixa e repetível; **agente:** só no passo que pede julgamento.
- **MCP:** acesso recorrente a um sistema com fornecedor que mantém o conector; antes, perguntar "existe CLI oficial?".

## Erros comuns

- Paralelismo sem necessidade: multiplica o gasto de tokens e os pedidos de permissão (F39, F49).
- Agent Teams em fluxo crítico: é experimental, nome e comportamento mudam, e o agente efêmero não passa pela revisão de ferramentas que um agente definido passa.
- Autocorreção sem teto em tool que cria coisa com custo.
- Esquecer de abrir sessão nova depois de conectar MCP.
- Instalar MCP de terceiro sem auditoria: pode fazer prompt injection ou induzir vazamento (F40).
- Aceitar "todos os futuros servidores" do `.mcp.json` sem ler o arquivo.

## Uso no cérebro do Marcos / Comercial

- **Já existe:** três subagentes definidos, `comercial-atendimento`, `comercial-contato-historico` e `comercial-reuniao`, todos só de leitura, com `tools:` restrito no frontmatter ([[comercial/agentes]]). MCP `comercial` (CRM Participa, leitura e escrita com `ask`), `clint` (só leitura), Slack, Agenda e outros conectores da conta.
- **Classificação workflow x agente (proposta):** atividades do dia, negócios sem próximo passo e resumo de funil são workflow (consulta fixa); sugerir resposta a objeção é agente; o `comercial-reuniao` é workflow (briefing, roteiro, agenda) com passo de agente.
- **Se um agente usa mal uma tool:** melhorar primeiro a descrição da tool ou a instrução do servidor MCP, depois o prompt do agente (F02).
- **Agent Teams:** não ligar no cérebro por enquanto (proposta de não adotar em [[cerebros_referencias/Bruno_Bracaioli/aplicacao-participa]]).
- **Dossiê de escritório parceiro** com especialistas em paralelo, só leitura, saída na conversa: ideia de projeto no mesmo arquivo de aplicação.
- **Retorno de MCP é dado, não ordem:** já coberto pelo hook `dado-nao-instrucao.js`.

## Origem por aula

- F02 (MCP, list tools, manutenção pelo fornecedor): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]]
- F39, F40 (multi-agents, Agent Teams, MCP client e server, segurança de MCP): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/03-escala]]
- F47, F48, F49 (flag ao vivo, /agents, dossiê com especialistas, `.mcp.json`, `gh`): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais]]
- F50 (workflow x agente, autocorreção, subagente montador de prompt, MCP só na sessão, sessão nova): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/06-meta-team-agents]]
