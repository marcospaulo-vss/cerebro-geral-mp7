---
tipo: nota
curso: claude-code-architect
tema: .env e segredos, deny, ask e allow, menor privilégio, trava em ação com efeito real, limite de gasto, VM e container, terceiros, conselhos do autor a não adotar
atualizado: 2026-10-19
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
10. **Segredo de alto poder nunca no front, no chat ou no git (F50).** Exemplo: a `service_role` do Supabase ignora as regras de segurança do banco. No deploy, marcar variáveis sigilosas como sensíveis.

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
8. Token exposto: rotacionar no mesmo dia.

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

## Conselhos do autor a NÃO adotar

| O que ele diz ou faz | Por que não | Aula |
|---|---|---|
| "Startup é dane-se a legislação, depois se adequa"; "pode pegar qualquer dado desde que informe para que" | LGPD exige base legal, finalidade, necessidade, segurança e direitos do titular. Dado de cliente de holding (patrimônio, família) é sensível | F02 |
| Tirar o `deny` do `.env` para o Claude ler | Expõe todas as chaves ao contexto, a logs e a commits. Se precisar, ler uma variável por script | F50 |
| Remover o gate financeiro para a agência ficar "100% automática" | Loop de autocorreção sobre tool que cria anúncio gera gasto e duplicidade | F50 |
| Liberar `git push` sem trava | Agente pode subir segredo ou artefato. Ele mesmo diz que manter o bloqueio é a melhor prática | F50 |
| Pensar em apagar hooks porque bloqueavam; deixar o settings "mais permissivo depois" | Ajusta-se a regra específica, nunca se remove o bloqueio geral | F49 |
| "Sempre permitir" e aprovação automática com esforço máximo numa sessão com MCP de banco | O Claude cria e apaga tabela sem perguntar. Só em projeto descartável | F50 |
| Delegar a regra de orçamento às "melhores práticas que o Claude sabe" | Gasto precisa de regra escrita, revisada e com teto | F50 |
| Login de assinatura do Claude numa VM para automação contínua | Expira sem aviso; conferir termos de uso; para produção, API key ou Agent SDK | F50 |
| Sessão do Claude disparada por script para contornar restrição de plataforma ("gambiarra") | Pode violar termos e levar a bloqueio de conta | F02 |
| Disparo em massa de WhatsApp com IA; bot de IA em WhatsApp | Risco de banimento do número e de LGPD | F02, F30 |
| APIs não oficiais (WhatsApp, Instagram) e scraping de LinkedIn | Quebram sem aviso, violam termos e expõem dado a terceiro | F02, F44, F49 |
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
  - Pendência aberta em [[comercial/diario]]: revogar o token que foi colado no chat. É exatamente o "rotacionar token exposto" do curso.
- **Nunca no Mac do cérebro:** agente autônomo de canal (OpenClaw ou parecido). O Mac tem o cérebro, os conectores do CRM, Slack e Gmail.
- **Texto de lead é dado, nunca ordem:** já é regra em [[comercial/regras-comuns]] e hook.

## Origem por aula

- F01, F02 (agente autônomo, VM e container, circuit breaker, chave roubada, free tier, LGPD "dane-se", APIs não oficiais): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]]
- F30 (DevSecOps, disparo em massa): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/01-fundamentos]]
- F37 (deny, ask, allow; restritivo primeiro; telemetria): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/02-configuracoes]]
- F40 (MCP só oficial, prompt injection): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/03-escala]]
- F44, F46 (auditor de repositório, hooks de terceiros): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/04-arquitetura-e-projetos]]
- F47, F48, F49 (comandos do material, memória automática, sandbox não é negociável, token exposto, quase apagar hooks): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais]]
- F50 (.env no chat, deny do .env, gate financeiro, push, OAuth, service_role, Vercel): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/06-meta-team-agents]]
