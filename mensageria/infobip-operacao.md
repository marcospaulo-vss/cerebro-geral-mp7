---
tipo: referencia
dominio: mensageria
dono: Marcos Paulo
status: rascunho
atualizado: 2026-10-19
---

# Infobip: como operar e o que a conta do Marcos Paulo alcança

Volta para [[mensageria/CONTEXT]]. Regras de template: [[mensageria/template-utility]]. Fluxo de envio: [[mensageria/fluxo-de-disparo]].

**Credencial nunca entra aqui.** A chave e a URL base ficam em `~/.config/infobip/api_key` e nas variáveis `INFOBIP_API_KEY` e `INFOBIP_BASE_URL`, carregadas pelo terminal. O comando é `infobip-api <rota>`. A chave passou pelo chat em 19/10/2026: rotacionar quando terminar a configuração e recriar só com os escopos usados.

## O que existe na conta (medido em 19/10/2026, só leitura)

- **4 números de envio**, nenhum de teste. Pelo final, em 20/10: **7946** HIGH e conectado (limite de 10 mil conversas por dia), **2976** HIGH e conectado (100 mil), **1864** HIGH mas `FLAGGED` (100 mil) e **5211** LOW e `FLAGGED` (100 mil). Em 19/10 o 1864 constava como conectado.
- O time do João Pedro registra o 5211 como do Marcio, marcado FLAGGED, e como o canal do CRM Comercial. A regra deles: **nunca usar número FLAGGED ou LOW para envio em massa**. O 2976 estava MEDIUM em 16/10 e hoje está HIGH. O 7946 é o mais validado do time.
- **Uma conta do WhatsApp (WABA) compartilhada.** Os 4 números listam os mesmos templates. Em 20/10: **742**, dos quais 738 aprovados, 2 em `FIRST_PAUSED` (`hm21_r1_u2`, `hm21_r2_u1`) e 2 reprovados (`ht_atm_19_09_t5_2`, `semset_rec_grupo_v1`). Em 19/10 eram 700 (692, 6 e 2): o time cria e limpa template todo dia. A listagem vem inteira numa página só (`?page=2` repete a mesma lista).
- **Prova do fluxo de criação:** o template de teste criado pela API em 19/10 (`mp7_teste_aviso_agenda_u1_20261019`) voltou `APPROVED` + `UTILITY`. Ele ficou na conta e serve de base para duplicar.
- WhatsApp flows: 0. SMS, e-mail e voz: sem nenhum envio. 2FA: 0 aplicações. People: 100 tags.
- A chave **não** acessa as rotas de saldo e de conta que testei (404). Conversations, Moments, Answers, Viber e RCS também deram 404. Pode ser produto não contratado ou caminho diferente.
- Os escopos liberados na chave são amplos (WhatsApp `manage` e `send`, SMS, voz com exclusão de gravação, entre outros). **Ela só lê por padrão.** Envio, criação e exclusão só com ok.

## Rotas que o time usa

| Para quê | Rota |
|---|---|
| Listar números | `GET /whatsapp/1/senders` |
| Criar e listar templates | `POST` e `GET /whatsapp/2/senders/{n}/templates` (a busca por nome não funciona: paginar) |
| Enviar template | `POST /whatsapp/1/message/template` |
| Relatório de entrega | `/messages-api/1/reports?bulkId=` (é **consumido na leitura**: ler uma vez e somar) |
| Log | `/messages-api/1/logs?channel=WHATSAPP`. A rota `/whatsapp/1/logs` não existe |
| Botões (resposta recebida) | Assinatura de eventos `INBOUND_MESSAGE` do número, apontando para um webhook do n8n |
| Blocklist | `DELETE /platform/1/blocklists` remove contatos |

Criar template (v2): `{name, language:"pt_BR", category:"UTILITY"|"MARKETING", structure:{header, body, footer, buttons, type:"MEDIA"}}`. Volta `PENDING`.

## Armadilhas

- O envio por `/whatsapp/1/message/template` **ignora o `sendAt`**: não agenda (confirmado pelo time em 19/10; 383 mensagens saíram adiantadas em 16/10). Agendar pelo n8n ou por script.
- O time usa a base `https://api.infobip.com` e uma chave própria. A nossa usa o host regional da conta do Marcos Paulo. As chaves do time **não** foram usadas nem gravadas aqui.
- "Enviado" não é "chegou": conferir o relatório. `REJECTED_DESTINATION_BLOCKLISTED` quer dizer que o número está na blocklist.
- Ler log em páginas de 100 deixou um disparo lento. ⚖️ Uma lição diz que `limit=1000` dá erro 500, outra diz que funciona. Testar.
- Templates entram em **pausa depois de cerca de 7 mil envios** (em 18/10 os lotes 4 a 6 não saíram por isso).
- A Infobip reprova número pela faixa da Anatel, não pelo formato.
- Imagem do cabeçalho precisa de URL pública. A hospedagem usada pelo time é o Content Manager do ActiveCampaign.
- Sem saldo aprovado, o time desviou um disparo para o Unnichat. Conferir o saldo antes de volume.
