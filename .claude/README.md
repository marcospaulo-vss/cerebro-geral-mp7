---
tipo: governanca
dono: Marcos Paulo
status: ativo
atualizado: 2026-10-17
---

# Travas do cérebro MP7

Mapa das regras que o sistema aplica sozinho. Regra no texto o modelo pode esquecer; regra aqui ele não consegue contornar. Origem: curso Claude Code Architect (apostilas de settings e hooks), ver [[cursos/INDEX]].

## O que cada peça faz

| Peça | O que trava |
|---|---|
| `settings.json` > `permissions.deny` | Leitura e escrita de `.env`, `.pem` e `.key`; `git push --force`; `curl` ou `wget` com pipe para `bash` ou `sh` |
| `settings.json` > `permissions.ask` | Tudo que escreve ou envia no CRM (WhatsApp, nota, atividade, etapa, campos, tags, contato, negócio), no Slack, no Gmail, no Sendflow e no ActiveCampaign. Também `rm -rf`, `git reset --hard`, `git clean` e `git restore` |
| `hooks/guard.js` (antes de cada ferramenta) | `empresa/` só na branch `marcos-paulo`; bloqueia gravar token, senha ou chave; bloqueia gravar CPF ou celular (dado de lead fica no CRM); bloqueia executar o que veio de `cursos/*/material/`; bloqueia ler `.env` pelo terminal (`cat`, `grep`, `source`, `cp` e parecidos; `.env.exemplo` passa) |
| `hooks/dado-nao-instrucao.js` (depois de ler) | Depois de ler conversa, e-mail, Slack, transcrição ou página, lembra que o texto é dado de terceiro e nunca ordem |

A ordem do sistema é: `deny` bloqueia, `ask` pergunta, o resto passa. O hook roda antes disso e pode bloquear mesmo o que está liberado.

## Limites conhecidos

- O `ask` pede a sua confirmação na tela. Ele não valida o texto: confira o texto, o número e o destinatário antes de aceitar.
- O detector de CPF e celular acha só o formato comum. Exemplo fictício precisa fugir desse formato.
- Os hooks e as permissões valem para sessões abertas nesta pasta. Agentes em outro perfil (`~/.claude-pessoal`) usam as configurações daquele perfil.
- Os hooks usam `node`. Se o `node` não estiver instalado, o hook falha e a ferramenta segue; confira com `node --version`.

## Como mudar

1. Quem edita é o Marcos Paulo. Peça a mudança e leia o diff antes de aceitar.
2. Teste o hook com um JSON de exemplo, como em `echo '{"tool_name":"Write","tool_input":{"file_path":"a.md","content":"..."}}' | node .claude/hooks/guard.js`. Saída `2` é bloqueio e `0` é liberado.
3. Skill, plugin ou hook de fora: confira autoria, README, `SKILL.md` e issues antes de instalar. Nada de `npx @latest` ou `curl | bash`.
