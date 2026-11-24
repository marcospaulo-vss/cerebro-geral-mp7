---
tipo: spec
projeto: sem-07-2026-12
atualizado: 2026-11-24
---

# Painel ao vivo do Seminário 07/12

Pedido do Marcos Paulo em 24/11. Endereço: `https://n8n.grupoparticipa.app.br/webhook/painel-seminario#<chave>`; a chave fica só em `~/.config/painel/sem-07`. A página não traz dado nenhum sem a chave, e nunca traz dado de pessoa (só contagens).

| Fluxo no n8n | O que faz |
|---|---|
| `PAINEL · tela` (hO1I6Xqv8kzLMVyL) | entrega `tela.html` |
| `PAINEL · dados` (8WJgiLWM1Iheyjwv) | confere a chave, junta as tabelas (`agrega.js`) e responde; guarda o resumo por 12 s |
| `PAINEL · coleta` (myHQ72kO2NGIovM8) | e-mail a cada 2 min (`coleta_ac.js`); planilha, templates, número e saldo a cada 10 min (`coleta_lenta.js`); link de entrada de hora em hora, 8h às 23h (`coleta_link.js`) |
| `ONBOARDING · LEADS` (GJrngcnDNPAi10GO) | ganhou um ramo lateral só de contagem (`coleta_leads.js`), a cada 2 min; o envio segue igual, `LIGADO = false` |

Tabela `sem_07_painel` (5pmeWE93C18XDlhE). Subir: `python3 -I sobe_painel.py`. Nada aqui envia mensagem.

**Frescor:** API, botões e grupo na hora (webhook da Infobip e sendhook do SendFlow); a tela relê a cada 15 s. Inscrições e e-mail, até 2 min. Planilha, até 10 min.

**Decisões**
- n8n em vez de artefato do claude.ai: o artefato não lê endereço externo ao vivo. Sem Supabase nem Vercel (Promovaweb: usar o que já existe).
- Nenhuma consulta periódica ao SendFlow (bloqueia a chave): pessoas no grupo = leitura de 24/11 10h55 + entradas − saídas do sendhook.
- O WhatsApp recusa o servidor do n8n (429): convites conferidos do Mac com `confere_convites.py`, sob demanda.
- Template A, B, C: cada versão precisa de `bulkId` próprio (`sem-07-2026-12-api-01-a`, `-b`, `-c`), com o `notifyUrl` do fluxo ENTREGAS.

**Antes do 1º disparo grande (CPL 1):** as entregas entram uma linha por mensagem na tabela do n8n. Com 10 mil ou mais por disparo é preciso trocar por contador agregado (log da Infobip por `bulkId`), senão pesa no n8n e no consolidador.

**Próximas ondas:** mensagens do grupo (enviadas e lidas) e ligação/SMS, quando houver; entrar os outros projetos (ver [[automacao/painel-mensageria/README]]).
