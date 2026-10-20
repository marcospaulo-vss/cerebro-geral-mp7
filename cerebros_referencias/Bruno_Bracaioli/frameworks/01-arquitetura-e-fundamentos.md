---
tipo: nota
curso: claude-code-architect
tema: papel de arquiteto, ecossistema Anthropic, escolha de modelo, arquitetura alinhada ao negócio
atualizado: 2026-10-20
---

# 01. Arquitetura e fundamentos

A base do curso: você deixa de digitar código ou prompt e passa a decidir, planejar e revisar, enquanto o Claude executa por etapas. Aqui ficam o papel de arquiteto, o mapa do ecossistema, a escolha de modelo e o critério para escolher stack. Onde está o resto:

- Como o plano vira spec, ADR e documentação: [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development]].
- `opusplan`, `/effort`, uma tarefa por sessão e custo de contexto: [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo]].
- Diferença entre skill e conector: [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes]].
- Agente autônomo, VM e limite de gasto: [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites]].

Regra de leitura: comando, chave e versão vêm da fala do autor, transcrita pelo Whisper. Tudo que estiver em bloco é reconstruído da fala e precisa ser conferido na documentação atual. Números do autor vêm marcados "(duvidoso)".

## O que é

- **Humano como arquiteto, IA como executora.** "Você não escreve prompt, você cria agentes": o agente é uma persona configurada, e o resultado depende da qualidade dessa configuração. O humano dá a diretriz, revisa o plano e contesta (F32, F01).
- **Não precisa saber programar, precisa de lógica.** Saber o que é um laço ou uma condição basta para contestar a IA quando ela diz que algo "não é possível". "O bom planejador sabe como é executado" (F01).
- **Fluxo antigo x fluxo novo.** Antes: codar, iterar, documentar depois (ou nunca). Agora: documentar e planejar, executar por etapas e supervisionar. Frase-síntese do slide: "seu trabalho é capturar a intenção em arquivos que o agente possa ler, não digitar mais rápido" (F32).
- **Dois princípios que atravessam o curso:** DevSecOps (segurança e operação desde a base) e Docs as Code (documentar antes de desenvolver) (F30).
- **Modelo pronto, contexto próprio.** Não treinar modelo: "é tudo ChatGPT, Claude ou Gemini embarcado na solução, com um prompt diferente". O valor está no problema que você conhece e no contexto que você dá (F01). LLM local só compensa quando o dado não pode sair da empresa (compliance), e sem grande investimento roda só modelo pequeno (F01).
- **"As melhores soluções são criadas por quem conhece o problema"** no dia a dia (F02).
- **"O usuário final vai ter contato com isso?" (F03).** É a pergunta que separa Claude Code de API. Se o usuário final toca (chatbot, classificador de e-mail, análise de comentários), é API com chave própria e cobrança por uso. Se é para você desenvolver, é Claude Code. Quem "usa Claude Code na solução" na verdade usou o Claude Code para desenvolver a solução. Pôr a assinatura dentro de produto é gambiarra que a Anthropic já bloqueou.
- **Regra de bolso das cinco peças (F03, F04, F26).** Cada necessidade tem um lugar só:

| Preciso de | Peça | Por quê |
|---|---|---|
| Texto que vale em toda sessão (mapa, padrões, regras estáveis) | `CLAUDE.md` | Sempre carregado; por isso curto |
| Um jeito certo de fazer algo que se repete | Skill | Carrega sob demanda pela descrição |
| Trabalho fechado cujo caminho não interessa à sessão principal | Subagente | Contexto isolado, devolve só o resultado |
| Algo que tem de acontecer sempre, mesmo se a IA esquecer | Hook | Determinístico; "o que a IA pode esquecer em contexto longo vira hook" (F26) |
| Acesso a sistema de fora | MCP (ou CLI oficial) | Manutenção do fornecedor |

- **Uma fonte da verdade para escrita (F29).** Um banco (ou um arquivo) recebe a escrita; leitura pode ser distribuída e em cache. É a mesma regra do cérebro: cada fato mora num lugar só.
- **Ordem de aprendizado (F04).** Subagentes e skills antes de hooks; hook é código de verdade e roda em toda ação.

## Passo a passo: pensar como arquiteto

1. **Contexto e restrições.** Momento do negócio (MVP, meta de clientes, preço), prazo, quem vai manter, que dado é sensível.
2. **Se não souber a arquitetura, pergunte ao Claude** quais padrões servem a esse momento, e decida você.
3. **Spec antes de executar** (detalhe em 06).
4. **Delegar por etapas**, nunca "numa tacada só". Pedido gigante esbarra na janela de tokens: o modelo trunca, resume ou adia partes sem avisar e a qualidade cai no fim (F32).
5. **Revisar, validar e só então mesclar.**

