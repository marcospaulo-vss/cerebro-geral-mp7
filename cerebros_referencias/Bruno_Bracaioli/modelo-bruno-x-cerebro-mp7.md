---
tipo: analise
cerebro: bruno-bracaioli
atualizado: 2026-10-20
fonte: 50 gravações do Claude Code Architect (todas lidas em 2026-10-20) e o sistema atual em .claude/
---
# Modelo do Bruno x cérebro MP7: o que bate, o que falta e a estrutura proposta

Voltar: [[cerebros_referencias/Bruno_Bracaioli/MAPA_MENTAL|Mapa mental]] · [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Perfil]] · [[cerebros_referencias/Bruno_Bracaioli/aplicacao-participa|Aplicação no Comercial]]

Em uma frase: o modelo do Bruno é **cinco peças, cada uma com um trabalho só** (CLAUDE.md, skill, subagente, hook, MCP), operadas por um humano que decide e aprova; o cérebro MP7 já segue esse desenho e é mais seguro que o próprio Bruno, mas falta a parte de **continuidade** (notas antes de compactar, revisor de contexto limpo, teste de descoberta) e **descrições que digam quando não usar**.

## 1. O modelo dele em cinco peças

A regra de bolso que ele repete do aulão (F03) às imersões (F16, F18, F26):

| Peça | Trabalho | Quando usar | No cérebro MP7 |
|---|---|---|---|
| CLAUDE.md | O que precisa estar presente sempre | Mapa curto, até 200 linhas, aponta onde está a informação | `CLAUDE.md` raiz (mapa de pastas) |
| `.claude/rules/` | Regra de uma área, carrega só quando mexe nela | Quando o CLAUDE.md começa a crescer | Não existe |
| Skill | Método que se usa quando a tarefa pede | "Deu certo uma vez, vira skill"; testar em sessão nova | 11 skills (projeto + usuário) |
| Subagente | Tarefa com começo e fim e contexto isolado | Pesquisa, varredura, revisão; separado por risco | Nenhum ativo (os `comercial-*` foram arquivados) |
| Hook | O que tem de acontecer sempre, sem depender da memória do modelo | Segredo, trava de negócio, lembrete no fim | `guard.js` e `dado-nao-instrucao.js` |
| MCP | Acesso a sistema de fora | Oficial primeiro; próprio só quando o oficial não traz o dado | CRM `comercial`, `clint`, Slack, Gmail, Agenda, Drive, ClickUp, ActiveCampaign |

Por cima das peças fica o **humano arquiteto**: conversa antes, pede o plano, aprova, e só então o Claude executa (F03, F32). Nas imersões ele mesmo fura isso o tempo todo (aprova sem ler, tira travas para ganhar tempo); vale o que ele diz, não o que ele faz ao vivo.

Detalhe de cada peça: [[cerebros_referencias/Bruno_Bracaioli/frameworks/02-configuracoes-e-settings|02 Configurações]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes|03 Skills]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes|04 Hooks]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp|05 Multi-agents e MCP]].

## 2. Os padrões que fazem o modelo funcionar

1. **Notas antes de compactar** (F15, F19, F20, F24). Antes do `/compact`, pedir um `notes.md` com achados, decisões, status e próximo passo; retomar com "leia o notes e siga daqui". Ele compacta por volta de 200 mil tokens ou ao fim de cada tarefa. Motivo: em contexto longo o modelo perde o meio da conversa. → [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo|08 Sessão]]
2. **Hook Stop de continuidade** (F24, F26). No fim da resposta, se o `git status` mostra mudança fora das notas, o hook devolve ao Claude mais um turno para atualizar notas e spec; tem proteção contra laço e fica quieto quando não há pendência. → [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes|04 Hooks]]
3. **Revisor de contexto limpo** (F04, F09, F10). Quem escreveu não aprova: a sessão que fez o código "acha óbvio que passa". A revisão vai para subagente ou sessão nova.
4. **Deu certo vira skill, testada em sessão nova** (F09, F15, F21, F27). Faz à mão até acertar, pede "crie uma skill com todos os aprendizados", abre sessão nova e testa. Skill gerada de conversa congela o caso; pôr um passo que confere o que já existe antes de criar (F15).
5. **Descrição diz quando usar e quando não usar** (F06, F16). Nome e descrição de toda skill e agente entram em toda conversa; nomes parecidos confundem. Três exemplos de uso ajudam.
6. **Subagente por risco** (F09). Buscar (Sonnet, só leitura), analisar (Opus, só leitura), editar (Sonnet, com permissão e hook). Ferramenta mínima: agente de leitura não ganha nada que escreve.
7. **MCP à prova de erro** (F07, F08, F12, F13, F14). Começa só com leitura; a descrição da tool é o manual; resposta grande vem com janela de datas, limite ordenado por relevância e aviso "há mais N"; teste de descoberta (pedir a tarefa sem citar a tool); prévia antes da escrita; reconectar depois de mudar o esquema.
8. **Nasce pausado** (F06, F13, F22, F24, F28). Tudo que gasta é criado parado, com resumo e "posso confirmar?", e só uma pessoa ativa. → [[cerebros_referencias/Bruno_Bracaioli/frameworks/11-operacao-autonoma-e-gate-humano|11 Operação autônoma]]
9. **Spec em ondas, teste antes do código** (F10, F11, F19, F23). Pesquisa em paralelo, "crie apenas a spec", implementação em sessão limpa, critério de pronto antes de cada onda. Paralelismo com worktrees falhou ao vivo (F21, F25): sequencial no caminho crítico. → [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development|06 Spec]]
10. **Mensageria só por API oficial** (F05, F24, F29). Até 2 mensagens de Marketing por número por dia; Utilidade sem floreio e ligada a algo que a pessoa fez; a Meta reclassifica depois de aprovado; etiqueta no app não gera webhook, então a qualificação mora no CRM. → [[cerebros_referencias/Bruno_Bracaioli/frameworks/10-mensageria-meta-e-whatsapp|10 Mensageria]]

