---
tipo: consulta
especialista: Luiz Eduardo Fonseca (Promovaweb)
curso: Formação Promova Web
atualizado: 2026-10-28
---

# Consulta rápida: "quero fazer X"

Achou a linha, vá para a nota: lá está o passo a passo, a aula de origem e as pegadinhas. Comandos e stacks aparecem só como referência: **nada do curso é executado sem ler e conferir antes**.

Volta para o [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|dossiê]] · lista de notas no [[cerebros_referencias/Luiz_Eduardo_Promovaweb/MAPA_MENTAL|mapa mental]].

Siglas: `N11` = [[cursos/formacao-promova-web/notas/11-configuracao-vps|Notas 11]] e assim por diante; `D` = [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp|dossiê de automações]].

## Servidor e instalação

| Quero | Como | Nota |
|---|---|---|
| Subir uma VPS do zero | checklist de 13 passos: projeto, IP alocado, `manager01` + `bancodedados01`, backup diário, firewall do provedor | N11 §3 |
| Saber quais portas abrir | 80/443 para todos; 22 para VPS + seu IP; Swarm e Portainer só VPS; bancos só VPS (+ seu IP se precisar) | N11 #F030 |
| Atualizar sem medo | Shutdown → snapshot → liga → atualiza → testa → apaga o snapshot | N11 §3 |
| Aumentar a máquina | Rescale/Resize só CPU e RAM (reversível), desligada | N11 #F011, #F023 |
| Entender um stack YAML | campo a campo: image, volumes, networks, deploy, labels do Traefik | N12 bloco A |
| Instalar Postgres, MySQL, Mongo, Redis, MinIO, RabbitMQ | stacks no Portainer, no nó de banco, versão principal travada | N12 bloco B |
| Acessar o banco do meu computador | porta publicada + firewall por IP + CNAME `db.`; Compass, Workbench, pgAdmin | N12 #F062–#F064 |
| Consertar Redis corrompido | remover o volume, apagar serviço e volume, redeploy | N12 #F065 |
| Evitar erro de SSL | DNS propagado (MXToolbox) antes do deploy | N12 #F069, #F077 |
| Instalar Typebot, Chatwoot, Evolution | ordem, versões e variáveis | [[cursos/formacao-promova-web/notas/01-setup-typebot-chatwoot-evolution\|N01]] |
| Instalar n8n em modo fila, Dify, Cal.com, Metabase | editor, webhook e worker em stacks separados; limites de recurso | [[cursos/formacao-promova-web/notas/02-setup-dify-n8n-cal-metabase\|N02]] |
| Instalar WordPress | imagem otimizada, Redis Object Cache, WP-CLI | N12 bloco C |
| Dimensionar o Mautic | 1 GB a cada 20 mil contatos | N12 #F075 |

## n8n

| Quero | Como | Nota |
|---|---|---|
| Receber evento de qualquer sistema | Webhook (path com variável para várias origens) + Set para normalizar | [[cursos/formacao-promova-web/notas/04-n8n-gatilhos-webhooks-e-http\|N04]] |
| Link que registra o clique e redireciona | Webhook GET + Respond to Webhook com redirect | N04 #F201, #F202; D 4.A1 |
| Espaçar envios item a item | Loop Over Items + Wait | [[cursos/formacao-promova-web/notas/03-n8n-core-nodes-e-expressoes\|N03]] #F157, #F165 |
| Parar quando o dado está errado | Stop and Error | N03 #F166 |
| Tratar 429, 401 e 5xx de uma API | HTTP Request "never error" + Switch por código | [[cursos/formacao-promova-web/notas/06-n8n-erros-mautic-e-google\|N06]] #F274 |
| Não perder lead se o destino cair | RabbitMQ, apagar só no sucesso, paralelismo 5 | [[cursos/formacao-promova-web/notas/05-n8n-code-bancos-redis-rabbitmq\|N05]] #F259–#F265 |
| Contar envios por número por dia | Redis INCR + Cron que zera | N05 #F252 |
| Resumo do dia num horário só | Redis PUSH/POP | N05 #F255, #F256 |
| Ficha única por pessoa | upsert por chave (Mongo ou MySQL UNIQUE) | N05 #F231, #F245 |
| Ser avisado quando um fluxo falha | Error Workflow global → mensagem no celular | N06 #F272; D 4.F1 |
| Agendar sem ritmo de robô | Cron em minutos irregulares, horário comercial | N04 #F188 |
| Sheets, Gmail, Agenda | adicionar ou atualizar por chave; rascunho para revisão; evento iniciou/terminou | N06 #F290–#F330 |
| Aguentar pico de live | webhook dedicado, concorrência do worker, ordem de escala | [[cursos/formacao-promova-web/notas/07-n8n-escala-manutencao-e-backup\|N07]] #F332–#F338 |
| Backup dos workflows | GitHub privado, de hora em hora, só o que mudou | N07 #F355–#F365 |
| Achar webhook inseguro | `n8n audit` | N07 #F349 |
| Atualizar o n8n | só por motivo, editor primeiro, nunca na véspera | N07 #F340–#F342 |

