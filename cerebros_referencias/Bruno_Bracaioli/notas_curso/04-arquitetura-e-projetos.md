---
tipo: nota
curso: claude-code-architect
modulo: "Módulo 4 Arquitetura de Software, Stacks e Projetos (F43 a F46)"
atualizado: 2026-10-19
---

# Módulo 4: Arquitetura de Software, Stacks e Projetos (F43 a F46)

Mapa: [[cerebros_referencias/Bruno_Bracaioli/notas_curso/00-mapa-das-aulas|00-mapa-das-aulas]]. Índice bruto: [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|índice do curso]].

Leitura: as 4 transcrições inteiras. F43 e F45 vieram com nome de arquivo truncado; os títulos foram tirados do conteúdo. A versão anterior desta nota chamava F45 de "As 3 Fases do Desenvolvimento Ágil com IA": errado, F45 é sobre o Claude Desktop. Nenhum comando, link ou repositório do curso foi executado ou aberto.

## Visão do módulo

- **Arquitetura serve ao negócio:** a pergunta é "qual a melhor stack para o momento da empresa", não "qual a melhor stack".
- **Registrar decisões (ADR)** em `docs/`, para quem herdar o projeto.
- **Os 5 projetos práticos** do curso (feitos em F49 e F50): dossiê de empresa, auditor de repositório, carrossel de Instagram, comparador competitivo e agência de tráfego.
- **Três jeitos de trabalhar:** Claude Desktop, VS Code e CLI.
- **Hooks** transformam regra em controle determinístico: o que deve acontecer sempre vira hook.

---

### F43: Arquitetura de Software

**O que ensina**
- A arquitetura deve **potencializar o negócio, não travar**. Trocar de sistema sem motivo gera curva de aprendizado e erro na equipe. Mudança se justifica por crescimento súbito; então escolha serviços que escalem sozinhos.
- Critérios de decisão: tempo disponível; familiaridade da equipe com a stack; manutenção da infraestrutura (dev solo não aguenta infraestrutura pesada); **compliance e proteção de dados** (caso dele: usuários europeus exigiram banco e servidor na Europa).
- Tipos de infraestrutura: **SaaS** (Supabase, Stripe: terceiriza pagamento, auth, banco), **PaaS** (Vercel, Cloud Run, Fly.io), **IaaS** (máximo controle, mais trabalho). Na prática se mistura; multi-cloud por escolha consciente.
- **Stack MVP:** Vercel (front, API), Supabase (banco e auth), Upstash (cache), Fly.io (VM e workers), escolhidos pelo plano gratuito. Monólito com domínios e *vertical slices* para migrar a microsserviço depois.
- **Stack enterprise:** GCP (Cloud Run, Cloud SQL, Cloud Tasks, Pub/Sub, load balancer); na AWS, S3, EC2, Lightsail.
- **ADR** (Architecture Decision Record): uma decisão por arquivo Markdown em `docs/`.
- **Terraform** (infraestrutura como código, replicável) e **observabilidade** (logs de tudo; detectar força bruta e escalada de privilégio).

**Modelo de ADR (síntese da fala, conferir)**
```markdown
# ADR-001: <decisão>
- Data:
- Contexto: (momento do negócio, restrições)
- Decisão:
- Alternativas consideradas e por que não:
- Consequências:
```

**Números (duvidoso):** "de 3 mil para 30 mil usuários" (viralização); "guardar log por pelo menos 1 ano por compliance" como regra geral (depende da norma aplicável).

**Uso no cérebro do Marcos / Comercial:**
- ADR fora do software: uma seção "Decisões" em `comercial/CONTEXT.md` (ou `comercial/decisoes/`) com o porquê das regras. Exemplos: "por que o agente só propõe e nunca envia WhatsApp", "por que o MCP clint é só leitura", "por que dado de lead não entra no git".
- "Familiaridade da equipe" vale para ferramenta de venda: antes de mudar o fluxo do CRM ou criar régua nova em `mensageria/`, pesar a curva de aprendizado do time.
- Compliance: a LGPD é o equivalente ao caso europeu. Dado de cliente de holding (patrimônio, família) é sensível.

**Cuidado:** o caso Europa e a regra de log anual são relato pessoal, não parecer jurídico. Planos gratuitos mudam.

Fonte: [transcrição F43](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F43_45.md)

---

### F44: Os 5 Projetos Que Vamos Desenvolver

**O que ensina**
1. **Dossiê de empresa:** o usuário dá o link do site e agentes simultâneos pesquisam a empresa e os decisores, geram relatório e **proposta de negócio** com base nos dados da empresa do usuário.
2. **Auditor de repositório:** verifica se um repositório público (skills, hooks, integrações "da moda") tem arquivo malicioso e faz auditoria de segurança e configuração.
3. **Gerador de carrossel para Instagram:** HTML/React renderizado em PNG; vídeo com Remotion opcional; sem API do Instagram.
4. **Comparador competitivo:** sua empresa contra concorrentes, com dados da web.
5. **Agência de tráfego (bônus):** Supabase, Vercel, Fly.io (VM com agentes 24h) e Upstash.
- Ferramentas: Claude Desktop (Chat, Cowork e Code) e um "Starter Pack" gratuito do autor (`.claude/` e CLAUDE.md mínimos) contra o "Claude Code Bootstrap Pro" pago.

