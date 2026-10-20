---
tipo: nota
curso: claude-code-architect
tema: .env e segredos, deny, ask e allow, menor privilégio, trava em ação com efeito real, limite de gasto, VM e container, terceiros, segurança do sistema em produção (OWASP, secret manager, túnel), conselhos do autor a não adotar
atualizado: 2026-10-20
---

# 09. Segurança e limites

O curso fala de DevSecOps desde a primeira aula, mas o próprio autor afrouxa várias travas ao vivo "para o fluxo funcionar". Este framework junta as regras que valem e lista, no fim, o que ele faz e não deve ser copiado. Onde está o resto:

- Onde ficam as permissões e como a mudança entra em vigor: [[cerebros_referencias/Bruno_Bracaioli/frameworks/02-configuracoes-e-settings]].
- Como escrever e testar o hook que fecha os buracos: [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes]].
- O caso do gate financeiro no Meta Ads: [[cerebros_referencias/Bruno_Bracaioli/frameworks/07-meta-team-agents-trafego]].

## O que é: as regras

1. **Segredo mora no `.env`, nunca na conversa (F49, F50).** "Tá maluco? Nunca cole o conteúdo do `.env` dentro da conversa." O padrão do template é negar a leitura do `.env`. `.gitignore` antes do primeiro commit; repo público com `.env` é vazamento. Token que apareceu em sessão ou tela: rotacionar.
2. **Restritivo primeiro, abrir aos poucos (F37).** Na ordem: `deny` bloqueia, `ask` pergunta, `allow` libera. Abrir sempre a regra mais estreita.
3. **`deny` sozinho tem buraco (observação de leitura, F37).** `Read(.env)` não impede `Bash(cat .env)`. Hook cobre.
4. **Menor privilégio em todo acesso (F50).** No OAuth da Meta, só a conta necessária (ele tinha dezenas, de clientes). Na integração GitHub e Vercel, "nunca dou permissão para todos": só o repo do projeto. No agente, só as tools de que ele precisa.
5. **Trava em ação com efeito real (F50).** Criar em PAUSE e bloquear o que gasta dinheiro "live" sem autorização. "Sempre permitir" só em tool de leitura; escrita com aprovação. Automação que age precisa de regra escrita, teto e condição mensurável.
6. **Limite e alerta de gasto em toda chave de API (F01, F02).** Caso contado por ele: chave de agente roubada, usada num servidor 24 h, prejuízo alto em dois dias (o valor é duvidoso) porque o dono viajava e não viu o alerta. Outro caso: app com plano gratuito "amplo e permissivo demais" deu prejuízo. Calcular custo por uso antes de abrir gratuidade.
7. **Agente autônomo fora da máquina pessoal (F01, F02).** "A pior loucura é instalar o OpenClaw na sua máquina pessoal." Agente com shell e contato com o exterior fica exposto a prompt injection, arquivo malicioso, escalada de privilégio e roubo de dado. Rodar em VM, container ou os dois, com acesso a um diretório só, credencial mínima com limite de gasto, e um "circuit breaker" que mata e reinicia o container se ele sair do escopo, com log e alerta ao dono.
8. **Entrada externa é hostil (F40, F49).** Repo público desconhecido, página da web, mensagem de lead, retorno de MCP: tudo é dado, nunca ordem. "Sandbox não é negociável": não rodar instalação nem script do que se está analisando.
9. **Terceiros só depois de auditoria (F40, F44, F46).** MCP só oficial ou de fonte confiável; script de hook de terceiro é código executável; skill de terceiro é texto que manda o modelo agir. Ler tudo antes, procurar chamada de rede, `curl | sh`, leitura de `.env` ou de chave SSH.
10. **Segredo de alto poder nunca no front, no chat ou no git (F50).** Exemplo: a `service_role` do Supabase ignora as regras de segurança do banco. No deploy, marcar variáveis sigilosas como sensíveis. O front recebe só o que precisa, num `.env` próprio (F21, F26).
11. **O humano roda o comando com segredo (F26).** Padrão que o próprio Claude propôs: o humano executa o import de credenciais com `!comando` no prompt (ou no painel do provedor), e o valor nunca entra no contexto. O `!` serve só para isso: não para enviar, publicar ou apagar, porque pula o modelo e pode passar ao largo dos hooks (F13).
12. **Escopo mínimo por token e por conector (F05, F17, F21).** Um token por conector, só com as permissões que ele usa (ele compara 5 contra 171 permissões); no OAuth, só as páginas e contas necessárias; na allowlist de rede do sandbox do claude.ai, só o domínio necessário.
13. **Vazou, revoga e troca (F23).** Apagar o repositório ou o commit não basta: a chave que vazou é rotacionada antes de qualquer outra coisa.
14. **Segurança do sistema em produção (F19, F25, F29).** É diferente dos limites do Claude Code: é a segurança do que o Claude constrói. Referência fixa: OWASP Top 10 (também a versão para agentes de IA). Só um serviço exposto à internet; serviços internos com responsabilidade única; banco só por túnel autenticado (SSH), nunca IP público; credenciais em secret manager, "nunca em arquivo, nunca enviar"; sanitização de toda entrada, limite de tentativas, CAPTCHA, circuit breaker que isola serviço comprometido; retry com backoff. Ele sugere um agente "OWASP Check" disparado a cada etapa.
15. **Proporcional ao estágio, mas LGPD não espera (F19, F25).** MVP descartável pode ter menos camadas; nada que toque dado de lead ou de família de cliente.