## WhatsApp e atendimento

| Quero | Como | Nota |
|---|---|---|
| Conectar um número | instância configurada inteira antes do QR Code | [[cursos/formacao-promova-web/notas/08-whatsapp-evolution-parte-1\|N08]] #F384–#F386 |
| Receber mensagens no n8n | Evolution → RabbitMQ (eventos por instância) → n8n | [[cursos/formacao-promova-web/notas/09-whatsapp-chatwoot-eventos-e-filas\|N09]] #F402, #F403 |
| Saber se a mensagem foi lida | evento `messages.update` | N09 #F402 |
| Saber quem entrou no grupo | evento `group-participants.update` | N09 #F402 |
| Ser avisado se o número cair | evento `connection.update` | N09 #F402 |
| Proxy por número | Webshare Rotating ou Backbone | N08 #F387–#F390 |
| Atendimento com etiqueta por palavra | automação do Chatwoot + macros | N09 #F396, #F401 |
| Reduzir risco de ban | perfil completo, chip aquecido, blocos, quente primeiro, "SAIR" (duvidoso) | N08 #F381, #F382 |

## E-mail e Mautic

| Quero | Como | Nota |
|---|---|---|
| Saber por que a automação atrasa | segmento + rebuild + trigger; `--kickoff-only` | [[cursos/formacao-promova-web/notas/13-mautic-1-fundamentos-crons-configuracoes\|N13]] #F407 |
| Configurar no primeiro dia | URL, fuso, fila, API do provedor, token longo, um usuário por integração | N13 #F408–#F410 |
| Segmento que não manda para quem não pode | "e-mail não vazio" + excluir descadastro, bounce, não contatar | [[cursos/formacao-promova-web/notas/14-mautic-2-contatos-campos-segmentos\|N14]] #F416 |
| Segmento que anda sozinho | data relativa (`-30 day`, `anniversary`) | N14 #F416 |
| Importar contatos sem quebrar | data AAAA-MM-DD, campo do tipo certo | N14 #F413, #F414 |
| Formulário que já marca tudo | autônomo: tag em camadas, segmento, UTM, "remover do não contatar" | [[cursos/formacao-promova-web/notas/15-mautic-3-formularios-ativos-focus\|N15]] #F421 |
| Rastrear clique para YouTube, Zoom, checkout | ativo, um por origem | N15 #F422 |
| Lead score | Pontos > Ações + tag nos picos | [[cursos/formacao-promova-web/notas/16-mautic-4-pontuacao-campanhas-optin-boas-vindas\|N16]] #F424 |
| Editar campanha sem estragar | campanhas pequenas por tag; nunca montar publicada; clonar despublicado | N16 #F425–#F427 |
| Double opt-in | campo de status + ativo + duas campanhas | N16 #F428, #F429 |
| Boas-vindas | segmentos por "data identificado" relativa | N16 #F430 |
| Entregar e-book | 4 tentativas em horários diferentes | [[cursos/formacao-promova-web/notas/17-mautic-5-ebook-webinar-newsletter-emails\|N17]] §3.1 |
| Régua de webinar sem lembrete atrasado | espera relativa + despublicar o aquecimento na hora do evento | N17 §3.2 |
| Newsletter que todo novo recebe desde a edição 1 | campo `sequencia` + uma campanha por edição | N17 §3.3 |
| Melhorar entregabilidade | SPF/DKIM/DMARC, MAIL FROM no SES, Mail Tester ≥ 9, massa separada | N17 #F436–#F438 |
| Integrar com SendGrid | API + webhook de bounces | N12 #F081, #F082 |
| Mautic pelo n8n | OAuth2, usuário próprio, "criar" já atualiza | N06 #F278–#F289 |
| Fazer isso no ActiveCampaign | tabela de equivalência | [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/05-mautic-automacao-de-marketing\|fw 05]] §7 |

## Produtividade

| Quero | Como | Nota |
|---|---|---|
| Organizar o que capturo | Inbox + revisão semanal de 15 min + PARA | [[cursos/formacao-promova-web/notas/18-produtividade-segundo-cerebro-time-blocking\|N18]] #F447, #F448 |
| Transformar curso em conhecimento meu | destilar com as próprias palavras | N18 #F449 |
| Montar a semana | blocos por categoria, intervalos, uma cor por tipo | N18 #F457–#F459 |
| Não entrar em burnout | hora de parar, demanda agendada, fim de semana livre | N18 #F455 |
