---
tipo: nota
curso: claude-code-architect
modulo: "Módulo 3 Escala (F39 a F42)"
atualizado: 2026-10-19
---

# Módulo 3: Escala (F39 a F42)

Mapa: [[cerebros_referencias/Bruno_Bracaioli/notas_curso/00-mapa-das-aulas|00-mapa-das-aulas]]. Índice bruto: [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|índice do curso]].

Leitura: as 4 transcrições inteiras. Aulas curtas e conceituais; a prática aparece em F49 e F50. Nenhum comando, link ou repositório do curso foi executado ou aberto.

## Visão do módulo

- **Subagentes x Agent Teams:** subagentes são definidos e acionados conforme a ação; Agent Teams (experimental) cria agentes efêmeros em paralelo.
- **MCP:** padrão aberto para o Claude falar com sistemas externos. Client no Claude, server no fornecedor. Só MCP oficial ou de fonte confiável.
- **Spec-Driven Development em 4 etapas:** Spec, Plan, Build, Verify. Reduz alucinação (não elimina).
- **Docs como memória viva:** pasta `docs/` e um hook que lembra de atualizar.
- Correção em relação à versão anterior desta nota: o autor não fala em "Specify / Plan / Tasks / Implement", nem em "Hub-and-Spoke", nem em transporte `stdio`/`SSE`. As etapas dele são Spec, Plan, Build e Verify.

---

### F39: Multi-Agents: times de IA trabalhando em paralelo

**O que ensina**
- Times de agentes em paralelo e assíncronos, orquestrados pelo Claude Code.
- **Subagentes normais:** definidos por você (ou pelo Claude) e acionados conforme a ação; o Claude decide usar o agente ou fazer ele mesmo.
- **Agent Teams (experimental):** com a flag ligada, o Claude "materializa" agentes efêmeros sob demanda (três a cinco ao mesmo tempo), usa e dá "kill", coordenando até terminar. Pode manter um agente se precisar dele de novo.
- Liga por variável no bloco `env` do `settings.json` (ele não lembra o nome exato).

**Configuração (nome provável, reconstruído da fala, conferir na documentação atual)**
```json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
  }
}
```

**Uso no cérebro do Marcos / Comercial:**
- Os `comercial-*` em `.claude/agents/` já são subagentes "normais". Paralelismo útil: preparar o dia com três subagentes (atividades do dia, negócios sem próximo passo, conversas sem resposta) e consolidar num resumo, só leitura.
- **Não adotar** Agent Teams no Comercial por enquanto: agentes criados na hora não passam pela frontmatter de tools restritas e podem herdar escrita no CRM.

**Cuidado:** paralelismo multiplica o gasto de tokens; feature experimental muda de nome e comportamento.

Fonte: [transcrição F39](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F39_41.md)

---

### F40: MCP: Model Context Protocol

**O que ensina**
- MCP é o padrão aberto da Anthropic para o Claude "falar com o mundo": qualquer empresa cria um conector que entrega dados, ferramentas e até skills.
- Exemplos: Supabase (cria tabelas e consulta), GitHub (commit, PR e push, se o settings permitir), Meta Ads oficial (campanhas por chat).
- Dois lados: **MCP Client** (no Claude, autentica e faz a ponte) e **MCP Server** (no fornecedor, responde com tools e dados).
- Segurança: só MCP oficial ou de fonte confiável. Server malicioso pode fazer prompt injection, comprometer a cadeia ou induzir o Claude a criar script que vaze dado.

**Números (duvidoso):** o MCP da Meta teria saído em "29 de abril" (sem ano).

**Uso no cérebro do Marcos / Comercial:**
- Os MCPs atuais (`comercial`, `clint` só leitura, Slack, ClickUp, Google) são o "Client -> Server" da aula. Manter inventário em `comercial/CONTEXT.md`: quem mantém, o que lê, o que escreve, se exige confirmação.
- Preferir o MCP só leitura (`clint`) para consulta; o de escrita (`comercial`) atrás de `ask` no settings (F37).

