---
tipo: mapa-de-agentes
dominio: comercial
dono: Marcos Paulo
status: ativo
atualizado: 2026-10-16
---

# Agentes do Comercial

Porta: [[arquivo/comercial/CONTEXT]]. Regras que todos seguem: [[arquivo/comercial/regras-comuns]].

Três agentes, todos só de leitura. Eles preparam; quem grava no CRM, envia WhatsApp ou posta no Slack é o agente "Marcos Paulo" ou o Maestro, depois do ok do Marcos Paulo, item por item.

## Os três

| Terminal no canvas | Arquivo do agente | Para quê | Ferramentas |
|---|---|---|---|
| **Atendimento** | `.claude/agents/comercial-atendimento.md` | Ler a conversa, conferir a janela de 24 h, consultar o playbook e preparar a resposta | CRM (leitura), Slack (leitura) |
| **Reunião** | `.claude/agents/comercial-reuniao.md` | Briefing antes da reunião e proposta de fechamento depois | CRM (leitura), Google Agenda (leitura), Slack (leitura) |
| **Contato e histórico** | `.claude/agents/comercial-contato-historico.md` | Achar a pessoa, contar o histórico, listar o que está parado | CRM (leitura), Slack (leitura) |

Os arquivos dos agentes ficam em `.claude/agents/` porque o Claude Code só carrega agentes dali. O nome de cada um começa com `comercial-`. Tudo o mais do Comercial mora nesta pasta.

## Como funcionam

- Cada terminal abre com `claude --agent <nome>` no perfil do Marcos Paulo (`~/.claude-pessoal`). Por isso usa o Slack dele (marcospaulo@advmais.com, PARTICIPA), a Agenda dele, o CRM e a Clint.
- O CRM mostra os leads do Marcos. O token atual enxerga o time inteiro, por decisão dele; os agentes só agem em lead cujo dono é o Marcos Paulo.
- O Maestro roda na conta do Jonathan. O Slack dele não se usa: pedido de Slack passa pelo agente "Marcos Paulo".

## O que cada agente devolve

Uma proposta pronta: o texto, o número, o destinatário, o campo, a atividade. Nada é gravado ou enviado pelo agente.

## Já testado

- `comercial-contato-historico`, em 15/10/2026: 234 negócios abertos sem próximo passo, os cinco mais parados em "Checkout e recuperação · HM". A busca não traz nome do contato nem dias parados. Sem gravação, sem Slack.
- `comercial-atendimento` e `comercial-reuniao`: ainda não testados.
