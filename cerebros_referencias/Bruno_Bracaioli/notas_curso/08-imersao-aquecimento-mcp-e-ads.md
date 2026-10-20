---
tipo: nota
curso: claude-code-architect
modulo: "Imersão AgêncIA, lives de aquecimento (F06 a F17)"
atualizado: 2026-10-20
---

# Imersão AgêncIA: aquecimento com MCP, skills, agentes e Ads (F06 a F17)

Voltar: [[cerebros_referencias/Bruno_Bracaioli/notas_curso/00-mapa-das-aulas|00-mapa-das-aulas]] · [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives|07 Lives]] · [[cerebros_referencias/Bruno_Bracaioli/notas_curso/09-imersao-agencia-partes-1-a-3|09 Imersão Partes 1 a 3]] · [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|índice do curso]].

Frameworks ligados: [[cerebros_referencias/Bruno_Bracaioli/frameworks/02-configuracoes-e-settings|02 Configurações]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes|03 Skills]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes|04 Hooks]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp|05 Multi-agents e MCP]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development|06 SDD]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/07-meta-team-agents-trafego|07 Meta Team Agents]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo|08 Sessão]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites|09 Segurança]].

Estado em 2026-10-20: as 12 gravações lidas por relatório. Comandos e configurações são reconstruídos da fala (conferir na documentação atual); nenhum comando, link, repositório ou MCP do curso foi executado ou conectado. Nomes de alunos omitidos.

## Visão do bloco

- São as **lives públicas de aquecimento** antes da Imersão AgêncIA "do dia 20" (de junho). Cada uma mistura conteúdo, demonstração ao vivo e venda do ingresso. Os preços e lotes citados são oferta, não dado.
- **Ordem real não é a dos números.** Pela fala: F07 é a 1a live (CLAUDE.md e settings), F06 a 2a (skills, agentes, hooks, MCP na teoria), depois vem a live de "MCP do zero" (F10 + F11), e só então F09 (MCP oficial da Meta, que se diz "4a live" e cita a do MCP do zero como anterior). F08 também cria um MCP do zero, mas é outra live, mais simples (MCP de demonstração na Vercel). F12 + F13, F14, F15 e F16 + F17 seguem com os MCPs próprios de Meta, Google, Cloudflare e Instagram.
- **Partes da mesma live (confirmado pelo corte da frase):** F10 + F11, F12 + F13, F16 + F17. **F14 não repete F09**: o título é igual, mas o assunto é o MCP do Google Ads.
- **Ideias que atravessam o bloco:**
  - Descrição da skill e da tool é o "manual" do modelo; cabeçalho de toda skill e agente vai em toda sessão, então pouco e bem nomeado.
  - Toda ação que gasta nasce **pausada**, com **prévia e confirmação em dois passos** (`confirm=false` → `confirm=true`) e um ID de processo para acompanhar.
  - MCP próprio se constrói com spec, começa **só com leitura**, passa pelo **MCP Inspector**, separa dev (stdio) de prod (HTTP), e cada sessão longa termina num **`notes.md`** de passagem.
  - Quem escreveu não testa: revisão em sessão nova ou por outro agente.
  - Ao vivo, o autor quebra as próprias regras ("sempre permitir" em tudo, push direto na main, chave na tela). Isso está em **Não adotar**.

---

## Fundamentos e capacidades (F07, F06)

### F07: Live 08/06, "A agência que trabalha sozinha" + fundamentos (1a live)

**O que ensina**
- **Mapa de produtos:** Claude.ai = consultor (chat); Cowork = assistente pessoal (e-mail, agenda, navegação, conectores); Claude Code = engenheiro. Mesmo modelo por trás; o Code é "um paletó" que enriquece o prompt e lida melhor com comandos e MCP.
- **Anatomia:** sessão (tem ID; janela nova = sessão nova) e turno. Componentes: CLAUDE.md, skills, subagents (tarefa com começo e fim), MCP ("porta USB universal"), hooks (ações determinísticas). Pergunta-guia: "se ele faz uma vez comigo, consegue fazer sozinho?"
- **Superfícies:** CLI = poder máximo (scripts, vários agentes); VS Code com terminal integrado = o que ele mais usa; Desktop = porta de entrada; web e mobile limitados.
- **CLAUDE.md:** "o arquivo que todo mundo acha que entende e todo mundo cria errado". Vai em toda requisição, então menos de 200 linhas, regras estáveis. Níveis que somam: usuário (padrões gerais), projeto (versionado), subpasta (ele diz que está "sendo descontinuado" em favor de `.claude/rules`, opinião dele) e gerenciado por admin. Conteúdo do de projeto: o que é, tecnologias, servidor, MCPs usados em todo o projeto. `@caminho` referencia arquivo. CLAUDE.md (estável) é diferente da auto memory (viva, o Claude atualiza).
- **settings.json:** `model` padrão Sonnet; `opusplan` = Opus no Plan Mode e Sonnet na execução. Permissões `allow`, `ask`, `deny`; **deny sempre vence**. `settings.local.json` não vai para o GitHub.
- **Menor privilégio também economiza:** dar WebFetch a um agente que só resume faz ele "achar" que deve pesquisar, gasta token e piora o resultado.
- **Orquestrador do produto dele (Ultron):** conversa por voz, enfileira pedidos para agentes numa VM e monitora. Escrita em **dois passos**: chama a ferramenta com `confirm=false`, lê os detalhes (nome, orçamento) para o operador, e só com o "sim" chama com `confirm=true`. Leitura é livre e imediata.

