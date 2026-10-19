---
tipo: nota
curso: claude-code-architect
modulo: "Lives, Imersão AgêncIA e Desafio MVP15 (F01 a F29)"
atualizado: 2026-10-19
---

# Lives, Imersão AgêncIA e Desafio MVP15 (F01 a F29)

Mapa: [[cerebros_referencias/Bruno_Bracaioli/notas_curso/00-mapa-das-aulas|00-mapa-das-aulas]]. Índice bruto: [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|índice do curso]].

Estado em 2026-10-19: só a live de abertura (F01 + F02) foi lida. F03 a F29 estão com transcrição em andamento e não têm conteúdo aqui. A versão anterior desta nota descrevia essas aulas a partir dos títulos (e chamava F01-F02 de "metodologia" e F03-F04 de "imersão em linha de comando"); isso foi retirado por não ter sido lido.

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

## Pendente: transcrição em andamento

F03 a F29 ainda estão sendo transcritas. Abaixo só título e duração do índice do curso, sem conteúdo. Títulos repetidos parecem partes do mesmo vídeo (a confirmar). Quando a transcrição sair, cada aula ganha sua seção "### F<nn>" acima desta lista.

**Gravações de calls e lives**

| Código | Título (índice) | Min |
|---|---|---:|
| F03 | Aulão Claude Code Foundations | 78,5 |
| F04 | Aulão Claude Code Foundations | 78,5 |
| F05 | Live 27/06: Projetos para gerar grana no curto prazo | 98,2 |

**Imersão AgêncIA**

| Código | Título (índice) | Min |
|---|---|---:|
| F06 | MCP, Habilidades, Agentes, Ganchos e mais | 53,1 |
| F07 | Live 08/06: A agência que trabalha sozinha + Fundamentos de Claude Code | 62,6 |
| F08 | Criando um MCP Personalizado do Zero | 66,0 |
| F09 | Claude + Meta Ads MCP (aquecimento) | 102,5 |
| F10 | Criando um MCP do Zero (aquecimento) | 93,0 |
| F11 | Criando um MCP do Zero (aquecimento) | 93,0 |
| F12 | Claude + Multi Agents (aquecimento) | 80,2 |
| F13 | Claude + Multi Agents (aquecimento) | 80,2 |
| F14 | Claude + Meta Ads MCP (aquecimento) | 72,9 |
| F15 | Claude Gestor de Tráfego: MCPs Meta e Google Ads (aquecimento) | 117,8 |
| F16 | Claude Code + MCPs da Meta, Google Ads, Cloudflare e Insta (aquecimento) | 116,8 |
| F17 | Claude Code + MCPs da Meta, Google Ads, Cloudflare e Insta (aquecimento) | 116,8 |
| F18 | Imersão AgêncIA Parte 1 | 96,2 |
| F19 | Imersão AgêncIA Parte 1 | 96,2 |
| F20 | Imersão AgêncIA Parte 1 | 96,2 |
| F21 | Imersão AgêncIA Parte 1 | 96,1 |
| F22 | Imersão AgêncIA Parte 1 | 96,2 |
| F23 | Imersão AgêncIA Parte 2 | 84,6 |
| F24 | Imersão AgêncIA Parte 2 | 84,6 |
| F25 | Imersão AgêncIA Parte 2 | 84,7 |
| F26 | Imersão AgêncIA Parte 3 | 88,3 |
| F27 | Imersão AgêncIA Parte 3 | 88,3 |
| F28 | Imersão AgêncIA Parte 3 | 88,3 |

**Desafio MVP15**

| Código | Título (índice) | Min |
|---|---|---:|
| F29 | Live MVP15 16/05 | 82,0 |