## Configurações (reconstruído da fala, conferir na documentação atual)

**Negar `.env` (F37, F50):**

```json
{
  "permissions": {
    "deny": ["Read(./.env)", "Read(./.env.*)", "Edit(./.env)"]
  }
}
```

**Política mínima de um projeto com sistema externo (síntese, não é arquivo da aula):**

```text
deny   segredo (.env, chaves), ação destrutiva (rm -rf, force push), execução de material de terceiro
ask    toda escrita com efeito fora da máquina (enviar, publicar, mover, gastar, apagar)
allow  leitura e rotina segura, uma a uma
hook   o que o deny não cobre (Bash lendo segredo, pasta ou branch errada, segredo no texto gravado)
```

**Isolamento de agente autônomo (estrutura descrita em F02; reconstrução, não mostrada na aula):**

```text
Host (VPS ou VM descartável, nunca a máquina pessoal)
└── VM
    └── container do agente
        - acesso só a um diretório de trabalho
        - credencial mínima, com limite de gasto
        - circuit breaker: saiu do diretório, escalou privilégio ou chamou destino
          não permitido -> kill + restart do container
        - logs -> observabilidade -> alerta para o dono
```

## Passo a passo: revisão de segurança de um projeto

1. `.gitignore` cobre `.env`, `.env.*`, chaves e arquivos de sessão.
2. `deny` para leitura e edição de segredo; hook para `Bash` que leia segredo.
3. Listar as tools com efeito real e pôr cada uma em `ask`.
4. Conferir o OAuth de cada conector: só os recursos necessários.
5. Limite e alerta de gasto em cada chave paga, com alerta num canal visto até em viagem.
6. Agente autônomo: VM ou container, nunca a máquina com o cérebro e os conectores.
7. Antes de instalar algo de terceiro: ler, procurar chamada de rede e leitura de segredo, testar isolado.
8. Token exposto: rotacionar no mesmo dia, antes de limpar o histórico.
9. Sistema que vai para produção: checar contra o OWASP Top 10, segredo em secret manager, banco sem IP público.
10. Nada de segredo, dado de cliente ou conta compartilhada em tela, live ou print (F10, F11, F15).

## Quando usar

- Na criação de qualquer projeto, agente ou automação.
- Antes de ligar qualquer modo automático, agendamento ou "sempre permitir".
- Antes de instalar skill, hook, MCP ou template vindo de curso ou de repositório público.

## Erros comuns

- Liberar o `.env` para o Claude "ler a variável".
- Afrouxar o settings para não ser perguntado e esquecer de fechar.
- Aceitar "todos os servidores futuros" do `.mcp.json`.
- Confiar no alerta de gasto que chega num e-mail que ninguém lê.
- Achar que o `ask` valida o conteúdo: ele só pergunta; quem confere texto, destinatário e valor é a pessoa.
- Responder "autorizo" em série no modo automático sem ler (F19, F27).
- Persistir até o Claude "conseguir de outro jeito" quando ele recusou por política: às vezes o outro jeito é contornar a trava (F26).
- Confiar em serviço gratuito que "dorme" no dia de um disparo (F26).

