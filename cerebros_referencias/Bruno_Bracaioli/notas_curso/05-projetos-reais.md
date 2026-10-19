---
tipo: nota
curso: claude-code-architect
modulo: "Módulo 5 Construindo Projetos Reais com Claude Code (F47 a F49)"
atualizado: 2026-10-19
---

# Módulo 5: Construindo Projetos Reais (F47 a F49)

Mapa: [[cerebros_referencias/Bruno_Bracaioli/notas_curso/00-mapa-das-aulas|00-mapa-das-aulas]]. Índice bruto: [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|índice do curso]].

Leitura: as 3 transcrições inteiras. F49 é demonstração ao vivo, gravada de madrugada, com improviso e erro de digitação; o Whisper picotou trechos. Comandos e configurações abaixo são citação da fala ou reconstrução, nunca arquivo lido na tela. Nenhum comando, link ou repositório do curso foi executado ou aberto.

## Visão do módulo

- **F47:** ambiente (VS Code, WSL no Windows), instalação e o `settings.json` mínimo (`opusplan` + flag de Agent Teams).
- **F48:** comandos do Claude Code, com destaque para `/context`, `/rewind`, `/btw`, `@arquivo` e a lição "não encha o projeto de skills, MCPs e agentes".
- **F49:** quatro projetos em paralelo, cada um numa sessão. Método fixo: conversar com Opus, `/plan` + ultrathink, spec, implementar, atualizar docs.
- A versão anterior desta nota falava em "conflitos de merge" e "UTF-8"; isso não aparece nas aulas e foi retirado.

---

### F47: Preparando o ambiente: VS Code, WSL e Claude Code

**O que ensina**
- VS Code com as extensões recomendadas (Python, Node/JS/TS, GitHub, Markdown, Docker) e terminal integrado.
- No Windows, a Anthropic recomenda **WSL (Ubuntu)**: o Claude Code foi feito para terminal Linux.
- Passos: instalar WSL, criar senha sudo, atualizar o sistema, instalar Node (o npm vem junto), instalar o Claude Code, conferir versões; Python 3, venv e pip se o projeto for Python.
- Navegação: `cd /mnt/c/...`, `ls -a` (ocultos, como `.claude`), `cat` para ver, `nano` para editar.
- Na primeira execução, `claude` pergunta se confia na pasta e pede login na conta.
- Com `opusplan`, quem responde no dia a dia é o Sonnet; o modo automático (Shift+Tab), segundo ele, só aparece com Opus, e com `opusplan` o Sonnet fica pedindo permissão (mais cliques, mais economia). Sonnet + `/plan` faz o Sonnet planejar e perde-se o Opus no plano.
- `/effort` escolhe o nível de raciocínio; "ultrathink" no texto ativa o máximo.

**Comandos (citados quase literais; reconstruído da fala, conferir na documentação atual, porque hoje o instalador nativo é o recomendado e o npm pode estar obsoleto)**
```bash
wsl --install
wsl
sudo apt update && sudo apt upgrade -y
# instalar Node.js (comando "no material", não aparece na transcrição)
node --version
npm --version
npm install -g @anthropic-ai/claude-code
claude --version
python3 --version
pip3 --version
cd /mnt/c/Projects/business_dossier
ls -a
cd .claude
cat settings.json
nano settings.json      # salvar: Ctrl+O, Enter; sair: Ctrl+X
claude
```
```json
{
  "model": "opusplan",
  "env": { "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1" }
}
```
Atalhos citados: Shift+Tab (alternar plan/auto), `/model`, `/effort`, "ultrathink", Ctrl+C duas vezes para sair.

**Números (duvidoso):** "auto mode só com Opus".

**Uso no cérebro do Marcos / Comercial:**
- O Marcos usa Mac: WSL não se aplica. Vale VS Code ou `cat`/`nano` para revisar `.claude/settings.json`.
- `opusplan` como padrão do cérebro é bom equilíbrio: plano com Opus para tarefa estrutural (novo agente, reorganização), execução barata.
- Os pedidos de permissão do Sonnet são desejáveis no Comercial (confirmação antes de escrever).