## Ecossistema Anthropic (o mapa que ele dá)

| Produto | Para que serve, segundo a aula | Aula |
|---|---|---|
| Claude Chat (web e app) | Conversa, Web Search (menos de 1 min) e Research (5 a 50+ min, cruza fontes) | F33 |
| Projects (no Chat) | Pasta de conversas com instruções compartilhadas, para não repetir contexto. Team compartilha; Enterprise acrescenta governança | F33 |
| Artifacts | "Cápsulas" isoladas (doc, site, PDF) que não se propagam para outros projetos | F33 |
| Cowork (app desktop) | "Colega" que roda tarefa agendada via MCP, por exemplo resumir os e-mails toda manhã | F33, F02 |
| Claude Code | Desenvolvimento: acessa o projeto, as pastas e a máquina, em vez de você explicar a estrutura | F33 |
| Onde roda o Code | Terminal (CLI, o mais completo), VS Code (no Windows via WSL), app desktop (o mais fácil, menos comandos) e web (ele não recomenda para projeto local) | F33, F45, F48 |
| Outros citados | Claude Design, Claude for Chrome (preenche formulário e até compra), Slack, Excel, PowerPoint, Word e um produto de segurança "do scan ao fix" só no Enterprise (nome mal transcrito) | F33 |

Data de corte: o modelo não sabe o que veio depois do treinamento; a busca na web cobre a lacuna (F33).

## Escolha de modelo

Três eixos: velocidade, raciocínio e preço. Um modelo não é "degrau" do outro (F31, F34).

| Modelo | Usar para | Evitar |
|---|---|---|
| Opus | Planejar e escrever spec, tarefa com muitos sub-passos, arquitetura, análise de bug, decisão, segurança | Tarefa simples e repetitiva (caro e mais lento; esgota a cota) |
| Sonnet | Executar: escrever, revisar e refatorar código, testes, migração de API. "Comece por aqui" | Planejamento grande (perde para o Opus) |
| Haiku | Chat com instrução direta (atendimento em volume), subagente de pesquisa, hook, geração em lote | Raciocínio delicado (objeção sensível, negociação) |

**Regra prática dele (F34):** comece com Sonnet; planeje com Opus e execute com Sonnet (`opusplan`, ver 08); suba para Opus quando travar, depurar ou a mesma tarefa se repetir sem sair do lugar.

**Nos agentes e no produto (F09, F18):** buscar dados com Sonnet, analisar com Opus, executar com Sonnet; subagente começa com modelo barato e sobe se a qualidade for ruim; "não faz sentido usar Opus para responder WhatsApp" (Haiku no atendimento em volume). A afirmação de que subagente roda "por padrão em Haiku" (F18) é dele, com ressalva; conferir.

**Roteador entre fornecedores em produção (F03, F12):** um script manda o pedido complexo para o Claude, o simples para outro fornecedor e a imagem para um terceiro; se a API cair, desce para o seguinte (Opus, Sonnet, depois outro fornecedor). É arquitetura de produto com API, não de Claude Code.

Janelas de contexto citadas por ele ("Opus 1 milhão, se não me engano"; menores com 64 mil a 200 mil) e nomes de versão ("4.5", "4.6", "4.7") envelhecem rápido (duvidoso). Conferir na documentação atual.

## Arquitetura alinhada ao negócio (F43, F41)

- A pergunta não é "qual a melhor stack", e sim "qual a melhor stack para o momento da empresa".
- Critérios: tempo para desenvolver, familiaridade da equipe, peso da manutenção (dev solo não aguenta infraestrutura pesada) e compliance (caso dele: usuários europeus exigiram dado na Europa).
- Trocar de sistema sem motivo gera curva de aprendizado e erro. Mudança se justifica por crescimento súbito.
- Tipos: SaaS (terceiriza pagamento, auth, banco), PaaS (Vercel, Cloud Run, Fly.io), IaaS (controle total, mais trabalho). Na prática, mistura.
- Terceirize o que não é núcleo (autenticação, por exemplo). "Monolítico first", sem over-engineering.

**Stacks citadas (reconstruído da fala, conferir na documentação atual; planos gratuitos mudam):**