**Para o Marcos**
- **Confirmação em dois passos no desenho da ferramenta**, não só na instrução: ferramenta de disparo (Infobip, ActiveCampaign) com modo prévia que devolve destinatários, quantidade, template e custo estimado, e só executa com `confirm=true`. Casa com o fluxo "revisão de API antes da Infobip".
- Revisar se algum `comercial-*` tem Bash sem necessidade (os três têm).
- Manter fora do CLAUDE.md o que muda (status, contagens); `.claude/rules` por pasta para regras só de `mensageria/` ou `comercial/`, testando antes.
- `opusplan` em sessões de planejamento de régua, se o gasto estiver alto.

**Não adotar**
- "Agentes autônomos 24/7, sem precisar mais da comanda" para disparo ou escrita no CRM; agente que "vê a tela" (pode levar conversa de WhatsApp para o contexto).
- "Tá começando, não se preocupa com permissões": não vale com CRM, Gmail, Slack e ClickUp conectados.
- Nomes de modelo e de configuração ditos de memória ("enable auto memory", compactação "a cada 100 mil tokens"): conferir antes.

Fonte: [transcrição F07](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F07_9.md)

### F06: MCP, Habilidades, Agentes, Ganchos e mais (2a live)

**O que ensina**

*Skills*
- Skill torna o Claude especialista de forma compartimentada. O Claude ativa sozinho, ou o usuário chama por `/nome`.
- Local `.claude/skills/<nome-descritivo>/SKILL.md`; o nome é o da pasta; o arquivo é sempre `SKILL.md`. Pode ter `scripts/` e `assets/`. Dois níveis: usuário e projeto (vai para o git).
- **Custo:** o cabeçalho de toda skill, todo agente e todo plugin vai em toda sessão. "Pacote de 70 skills" gasta token e "deixa o Claude mais burro" por excesso de opção.
- Anatomia: `name` igual à pasta; `description` objetiva e detalhada (o que faz e quando usar); corpo no imperativo ("para X, faça Y"); **exemplos de uso correto e de "não usar quando"** para desambiguar skills vizinhas; opcional `output format`. `disable-model-invocation: true` = só o usuário chama. `context: fork` existe, mas **ele não recomenda**: para isolar contexto, use subagente.
- O slide fala em instruções abaixo de 5 mil palavras; a orientação oficial costuma ser mais apertada (ver [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes|03 Skills]]).

*Subagentes*
- Contexto isolado para **tarefa com começo e fim em que só o resultado importa**. Evita "contexto sujo" que encarece a sessão e faz o Claude "começar a inventar".
- Desenho: agente gerente (sessão principal) + subagentes de pesquisa, resumo e verificação de fontes em paralelo. "A skill é uma habilidade; o subagente é um especialista": a metodologia vai na skill, atribuída ao subagente na criação. Criar com `/agents`. Nível de projeto tem prioridade.

*Hooks*
- PreToolUse e PostToolUse (SessionStart também existe), para ações que não dependem da decisão do Claude.
- Guarda: antes de Read, Bash ou Grep, conferir se o comando toca arquivo de credencial e barrar. Risco citado: o Claude imprimir a chave do `.env` numa conversa que o admin vê.
- Qualidade: lint depois de editar; o que ele mais usa é **"depois de editar certos arquivos, verificar se a spec precisa ser atualizada"**. Também aviso no Slack ao terminar e log de auditoria.

*MCP*
- "Um USB para IA"; a manutenção fica com quem publica. Três origens: oficiais, comunidade (às vezes gambiarra) e próprios. MCP de comunidade pode "hackear seu agente" (prompt injection, cadeia de suprimentos): verificar autor, uso e idade. `/mcp` lista, adiciona, remove e reautentica.

*Operação do Ultron*: "a campanha nasce pausada, sem gasto, até você ativar"; devolve ID de processo; análise a cada 3 dias; fallback de modelo de imagem; limpeza de contexto entre gerações em lote.

**Para o Marcos**
- **Auditar o peso fixo do cérebro:** contar skills, agentes `comercial-*` e plugins ativos; desligar o que não se usa. O inverso de "três vezes vira skill" também vale: skill não usada sai.
- **"Quando usar / não usar" nas descriptions** das vizinhas: `estrategia-ladeira` × `estrategia-erico` × `conselho-de-especialistas`; `whatsapp-template-utility` × `arte-mensageria` × `registro-disparo-api`; e os três `comercial-*`.
- **"Nasce pausado" como regra escrita** nos agentes e na skill `email-activecampaign`: tudo que gasta é rascunho ou agendamento pausado; só o Marcos ativa.
- `disable-model-invocation: true` em `registro-disparo-api` e `email-activecampaign`.
- Hook PostToolUse de consistência: ao editar `comercial/*.md` ou `mensageria/*.md`, lembrar `Home.md`, o `CONTEXT.md` e o cabeçalho `atualizado`. Só aviso.
- Reautenticar conectores por `/mcp` em vez de colar token em arquivo.

**Não adotar**
- Pacotes de skills, agentes ou plugins da internet; MCP de comunidade ou "online para testar" no mesmo Claude que acessa CRM, Gmail e Slack.
- Skill no nível de projeto com token, número de envio privado ou dado de lead (vai para o git).
- Afrouxar o deny do `.env` porque "o hook já cobre": manter as duas camadas.