**Cuidado:**
- Não rodar comando de instalação copiado do curso sem conferir a fonte oficial da Anthropic.
- Senha de `sudo` nunca em prompt ou arquivo.
- Flag experimental só depois de entender o impacto em custo e em acesso a ferramentas.

Fonte: [transcrição F47](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F47_49.md)

---

### F48: Principais comandos do Claude Code

**O que ensina**
- CLI, VS Code e Desktop dão resultado parecido; o Desktop tem menos comandos.
- Comandos demonstrados (reconstruído da fala, conferir na documentação atual):

```text
/resume    retoma conversa anterior ("parei às 2h, volto de manhã"); não existe no Desktop
/init      analisa o projeto e cria ou reescreve o CLAUDE.md (não cria o resto de .claude/)
/clear     zera o histórico; use a cada tarefa nova
/compact   resume o histórico dentro da mesma tarefa longa
/context   uso da janela por categoria: system prompt, tools, custom agents, memory files,
           skills, MCP tools, messages (a que mais cresce) e espaço livre
/memory    mostra e abre os arquivos de memória (usuário x projeto) para enxugar
/config    painel: auto-compact, thinking, fast mode, checkpoints, modo de permissão padrão,
           respeitar .gitignore, canal de auto-update, Claude in Chrome, team mode
/rewind    volta conversa E código a um checkpoint (cada pergunta/resposta é um)
/agents    lista e cria subagentes
/help      lista tudo (vistos ali: /export, /doctor, /diff, /fast, /hooks, /ide,
           /login, /logout, /permissions, /color)
!comando   roda shell direto, sem passar pelo Claude
@arquivo   ancora um arquivo na mensagem
/btw       pergunta lateral que responde sem interromper a tarefa
&          dispara algo em segundo plano (duvidoso)
```
- **Lição do `/context`:** não encher o projeto de tools, skills, MCPs e agentes. "30 skills que vão transformar seu Claude" é marketing. Só o necessário.
- Skill do projeto vira comando: com a skill `commit` copiada, aparece `/commit`.
- Ajustes que ele fez no `settings.json`: ligar memória automática do projeto e uma consolidação de memória ("auto dream"); remover a variável de "desabilitar tráfego não essencial", porque, segundo ele, corta avisos e atualizações.
- Auto-compact: deixar em "auto"; limiares manuais altos podem aumentar o gasto, segundo o próprio aviso da ferramenta.

**Configuração (nomes como ele falou, incertos; reconstruído da fala, conferir na documentação atual antes de usar)**
```json
{
  "model": "opusplan",
  "autoMemoryEnabled": true,
  "autoDreamEnabled": true
}
```
Variável que ele removeu (conferir efeito real): `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`.

**Números (duvidoso):** system prompt de cerca de 5.900 tokens; 200 mil no Sonnet e 1 milhão no Opus "com telemetria".

**Não adotar:** **rodar `/init` no cérebro.** Ele reescreveria o CLAUDE.md curado da raiz. No máximo pedir sugestão em texto e comparar à mão.

**Uso no cérebro do Marcos / Comercial:**
- **`/context` periódico:** medir quanto skills, agentes `comercial-*` e MCPs (CRM, Slack, ClickUp, Gmail, Drive, Calendar) pesam antes de qualquer mensagem; desligar por projeto o que não é usado no dia a dia.
- **`/rewind`** quando um agente propôs algo errado e a conversa seguiu. Atenção: **não desfaz** o que já foi escrito no CRM via MCP.
- **`/btw`** para perguntar "o que você está fazendo?" numa preparação de reunião longa.
- **`@comercial/CONTEXT.md`** ou **`@comercial/aprendizados.md`** para trazer o contexto certo sob demanda, em vez de pôr tudo no CLAUDE.md.
- **`/resume`** para retomar a preparação de reunião do dia anterior.
- Memória automática: preferir a regra manual atual (`comercial/aprendizados.md`, revisado pelo Marcos).

**Cuidado:**
- `!` executa shell sem o filtro do modelo.
- Memória automática e "auto dream": risco de LGPD (trecho de conversa de lead persistido fora do CRM) e de memória desatualizada. Revisar com `/memory`.
- Auto-update ligado é bom para correções de segurança.
- `/export` de conversa com dado de lead gera arquivo com dado pessoal: nunca no repositório.

Fonte: [transcrição F48](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F48_50.md)

