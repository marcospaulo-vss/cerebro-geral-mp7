---
tipo: framework
cerebro: luiz-eduardo-promovaweb
dominio: infraestrutura
atualizado: 2026-10-28
---

# Framework 02: a stack MarTech open source e como operá-la

Volta para o [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|dossiê]]. Detalhe: [[cursos/formacao-promova-web/notas/12-docker-swarm-traefik-wordpress-mautic|Notas 12]] (bancos, WordPress, Mautic), [[cursos/formacao-promova-web/notas/01-setup-typebot-chatwoot-evolution|Notas 01]] (Typebot, Chatwoot, Evolution) e [[cursos/formacao-promova-web/notas/02-setup-dify-n8n-cal-metabase|Notas 02]] (Dify, n8n, Cal.com, Metabase).

> **Em uma frase:** cada ferramenta faz uma coisa, todas na mesma versão fixada, com a chave de criptografia guardada fora do servidor, e ninguém atualiza nada sem motivo, sem teste e sem backup.

## 1. O que cada peça faz

| Peça | Serve para | Não serve para / cuidado |
|---|---|---|
| **n8n** (modo fila: editor, webhook, worker) | o cérebro: liga tudo, filas, regras | ver [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/03-arquitetura-n8n-queues-redis-rabbitmq|fw 03]] |
| **Evolution API 2** | WhatsApp por instância (QR Code não oficial ou Cloud API) | uma réplica só; duas = mesma sessão em dois lugares = queda ou ban |
| **Chatwoot** | atendimento humano, log e auditoria do bot | admin e sidekiq na mesma versão; SMTP desde o início |
| **Typebot** | bot de fluxo | o curso só instala; não ensina a montar fluxo |
| **Dify** | agente com RAG, cache de respostas | pesado e instável (0.x na gravação); secret key de 42 caracteres |
| **Mautic** | e-mail com automação, segmentação e rastreamento | não é bot, CRM, CMS nem SMTP; ver [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/05-mautic-automacao-de-marketing|fw 05]] |
| **Cal.com** | agenda | self-host só manda webhook ao agendar; criar por API exige o SaaS |
| **Metabase** | painel e relatório sobre qualquer Postgres | só leitura, permissão por cliente |
| **WordPress** | site e página | só vale hospedar se você vai manter; Redis Object Cache e WP-CLI |
| **Postgres / MySQL / Mongo** | bancos | Postgres e MySQL podem ser compartilhados em cliente pequeno; o n8n merece o próprio |
| **Redis** | cache e fila do n8n | **um por aplicação** (ou índice diferente); é efêmero |
| **RabbitMQ** | fila durável | painel nunca exposto; usuário e senha fortes |
| **MinIO** | arquivos (S3) | antes, pergunte "preciso mesmo?"; manutenção custa mais que storage externo |

## 2. Regras de operação

1. **Versão fixa, nunca `latest`, `main`, `nightly` ou beta** em produção. Componentes do mesmo sistema na mesma versão.
2. **Chaves de criptografia não mudam e têm backup** (`N8N_ENCRYPTION_KEY`, secret do Typebot e do Chatwoot, chave do Dify). Backup de banco sem a chave não adianta.
3. **O stack mora fora do Portainer** (Git ou Drive) e é colado nele; nunca editar só lá.
4. **Chave diferente por instalação**, gerada longa, sem caractere especial; a chave global da Evolution nunca sai da sua mão, e é trocada a cada 3 a 6 meses.
5. **Habilite só o que usa:** webhook e Rabbit globais desligados; liga por instância. Não duplique armazenamento (se o Chatwoot guarda a mídia, a Evolution não guarda).
6. **Atualizar só por motivo** (bug que atrapalha ou recurso desejado), testado num laboratório (uma VPS barata com fluxos de teste), com snapshot antes e log acompanhado. **Nunca** em sexta, fim de semana, feriado ou véspera de lançamento.
7. **No n8n, editor primeiro** (ele roda as migrações), depois worker e webhook. Mautic 4 atualiza pela linha de comando, nunca pelo botão.
8. **Limite de recurso em cada serviço** para um sistema não derrubar o servidor; suba olhando o gráfico, não no chute.

## 3. SaaS ou self-host

- **SaaS no começo:** o seu tempo vale mais que o servidor.
- **Self-host quando o projeto cresce e o cliente paga pelo cuidado:** são 12 ou 13 serviços para manter. Venda manutenção recorrente (ele sugere quinzenal: disco, memória, CPU, logs, serviços) e guarde a versão de cada cliente.
- **Um cliente por instalação** quando a versão importa: mudança de endpoint entre versões do Chatwoot e da Evolution já quebrou integrações.
- **Licença do n8n:** pode instalar e cobrar o serviço; não pode revender o n8n como SaaS nem fazer white label.

## 4. Para o Marcos Paulo

A casa já tem Infobip, SendFlow e ActiveCampaign. O valor imediato aqui são as **regras de operação** (versão fixa, congelamento antes de evento, chave guardada), que valem também para o n8n do Grupo. Montar a stack inteira é decisão de custo: ver o caminho B no [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/07-metodo-integrado-n8n-whatsapp|fw 07]].