Fonte: [transcrição F06](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F06_8.md)

---

## MCP do zero (F08, F10 + F11)

### F08: Criando um MCP Personalizado do Zero (demo na Vercel)

**O que ensina**
- MCP de demonstração com três tools (banner de texto, QR code a partir de link, cotação do dólar e do bitcoin), construído quase só por comando ao Claude Code, testado e publicado na Vercel.
- **Receita da live:**
  1. Dois guias de spec escritos antes: `guia-mcp-dev` (local, stdio) e `guia-mcp-prod` (Vercel, HTTP). A spec é o ativo; o código é gerado.
  2. Pasta nova → `claude` → confiar na pasta → `/init`.
  3. Copiar um "starter pack" enxuto (settings com segurança, poucas skills, hooks). Rodar `/init` de novo e **sair e reabrir a sessão** para o CLAUDE.md valer.
  4. Prompt curto apontando o guia com `@` + ultrathink + Plan Mode; responder às perguntas do plano.
  5. Validação em camadas: instalação, testes e auditoria de dependências → **MCP Inspector** (transporte stdio para dev; ele errou usando HTTP) → instalação local (`claude mcp add`) → **teste de descoberta**: pedir a tarefa em linguagem natural sem citar o MCP, para provar que a descrição da tool está boa.
  6. Produção em **diretório separado** (enviar o dev para a Vercel "não funciona"), nova spec, plano e deploy pelo MCP da Vercel já conectado. `/clear` entre fases.
  7. Pedir ao Claude o comando de instalação para terceiros.
- "O correto é ler o plano antes de aprovar" (ele pulou por já conhecer a spec).
- Monetização de MCP: autenticação que confere no banco se a assinatura está em dia; MCP interno para funcionários consultarem pedidos e estoque. Postar em rede social só por API oficial.

**Para o Marcos**
- **Teste de descoberta já:** perguntar "o que tenho para hoje no CRM?" ou "quanto gastou o último disparo?" sem citar ferramenta e ver se o Claude escolhe `comercial_atividades_do_dia` ou `registro-disparo-api`. Errou, ajustar a descrição.
- Em qualquer MCP próprio (mensageria, Infobip): versão local stdio com dados fictícios e versão remota em pasta separada, cada uma com spec. MCP Inspector como etapa obrigatória antes de ligar ferramenta que escreve. Conferir se a skill `arquiteto-claude-mcp` inclui Inspector e teste de descoberta.
- Reabrir a sessão depois de mexer no CLAUDE.md, em skills ou agentes.

**Não adotar**
- Aprovar plano sem ler e rodar em modo automático em qualquer coisa que toque CRM, WhatsApp, Infobip, ActiveCampaign ou git.
- Clonar repositório de terceiro direto na pasta (sobrescreveu o CLAUDE.md na live). Num cérebro com `guard.js` e deny, um starter pack pode trocar settings, hooks e skills sem aviso. Se quiser olhar, pasta isolada, ler tudo, copiar item por item.
- Apagar `.git` e remover remoto por comando para "limpar" o projeto.
- MCP de infraestrutura (Vercel) no mesmo Claude que acessa o CRM; MCP aberto "mesma URL para todos" com dado de lead.

Fonte: [transcrição F08](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F08_10.md)

### F10 + F11: MCP próprio de Meta Ads como Tech Provider (uma live em duas partes)

F11 começa exatamente onde F10 para (no teste de `get_insights`). F11 só tem fala até cerca de 28:15; depois a transcrição repete uma frase em loop até o fim, sem conteúdo.

**O que ensina (F10)**
- **Por que construir:** o MCP oficial da Meta não devolve os eventos de funil (visualização de página, add to cart, begin checkout, purchase). Critério: medir a lacuna de dados antes de decidir.
- **Meta Tech Provider:** credencial para o app agir em nome de outros usuários; exige conta de desenvolvedor, app revisado e BM verificada. Criação do app, caso de uso "API de Marketing", política de privacidade, termos, publicação. Token de usuário do sistema gerado nas configurações do negócio.
- Projeto a partir do starter pack, credenciais em `.env.local` (no `.gitignore`), ambiente virtual Python para isolar versões de biblioteca e de API.
- **Mudança no settings só vale em sessão nova** (ele corrige o nome da flag experimental de times de agentes e reinicia).
- **Prompt de partida:** objetivo + "crie e coordene agentes de pesquisa para depois criar um Spec Driven Development", **um tema por agente** (API de Marketing atual, fluxo OAuth, documentação de MCP no Claude Code) + stack de produção já dita (Supabase, Upstash, Vercel) + recorte do MVP ("por enquanto só MCP local, sem banco e sem cache") + ultrathink + Plan Mode + "crie o plan detalhado".
- O Claude abre 3 subagentes (30 a 34 consultas cada). Pelo `/btw` ("travou?") ele vê que o orquestrador avaliou os retornos e relançou o que falhou.
- Decisões do plano: escopo "**leitura + gestão segura**" (criar, editar, pausar; destrutivas exigem confirmação; criativos e pixel depois); OAuth embutido; lógica de domínio separada do transporte para migrar a produção sem reescrever; multi-cliente sem banco por enquanto.
- **"Lost in the middle":** depois do spec, encerrar e implementar em **waves** numa sessão nova, porque o contexto acumulado é reenviado a cada turno e o meio se perde.
- O Claude entregou 33 testes passando; ele mesmo aponta: "ele mesmo criou e ele mesmo testou"; o certo é outra sessão verificar.
- Teste no MCP Inspector: listar tools e rodar uma a uma.

