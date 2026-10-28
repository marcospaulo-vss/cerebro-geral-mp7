---
tipo: moc
cerebro: luiz-eduardo-promovaweb
atualizado: 2026-10-28
---

# Mapa mental: Luiz Eduardo (Formação Promova Web)

Voltar: [[cerebros_referencias/mapa-por-area]] · Dossiê: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS]] · Curso: [[cursos/formacao-promova-web/CURSO]]

> **Em uma frase:** infraestrutura própria bem cuidada (duas máquinas, versão fixa, backup) → n8n que não perde dado (normalizar, fila, apagar só no sucesso) → WhatsApp e e-mail que deixam marca no contato → conhecimento e tempo organizados para sustentar a operação.

```mermaid
mindmap
  root((Luiz Eduardo<br>Promovaweb))
    Infra
      manager01 + bancodedados01
      Backup diário, snapshot antes de mexer
      Firewall do provedor, tudo fechado
      Stack versionado fora do Portainer
      Versão fixa, nunca latest
      DNS antes do deploy
    Stack
      n8n modo fila
      Evolution, Chatwoot, Typebot
      Dify, Cal.com, Metabase
      Postgres, MySQL, Mongo, Redis, RabbitMQ
      Atualizar só por motivo, nunca na véspera
    n8n
      Um gatilho por fluxo
      Normalizar na entrada
      Stop and Error
      RabbitMQ apaga só no sucesso
      Redis: cache, cota, resumo, Pub/Sub
      Never Error + Switch por código
      Webhook dedicado no pico
      Backup no GitHub, n8n audit
    WhatsApp
      Instância = número
      Configurar antes do QR Code
      Eventos por fila
      Chatwoot como log do bot
      Anti-ban: comunidade, não Meta
    Mautic
      Crons: segmento, rebuild, trigger
      E-mail não vazio + exclusões
      Formulário autônomo + ativo
      Snapshot: campanhas pequenas por tag
      Clique vale mais que abertura
      Opt-in, boas-vindas, e-book, webinar, newsletter
      Reputação acima de lead
    Produtividade
      CODE e PARA
      Revisão semanal de 15 min
      Bloco é categoria
      Hora de parar
```

## Por onde entrar

| Preciso de | Vá para |
|---|---|
| Fazer uma tarefa concreta | [[cerebros_referencias/Luiz_Eduardo_Promovaweb/CONSULTA_RAPIDA\|Consulta rápida]] |
| As regras dele por tema | frameworks 01 a 07 no [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS\|dossiê]] |
| Ideias prontas para a mensageria e os eventos | [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp\|Dossiê de automações]], seções 4 e 5 |
| O passo a passo de uma aula | a nota da faixa abaixo |

## Notas por faixa (substituem os vídeos)

| Módulo | Aulas | O que tem | Nota |
|---|---|---|---|
| 01 VPS | F001–F039 | Hetzner, DigitalOcean, backup, snapshot, firewall, portas, SSH, Termius | [[cursos/formacao-promova-web/notas/11-configuracao-vps\|Notas 11]] |
| 02 Setup | F040–F082 | anatomia do stack, bancos, MinIO, RabbitMQ, WordPress, Mautic 4, SendGrid | [[cursos/formacao-promova-web/notas/12-docker-swarm-traefik-wordpress-mautic\|Notas 12]] |
| 02 Setup | F083–F118 | Typebot, Chatwoot, Evolution API 2 | [[cursos/formacao-promova-web/notas/01-setup-typebot-chatwoot-evolution\|Notas 01]] |
| 02 Setup | F119–F153 | Dify, n8n em modo fila, Cal.com, Metabase | [[cursos/formacao-promova-web/notas/02-setup-dify-n8n-cal-metabase\|Notas 02]] |
| 03 n8n | F154–F183 | nodes básicos e expressões | [[cursos/formacao-promova-web/notas/03-n8n-core-nodes-e-expressoes\|Notas 03]] |
| 03 n8n | F184–F219 | gatilhos, webhooks, segurança, HTTP Request | [[cursos/formacao-promova-web/notas/04-n8n-gatilhos-webhooks-e-http\|Notas 04]] |
| 03 n8n | F220–F269 | Code, MongoDB, MySQL, Redis, RabbitMQ | [[cursos/formacao-promova-web/notas/05-n8n-code-bancos-redis-rabbitmq\|Notas 05]] |
| 03 n8n | F270–F330 | erros, Mautic, Sheets, Gmail, Agenda, Contatos | [[cursos/formacao-promova-web/notas/06-n8n-erros-mautic-e-google\|Notas 06]] |
| 03 n8n | F331–F378 | escala, upgrade, usuários, backup no GitHub, básico | [[cursos/formacao-promova-web/notas/07-n8n-escala-manutencao-e-backup\|Notas 07]] |
| 04 WhatsApp | F379–F391 | Evolution: instâncias, chaves, anti-ban, proxy | [[cursos/formacao-promova-web/notas/08-whatsapp-evolution-parte-1\|Notas 08]] |
| 04 WhatsApp | F392–F404 | Chatwoot, eventos, RabbitMQ, node da Evolution | [[cursos/formacao-promova-web/notas/09-whatsapp-chatwoot-eventos-e-filas\|Notas 09]] |
| 05 Mautic | F405–F438 | visão geral do módulo (leitura parcial anterior) | [[cursos/formacao-promova-web/notas/10-mautic-automacao-de-marketing\|Notas 10]] |
| 05 Mautic | F405–F410 | o que é, crons, configurações | [[cursos/formacao-promova-web/notas/13-mautic-1-fundamentos-crons-configuracoes\|Notas 13]] |
| 05 Mautic | F411–F416 | contatos, campos, segmentos | [[cursos/formacao-promova-web/notas/14-mautic-2-contatos-campos-segmentos\|Notas 14]] |
| 05 Mautic | F417–F423 | formulários, ativos, Focus | [[cursos/formacao-promova-web/notas/15-mautic-3-formularios-ativos-focus\|Notas 15]] |
| 05 Mautic | F424–F430 | pontuação, campanhas, double opt-in, boas-vindas | [[cursos/formacao-promova-web/notas/16-mautic-4-pontuacao-campanhas-optin-boas-vindas\|Notas 16]] |
| 05 Mautic | F431–F438 | e-book, webinar, newsletter, construção de e-mail | [[cursos/formacao-promova-web/notas/17-mautic-5-ebook-webinar-newsletter-emails\|Notas 17]] |
| 06 Produtividade | F439–F460 | Segundo Cérebro (Evernote), time blocking, abertura do ClickUp | [[cursos/formacao-promova-web/notas/18-produtividade-segundo-cerebro-time-blocking\|Notas 18]] |
| 07 Empreendedorismo | F461–F462 | não transcritas | — |