**Uso no cérebro do Marcos / Comercial:**
- **Dossiê de empresa -> dossiê de prospect PJ** (escritórios de contabilidade e advocacia): agentes em paralelo leem site, área de atuação e se já falam de holding, e geram rascunho de abordagem a partir do playbook. A saída fica na sessão; o útil vira nota no CRM com confirmação. Nada salvo no cérebro.
- **Comparador competitivo:** oferta de holding do Grupo Participa x concorrentes públicos, para alimentar objeções no playbook. Conferir fontes e não inventar preço.
- **Auditor de repositório:** aplicar a ideia, não o código, antes de usar qualquer skill, hook ou MCP de terceiro (inclusive deste curso): ler tudo, procurar chamadas de rede, `curl | sh`, leitura de `.env` ou `~/.ssh`.

**Cuidado:**
- Starter Pack e Bootstrap são repositórios de terceiro: não clonar nem executar sem auditoria.
- Dossiê de "decisores" é tratamento de dado pessoal (LGPD: finalidade e base legal). Para pessoa física, não fazer.
- API não oficial do Instagram: risco de banimento e de termos de uso.

Fonte: [transcrição F44](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F44_46.md)

---

### F45: Claude Desktop

**O que ensina**
- Três jeitos de trabalhar: **Claude Desktop** (mais fácil), **VS Code** (IDE) e **CLI** (mais "hardcore"). Dá para combinar.
- Limites do Desktop: não se edita arquivo "na unha" (precisa pedir ao Claude). Em compensação, conectar MCP é mais fácil.
- Plano: no mínimo Pro. Ele usa Max e mesmo assim bate o limite.
- Fluxo: baixar o zip do Starter Pack, extrair em `C:\Projects\`, renomear a pasta (ele usa `_`, ex.: `business_dossier`) e abrir a pasta no Desktop.
- Interface: seletor de modo (planejamento / automático), seletor de modelo, **esforço** (máximo para tarefa difícil; alto ou médio para seguir um spec pronto). Plan mode + esforço máximo equivale ao "ultrathink" do CLI.
- Configurações do Claude Code no Desktop: permissões automáticas, notificações, "corrigir PRs automaticamente", "criar PR como rascunho", políticas do Claude for Chrome, tema.
- PR passa por revisão antes do merge na `main`.

**Números (duvidoso):** modos de plano e automático "só funcionam com Opus"; nomes de versão de modelo citados; "desligar telemetria remove o contexto de 1M"; reset semanal do limite às 3h. Conferir na documentação atual.

**Uso no cérebro do Marcos / Comercial:**
- Desktop ou VS Code para tarefas leves; edição de `settings.json` e hooks fica melhor no VS Code ou no terminal (F47).
- Esforço médio nas tarefas rotineiras (seguir roteiro do playbook); alto só para estratégia de negociação difícil.

**Cuidado:**
- Permissões automáticas junto com MCP de escrita no CRM é perigoso. Manter `ask` para escrita (F37).
- "Corrigir PRs automaticamente" em repo da empresa: só com revisão.
- Sessões longas e Opus aceleram o consumo do limite semanal.

Fonte: [transcrição F45](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F45_47.md)

---

### F46: Hooks: controle determinístico do Claude Code

**O que ensina**
- Hooks são ações disparadas por eventos: **PreToolUse** (antes de o Claude usar uma ferramenta) e **PostToolUse** (depois).
- Exemplos: Pre bloqueia acesso ao `.env`; Post roda checagem de segurança, lint ou formato; Post verifica se a edição pede atualização de documentação.
- Tudo que deve acontecer **sempre** vira hook.
- Declarar no `settings.json` e, se precisar de lógica, um script `.sh` (simples) ou JavaScript (complexo) referenciado ali.
- O que a aula não detalha (vem da documentação, conferir na versão atual): os dados chegam ao script em JSON pela entrada padrão, e sair com código `2` bloqueia a ação no PreToolUse.

**Configuração (estrutura geral reconstruída da fala, conferir nomes de evento, matcher e protocolo de bloqueio na documentação atual)**
```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Read|Edit|Write|Bash",
        "hooks": [{ "type": "command", "command": ".claude/hooks/bloquear-env.sh" }]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [{ "type": "command", "command": ".claude/hooks/lembrar-docs.sh" }]
      }
    ]
  }
}
```

**Uso no cérebro do Marcos / Comercial (hooks propostos; implementar com a skill `update-config`, com revisão):**
1. **PreToolUse, bloquear `.env`** em Read, Edit e Bash (`cat .env`): fecha o buraco do `deny` simples.
2. **PreToolUse, guarda de `empresa/`:** antes de ler ou gravar em `empresa/`, conferir `git -C empresa branch --show-current` = `marcos-paulo` e bloquear se não for.
3. **PreToolUse em `mcp__comercial__comercial_enviar_whatsapp`:** além do `ask`, registrar em log local (sem o conteúdo) que houve envio.
4. **PostToolUse em Edit/Write de `.claude/agents/comercial-*` ou `.claude/skills/`:** lembrar de atualizar `comercial/CONTEXT.md` e `aprendizados.md`.
5. **PostToolUse em Write em `pessoas/`, `comercial/`, `notas/`:** procurar padrão de telefone, CPF e e-mail e alertar "possível dado de lead" (alerta, não bloqueio, porque ficha de pessoa do Marcos é permitida).

**Cuidado:**
- Hook roda com as permissões do usuário. Script de hook de terceiro é código executável: revisão linha a linha antes.
- Hook mal escrito trava todas as ações. Testar em sessão separada.
- Nada de token dentro de script de hook.
- Lembrete a cada ferramenta enche o contexto; para "fim de tarefa", ver o evento `Stop` em F49.

Fonte: [transcrição F46](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F46_48.md)