**O que ensina (F11)**
- `get_insights` no nível certo ("object id" = nível do relatório); aparecem os eventos de funil que faltavam.
- **`notes.md` de passagem com status e decisões:** "crie um notes.md com o status atual, o que foi feito, para seguirmos depois". Ele manda registrar também a decisão de arquitetura ("o OAuth não depende de webhook") e o próximo passo.
- MCP do Supabase no `.mcp.json` do projeto, com autenticação pelo navegador; diagnóstico de MCP com falha pelo próprio `/mcp`.
- Prompt do spec de produção, em sessão nova: "Leia o notes.md e crie um plan de implementação de um SDD do MCP de produção, multi-tenant, Vercel, Supabase e Upstash, credenciais no `.env.local`. Ultrathink. Plan mode. **Crie apenas o SDD. A implementação será feita em outra sessão, com contexto limpo.**"
- Decisões: reaproveitar o núcleo Python no MVP e refatorar depois; API key por tenant; tokens criptografados e isolamento por tenant; App Review da Meta na fase 2; cron nativo da Vercel.

**Para o Marcos**
- **Critério "o MCP oficial traz o dado que eu preciso?"** antes de pedir conector novo (ActiveCampaign, Infobip): entregue, lido e clicado por mensagem, evento por lead. Se não trouxer, o caminho é um MCP próprio de **somente leitura**, como o `comercial`.
- **Prompt de partida com 2 ou 3 agentes de pesquisa e depois só o spec** para relatório de régua, painel de lives ou leitura do ActiveCampaign (combina com `arquiteto-claude-spec`).
- **`notes.md` com status, decisões e próximo passo** ao fim de cada sessão longa; os `00_STATUS_*.md` do cérebro ganham a parte de decisões. "Crie apenas o spec; implementação em outra sessão."
- Escopo "leitura + gestão segura com confirmação para destrutivas" como modelo para qualquer ferramenta que escreva em CRM, ClickUp ou ActiveCampaign.
- Separar fase 1 (uso próprio, leitura) de fase 2 (time, revisão e segurança).

**Não adotar**
- **Tirar o deny de leitura do arquivo de credenciais** "porque quero que ele acesse": aqui o `.env` continua bloqueado; a chave é lida pelo processo do servidor, não pelo Claude na conversa.
- Afrouxar a lista "ask" (git push, WebFetch geral) para parar de pedir permissão; no máximo liberar domínio específico de documentação.
- Mostrar chave na tela e "rotacionar depois"; token "nunca expira" com todos os escopos.
- MCP de banco com escrita no mesmo projeto sem `ask`.
- Confiar nos testes que o próprio Claude escreveu.

Fonte: [transcrição F10](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F10_12.md) · [transcrição F11](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F11_13.md)

---

## Meta Ads e Google Ads (F09, F14, F15)

### F09: Claude + Meta Ads MCP (oficial), de conversa a skill e a time de agentes

Pela fala, é a "4a live" da semana e vem **depois** de F10 + F11 (ele cita o "MCP do zero" como anterior).

**O que ensina**
- **Conectar o MCP oficial no app Claude:** URL do MCP remoto da central de ajuda da Meta → Customize → Connectors → "+" → OAuth escolhendo só a conta de teste. Leitura das contas e métricas por conversa.
- O conector do app Claude **não aparece no `/mcp` do Claude Code**, mas o Claude Code acha e chama mesmo assim.
- **Conversa vira skill com `/fork`:** abre outra linha da conversa sem estragar a original e, no ramo novo, pede "crie `.claude/skills/get-<cliente>-campaign-data` com base nesta conversa". Testa a skill em **sessão nova**. O ramo pode não aparecer logo no `/resume`.
- **Uma skill por cliente:** o agente é generalista e escolhe a skill do cliente; para outro cliente, duplica e troca os dados. Acesso às contas se escolhe no OAuth.
- **Especificidade economiza token:** dar o caminho exato do arquivo evita que a IA varra pastas para decidir onde salvar.
- **Time de 3 subagentes por risco**, criados em `/agents` → Generate with Claude → escopo projeto, e depois editados à mão:

```text
.claude/agents/
  meta-ads-data-fetcher.md     Sonnet, azul,     tools de leitura,           skills: get-<cliente>-...
  campaign-metrics-analyst.md  Opus,   verde,    só leitura,                 skills: run-analises-...
  meta-ads-campaign-editor.md  Sonnet, vermelho, edição + execução + MCP,    skills: run-edit-...
                                                 "sempre pedir permissão"
.claude/hooks/<nome>.sh        bloqueia ação do editor sem permissão (registrado no settings.json)
```
- `skills:` é campo próprio do frontmatter, não vai dentro de `tools:`. Há também `memory` com escopo de projeto e `color` por risco.
- Ele recusa que o Claude teste a skill que acabou de criar: "quem criou vai falar que funcionou".
- "O agente pode ser rebelde" e ignorar a instrução; por isso a regra crítica (permissão antes de aumentar orçamento) vai num **hook**.
- Teste de ponta a ponta com o Claude como "agent manager": o fetcher grava um **dossiê em arquivo**, o analista lê e recomenda, o editor executa só o aprovado e registra log. O orquestrador avisa: "nenhuma edição será aplicada sem sua confirmação explícita".
- Limite real: o MCP oficial edita targeting mas não o devolve na leitura.
- Comparação com o Codex CLI (mesmos conceitos; ele lê o aviso de que o modo bypass de permissões deve ser evitado).