---

### F49: Criando 5 projetos simultaneamente com Multi-Agent Teams

Demonstração ao vivo: várias sessões do Claude Code abertas, uma por projeto, cada uma num diretório criado a partir do starter pack do autor. Quatro projetos são identificáveis (dossiê de empresa, scanner de repositório, carrossel, matriz competitiva); o quinto não fica claro na transcrição.

**Método que se repete em todos**
1. Trocar para Opus (`/model`) e **conversar antes do `/plan`** ("não quero desperdiçar token com o planejamento").
2. Descrever input e output de forma explícita ("input: link do site; output: arquivos").
3. Fechar o prompt com: "primeiro vamos apenas conversar sobre isso; ato seguinte ativarei o plan mode para criar o spec-driven development de implementação step by step" + `ultrathink`.
4. O Claude devolve riscos e perguntas de escopo. **Decisão de negócio é do humano**; nas técnicas dá para responder "use o recommended".
5. `/plan` + ultrathink, spec, implementar.
6. Atualizar README e docs; `/commit` (comando do template).

**Projeto 1: dossiê de empresa (00:00 a 11:00)**
- Subagentes em paralelo: pesquisador web, dados oficiais e redes, decisores, presença social e um compilador que gera o dossiê em `.md`.
- O Claude apontou o "elefante na sala": LinkedIn não tem API pública. V1 sem LinkedIn, só busca pública. Perguntas: escopo (Brasil first ou global), uso de CNPJ, produto ou ferramenta pessoal, repo novo.
- Resultado: `/dossie <url>` gerou o dossiê; um subagente não achou o CNPJ e outro achou (redundância entre agentes funcionando).

**Projeto 2: scanner de repositório (11:00 a 21:00)**
```bash
# reconstruído da fala (WSL), conferir; não executar
mkdir /mnt/c/repo_scan && cd /mnt/c/repo_scan
cp -r /mnt/c/claude-code-starter-pack /mnt/c/repo_scan    # errado: copia a pasta dentro da pasta
cp -r /mnt/c/claude-code-starter-pack/. /mnt/c/repo_scan  # certo: "/." copia só o conteúdo
ls -a
```
- Padrões que o Claude devolveu: "sandbox não é negociável" (repo desconhecido é input hostil, nada de `npm install` dele); scanner determinístico primeiro ("rápido, barato, reproduzível") e agentes por cima; seis revisores paralelos, cada um com um ângulo; saída em Markdown e JSON normalizado.
- Regra que ele tentou gravar na memória (com o atalho `#`, que pode ter mudado; o caminho seguro é editar o CLAUDE.md ou usar `/memory`):
```text
Sempre antes de começar a codar uma task, planeje e crie spec driven development
e ADR (decisão de arquitetura), e documente o que foi feito e o que será feito.
```
- Ele pensou em fazer disso um hook e desistiu: lembrar a cada execução "preenche o contexto com informação que não precisa". Regra permanente vai no CLAUDE.md, não em hook.

**Projeto 3: carrossel de Instagram (21:00 a 48:00)**
```bash
# reconstruído da fala, conferir
python3 -m venv venv
source venv/bin/activate
```
- Um ambiente virtual por projeto; `/color` muda a cor da sessão para distinguir terminais; `/init` não foi usado porque o projeto estava vazio.
- Fluxo: tema -> subagente escolhe a notícia de maior potencial -> agente gera JSON dos slides -> agente com a skill de carrossel (fonte, dimensões, cores) faz o design -> script converte em PNG (Playwright) -> agente de legenda (máx. 5 hashtags) -> saída versionada em `images/carrossel/<tema>/v<n>/`.
- Referência visual: exemplos numa pasta `exemplos/`, citados com `@arquivo`.
- Credencial de imagem no `.env` (linha `OPENAI_API_KEY=`, valor omitido); `!nano` não funciona dentro do Claude (editor interativo).