## 3. Faz sentido para o que você usa hoje?

**Sim, na arquitetura; não, na operação autônoma.**

- **Bate:** CLAUDE.md como mapa, agentes que só preparam, escrita no CRM em `ask`, hook de segredo. O seu cérebro já está no desenho dele.
- **Você é mais seguro que ele:** deny e trava do `.env` (ele tira ao vivo, F10, F23, F26), `ask` em toda escrita do CRM, Slack, Gmail e ActiveCampaign (ele usa "sempre permitir"), trava de CPF e celular, trava de `empresa/` e o `dado-nao-instrucao.js` contra instrução escondida em conversa lida, que ele não tem.
- **Não serve agora:** a agência que roda sozinha (Ultron, runner com `claude -p`, agentes 24 h na VM). A mensageria tem gate humano por natureza (LGPD, política da Meta, revisão antes da Infobip); o que serve dali é o gate (prévia, confirmação, nasce pausado) e a ideia de interface que só enfileira, para quando houver automação agendada só de leitura.
- **Falta:** continuidade (notas e hook Stop), revisor limpo, "não use" nas descrições, modelo declarado em cada agente, teste de descoberta das skills e do MCP do CRM.

## 4. Comparação peça por peça

| Bruno | Cérebro MP7 hoje | Situação | O que fazer |
|---|---|---|---|
| CLAUDE.md curto que aponta (F03, F36) | `CLAUDE.md` mapa de pastas | igual | Manter; nunca `/init` |
| `.claude/rules/` por área (F07, F23) | Regras de mensageria espalhadas em skills e memória | falta | Avaliar `rules/mensageria.md` e `rules/comercial.md` (conferir na documentação como a regra declara a pasta) |
| Lista "o que não fazer" que cresce com o erro (F23) | Regra 0 dentro das skills; `comercial/aprendizados.md` | parcial | Uma seção de proibições aprendidas num lugar só |
| `deny` do `.env` (que ele tira) | `deny` + `guard.js` também no terminal | mais seguro | Manter |
| Segredo fora do `.env` | Chave do ActiveCampaign em `~/.config/activecampaign` | falta | Proteger esse caminho no `deny` e no `guard.js` |
| `git push` com revisão (diz) | `git push` comum passa sem pergunta | falta | `ask` para push (diff abaixo, você cola) |
| Modelo por agente; `opusplan` (F09, F34) | Nenhum agente ativo | falta | Todo agente novo declara `model:` |
| Ferramenta mínima (F07) | Os antigos `comercial-*` tinham `Bash` | regra | Agente novo sem terminal, salvo justificativa escrita |
| Descrição com "não use" (F06, F16) | Só "Use quando" | parcial | "Não use para X (use Y)" nos pares que competem |
| Revisor de contexto limpo (F04, F09) | Não há | falta | Agente `revisor-de-disparo` (abaixo) |
| Hook Stop de continuidade (F24) | Não há | falta | Versão para `comercial/` e `mensageria/` |
| Notas antes do `/compact` (F20, F24) | `00_STATUS_PROCESSO_*.md` só nas transcrições | parcial | Ritual de sessão (abaixo) |
| Teste de descoberta (F08) | Não há | falta | Rodar uma vez por skill e por agente |
| Pre-flight contra duplicar (F15) | `email-activecampaign` não confere o que já existe | falta | Passo 0: listar campanhas e listas do dia antes de criar |
| Resposta de MCP com limite e aviso (F12, F13) | Não se sabe se o MCP do CRM trunca | a conferir | Pedir a quem mantém o MCP `comercial` |
| Nasce pausado, prévia e confirmação (F07, F28) | MCP `comercial` exige confirmar; revisão antes da Infobip | igual | Levar o mesmo padrão ao ActiveCampaign (rascunho ou agendado) |
| Teto de gasto (F15, F50) | `arte-mensageria` com autorização permanente de crédito | parcial | Teto diário e registro do gasto |