**Para o Marcos**
- **`/fork` + "transforme isto em skill"** quando um atendimento, relatório de funil ou análise de disparo der certo: atende "três vezes vira skill".
- **Separar agentes por risco (buscar, analisar, executar).** Os `comercial-*` hoje só leem e propõem. Um agente que escreva no CRM ou envie WhatsApp seria à parte, com ferramentas mínimas e hook no `guard.js` que bloqueia envio sem confirmação.
- **Modelo por função:** Sonnet para buscar (CRM, ActiveCampaign, planilha), Opus para ler conversa e propor abordagem.
- Campo `skills:` nos `comercial-*` para amarrá-los às skills certas.
- Dossiê entre agentes só com agregados, em pasta de rascunho fora do git.

**Não adotar**
- "Sempre permitir" em todas as tools de um conector e "don't ask again"; OAuth com "todas as contas e no futuro".
- Tirar o hook depois de "ver que está certo" e deixar 100% automático ("vai para a praia").
- Agente com edição, execução e MCP juntos; no Comercial, quem escreve no CRM não envia mensagem.
- Flag experimental de times de agentes e cron sem teto de gasto.

Fonte: [transcrição F09](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F09_11.md)

### F14: MCP do Google Ads nascendo sobre o MCP da Meta

Título igual ao de F09, conteúdo diferente: aqui o assunto é o MCP do Google Ads, mais uma revisão da anatomia do `.claude/`. Transcrição fraca; de 48:22 a 50:46 só ruído.

**O que ensina**
- **Branch por escopo:** "para o branch específico da Meta, não mexa no branch do Google Ads". Branch é cópia segura; ele revisa o PR antes do merge.
- **Por que vai rápido:** reaproveita o projeto que funciona ("a estrutura que o Claude já aprendeu") e mantém a **documentação da API do Google Ads atualizada e compactada localmente**, renovada quando a API muda. Credenciais e OAuth já prontos no Google Cloud.
- **Sequência de MCP novo:** reaproveitar molde → doc local da API → credenciais → spec → testes (o Claude escreve por configuração) → **primeiro só 10 tools de leitura** → validar autenticação → testar local (ngrok + MCP Inspector) → deploy → por último as tools de escrita. Arquitetura hexagonal espelhada da Meta.
- **Multi-tenant:** nada de ID de conta fixo no código; o Claude pôs o "login customer ID" fixo e ele mandou voltar: "a gente tem que ficar em cima do Claude, às vezes ele viaja na maionese".
- **"No logs, no crime":** erro muitas vezes é resposta do software; toda execução grava log, o que deixa tudo auditável. Para erro 500, F12 → aba Rede, refazer e ler payload e resposta, "sem achismo".
- **Anatomia revista:** raiz com `CLAUDE.md`, `.env`, `.env.local`, `.gitignore`, `.mcp.json`; `.claude/skills/<nome>/SKILL.md` (pasta); `.claude/agents/<nome>.md` (arquivo único); `.claude/hooks/<nome>.js` (lógica complexa) ou `.sh` (simples), exemplo `block-env`.
- **Permissões:** liberar `rm` com curinga deixa apagar qualquer arquivo; melhor liberar só dentro de um diretório e, para garantir, `deny` + hook. Ele diz que `ask` "nem precisa", porque o padrão já é perguntar.
- Ctrl+C cancela a resposta quando o Claude trava.

**Para o Marcos**
- **Primeiro leitura, depois escrita** em qualquer integração nova (Infobip, ActiveCampaign, ampliação do `comercial`).
- **Documentação de API compactada** numa nota de `mensageria/` (endpoints, limites, erros; sem credencial), revisada quando a API mudar.
- **"No logs, no crime" na mensageria:** estender a `registro-disparo-api` para falhas tratadas como resposta (número inválido, janela de 24 h, template reprovado).
- Permissão de escrita só em pastas específicas; deny no `.env` e em `empresa/`.
- Pedir revisão para que nenhum número de envio, ID de lista do ActiveCampaign ou ID de funil fique fixo em skill ou script.

**Não adotar**
- Baixar vídeo de plataforma quebrando a criptografia com token de sessão (ele mesmo chama de "proibido").
- `rm` com curinga no `allow`; "ask nem precisa" (aqui `ask` explícito documenta a intenção em envio, escrita no CRM, push e ClickUp).
- Push e merge para a main confirmados no fluxo da live.

Fonte: [transcrição F14](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F14_16.md)

### F15: Claude Gestor de Tráfego, MCPs próprios de Meta e Google em uso

Continuação direta de F14: o MCP do Google já está em produção e com escrita.