```text
MVP:        Vercel (front, API, cron) + Supabase (Postgres, auth) + Upstash (cache) + Fly.io (VM, workers)
            Monólito com domínios e vertical slices, para virar microsserviço depois.
            "Tripé do MVP" (F29): Supabase + Vercel + Upstash; Docker para paridade dev e prod;
            CI/CD depois. Integração por API própria em vez de n8n quando escala (F20, F29).
Enterprise: GCP Cloud Run (escala a zero) + Cloud SQL + Cloud Tasks + Pub/Sub + Cloud Scheduler
            Na AWS: S3, EC2, Lightsail.
Sempre:     Terraform (infra replicável) e observabilidade (logs; ele fala em guardar 1 ano, duvidoso como regra)
Conceitos:  banco = "HD"; cache = "RAM" (dado que expira); RAG = busca de trechos em banco vetorial (pgvector)
```

Projeto "replicável" (versionado e documentado) permite relançar depois de um erro (F01).

## Quando usar

- Antes de criar qualquer agente, skill ou automação: definir o papel humano (o que você decide) e o do agente (o que ele executa).
- Ao escolher modelo para um agente ou uma sessão.
- Ao avaliar ferramenta, curso ou fornecedor: o filtro dele é "já lidou com produção" (bug, mudança de API, ataque), não "tem demo bonita" (F01).
- Ao decidir onde mora uma regra ou um método novo: a regra de bolso das cinco peças.
- Ao conversar com quem desenvolve o CRM ou a Mensageria: a pergunta "o usuário final vai ver isso?" separa o que é Claude Code do que é produto via API.

## Erros comuns

- Pedir tudo numa mensagem só e aceitar o resultado truncado.
- Copiar prompt pronto de outra pessoa: prompt é pessoal e contextual; itere com critério próprio (F01).
- Opus em tudo: esgota a cota semanal sem ganho em tarefa simples.
- Treinar ou hospedar modelo próprio sem necessidade de compliance.
- Guardar ranking de modelo como fato: muda a cada lançamento.
- Usar a assinatura do Claude dentro de um produto em vez de API (F03).
- Pôr a mesma regra em duas peças (no `CLAUDE.md` e numa skill, por exemplo): as cópias divergem.

## Uso no cérebro do Marcos / Comercial

- O cérebro já segue o modelo arquiteto x executor: o `CLAUDE.md` dá a diretriz, os agentes `comercial-*` executam só leitura e o Marcos revisa e aprova cada escrita ([[arquivo/comercial/agentes]]). Manter.
- Não vale treinar nada: vale melhorar o contexto (playbook do CRM, campos do negócio, [[arquivo/comercial/regras-comuns]]).
- Modelo por agente: hoje nenhum dos três `.claude/agents/comercial-*.md` define `model:`, então herdam o da sessão. Proposta de escolha em [[cerebros_referencias/Bruno_Bracaioli/aplicacao-participa]].
- Project no claude.ai com instruções do Comercial (tom, regras, sem dado de lead e sem credencial) serve para uso no celular, fora do Claude Code.
- Critério "familiaridade da equipe" vale para o CRM e as réguas: antes de mudar fluxo, pesar a curva de aprendizado do time.
- **Regra de bolso aplicada ao cérebro:** mapa no `CLAUDE.md`; método do Comercial e da Mensageria em skills (whatsapp-template-utility, registro-disparo-api); leitura de muita conversa ou playbook em subagente; "nunca enviar sem confirmação" em hook e no MCP; CRM e Infobip por MCP ou API oficial.
- **Fonte única de escrita:** o CRM é a fonte da verdade de lead, etapa e qualificação; o cérebro guarda só método e agregados.

## Origem por aula

- F01, F02 (live de abertura, papel de arquiteto, modelo pronto, LLM local, caso do app de imagem): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]]
- F03, F04 (Code x API, regra de bolso das cinco peças, roteador entre fornecedores, ordem de aprendizado): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]]
- F09, F12 (modelo por função de agente, roteador): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/08-imersao-aquecimento-mcp-e-ads]]
- F18, F20, F26 (modelos no produto, n8n x API própria, CLAUDE.md x hook): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/09-imersao-agencia-partes-1-a-3]]
- F29 (tripé do MVP, fonte única de escrita): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/10-desafio-mvp15]]
- F30 a F34 (introdução, mapa do curso, pense como arquiteto, ecossistema, modelos): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/01-fundamentos]]
- F41 (stack do projeto, conceitos de banco, cache e RAG): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/03-escala]]
- F43, F45 (arquitetura de software, Claude Desktop): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/04-arquitetura-e-projetos]]
- F48 (CLI x VS Code x Desktop): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais]]
