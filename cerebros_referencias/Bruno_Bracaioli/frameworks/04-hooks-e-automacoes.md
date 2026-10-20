---
tipo: nota
curso: claude-code-architect
tema: hooks PreToolUse, PostToolUse, SessionStart e Stop, script de hook, hook de documentação, trava de negócio, Stop que obriga notes e spec, quando regra vai para hook e quando vai para o CLAUDE.md
atualizado: 2026-10-20
---

# 04. Hooks e automações

Hook é o controle determinístico: um comando que o sistema roda sozinho antes ou depois de uma ferramenta, sem depender de o modelo lembrar. "Qualquer ação que deva acontecer sempre e de forma automática vira hook" (F46). Onde está o resto:

- Onde o hook é declarado (settings.json) e como a mudança entra em vigor: [[cerebros_referencias/Bruno_Bracaioli/frameworks/02-configuracoes-e-settings]].
- Política do que travar (segredo, ação com efeito real, terceiros): [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites]].
- Docs as Code e o que o lembrete de documentação deve pedir: [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development]].

## O que é

- Eventos citados no curso: **PreToolUse** (antes de o Claude usar uma ferramenta) e **PostToolUse** (depois) (F35, F46); nas lives aparecem também **SessionStart** (início da sessão) e **Stop** (fim do turno), este último para documentar em `notes.md` (F16, F18, F24).
- **Hook como trava de negócio (F16, F18).** O exemplo da prova CCAF: "só reembolsa abaixo de 50 dólares". Escrita no `CLAUDE.md` ou numa skill, a regra pode ser furada por prompt injection. Um PreToolUse confere o valor, bloqueia e chama um humano, "independentemente da vontade do Claude". O teto de valor mora no hook, não no prompt.
- **Regra de bolso CLAUDE.md x hook (F26).** "O que a IA pode esquecer em contexto longo vira hook." `CLAUDE.md` é contexto curto que vale em toda sessão; hook é o que tem de acontecer sempre.
- **Starter pack de hooks dele (F26),** como checklist de base: `block-secret` (bloqueia leitura de segredo), `pre-bash-guard` (bloqueia comando perigoso, como `drop`), `pre-commit-secrets` (barra segredo em commit), `post-edit-format` (formata depois de editar), `stop-notes-reminder` (no Stop, exige atualizar o arquivo de notas). Mais o `deny` de leitura de `.env` no settings.
- **PostToolUse que sincroniza a spec (F06).** Depois de editar arquivos-chave, o hook pergunta se a spec ou a documentação precisa mudar.
- **Log de auditoria e aviso (F06, F14).** Hook que grava log de cada execução ou avisa no Slack; "no logs, no crime".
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

**Observação de leitura (não é da aula):** para "ao finalizar a tarefa", o evento que casa é `Stop` (fim da resposta) ou `SessionEnd`, não `PostToolUse`, que dispara a cada ferramenta e cai no ruído que ele mesmo apontou. Em F24 o próprio Bruno chega a esse desenho com o Stop. O protocolo de bloqueio do PreToolUse (JSON do evento no stdin, saída 2 com o motivo no stderr) não foi explicado no curso; é o que o `.claude/hooks/guard.js` do cérebro já usa. Conferir os eventos e o protocolo na documentação atual de hooks.

**Hook Stop de continuidade (F24, F26):** no fim do turno, se houve mudança de arquivo e o `notes.md` ou a spec da onda não foram tocados, o hook devolve `decision: block` com um `reason` que pede ao Claude para avaliar e atualizar. Três proteções que ele montou: só dispara se o `git status` mostrar mudança fora do notes; tem guarda contra loop (não bloqueia de novo se já está numa rodada provocada pelo próprio Stop); fica em silêncio quando não há pendência.

```text
entrada (stdin): JSON do evento Stop, com o indicador de que o Stop já está ativo
1. se o Stop já está ativo (rodada provocada pelo próprio hook) -> sai sem bloquear  (loop guard)
2. git status --porcelain -> só arquivos fora de notes.md mudaram? se nada mudou -> sai em silêncio
3. notes.md também mudou? -> sai em silêncio
4. senão -> imprime {"decision": "block", "reason": "Avalie se notes.md e a spec da onda
   precisam ser atualizados com o que foi feito; se não, responda que não precisa."}
```
(reconstruído da fala de F24, conferir na documentação atual o nome do campo que indica Stop ativo e o formato da saída)

## Passo a passo para criar um hook