**O que ensina**
- **Dois ambientes, dois papéis:** Claude.ai com conectores é a "mesa do gestor" (operar, consultar, criar, salvar skill); Claude Code no terminal é a "oficina" (corrigir o MCP com ultrathink + Plan Mode, commit, deploy). O erro nasce no Claude.ai e o **log bruto** é levado ao Claude Code. "Com base nos logs eu peço; dados brutos ficam mais confiáveis."
- **Padrão das tools de escrita:** prévia → confirmação explícita → criar **pausado** → ativar depois. O agente avisa quando o fluxo "não é atômico" (se falhar no meio, sobram recursos criados).
- **Servidor x cliente:** mudança só no servidor não pede reconexão; tool nova pede. No Claude.ai não dá para reiniciar a sessão.
- **Desconfiança ativa:** conferiu o Keyword Planner na interface real "para validar se ele está mentindo"; achou que o limite de 50 resultados foi o próprio Claude que passou. O modelo descartou add-to-cart por "falta de lógica" e ele explicou o motivo.
- O Claude.ai "meteu o louco": tentou subir orçamento sozinho, repetiu a mesma falha oito vezes e sugeriu R$ 80/dia. Ele recusou.
- **Ritual pós-sessão:** "consolide os bugs que você encontrou, inclua mensagens de logs completas" → salvar em `docs/bugs/<mcp>.md` → corrigir no Claude Code.
- **Conversa → skill → generalizar → pre-flight:** pelo botão "save skill" do Claude.ai, gerou a skill de criação de campanha. Numa conversa nova ela tentou **recriar a mesma campanha** e colidiu com um orçamento órfão. Ele pediu uma versão "mais ampla, porém da forma correta": sem produto padrão, pergunta o que a variante testa e ganhou **pre-flight anti-duplicação** (checar o estado antes de criar). Depois acrescentou técnica (inserção dinâmica de palavra-chave).
- **Waves e handoff antes de compactar:** depois da wave 1 → branch da wave → `notes.md` com achados e decisões → `/compact` → "leia o notes.md e siga da wave 2, ultrathink" → "confira se tudo está num spec atualizado". Ele age por volta de 200 a 300 mil tokens de contexto.
- Doc local desatualizada → o Claude aciona agente de pesquisa na web.

**Números (duvidoso):** vendas, investimento e faturamento das campanhas ativas; preços de mentoria.

**Para o Marcos**
- **Ritual "consolide os erros com logs completos"** depois de cada disparo na Infobip ou campanha no ActiveCampaign, gravado numa nota de aprendizados em `mensageria/`, sem dado de lead.
- **Conversa → skill com pre-flight:** ao montar com sucesso uma régua, um template ou uma campanha de e-mail, gerar a skill, testar em sessão nova, generalizar (não presa ao evento do dia) e exigir checagem de "já existe?" antes de criar. Serve a `email-activecampaign`, `whatsapp-template-utility`, `registro-disparo-api`.
- **Prévia → confirmação → criar pausado → ativar** no ActiveCampaign (rascunho, teste, agenda após o sim) e na Infobip.
- **Handoff antes de `/compact`** em sessões longas (montar uma régua inteira).
- Conferir números do CRM, ActiveCampaign e Infobip no painel antes de levar ao time.

**Não adotar**
- Push e merge direto na main "porque estamos ao vivo"; ativar sem segmentação e sem UTM.
- "Sempre permitir" em tools de escrita; só leitura pode.
- Gravar tela ou demo com dado de cliente; skill gerada de conversa salva sem revisão (pode carregar dado de lead).
- Conectar conta da empresa a MCP de terceiro (o do autor) por conta própria.

Fonte: [transcrição F15](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F15_17.md)

---

## Multi agents (F12 + F13)

Uma live em duas partes: F12 termina em "ele criou um agente do zero, o scaffold" e F13 abre continuando a mesma frase. Em F13 há trechos longos de transcrição em loop (24:04 a 24:31, 30:00 a 33:52, 37:00 a 44:50, 55:00 a 55:13) sem conteúdo real.

**O que ensina (F12)**
- **Uso programático e custo:** segundo ele, `claude -p` (não interativo) passa a ser cobrado por API. **Batch API** para o que pode esperar até 24 h (revisão de segurança noturna, análise de conversas para identificar lead), nunca para o reativo. **LLM router** entre fornecedores (Claude para o complexo, outro para WhatsApp, outro para imagem).
- **Debug do MCP ao vivo:** resposta de ~120 mil caracteres estourava o contexto e voltava truncada. Correção: baixar o limite de linhas e **ordenar por relevância (gasto) antes de cortar**, respostas compactas que cabem no contexto, e testar com conta grande. "A melhor blindagem contra a mula é a própria descrição da tool, porque toda IA lê antes de chamar." Depois de mudar a descrição, **reconectar** o conector (o esquema fica em cache).
- Divergência útil: o Claude.ai culpou a permissão; o Claude Code no repo provou que era o nó errado da API. Usar uma segunda instância como verificadora.
- **Projeto multi-agents no terminal:** `.claude/settings.json` (reaproveitado, com hook pós-edição de formatação e flag de times de agentes), `.claude/agents/`, `.claude/hooks/` (copiada junto, senão o settings "dá pau"), `.claude/scripts/`; o CLAUDE.md fica para o Claude criar.
- **Critério de time:** "tem que ser multicamada, porque são agentes". Só vale com dependência real entre etapas: scrape da landing page → copy → criativo. Reaproveita agentes de um projeto anterior e confere com `ls` e `cat` "para ver se ele não inventou".
- Dois terminais em paralelo (repo do MCP e projeto que usa o MCP). `/resume` para voltar; `/rewind` com "restore code and conversation" quando mais contexto só confundiria.