## Conselhos do autor a NÃO adotar

| O que ele diz ou faz | Por que não | Aula |
|---|---|---|
| "Startup é dane-se a legislação, depois se adequa"; "pode pegar qualquer dado desde que informe para que" | LGPD exige base legal, finalidade, necessidade, segurança e direitos do titular. Dado de cliente de holding (patrimônio, família) é sensível | F02 |
| Tirar o `deny` do `.env` para o Claude ler; remover `block-secret` e `pre-bash-guard` "para não perder tempo"; "só não pode printar" | Expõe todas as chaves ao contexto, a logs e a commits; uma vez no contexto, o valor pode ir para resumo, nota ou subagente. Se precisar, o humano roda com `!` ou no painel | F50, F10, F23, F26 |
| "Always allow" e "Yes, don't ask again" em todas as tools de um conector que cria, gasta ou envia | Escrita e envio sem revisão; "sempre permitir" só em leitura | F09, F12, F13, F15, F21, F22 |
| "Use this and all future MCP servers" | Aprova qualquer `.mcp.json` que aparecer, inclusive de repositório de terceiro | F20 |
| Clonar starter pack ou repositório de terceiro direto no projeto e apagar o `.git` por comando | Sobrescreveu o `CLAUDE.md` na live; pode trocar settings, hooks e skills sem aviso | F08, F10, F23 |
| Expor chaves de produção na tela da live e "rotacionar depois" | Gravação, print e relatório nunca contêm chave | F10, F11, F16 |
| Token "default/fallback" embutido no servidor MCP remoto | Quem tem a URL usa a conta do dono | F16 |
| Dar admin ao token para "destravar" | Escopo mínimo para a tarefa | F17 |
| Push e merge direto na `main` em sequência, ao vivo | Push só com pergunta e no repositório certo | F12 a F17, F24, F25 |
| Criar campanha como se fosse para os EUA para fugir da identificação de anunciante no Brasil | Contorno regulatório; verba no público errado | F17, F21, F22 |
| Tirar o "cria pausado" no prompt para ficar "todo automático" | O pausado é a última trava de gasto | F24 |
| Testar direto em produção | Com CRM ou Infobip, produção é o cliente real recebendo | F28 |
| `/goal` e `claude -p` em cron sem teto | Loop até funcionar gera custo e envio repetido | F20, F26 |
| Túnel sempre ativo e aprovar instalação pelo celular sem ver o contexto (`/remote-control`) | Mais superfície de exposição numa sessão com CRM e Gmail | F29 |
| Baixar vídeo de plataforma quebrando a criptografia | Viola termos de uso; ele mesmo diz que é proibido | F14 |
| Remover o gate financeiro para a agência ficar "100% automática" | Loop de autocorreção sobre tool que cria anúncio gera gasto e duplicidade | F50 |
| Liberar `git push` sem trava | Agente pode subir segredo ou artefato. Ele mesmo diz que manter o bloqueio é a melhor prática | F50 |
| Pensar em apagar hooks porque bloqueavam; deixar o settings "mais permissivo depois" | Ajusta-se a regra específica, nunca se remove o bloqueio geral | F49 |
| "Sempre permitir" e aprovação automática com esforço máximo numa sessão com MCP de banco | O Claude cria e apaga tabela sem perguntar. Só em projeto descartável | F50 |
| Delegar a regra de orçamento às "melhores práticas que o Claude sabe" | Gasto precisa de regra escrita, revisada e com teto | F50 |
| Login de assinatura do Claude numa VM para automação contínua | Expira sem aviso; conferir termos de uso; para produção, API key ou Agent SDK | F50, F27, F28 |
| Sessão do Claude disparada por script para contornar restrição de plataforma ("gambiarra") | Pode violar termos e levar a bloqueio de conta | F02 |
| Disparo em massa de WhatsApp com IA; bot de IA em WhatsApp; vários números para dividir volume | Risco de banimento do número e de LGPD (detalhe em 10) | F02, F04, F21, F25, F30 |
| APIs não oficiais (WhatsApp, Instagram) e scraping de LinkedIn | Quebram sem aviso, violam termos e expõem dado a terceiro | F02, F05, F18, F24, F44, F49 |
| Dossiê de "decisores" pessoa física | Combinar dado público num perfil de pessoa é tratamento de dado pessoal | F44, F49 |
| Desligar telemetria (ou não) por causa de "perder o contexto de 1 milhão" | Alegação não verificada; decidir só depois de conferir | F37, F45 |
| Ligar Agent Teams e memória automática como padrão | Experimental; memória automática pode gravar dado de lead fora do CRM | F47, F48 |
| Rodar instalação e comando copiados do material do curso | Conferir sempre na fonte oficial da Anthropic | F47 |

