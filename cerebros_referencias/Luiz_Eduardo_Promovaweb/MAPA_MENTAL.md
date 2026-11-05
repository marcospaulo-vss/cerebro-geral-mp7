---
tipo: moc
cerebro: luiz-eduardo-promovaweb
atualizado: 2026-11-05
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

## Decisões
- **Se** vai desenhar um fluxo no n8n **então** um gatilho e uma tarefa por workflow; o resto vira sub-rotina com Execute Workflow, sem fluxo de 50 nodes · fonte: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/03-arquitetura-n8n-queues-redis-rabbitmq#1. O desenho de todo fluxo|Desenho do fluxo]]
- **Se** chega dado de outro sistema **então** normalize com Set logo depois do gatilho e pare com Stop and Error em telefone inválido, template não aprovado ou lista abaixo do mínimo · fonte: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/03-arquitetura-n8n-queues-redis-rabbitmq#1. O desenho de todo fluxo|Normalizar e falhar]]
- **Se** o evento não precisa de resposta na hora **então** vai para a fila, apagado só no sucesso e com paralelismo limitado; o Error Workflow só alerta, quem reprocessa é a fila · fonte: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/03-arquitetura-n8n-queues-redis-rabbitmq#2. As peças que garantem a entrega|Peças da entrega]]
- **Se** não há RabbitMQ nem Redis **então** a fila pode ser uma aba de planilha com status ou a Data Table do n8n (adaptação da nota para a casa, não do curso) · fonte: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/03-arquitetura-n8n-queues-redis-rabbitmq#5. Para o Marcos Paulo|Fila sem stack]]
- **Se** um fluxo chama uma API que pode falhar **então** HTTP Request em "never error" e Switch por código: 2xx segue, 429 espera e repete, 401 desliga e avisa, 5xx volta para a fila · fonte: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/03-arquitetura-n8n-queues-redis-rabbitmq#2. As peças que garantem a entrega|Roteador de erro]]
- **Se** precisa espaçar envios ou limitar por número **então** Loop Over Items com Wait, porque o Wait sozinho roda uma vez por lote, e cota diária com Redis INCR e Cron que zera · fonte: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/03-arquitetura-n8n-queues-redis-rabbitmq#2. As peças que garantem a entrega|Freio e cota]]
- **Se** vem um pico, como a live **então** webhook dedicado com réplicas próprias e escala do worker na ordem concorrência, CPU e memória, réplica; worker que cai não perde nada, webhook que cai perde a chamada · fonte: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/03-arquitetura-n8n-queues-redis-rabbitmq#3. Dia de pico|Dia de pico]]
- **Se** o fluxo já está no ar **então** rode `n8n audit` atrás de webhook sem autenticação, use segredo no cabeçalho, filtro e path com hash, e faça backup dos workflows num GitHub privado · fonte: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/03-arquitetura-n8n-queues-redis-rabbitmq#4. Manutenção|Manutenção]]
- **Se** pensa em atualizar n8n ou outro serviço **então** só por motivo, testado em laboratório, com snapshot antes e nunca em sexta, fim de semana, feriado ou véspera de lançamento; no n8n, editor primeiro · fonte: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/02-stack-martech-open-source#2. Regras de operação|Regras de operação]]
- **Se** instala um serviço com chave de criptografia, como `N8N_ENCRYPTION_KEY` **então** a chave não muda e tem backup fora do servidor, porque backup de banco sem a chave não adianta · fonte: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/02-stack-martech-open-source#2. Regras de operação|Chaves]]
- **Se** vai subir servidor seguindo o módulo 01 **então** complete a segurança antes de produção com chave SSH e login por senha desligado; o curso usa root com senha e adia isso · fonte: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/01-infraestrutura-vps-e-docker-swarm#3. Firewall: tudo fechado, no painel do provedor|Firewall]]
- **Se** a dúvida é stack própria ou o que já existe **então** comece pelo n8n chamando Infobip, SendFlow, ActiveCampaign e Sheets; a stack própria só compensa para atendimento e grupos com volume e é decisão de custo (recomendação da nota) · fonte: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/07-metodo-integrado-n8n-whatsapp#2. Dois caminhos para o Marcos Paulo|Caminhos A e B]]
- **Se** alguém propõe Evolution por QR Code **então** só com número isolado e risco declarado ao cliente; disparo em massa continua na Infobip (leitura da nota para a casa) · fonte: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/04-whatsapp-evolution-typebot-chatwoot#6. Para o Marcos Paulo|Evolution na casa]]
- **Se** usa número não oficial **então** primeiro quem engaja, envio em blocos e saída fácil com "SAIR"; o que mais bane é denúncia, e a referência de 100 contatos novos e 300 mensagens por chip por dia é (duvidoso) · fonte: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/04-whatsapp-evolution-typebot-chatwoot#5. Anti-ban (duvidoso: comunidade, não Meta)|Anti-ban]]
- **Se** usa Evolution e quer reagir ao que acontece **então** assine só os eventos necessários: `messages.update` para higiene de base e bloqueio, `connection.update` para alerta de queda, `group-participants.update` para entrada e saída · fonte: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/04-whatsapp-evolution-typebot-chatwoot#3. Eventos que importam|Eventos]]
- **Se** vai montar a régua de um evento **então** tag geral mais tag do evento, lembrete com espera relativa e trava no horário, link da sala rastreado e três grupos no fim: inscritos, entraram, não entraram · fonte: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/07-metodo-integrado-n8n-whatsapp#3. A régua do evento no método dele|Régua do evento]]
- **Se** vai levar um padrão do Mautic para o ActiveCampaign **então** condição por clique, abertura só como sinal fraco, automações curtas que chamam a próxima por tag, e ignore a parte de crons (conferência da nota, não do curso) · fonte: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/05-mautic-automacao-de-marketing#7. Levando para o ActiveCampaign (conferência nossa, não do curso)|Ponte para o AC]]
- **Se** vai montar um segmento de envio **então** comece em "e-mail não vazio", exclua descadastrado, bounce e "não contatar" e tire quem não abre há 6 meses (duvidoso): reputação vale mais que lead · fonte: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/05-mautic-automacao-de-marketing#2. Base: contatos, campos e segmentos|Segmentos]]

