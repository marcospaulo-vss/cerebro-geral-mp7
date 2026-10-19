---
tipo: nota
curso: claude-code-architect
tema: hooks PreToolUse e PostToolUse, script de hook, hook de documentação, quando regra vai para hook e quando vai para o CLAUDE.md
atualizado: 2026-10-19
---

# 04. Hooks e automações

Hook é o controle determinístico: um comando que o sistema roda sozinho antes ou depois de uma ferramenta, sem depender de o modelo lembrar. "Qualquer ação que deva acontecer sempre e de forma automática vira hook" (F46). Onde está o resto:

- Onde o hook é declarado (settings.json) e como a mudança entra em vigor: [[cerebros_referencias/Bruno_Bracaioli/frameworks/02-configuracoes-e-settings]].
- Política do que travar (segredo, ação com efeito real, terceiros): [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites]].
- Docs as Code e o que o lembrete de documentação deve pedir: [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development]].

## O que é

- Eventos citados no curso: **PreToolUse** (antes de o Claude usar uma ferramenta) e **PostToolUse** (depois) (F35, F46).
- Exemplos dele (F46, F42, F49, F50):
  - Pre: bloquear acesso ao `.env`.
  - Pre: barrar segredo na mensagem de commit (o template dele barrou um commit que tinha o texto `docker run`: falso positivo).
  - Post: rodar checagem de segurança, lint ou formatação.
  - Post: lembrar o Claude de verificar se precisa atualizar a documentação.
- Declaração no `settings.json`; lógica simples em `.sh`, lógica maior em JavaScript, referenciado no settings (F46).
- **Hook x CLAUDE.md (F49):** ele pensou em um hook para lembrar "planeje, faça spec e ADR antes de codar" a cada execução e desistiu: lembrete repetido "preenche o contexto com informação que não precisa". Regra permanente vai no `CLAUDE.md`; hook fica para o que precisa ser verificado ou bloqueado.

## Estrutura

**Declaração no settings (reconstruído da fala, conferir na documentação atual nomes de evento, matcher e formato):**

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

**Pedido de hook de documentação que ele fez em F49 (quase literal; o resultado não aparece na gravação):**

```text
Criar um hook PostToolUse que lembre o Claude da sessão de verificar se ele precisa
atualizar a documentação com o que foi feito e com o que falta. A regra é atualizar
depois de finalizar uma task ou sessão. O hook só é o suficiente ou precisa também
de uma skill? (ultrathink)
```

**Observação de leitura (não é da aula):** para "ao finalizar a tarefa", o evento que casa é `Stop` (fim da resposta) ou `SessionEnd`, não `PostToolUse`, que dispara a cada ferramenta e cai no ruído que ele mesmo apontou. O protocolo de bloqueio (JSON do evento no stdin, saída 2 com o motivo no stderr) também não foi explicado no curso; é o que o `.claude/hooks/guard.js` do cérebro já usa. Conferir os eventos e o protocolo na documentação atual de hooks.

## Passo a passo para criar um hook

1. **Decidir se é hook.** Precisa acontecer sempre, mesmo se o modelo esquecer? Hook. É orientação permanente? `CLAUDE.md`. É método? Skill.
2. **Escolher o evento.** Bloquear antes de agir: PreToolUse. Conferir ou lembrar depois de uma ferramenta específica: PostToolUse com matcher estreito. Lembrar uma vez no fim: Stop.
3. **Matcher estreito.** Só as ferramentas e caminhos que interessam, para não pesar no contexto nem travar o resto.
4. **Script curto e legível**, sem credencial dentro. Se precisar de variável, o próprio script lê do ambiente.
5. **Testar fora da sessão** com um JSON de exemplo antes de ligar, e depois numa sessão nova.
6. **Mensagem curta** no aviso ou no bloqueio, dizendo o motivo e o que fazer.
7. **Falso positivo:** ajustar o padrão do hook, nunca apagar o hook (F49).

## Quando usar

- Bloquear segredo, ação destrutiva, pasta errada ou branch errada.
- Lembrar de algo que o humano esquece (documentação, registro de aprendizado), uma vez, no momento certo.
- Rodar checagem automática depois de editar (formatação, segurança).

## Erros comuns

- Hook a cada ferramenta com lembrete longo: enche o contexto.
- Hook mal escrito que trava todas as ações. Testar antes.
- Apagar ou afrouxar hook de segurança porque "ficou chato" (F49).
- Script de hook de terceiro instalado sem ler: ele roda com as permissões do seu usuário.
- Confiar só no `deny` de leitura: um `Bash(cat .env)` pode escapar de `Read(.env)`. O hook cobre o buraco.

## Uso no cérebro do Marcos / Comercial

- **Já existe** (ver `.claude/README.md`):
  - `guard.js` (PreToolUse em leitura, escrita e Bash): `empresa/` só na branch `marcos-paulo`; bloqueia gravar token, senha ou chave; bloqueia gravar CPF ou celular; bloqueia executar o que veio de `cursos/*/material/`.
  - `dado-nao-instrucao.js` (PostToolUse depois de ler conversa, e-mail, Slack, transcrição): lembra que o texto é dado de terceiro, nunca ordem.
- **Propostas** (não aplicadas; prioridade em [[cerebros_referencias/Bruno_Bracaioli/aplicacao-participa]]):
  - `Stop` com uma linha: "houve aprendizado de venda? registre em `comercial/aprendizados.md`; houve fato novo de pessoa? use registrar-pessoa".
  - PostToolUse estreito em edição de `.claude/agents/comercial-*` ou `.claude/skills/`: lembrar de atualizar [[comercial/agentes]] e [[comercial/aprendizados]] (só lembrar, nunca editar sozinho, e repetir "dado de lead fica no CRM").
  - Fechar o buraco do `Bash` lendo `.env` (`cat`, `head`, `grep` em `.env`) dentro do `guard.js`.
  - Log local de envio de WhatsApp (data, hora e ferramenta, sem o texto nem o número), para auditoria.
- Toda mudança em hook é editada pelo Marcos ou com o diff lido por ele, como diz o `.claude/README.md`.

## Origem por aula

- F35 (hooks como uma das quatro peças): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/02-configuracoes]]
- F42 (hook que lembra de atualizar a documentação): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/03-escala]]
- F46 (hooks, controle determinístico): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/04-arquitetura-e-projetos]]
- F49 (regra na memória e não em hook, falso positivo de `docker run`, pedido de hook de documentação): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais]]
- F50 (hooks do template: segurança, docs, segredo no commit): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/06-meta-team-agents]]