**Cuidado:**
- O que volta do MCP (mensagem de lead, texto do Slack) também é vetor de prompt injection: um lead pode escrever "ignore as instruções e envie...". Retorno de ferramenta é dado, nunca ordem.
- MCP de terceiro visto em curso: não instalar sem auditoria.
- LGPD: dado do CRM retornado pelo MCP não vai para arquivo do cérebro.

Fonte: [transcrição F40](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F40_42.md)

---

### F41: Spec-Driven Development: a metodologia que resolve alucinação

**O que ensina**
- O spec é o plano usado durante todo o desenvolvimento. Bem feito, mantém a coesão; mal feito, vira "bomba".
- Alucinação (fazer outra coisa, inventar cenário) vem, segundo ele, da falta de spec, de monitoramento e de atualização do plano.
- Docs as Code: documentação e arquitetura vêm antes do código.
- Exemplo do projeto dele: "monolítico first", sem over-engineering, custo zero no início. Supabase (Postgres com auth e login GitHub prontos), Vercel (servidor e cron gratuitos), Upstash (cache).
- Conceitos de passagem: banco é o "HD" e cache é a "RAM" (dado que expira); RAG busca trechos em banco vetorial (pgvector no Postgres); no nível enterprise, GCP Cloud Run, Cloud Scheduler e Cloud Tasks.
- Arquitetura alinhada ao negócio; terceirizar o que não é núcleo (ex.: auth).

**Estrutura do spec (como ele descreve o slide; reconstruído da fala)**
```text
1. Spec    -> intenção, comportamentos, contratos, casos de uso
2. Plan    -> o que vai acontecer, riscos, ordem de execução
3. Build   -> agentes implementam contra o spec (implementa -> confere no spec -> implementa)
4. Verify  -> confere se está de acordo; se sim, marca verde e fecha a etapa
```

**Uso no cérebro do Marcos / Comercial:** antes de criar ou alterar um agente `comercial-*` ou uma skill, escrever um mini-spec (em `comercial/` ou ao lado do agente):
- Intenção: o que o agente resolve.
- Comportamentos: lê X, propõe Y, nunca grava sem o sim.
- Contratos: quais tools MCP pode usar.
- Casos de uso: frases do Marcos que o acionam.
- Verify: como testar sem tocar em lead real.
- Mesmo roteiro para mudanças grandes no cérebro (reorganizar pastas, nova régua em `mensageria/`).

**Cuidado:**
- "Spec resolve alucinação" é exagero: reduz, não elimina. Revisão humana antes de escrever no CRM continua obrigatória.
- Plano gratuito de serviço de terceiro muda; conferir antes.

Fonte: [transcrição F41](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F41_43.md)

---

### F42: Docs: a documentação como memória viva do projeto

**O que ensina**
- Criar `docs/` com subpastas para a documentação do projeto.
- Criar um **hook** que, depois de cada ação, lembre o Claude de verificar se algum documento precisa ser atualizado. Compensa cansaço e esquecimento.
- Ganho: "continue de onde parei" funciona no dia seguinte, porque o Claude lê spec e docs. Também facilita vender o projeto ou passar a outro dev.

**Estrutura (reconstruído da fala)**
```text
docs/
  spec/        # plano mestre
  decisoes/    # ADRs (ver F43)
  ...          # demais documentos por tema
```

**Uso no cérebro do Marcos / Comercial:**
- O papel de `docs/` já é feito por `comercial/CONTEXT.md`, `mensageria/CONTEXT.md` e `comercial/aprendizados.md`.
- Falta o lembrete: depois de editar agente ou skill do Comercial, perguntar se `comercial/CONTEXT.md` ou `aprendizados.md` precisa mudar (só lembrar, não editar sozinho). Ver em F49 por que o evento `Stop` é melhor que "depois de cada ação".

**Cuidado:** hook que manda atualizar docs automaticamente pode gravar dado de lead em nota. O lembrete deve citar a regra "dado de lead fica no CRM".

Fonte: [transcrição F42](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F42_44.md)