**O que ensina (F13)**
- **Subagentes criados sob demanda:** com o plano aprovado, o principal criou três subagentes (estrutura, efeito de onda, texto digitado) rodando em paralelo em background. Dá para entrar em cada um e voltar; `--agent <nome>` abre conversa direta com um subagente.
- O Claude sobe o servidor local e abre navegador para conferir o próprio trabalho. Hook pós-edição de lint bloqueou por falso positivo; o guarda de comandos barrou um `kill`.
- **Comunicação visual:** descrever o efeito em linguagem simples; colar print com a área marcada em vermelho (no terminal funciona; no VS Code não colou); pedir a outro modelo uma descrição técnica e usá-la como especificação.
- **`!comando`** executa direto no shell sem passar pelo modelo.
- **Higiene de sessão:** `/compact` quando incha; `/rewind` quando piora; sessão "viciada" → `exit` e sessão nova com o último prompt bom; checkpoint quando gosta de um estado.
- **Ciclo do MCP:** spec → código → build → commit → deploy → **conferir se o deploy subiu** ("às vezes o deploy não está funcionando, aí não adianta nada") → reconectar → testar → colar o erro de volta.
- MCP de dados grandes: janela de datas como parâmetro, limite ordenado por gasto, aviso de cauda truncada.
- Ultron por voz: "a campanha nasce pausada, sem gasto nenhum, orçamento diário R$ 50, confirma?"; só dispara após "confirmo" e devolve ID de processo.

**Para o Marcos**
- **Descrição das tools do MCP `comercial`:** parâmetros, valores aceitos e quando usar, com clareza; depois, reconectar. É a correção mais barata contra erro de chamada.
- **Respostas compactas e período explícito no CRM:** pedir a quem mantém o MCP limite de linhas ordenado por prioridade (valor, data, etapa), janela de datas e aviso "há mais N" em `comercial_negocios_por_etapa`, `comercial_sem_proximo_passo`, `comercial_atividades_do_dia`, `comercial_desempenho`.
- **Batch para análise noturna de conversas** (classificar objeção, sugerir campos), só com o dado no ambiente da empresa, base legal e teto de gasto.
- Quando um `comercial-*` disser que falhou "por permissão", conferir antes de mudar configuração.
- **Cadeia em camadas** para o pacote de uma live: um lê a página da oferta, outro escreve a copy (via `whatsapp-template-utility`), outro prepara a arte (`arte-mensageria`); em paralelo só o que não depende.
- `/compact`, `/rewind` e sessão nova com o último pedido bom, já.
- Print anotado em vermelho para revisar artes da mensageria.

**Não adotar**
- Copiar `.env.local` com credenciais entre projetos.
- **`!comando` para deploy, envio, publicação ou remoção:** pula o modelo e os hooks PreToolUse (como o `guard.js`) podem não ver.
- "Commit, push, merge, deploy" de uma vez, sem revisão.
- **Afrouxar permissão porque o guarda bloqueou** (`kill`, limpeza de cache): o bloqueio fez o trabalho; rodar à mão ou aprovar caso a caso.
- Recriar a página de outra empresa "idêntica" com as cores do logo dela: risco de marca; usar `marca/`.
- Flag experimental de times em fluxo que escreve no CRM.

Fonte: [transcrição F12](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F12_14.md) · [transcrição F13](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F13_15.md)

---

## Quatro MCPs próprios ao vivo (F16 + F17)

Última live da semana de aquecimento, em duas partes: F16 corta no meio de uma frase sobre os países que exigem verificação de anunciante e F17 continua dali. Somam quase 4 horas. Há trechos sem fala enquanto o Claude trabalha.

**O que ensina (F16)**
- **Um repositório local com 4 servidores MCP irmãos** (Meta Ads, Google Ads, Cloudflare, Instagram), cada um com banco, cache e servidor próprios. O primeiro bem feito virou gabarito dos outros.
- Lição de carga: um teste de disparo em massa de template na plataforma dele derrubou o próprio servidor ("eu mesmo me dei um ataque DDoS"). Plano: migrar para infraestrutura que escala sozinha.
- **Resumão:** CLAUDE.md guarda o que você repetiria em todo prompt, no máximo 200 linhas; níveis usuário, projeto, organização (Enterprise) e subpasta ("não é tão recomendado hoje"). No Codex o equivalente é AGENTS.md. Ele "praticamente não cria arquivo à mão": `/init`, `/agents` e skills pedidas ao Claude.
- **Descrição de skill:** quando usar e quando não usar, **3 exemplos** e um trecho de raciocínio simulado em que o Claude descarta a ferramenta errada. Questão de prova citada: duas skills de nome ambíguo ("achar documento" e "achar conteúdo"); a resposta certa é **renomear com precisão**, não juntar. Exemplo montado ao vivo: skill `web-research` + agente `web-researcher` com `tools: Read` e a skill. Aqui ele mostra `context: fork` para a skill rodar sem o contexto anterior contaminado (em F06 desaconselhou).
- **Hooks com teto de negócio:** o exemplo da prova é o reembolso: acima de 50 dólares o hook barra e chama um humano, **mesmo que o Claude tenha sido convencido por prompt injection**. "O que deve rodar independentemente da vontade do Claude vira hook." Eventos: PreToolUse, PostToolUse, SessionStart, Stop (pode documentar em `notes.md`).
- Alerta: "comandos secretos" virais como "godmode" não existem.
- **Agente-crítico de dados:** pedido o "top 3 criativos", o Claude contestou: o relatório vinha ordenado por gasto e truncou 78 anúncios; só havia 2 vencedores claros.
- "A API não faz tudo que a interface faz; a Meta decide" (a duplicação não troca a URL).
- A instrução do carrossel estava num Projeto do Claude.ai, mas ele chamou uma skill de nome parecido e o tema saiu errado.