## 5. Estrutura proposta

### 5.1 Skills (poucas, cada uma com um trabalho)

| Grupo | Skill | Estado | Mudança proposta |
|---|---|---|---|
| Mensageria | `whatsapp-template-utility`, `arte-mensageria`, `email-activecampaign`, `registro-disparo-api` | existem | "Não use" entre elas; pre-flight no e-mail; limite de 2 Marketing por dia no template; teto de crédito na arte |
| Estratégia | `estrategia-ladeira`, `estrategia-erico`, `conselho-de-especialistas` | existem | "Não use" entre as três |
| Cérebro | `registrar-pessoa` | corrigida | nada |
| Construção | `arquiteto-claude-spec`, `-hooks`, `-mcp` | criadas por outra sessão | **Juntar numa só**, `arquiteto-bruno`, que aponta para os frameworks 04, 05, 06, 10 e 11 em vez de copiar. As atuais têm problemas: a de hooks roda formatador baixado na hora em todo `.md` (reformataria as notas) e diz que o Stop não bloqueia; a de MCP instala para todos os projetos e põe servidor de produção sem autenticação; a de spec não tem a etapa de verificação |
| Sessão | `fechar-sessao` | nova | "Vou compactar": grava notas (decisões, status, próximo passo) no arquivo do tema e diz o que fazer na retomada |

### 5.2 Agentes

Os três `comercial-*` foram arquivados em 2026-10-20, quando o Marcos deixou o Comercial ([[arquivo/comercial/README|arquivo]]). Proposta para o foco novo (automação e mensageria):

| Agente | Papel | Ferramentas | Modelo |
|---|---|---|---|
| `revisor-de-disparo` (novo) | Revisa copy, template e régua **antes** do disparo, com contexto limpo: categoria Utilidade x Marketing, limite por dia, promessa, LGPD, CDC | Só `Read` | opus |
| `pesquisador` (novo, opcional) | Pesquisa de documentação, ferramenta ou API antes de uma spec, devolvendo só o resumo com fontes | `Read`, `WebSearch`, `WebFetch` | sonnet |

### 5.3 Hooks e travas

- `guard.js` (existe): acrescentar o caminho `~/.config/activecampaign`.
- **Stop de continuidade** (novo, desenho do F24): se o `git status` mostra mudança em `comercial/` ou `mensageria/` fora de `aprendizados.md`, pede uma vez para conferir se há aprendizado a registrar; silencioso sem mudança; nunca repete.
- **PostToolUse "sincronizar mapa"** (novo, F42): ao editar `.claude/agents/` ou `.claude/skills/`, lembra de atualizar o `.claude/README.md` e o `CLAUDE.md`.
- `settings.json` (só você edita): `ask` para `git push`; `deny` para ler `~/.config/activecampaign`.

### 5.4 Conexões (MCP)

- **Leitura livre, escrita com prévia:** CRM `comercial` (escritas já em `ask`), `clint` (só leitura), Slack, Gmail, Agenda, Drive e Planilhas, ClickUp, ActiveCampaign. Escritas novas de ClickUp e Agenda ainda não estão em `ask`.
- **Pedir ao dono do MCP do CRM:** limite e ordem por prioridade com aviso "há mais N" nas listagens (`negocios_por_etapa`, `sem_proximo_passo`, `desempenho`), como o Bruno corrigiu no dele (F12, F13).
- **MCP próprio:** só se aparecer um dado que nenhum conector traz (ex.: status de entrega da Infobip por disparo). Começar só com leitura.
- **Depois de mexer em conector:** `/exit` e `/resume` (F20); conferir no claude.ai que nenhuma tool de escrita está em "sempre permitir".

### 5.5 Ritual de sessão

1. Uma tarefa por sessão; um lead por sessão no Comercial.
2. Perto de 200 mil tokens ou ao fim da tarefa: `fechar-sessao`, depois `/compact` ou sessão nova.
3. Algo deu errado e a sessão "travou no erro": sessão nova para diagnosticar.
4. Fluxo aprovado três vezes, ou aprovado uma vez e importante: vira skill, testada em sessão nova.

## 6. Não adotar (resumo)

Lista completa com as gravações em cada nota de módulo. Os principais: tirar `deny` ou hook de segredo para destravar (F10, F23, F26); "sempre permitir" em tool que escreve ou gasta (F09, F16, F22); runner sem permissões (material SPEC-000); push direto na main (F15, F24); API não oficial de WhatsApp, vários números para fugir do limite e template de "pendência" (F04, F05, F24); trocar o país do anúncio para fugir da verificação (F17, F22); orçamento decidido ou confirmado por voz (F15, F28); worktrees e muitas sessões em paralelo no cérebro (F21, F25).