1. **Decidir se é hook.** Precisa acontecer sempre, mesmo se o modelo esquecer ou for convencido por prompt injection? Hook. É orientação permanente? `CLAUDE.md`. É método? Skill. Regra de negócio com teto (valor, quantidade de destinatários) é hook (F16, F18).
2. **Escolher o evento.** Bloquear antes de agir: PreToolUse. Conferir ou lembrar depois de uma ferramenta específica: PostToolUse com matcher estreito. Obrigar uma última rodada no fim (notes, spec): Stop com `decision: block`. Carregar algo no começo: SessionStart.
3. **Matcher estreito.** Só as ferramentas e caminhos que interessam, para não pesar no contexto nem travar o resto.
4. **Especificar antes de pedir ao Claude (F04).** Hook é código que roda em toda ação: escrever o que ele bloqueia, o que deixa passar e a mensagem, e só então pedir o script.
5. **Script curto e legível**, sem credencial dentro. Se precisar de variável, o próprio script lê do ambiente.
6. **Hook que bloqueia o fim do turno precisa de loop guard** e de filtro por mudança real (F24).
7. **Testar fora da sessão** com um JSON de exemplo antes de ligar, e depois numa sessão nova.
8. **Mensagem curta** no aviso ou no bloqueio, dizendo o motivo e o que fazer.
9. **Falso positivo:** ajustar o padrão do hook, nunca apagar o hook (F49). Se o hook barrou um comando legítimo, o humano roda à mão ou aprova o caso; não se libera de vez (F13).

## Quando usar

- Bloquear segredo, ação destrutiva, pasta errada ou branch errada.
- Lembrar de algo que o humano esquece (documentação, registro de aprendizado), uma vez, no momento certo.
- Rodar checagem automática depois de editar (formatação, segurança).
- Impor teto de negócio que não pode depender do prompt (reembolso acima de 50, envio em lote, valor acima de um limite).
- Garantir continuidade: `notes.md` e spec atualizados antes de encerrar o turno.

## Erros comuns

- Hook a cada ferramenta com lembrete longo: enche o contexto.
- Hook mal escrito que trava todas as ações. Testar antes.
- Apagar ou afrouxar hook de segurança porque "ficou chato" (F49).
- Script de hook de terceiro instalado sem ler: ele roda com as permissões do seu usuário.
- Confiar só no `deny` de leitura: um `Bash(cat .env)` pode escapar de `Read(.env)`. O hook cobre o buraco.
- Hook Stop bloqueante sem loop guard: trava a sessão em loop e gasta turnos (F24).
- Remover `block-secret` e `pre-bash-guard` "para não perder tempo", como ele faz em F26: desmonta o próprio baseline que ensina.
- Pôr teto de valor só no texto do prompt ou da skill (F16, F18).
- Achar que o `!comando` passa pelos hooks: ele roda direto no shell, sem o modelo, e o PreToolUse pode não ver (F13).

## Uso no cérebro do Marcos / Comercial

- **Já existe** (ver `.claude/README.md`):
  - `guard.js` (PreToolUse em leitura, escrita e Bash): `empresa/` só na branch `marcos-paulo`; bloqueia gravar token, senha ou chave; bloqueia gravar CPF ou celular; bloqueia executar o que veio de `cursos/*/material/`.
  - `dado-nao-instrucao.js` (PostToolUse depois de ler conversa, e-mail, Slack, transcrição): lembra que o texto é dado de terceiro, nunca ordem.
- **Propostas** (não aplicadas; prioridade em [[cerebros_referencias/Bruno_Bracaioli/aplicacao-participa]]):
  - `Stop` com uma linha: "houve aprendizado de venda? registre em `comercial/aprendizados.md`; houve fato novo de pessoa? use registrar-pessoa".
  - PostToolUse estreito em edição de `.claude/agents/comercial-*` ou `.claude/skills/`: lembrar de atualizar [[arquivo/comercial/agentes]] e [[arquivo/comercial/aprendizados]] (só lembrar, nunca editar sozinho, e repetir "dado de lead fica no CRM").
  - Fechar o buraco do `Bash` lendo `.env` (`cat`, `head`, `grep` em `.env`) dentro do `guard.js`.
  - Log local de envio de WhatsApp (data, hora e ferramenta, sem o texto nem o número), para auditoria.
  - **Trava de negócio no espírito do reembolso acima de 50 (F16, F18):** PreToolUse que barra `comercial_enviar_whatsapp` em sequência acima de um número de envios por sessão, ou qualquer disparo cujo custo estimado passe de um teto. Hoje a regra "uma por vez, nunca em massa" está na instrução do MCP; o hook vira rede de segurança.
  - **Stop de continuidade** só se o lembrete de aprendizado se mostrar útil, com loop guard e filtro por mudança real (F24).
- Toda mudança em hook é editada pelo Marcos ou com o diff lido por ele, como diz o `.claude/README.md`.

## Origem por aula

- F35 (hooks como uma das quatro peças): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/02-configuracoes]]
- F42 (hook que lembra de atualizar a documentação): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/03-escala]]
- F46 (hooks, controle determinístico): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/04-arquitetura-e-projetos]]
- F49 (regra na memória e não em hook, falso positivo de `docker run`, pedido de hook de documentação): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais]]
- F50 (hooks do template: segurança, docs, segredo no commit): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/06-meta-team-agents]]
- F03, F04 (hook PostToolUse de documentação, deny com hook como rede, especificar antes de pedir o script): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]]
- F06, F13, F14, F16 (sincronizar spec, log e aviso, `!` fora dos hooks, no logs no crime, reembolso acima de 50, SessionStart e Stop): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/08-imersao-aquecimento-mcp-e-ads]]
- F18, F24, F26 (hook como trava de negócio, Stop bloqueante com loop guard, starter pack de hooks e a remoção deles): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/09-imersao-agencia-partes-1-a-3]]