**O que ensina (F17)**
- **Limitação vira tool, não gambiarra:** o MCP da Meta não tinha upload e a API do Instagram só aceita URL. Ele criou no MCP da Cloudflare uma tool de **upload de N imagens para bucket R2 com URL pública**, reaproveitada por Instagram, Meta e Google. Passos: bucket R2, política de CORS com origens e métodos permitidos, token R2 de leitura e gravação, credenciais no `.env` local. "Não seja louco de mostrar o seu arquivo env na internet nem enviar no seu repositório."
- **URL pré-assinada:** o Claude.ai limita payload grande; "o conserto é do nosso lado": os bytes da imagem não passam pelo modelo, só o link.
- **Allowlist de saída do sandbox do Claude.ai:** o proxy bloqueava o domínio do R2; a configuração de rede só vale em sessão nova.
- **Corrigir o gerador, não só a peça:** faltavam 2 sitelinks para a campanha "nascer Excelente"; ele criou os 2 e mandou o MCP recomendar 6 por padrão. O Claude escolheu "recomendar em vez de exigir; não gosto de nada bloqueante".
- Variantes de copy (3 legendas) com escolha humana.
- **`.env` com variável duplicada:** duas linhas do mesmo token, o app usava a última, inválida; o erro parecia de permissão. Comparou o token criado pelo agente da Cloudflare (171 permissões) com o dele (5).
- Contexto "contaminado bloqueia o raciocínio": abrir chat novo com o mínimo (as URLs prontas). "Não quero fazer isso [à mão], quero que o Claude aprenda a fazer."
- Claude Code entrega a "wave 4" com 104 testes, atualiza a spec e faz commit em branch de feature com nomes de variáveis, não valores.
- O Claude citou "subagents que criam subagents" como novidade (ele não sabia); o "multiplica a conta por sete" é alegação sem fonte, mas vale o alerta de custo de recursão.

**Para o Marcos**
- **Descriptions dos `comercial-*` e das skills** com quando usar, quando não usar, 3 exemplos e nomes que não se confundam.
- **Hook com teto de negócio no `guard.js`:** impedir `comercial_enviar_whatsapp` em lote, ou exigir confirmação acima de N destinatários ou de um custo estimado de Infobip. O teto fica no hook, não no prompt.
- **Lição de carga:** antes de régua grande na Infobip, respeitar o limite de requisições e escalonar os lotes; registrar falhas e custo.
- **"Hospedar e mandar URL"** para imagens de disparo (a `arte-mensageria` já faz por FTP): ao automatizar, a imagem nunca passa em base64 pelo modelo.
- **Corrigir o gerador:** template que virou Marketing vira regra nova na `whatsapp-template-utility`. Recomendar em vez de bloquear, salvo custo ou LGPD.
- Agente que diz quando o recorte está truncado ou enviesado no resumo de funil.
- Higiene de `.env` (uma variável por linha, sem duplicata) antes de culpar o MCP.

**Não adotar**
- **Trocar o país do anúncio para EUA** para fugir da verificação de anunciante brasileira: contornar regra regulatória.
- Dar admin ao token para destravar; liberar **todos os domínios** na allowlist do sandbox.
- Token como "default/fallback" embutido no servidor remoto (quem tem a URL usa a conta).
- "Pode publicar direto" sem prévia (publicou com bug e teve de apagar); push e merge para main em sequência.
- Campanha pausada como única trava de gasto, sem teto por hook.
- Clonar starter packs de terceiros (o link não foi aberto).

Fonte: [transcrição F16](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F16_18.md) · [transcrição F17](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F17_19.md)

---

## Resumo para aplicar

| Técnica | Gravação | Onde aplicar no cérebro |
|---|---|---|
| Prévia + `confirm=true` + nasce pausado + ID | F06, F07, F13, F15 | disparo Infobip, campanha ActiveCampaign, agentes `comercial-*` |
| Teste de descoberta (pedir sem citar a tool) | F08 | MCP `comercial` e skills |
| Descrição com usar / não usar / 3 exemplos; renomear as ambíguas | F06, F16 | todas as skills e os três `comercial-*` |
| Resposta compacta, ordenada, com janela de datas e aviso de truncamento | F12, F13 | pedido ao mantenedor do MCP do CRM |
| Primeiro leitura, depois escrita; MCP Inspector antes de ligar | F08, F10, F14 | qualquer MCP novo de mensageria |
| `notes.md` com status e decisões; "crie apenas o spec" | F10, F11, F15 | sessões longas; arquivos `00_STATUS_*` |
| Conversa → skill (`/fork` ou "save skill") → sessão nova → generalizar → pre-flight | F09, F15 | `email-activecampaign`, `whatsapp-template-utility` |
| Agentes por risco (buscar, analisar, executar) + hook para a regra crítica | F09, F16 | futuro agente que escreva no CRM |
| Teto de negócio em hook, não no prompt | F16 | `guard.js` |
| Corrigir o gerador, não a peça | F17 | skills de template e arte |

Ver também [[cerebros_referencias/Bruno_Bracaioli/notas_curso/06-meta-team-agents|06 Meta Team Agents]] (F50), que mostra a versão gravada do mesmo time de tráfego.