**GitHub: MCP x CLI, contexto e permissões (40:00 a 58:00)**
- Criou `.mcp.json` na raiz (conteúdo não aparece) e aceitou "use este e todos os futuros servidores MCP do projeto". Depois percebeu que o `gh` (CLI oficial, já autenticado) resolvia sem MCP.
- Antes do primeiro commit: decidir público ou privado e criar `.gitignore`. O próprio Claude lembrou de rotacionar o token do GitHub exposto na sessão.
- Um hook do template bloqueou a mensagem de commit por conter `docker run` (falso positivo de PreToolUse por padrão de texto).
- Mediu o contexto com `/context` e, perto de 145 mil tokens, pediu "atualize a doc com o que você fez e com o próximo passo", saiu com `/exit` e abriu sessão nova ("onde paramos?").

**Projeto 4: matriz competitiva (51:00 a 1:08:00)**
```json
{
  "env": { "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1" },
  "model": "opusplan",
  "autoMemoryEnabled": true
}
```
(reconstruído da fala, nomes ditos de memória, conferir na documentação atual; mudança no settings só vale em sessão nova)
- Resultado: análise de cinco concorrentes. Com `opusplan`, "fica pedindo permissão toda hora"; ele aceita "porque é mais barato".

**README e hook de documentação (1:08:00 a 1:16:46)**
```text
Criar um hook PostToolUse que lembre o Claude da sessão de verificar se ele precisa
atualizar a documentação com o que foi feito e com o que falta. A regra é atualizar
depois de finalizar uma task ou sessão. O hook só é o suficiente ou precisa também
de uma skill? (ultrathink)
```
- O resultado não aparece. Observação de leitura: para "ao finalizar task ou sessão" o evento certo é `Stop` (ou `SessionEnd`), não `PostToolUse`, que dispara a cada ferramenta e cai no ruído que ele mesmo apontou. Conferir os eventos na documentação atual.

**Não adotar:**
- "Deixar o settings mais permissivo depois" e pensar em apagar hooks de segurança porque bloqueiam comando: ajustar a permissão específica, nunca remover o bloqueio geral.
- Aceitar "todos os futuros servidores MCP do projeto" sem ler o `.mcp.json`.

**Uso no cérebro do Marcos / Comercial:**
- **Dossiê de prospect PJ:** agente `comercial-dossie` (ou ampliar `comercial-reuniao`) para escritório de advocacia ou contabilidade antes da reunião: site, CNPJ em fonte pública, presença digital, se já fala de holding. Especialistas em paralelo, compilador no fim. O dossiê fica na conversa; o útil vai como nota no CRM (`comercial_adicionar_nota`, com confirmação). Só o roteiro genérico vira skill.
- **Conversar com Opus antes do `/plan`** para qualquer agente ou skill nova do Comercial; acrescentar ao fluxo: "antes de criar ou alterar `comercial-*` ou skill, escrever objetivo, entradas, saídas e limites em 5 linhas".
- **Carrossel de holding** em `conteudo/` + `marca/`: pauta (holding, sucessão, ITCMD), JSON de slides, render com as cores e fontes de `marca/` (fonte única, sem duplicar na skill), legenda no tom de voz, versão por pasta (`v1`, `v2`).
- **Matriz competitiva** em `negocios/` para resposta a objeção ("por que vocês e não o escritório X").
- **Handoff por contexto:** perto do limite, atualizar a nota de status, sair e retomar em sessão nova.
- **Hook `Stop`** com mensagem curta: "houve aprendizado de venda? registre em `comercial/aprendizados.md`; fato novo de pessoa? use registrar-pessoa". Implementar com `update-config` e revisão do Marcos.
- Perguntar "existe CLI oficial?" antes de instalar MCP novo: menos superfície de credencial.

**Cuidado:**
- Scraping de LinkedIn viola termos; só busca pública. CNPJ e sócios são públicos, mas juntar num perfil de pessoa física é tratamento de dado pessoal (LGPD).
- Scanner de repositório de terceiro: nunca instalar dependência nem rodar script do repo analisado; prompt injection pode vir no README. Escanear repo alheio fica na análise estática.
- Chave de API só no `.env` (ignorado pelo git); geração de imagem tem custo por chamada. Token exposto em sessão: rotacionar.
- Conteúdo jurídico errado sobre holding é risco de reputação: revisão humana antes de postar. Rosto de pessoa só com autorização.
- Agent Teams e vários subagentes com web fetch multiplicam tokens e pedidos de permissão.

Fonte: [transcrição F49](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F49_51.md)