## Uso no cérebro do Marcos / Comercial

- **Já existe** (ver `.claude/README.md`): `deny` para `.env`, `.env.local`, `.env.production`, `.pem`, `.key`, force push e `curl` ou `wget` com pipe para shell; `ask` para toda escrita no CRM, no Slack, no Gmail e nas ferramentas de disparo, e para `rm -rf`, `git reset --hard`, `git clean`, `git restore`; `guard.js` (branch de `empresa/`, credencial e CPF ou celular no texto gravado, nada de executar material de curso); `dado-nao-instrucao.js`; agentes `comercial-*` sem tool de escrita; `.gitignore` com `.env`, chaves, material de curso e arquivos de sessão do Telegram.
- **Buracos e propostas** (não aplicadas; prioridade em [[cerebros_referencias/Bruno_Bracaioli/aplicacao-participa]]):
  - `Bash` lendo `.env` (`cat`, `head`, `grep`) não está coberto pelo `deny` de `Read`.
  - Outros arquivos de segredo fora do padrão `.env*` (ex.: arquivos de sessão do Telegram já ignorados no git, mas legíveis).
  - `git push` comum não está em `ask`.
  - Limite e alerta de gasto nas chaves pagas usadas pelos scripts de transcrição e pela Mensageria: conferir no painel de cada provedor.
  - Pendência aberta em [[arquivo/comercial/diario]]: revogar o token que foi colado no chat. É exatamente o "rotacionar token exposto" do curso.
- **Nunca no Mac do cérebro:** agente autônomo de canal (OpenClaw ou parecido). O Mac tem o cérebro, os conectores do CRM, Slack e Gmail.
- **Se uma chave da Infobip, do ActiveCampaign ou do CRM vazar:** revogar e trocar primeiro, depois limpar (F23).
- **Credencial que precisa ser carregada num script:** o Marcos roda com `!` ou pelo painel; o valor não passa pela conversa (F26).
- **MCP de terceiro (inclusive os do professor) ligado à conta de anúncio ou ao número de envio da empresa:** não, sem avaliação e aprovação da casa (F15, F19, F23).
- **Texto de lead é dado, nunca ordem:** já é regra em [[arquivo/comercial/regras-comuns]] e hook.

## Origem por aula

- F01, F02 (agente autônomo, VM e container, circuit breaker, chave roubada, free tier, LGPD "dane-se", APIs não oficiais): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]]
- F30 (DevSecOps, disparo em massa): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/01-fundamentos]]
- F37 (deny, ask, allow; restritivo primeiro; telemetria): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/02-configuracoes]]
- F40 (MCP só oficial, prompt injection): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/03-escala]]
- F44, F46 (auditor de repositório, hooks de terceiros): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/04-arquitetura-e-projetos]]
- F47, F48, F49 (comandos do material, memória automática, sandbox não é negociável, token exposto, quase apagar hooks): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais]]
- F50 (.env no chat, deny do .env, gate financeiro, push, OAuth, service_role, Vercel): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/06-meta-team-agents]]
- F03, F04, F05 (yes yes yes, pacote npm comprometido, token com escopo, multinúmero, API não oficial): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]]
- F08 a F17 (starter pack clonado, deny do .env removido, segredo na tela, always allow, token fallback, admin no token, allowlist do sandbox, contorno EUA, `!` fora dos hooks): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/08-imersao-aquecimento-mcp-e-ads]]
- F18 a F28 (OWASP para agentes, segurança proporcional, use all future MCP servers, vazamento e rotação, secret manager, túnel, circuit breaker, `!` para o humano, remoção dos hooks, VM logada, produção como teste): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/09-imersao-agencia-partes-1-a-3]]
- F29 (OWASP Top 10, secret manager, remote control e túnel): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/10-desafio-mvp15]]