## Ligações com outros cérebros
- Bruno Bracaioli: divergem na API não oficial. Bruno diz só API oficial e trata QR Code como caminho para bloqueio; Luiz ensina a Evolution por QR Code e avisa que o risco é de quem opera. Os dois mandam volume grande pela oficial · [[cerebros_referencias/Bruno_Bracaioli/frameworks/10-mensageria-meta-e-whatsapp|Bruno 10 Mensageria]] x [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/04-whatsapp-evolution-typebot-chatwoot|Promovaweb 04 WhatsApp]]
- Bruno Bracaioli: Luiz cuida de não perder o dado, Bruno de não agir sem aprovação; fila que reprocessa e prévia com confirmação se somam, e os dois exigem registro de cada execução · [[cerebros_referencias/Bruno_Bracaioli/frameworks/11-operacao-autonoma-e-gate-humano|Bruno 11 Gate humano]] x [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/03-arquitetura-n8n-queues-redis-rabbitmq|Promovaweb 03 n8n]]
- Jev (TypeSafe): o vídeo #J16 do canal Promovaweb põe o Jev no n8n com Mautic; o trilho do fluxo vem do Luiz e a decisão de julgamento vem do Jev · [[cerebros_referencias/Jev_TypeSafe/frameworks/05-padroes-de-fluxo|Jev 05 Padrões]] x [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/03-arquitetura-n8n-queues-redis-rabbitmq|Promovaweb 03 n8n]]
- Leandro Ladeira: os dois pedem resposta no primeiro e-mail e usam clique e tag para segmentar; Ladeira cobre o texto e Luiz a montagem no sistema · [[cerebros_referencias/Leandro_Ladeira/frameworks/04-email|Ladeira 04 E-mail]] x [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/05-mautic-automacao-de-marketing|Promovaweb 05 Mautic]]
- Érico Rocha: Érico define os toques e o texto dos lembretes; Luiz faz a régua não mandar lembrete atrasado, com espera relativa e trava no horário · [[cerebros_referencias/Erico_Rocha/frameworks/08-carrinho-whatsapp-e-reguas|Érico 08 Réguas]] x [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/07-metodo-integrado-n8n-whatsapp|Promovaweb 07 Método integrado]]
- Matheus do Excel: quando a fila é uma aba de planilha, vale a base dele: uma linha por registro, lista com "Parar" e telefone conferido antes da Infobip; Luiz normaliza no n8n, Matheus na planilha · [[cerebros_referencias/Matheus_do_Excel/frameworks/02-limpeza-e-higienizacao-de-dados|Matheus 02 Base limpa]] x [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/03-arquitetura-n8n-queues-redis-rabbitmq|Promovaweb 03 n8n]]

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
