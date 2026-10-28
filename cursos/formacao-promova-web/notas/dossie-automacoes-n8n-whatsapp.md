---
tipo: dossie
curso: formacao-promova-web
especialista: Luiz Eduardo Fonseca (Promovaweb)
atualizado: 2026-10-28
---

# Dossiê: tudo que dá para fazer com as automações da Formação Promova Web (n8n + WhatsApp)

Ficha do curso: [[cursos/formacao-promova-web/CURSO]]. Perfil do professor: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS]].

**Base:** leitura de 356 aulas transcritas (#F083 a #F438): setup das ferramentas, as 225 aulas de n8n, as 26 de WhatsApp e as 34 de Mautic. O detalhe de cada faixa, com a aula de origem de cada item, está nas notas da seção 7. Em 2026-10-28 entraram as faixas que faltavam (VPS e Swarm, Mautic lido por inteiro, produtividade: notas 11 a 18), e o dossiê geral do professor passou a ser o [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|perfil e frameworks]]. Este arquivo continua sendo o catálogo de ideias de n8n e WhatsApp.

---

## 1. O que o curso realmente ensina (e o que não ensina)

Antes das ideias, o que é preciso saber para não esperar o que não está lá:

- **O módulo de WhatsApp é Evolution API 2 + Chatwoot + RabbitMQ.** Ensina instâncias, eventos, filas, o node da Evolution no n8n, Chatwoot e anti-ban. **Não ensina** fluxo de Typebot, agente no Dify, disparo em massa nem lista de endpoints de envio. Typebot e Dify aparecem só na instalação.
- **O bloco chamado "fluxos avançados" (#F366 a #F378) é o curso básico do n8n.** O que tem de avançado no fim do módulo é o backup dos workflows no GitHub (#F355 a #F365).
- **O que o curso tem de mais forte e raro:** não perder dado (fila com confirmação, cópia de estado, roteamento por código de erro), escalar o n8n em dia de pico e operar com segurança (chaves, versão fixa, congelamento antes de lançamento).
- **Mautic** está gravado em 2022 e a transcrição veio suja. Ele vale como **padrão de régua**, para copiar no ActiveCampaign, não como ferramenta para adotar.
- O professor vende a tese de trocar SaaS por stack própria em VPS. Para você isso é opcional (ver seção 2).

---

## 2. Dois caminhos a partir de onde você está

Hoje você tem: **Infobip** (API oficial, disparo de template), **SendFlow** (grupos), **ActiveCampaign** (e-mail), Google Sheets como controle e **leitura** do n8n do Grupo Participa (a chave não lista workflows, ver [[mensageria/n8n-mensageria]]).

| | Caminho A: com o que já existe | Caminho B: stack própria (o que o curso monta) |
|---|---|---|
| O que é | n8n (do Grupo ou um seu) chamando Infobip, SendFlow, AC e Sheets por HTTP | VPS + n8n em modo fila + Evolution + Chatwoot + RabbitMQ + Redis (+ Dify, Metabase) |
| Serve para | Medir, proteger e automatizar a mensageria que você já faz | Atendimento, bots, eventos de grupo em tempo real, painel próprio |
| Custo | Quase zero | VPS e manutenção mensal (o professor fala em 12 a 13 serviços para cuidar) |
| Risco | Baixo | Evolution por QR Code é API **não oficial**: risco de ban fica com você |
| Começar por | Seções 4.A, 4.B e 4.F | Depois que o A estiver rodando |

**Recomendação:** quase tudo de valor do curso funciona no caminho A, porque é método de n8n e não depende da Evolution. O caminho B só compensa para atendimento e grupos com volume, e é decisão de custo.

---

## 3. Catálogo: tudo que dá para fazer

### 3.1 Gatilhos do n8n (o que faz um fluxo começar)

| Gatilho | O que dá para fazer | Aula |
|---|---|---|
| Webhook | Receber evento de qualquer sistema. GET, POST, PUT, PATCH, DELETE, HEAD. Path com variável (`/entrar/:canal`) atende várias origens num endpoint só | #F192 a #F203 |
| Respond to Webhook | Responder JSON, texto, arquivo ou **redirect**. Transforma o n8n numa mini-API | #F201, #F202 |
| Schedule e Cron | Rodar em horário, inclusive em **minutos irregulares** (1, 6, 13, 19...) para quebrar o ritmo robótico | #F187, #F188 |
| Polling | Consultar uma API de tempos em tempos e pegar o que o webhook perdeu | #F185, #F187 |
| Gatilho de app | Mais de 250 integrações. Por baixo quase todas são webhook que o n8n cadastra sozinho | #F189 |
| RabbitMQ Trigger | Consumir uma fila, apagando a mensagem **só se o fluxo terminar bem** | #F264, #F403 |
| Redis Trigger | Escutar um canal Pub/Sub: um aviso dispara vários fluxos ao mesmo tempo | #F257, #F258 |
| Sheets Trigger | Reagir a linha nova ou alterada. Mostra o valor antigo e o novo | #F299 a #F301 |
| Gmail Trigger e IMAP | Uma execução por e-mail novo, com filtro | #F190, #F313 |
| Calendar Trigger | Evento criado, alterado, **iniciado** e **terminado** | #F323 |
| Error Trigger | Recebe o erro de qualquer outro fluxo (nome, node, mensagem, link da execução) | #F272 |
| "Instância iniciou" | Avisa que o n8n caiu e voltou | #F190 |
| Form e Chat Trigger | Formulário do próprio n8n; chat para agente de IA | #F186, #F190 |
| Execute Workflow | Um fluxo chama outro e espera a resposta (sub-rotina) | #F190, #F251 |

### 3.2 Tratar o dado (normalizar, filtrar, rotear)

- **Edit Fields (Set):** monta o payload enxuto logo depois do gatilho. "Normalizar na entrada" é a regra número um do professor. #F155, #F156
- **If, Switch (com saída Fallback), Filter:** rotear por evento, por palavra, por domínio de e-mail ou por DDD. #F158, #F159, #F162
- **Split Out, Limit, Sort, Remove Duplicates:** quebrar lista, pegar os N primeiros, deduplicar por telefone. #F160 a #F164
- **Sort Random + Limit 1:** sorteio de live, escolha de variação de mensagem, dono aleatório. Sem código. #F163
- **Loop Over Items + Wait:** espaça os envios item a item. O Wait **sozinho roda uma vez por lote**, não por item. Ele não ocupa servidor e aguenta dias de espera. #F157, #F165
- **Stop and Error:** para o fluxo com um erro de regra de negócio (telefone inválido, saldo zerado, template não aprovado). #F166, #F273
- **Expressões de uma linha:** `$ifEmpty`, `$if`, `$now`, `trim`, `toTitleCase`, `isEmail`, `extractUrl`, `extractEmail`, `extractDomain`, `removeTags`, `replaceSpecialChars`, `slice`, `toFloat` (para dinheiro; `toNumber` corta os centavos). #F168 a #F183
- **Node Code (JavaScript):** de preferência no modo "um item por vez", que gasta menos memória. Formata moeda em BRL, junta lista em texto ("A, B e C") e numera a ordem de envio (`$runIndex`). #F220 a #F226

### 3.3 Falar com qualquer sistema

- **HTTP Request** é o "canivete suíço": cobre o que o node nativo não cobre. Usa credencial predefinida ou genérica (Header, Bearer, Basic, Query, OAuth). #F204 a #F219
- **Envio em lote automático:** N itens viram N chamadas. Com **Retry On Fail** e **continuar no erro**, um número ruim não para 5 mil envios. #F216
- **Never Error + Switch por código:** 2xx segue, **429 espera e tenta de novo**, **401 desativa o fluxo e avisa**, 5xx volta para a fila. #F274
- PUT apaga o que você não mandou, PATCH altera só o campo enviado. Dado sensível vai no cabeçalho, nunca na query (que fica em log). #F215, #F218

### 3.4 Não perder nada (o coração do curso)

| Peça | O que faz | Aula |
|---|---|---|
| **RabbitMQ com "apagar só no sucesso"** | Se qualquer node falha, a mensagem volta para a fila e é reprocessada. Com fila Quorum, sobrevive até a reinício do servidor | #F259 a #F265, #F403 |
| **Paralelismo limitado (5)** | O padrão -1 puxa tudo de uma vez e derruba o n8n e o sistema de destino | #F264, #F403 |
| **Filas encadeadas** | Fila 1 grava, fila 2 põe no AC, fila 3 dispara. Se o AC cai, o lead não avança, e nada se perde | #F265 |
| `x-delivery-count` | Mostra quantas vezes uma mensagem já voltou (detector de item envenenado) | #F264 |
| **Cópia de estado em banco** | Grava o payload no início e atualiza o status a cada etapa. Permite reenviar só o que falhou | #F275 |
| **Redis SET com prazo** | Cache de token, de ID e de validação paga (não pagar duas vezes pelo mesmo lead) | #F249 a #F251 |
| **Redis INCR + Cron que zera** | Contador de cota: envios por número por dia, alertas por hora | #F252 |
| **Redis PUSH/POP** | Acumula eventos o dia todo e manda um resumo num horário só | #F255, #F256 |
| **Redis Pub/Sub** | Um aviso ("a live começou") dispara 3 fluxos no mesmo segundo | #F257, #F258 |
| **MongoDB upsert** | Uma ficha por pessoa, sem duplicar. Busca por tag com `$in` (qualquer uma) ou `$all` (todas) e por quem ainda não tem a tag com `$exists` | #F231 a #F238 |
| **Error Workflow** | Só **alerta**: não traz o dado que falhou nem reprocessa. O tratamento de verdade é a fila | #F272 |

### 3.5 Operar o n8n em dia de pico

- **Modo fila:** o editor fica na interface, o webhook recebe, o Redis guarda o job e o worker executa. Se o worker cai, nada se perde. **Se o webhook cai, perde-se a chamada.** #F137, #F138, #F332, #F333
- **Webhook dedicado por rota:** um serviço separado, com réplicas próprias, só para o endpoint pesado (a live) e outro para o resto. #F335
- **Respond to Webhook "afoga" o webhook** se o worker estiver lento. Isole esses endpoints. #F336
- **Concorrência do worker:** a ordem é concorrência, depois CPU e memória, por último réplica. A concorrência do worker deve ser o dobro do paralelismo do RabbitMQ. #F337, #F338
- **Atualizar sem derrubar** (`update_config`, start-first). Ordem do upgrade: editor, worker, webhook. **Nunca atualizar em véspera de lançamento.** #F137, #F340 a #F342
- **Limpeza:** apagar execuções com mais de 14 dias ou além de 10 mil. Salvar sucesso só nas primeiras semanas. **Timeout de 10 minutos** em todo fluxo. **O Wait exige "salvar progresso" ligado.** #F343, #F372
- **Backup no GitHub:** de hora em hora, exporta os workflows e as credenciais e envia só o que mudou. Para voltar uma versão, é copiar e colar. #F355 a #F365
- **`n8n audit`:** lista webhooks sem autenticação e sem filtro. Pode virar relatório recorrente. #F349
- **Licença do n8n:** pode instalar e cobrar o serviço. Não pode revender o n8n como SaaS nem fazer white label. #F367

### 3.6 WhatsApp com a Evolution API 2

- **Instância = número.** Ocupa uns 300 MB de RAM. Existe uma **chave global**, que controla tudo e nunca sai da sua mão, e uma **chave por instância**, que é a que vai no n8n e para o cliente. #F383, #F108
- **Três canais:** Baileys (QR Code, não oficial), Cloud API (oficial da Meta) e um canal próprio. **Grupo só funciona no não oficial.** A oficial não tem gestão de grupo nem validação de número (até a gravação). #F383, #F112
- **A Evolution recebe o único webhook que a Meta permite e redistribui** para Typebot, Chatwoot e n8n. #F383
- **Comportamento por instância:** rejeitar chamada com mensagem, ignorar grupos, sempre online, marcar como lida, sincronizar histórico. **Configure tudo antes de ler o QR Code.** #F384, #F385
- **Eventos (por RabbitMQ, que é melhor que webhook):** #F402
  - `messages.upsert`: mensagem enviada ou recebida (engajamento, última interação)
  - `messages.update`: pendente, entregue ou lida (higiene de base, detectar bloqueio)
  - `presence.update`: online ou digitando
  - `group-participants.update`: entrou ou saiu do grupo
  - `groups.upsert`, `contacts.update`, `chats.update`
  - `connection.update`: o número caiu ou voltou
  - `application.startup`, `call`
- **Node da Evolution no n8n:** criar, conectar, reiniciar e apagar instância, definir presença, enviar texto, imagem, vídeo, áudio, documento, **enquete** e status, e configurar webhook, RabbitMQ, proxy, Typebot e Chatwoot. Só aceita a chave global. Para ter controle de erro, use o HTTP Request. #F404
- **Mídia por URL**, não por base64 (que incha o banco). **Marcação fantasma** (mencionar todos) existe, mas é mal vista. #F404
- **Transcrição de áudio** por OpenAI dentro da Evolution, ajustando o idioma para pt-BR. #F107, #F114
- **Proxy por instância** (Webshare: Rotating ou Backbone, evitar Direct). Cada número sai por um IP. #F387 a #F390

### 3.7 Atendimento com o Chatwoot

- **Automações:** disparam com conversa criada, atualizada ou aberta e com mensagem criada. Filtram por conteúdo, telefone (prefixo), caixa ou status. Podem atribuir, etiquetar, mudar prioridade, mandar e-mail e **enviar webhook para o n8n**. #F396, #F401
- **Macros** (botão do atendente), **respostas prontas** (`/`), **etiquetas** e **atributos personalizados** (estágio do lead, live de origem), visíveis na lateral. #F395, #F396, #F400
- Também tem CSAT, rodízio entre atendentes, adiar a conversa e mesclar duplicados. O **humano assume e o bot para.** #F392, #F398, #F399
- Integração com a OpenAI: **resume a conversa e sugere a resposta**. #F396
- Serve de **log e auditoria do bot** mesmo sem atendente humano. #F391, #F392
- **Pegadinhas:** "conversa pendente" ligada faz as conversas sumirem. Importar contatos só se marcado antes do QR Code. Assinar a mensagem com o nome do atendente é sinal detectável. #F397

### 3.8 IA

- **Dify:** RAG com base de conhecimento (PDF, TXT), cache das respostas repetidas, API externa (a Evolution chama o Dify, e o agente fica no WhatsApp) e sandbox de código. O banco de vetores pode ser lido também por um fluxo do n8n. Pesado e instável (versão 0.x). O plano SaaS pago dá 10 mil mensagens. #F119 a #F130
- **n8n:** assistente de IA nos nodes Code e HTTP (com a sua chave da OpenAI). O Chat Trigger dá base para agente com ferramentas. #F135, #F190

### 3.9 Google, agenda e painel

- **Sheets:** "adicionar ou atualizar" com chave única (telefone), leitura com filtro e trigger reativo. Cota de 60 operações por minuto por usuário. #F296 a #F302
- **Gmail:** HTML, Markdown, anexo e **rascunho para revisão**. Limite de 500 e-mails por dia (grátis) ou 2 mil (Workspace); use até 80%. #F303 a #F315
- **Agenda:** criar, buscar e alterar evento. Ver quem **não confirmou** (`needsAction`). Disparo quando o evento começa e quando termina. Na gravação o node não tinha fuso (somava 3 horas); conferir hoje. #F316 a #F323
- **Cal.com:** no self-host só há **webhook ao agendar**. Criar agendamento por API exige o Cal SaaS. #F143
- **Metabase:** painel e relatório sobre qualquer Postgres (até sobre o banco do n8n). Só leitura, com permissão por cliente. #F149 a #F153

### 3.10 Mautic (padrões para copiar no ActiveCampaign)

- **Criar contato serve de "criar ou atualizar":** só com o e-mail, cria o contato ou devolve o que já existe. Por API dá para pôr e tirar de campanha ou segmento **na hora**, sem esperar recálculo. #F280, #F288, #F289
- **Lead score centralizado:** −1 ao enviar, +2 ao abrir, pontos por clique e por página. Quem passa de 40 pontos vai para contato humano. #F284, #F424
- **"Não contatar"** para bounce e para quem não abre há 6 meses. "Prefiro perder o lead a perder a reputação." #F285, #F426
- **Webinar em três segmentos:** inscritos, entraram (clique na sala) e não entraram. Aquecimento antes e replay depois. **Quem se inscreve tarde pula as etapas vencidas.** #F433, #F434
- **Double opt-in** com lembretes. Separar o remetente de atração do remetente de venda. Clique vale mais que abertura (robôs abrem e-mail). #F428, #F429, #F435, #F427

### 3.11 Anti-ban (o que o curso diz, com o peso certo)

Quase tudo aqui é **experiência da comunidade, não regra da Meta**. Marque como duvidoso.
- Perfil completo: Business, foto, descrição e verificação em duas etapas. Chip novo fica uma semana no celular antes do QR Code e sem entrar em grupo.
- Referência de uns **100 contatos novos por dia e 300 mensagens por chip** (duvidoso). Começar abaixo de 50% disso. Enviar em blocos ao longo do dia e **primeiro para quem engaja**.
- Pedir resposta, não assinar a mensagem como bot, variar o texto para lista fria. **Saída fácil ("SAIR")**. A Meta olha as últimas 5 mensagens quando avalia um ban.
- **O que mais bane é denúncia.** Lista fria é spam; utilidade e transacional vão pela API oficial. #F381, #F382

---

## 4. Ideias novas para você

Cada ideia traz o gatilho, os passos e o resultado. A coluna "Precisa" diz se dá com o que já existe (**A**) ou só com stack própria (**B**). As aulas de origem estão nas notas.

### A. Medir o lançamento de verdade

| # | Ideia | Como funciona | Precisa |
|---|---|---|---|
| A1 | **Link rastreado da sala** | Webhook GET `/entrar/:canal?id=` → **redirect na hora** para o Zoom → em segundo plano: grava o clique, a tag "entrou" no AC e o canal (api, email, grupo). Você passa a saber quem entrou e por qual peça | A |
| A2 | **Status da Infobip na planilha** | Webhook de entregue, lido e falha → atualiza a linha do envio → contador por status e custo. Alimenta a skill `registro-disparo-api` sem digitar | A |
| A3 | **Três segmentos pós-live** | Inscritos, entraram (A1) e não entraram. Replay para quem não veio, oferta para quem veio | A |
| A4 | **Lead score da live** | +1 clique, +5 entrou no grupo, +10 respondeu no WhatsApp. Quem passa da faixa entra na lista quente | A |
| A5 | **Resumo diário no seu WhatsApp** | Redis PUSH a cada inscrição, compra ou resposta → às 18h junta tudo num texto ("142 inscritos, 3 falhas, 12 respostas") | A |
| A6 | **Painel ao vivo do projeto** | Metabase sobre uma tabela que o n8n alimenta (inscritos por base, entregues, falhas, custo) no lugar da planilha | B |

### B. Disparo que não perde lead nem queima número

| # | Ideia | Como funciona | Precisa |
|---|---|---|---|
| B1 | **Fila de disparo com freio** | Lista aprovada → cada lead numa fila → o consumidor envia com Wait e paralelismo baixo, **apagando da fila só no sucesso**. Se a API cair, retoma do ponto (o seu "retomar às 19h", automático) | A* |
| B2 | **Roteador de erro da Infobip** | HTTP "never error" → 2xx registra, **429 espera e repete**, 401 e 403 **desligam o fluxo e te avisam**, 5xx volta para a fila | A |
| B3 | **Porteiro antes do envio** | Stop and Error se o template não está aprovado, se o telefone não é numérico ou se a lista está abaixo do mínimo. O erro aparece e ninguém recebe mensagem quebrada | A |
| B4 | **Saldo zerado não apaga a fila** | A API responde "sem crédito" sem dar erro HTTP → o fluxo força o erro → a mensagem fica na fila até recarregar | A* |
| B5 | **Cota por número** | Redis INCR por número por dia, If abaixo do teto, Cron zera à meia-noite. Trava automática de volume | A* |
| B6 | **Quente primeiro** | Antes do "falta 1 hora", envia primeiro para quem clicou ou respondeu nos últimos 7 dias e depois para o resto, em blocos | A |
| B7 | **Higiene por entrega** | Quem não recebe em N disparos ganha a tag "não entrega" e sai das réguas. Economiza Infobip e protege o número | A |
| B8 | **Cron em minutos irregulares** | A régua de lembrete sai nos minutos 1, 6, 13 e 19, sem ritmo de robô | A |
| B9 | **Double opt-in de WhatsApp** | Link único de confirmação → campo "opt-in WhatsApp" → só esses entram no disparo de marketing | A |

\* No caminho A sem RabbitMQ nem Redis, o mesmo efeito sai de uma aba de "fila" na planilha com coluna de status, ou da Data Table do n8n. É mais lento, mas funciona.

### C. Conversa e atendimento

| # | Ideia | Como funciona | Precisa |
|---|---|---|---|
| C1 | **Opt-out automático** | "SAIR" em qualquer canal → tag de descadastro no AC → sai do grupo e das listas → resposta única "cadastro removido" | A |
| C2 | **Triagem de respostas** | Resposta ao disparo → Switch por palavra exata ("quero", "link", "valor", "parar") → responde, etiqueta ou chama humano | A |
| C3 | **Agente de dúvidas da live** | Pergunta no número de suporte → n8n → Dify com a base do lançamento (horário, link, FAQ e copy aprovada) → resposta. O cache responde as perguntas repetidas | B |
| C4 | **Áudio vira texto** | Lead manda áudio → transcrição → classificação de intenção → prioridade no atendimento. Ninguém precisa ouvir para triar | B |
| C5 | **Plantão da live no Chatwoot** | Número de suporte separado do de disparo, automação por palavra (link, valor, boleto, parcelar) → etiqueta, prioridade e atendente. Relatório de tempo de resposta | B |
| C6 | **Respostas prontas na voz do Marcio** | Cadastrar como acessar, replay, cupom e política. A macro responde e etiqueta de uma vez | B |
| C7 | **E-mail que puxa conversa** | Botão "dúvida? fala no WhatsApp" no e-mail da live. Conversa iniciada pelo lead é o melhor sinal de reputação | A |

### D. Grupos

| # | Ideia | Como funciona | Precisa |
|---|---|---|---|
| D1 | **Quem entrou e quando** | Evento de entrada no grupo → data e grupo no AC → boas-vindas no privado. Depois dá para ofertar a quem está há 60 dias | B (ou API do SendFlow, se ela expuser entradas) |
| D2 | **Radar de engajamento** | `messages.upsert` filtrado pelo grupo → "última mensagem" no contato → separa quem interage de quem só lê. Os engajados viram a base da próxima live | B |
| D3 | **Monitor de lotação** | A cada 10 minutos lê os participantes de cada grupo, soma e avisa quando um passar de X. O link sempre aponta para grupo com vaga | A (SendFlow) |
| D4 | **Enquete de qualificação** | Enquete no grupo e respostas lidas pelo evento de mensagem → interesse por tema | B |

### E. Agenda e evento

| # | Ideia | Como funciona | Precisa |
|---|---|---|---|
| E1 | **Disparo amarrado ao evento real** | A live vira evento no Google Agenda. "Evento iniciado" dispara o "ao vivo agora" e "terminado" dispara o replay. Se a live atrasar, basta mover o evento | A |
| E2 | **Inscrição tardia pula etapas** | A régua checa a data e quem chega no dia não recebe "faltam 3 dias" | A |
| E3 | **Consultoria agendada** | Webhook do Cal ou Calendly → tag no AC, aviso no Slack, lembrete de 1 hora e recuperação de quem faltou | A |
| E4 | **Quem não confirmou** | Toda segunda, lista os convidados `needsAction` e manda lembrete | A |

### F. Operação e segurança

| # | Ideia | Como funciona | Precisa |
|---|---|---|---|
| F1 | **Alarme de falha no seu WhatsApp** | Error Workflow global → nome do fluxo, erro e link da execução no seu celular | A |
| F2 | **Teste de fumaça antes da live** | Fluxo que manda texto, imagem e link para um número de teste e escreve OK ou FALHA no `notas.md` | A |
| F3 | **Congelamento pré-lançamento** | Checklist na planilha: versões, disco, números conectados e templates aprovados. Ninguém atualiza nada na véspera | A |
| F4 | **Webhooks com segredo e filtro** | Todo webhook novo nasce com segredo no cabeçalho, Filter dos campos obrigatórios e dedupe por telefone + evento. Passa no `n8n audit` | A |
| F5 | **Um fluxo por tarefa** | Criar no AC, gravar na planilha e mandar a boas-vindas em fluxos separados. Se um falha, os outros já aconteceram | A |
| F6 | **Backup dos fluxos no GitHub** | De hora em hora, só o que mudou. Volta uma versão da régua da live em um clique | A (num n8n seu) |
| F7 | **Pin data nos testes** | Fixar o payload de exemplo e a resposta da IA. Testes sem lead falso e sem gastar crédito | A |
| F8 | **Alerta de número caído** | `connection.update` → aviso imediato para religar antes do horário de envio | B |

### G. Produto (se quiser vender isso)

- **Pacote "instalação + manutenção quinzenal"** de n8n e mensageria para professores, com versionamento no GitHub e relatório de `n8n audit` como recorrência. #F340, #F349, #F379
- **Painel por cliente no Metabase**, vendido à parte. #F149
- **Onboarding de número automático:** pagamento → cria a instância → define o proxy → manda o token ao cliente. #F404
- O que o licenciamento permite: cobrar instalação e serviço do n8n, não o acesso ao n8n como SaaS. #F367

---

## 5. Por onde começar (ordem sugerida)

1. **F1, alarme de falha:** dez minutos de trabalho, e você para de descobrir erro pelo resultado.
2. **A2, status da Infobip na planilha:** fecha o ciclo do registro de disparo com dado real.
3. **A1, link rastreado da sala:** a primeira medição de presença de verdade, já para o próximo ATM.
4. **B2 + B3, roteador de erro e porteiro:** blindam o disparo que você já faz.
5. **C1, opt-out automático:** protege os números (o maior risco de ban é denúncia).
6. **E1, disparo amarrado à agenda:** o "ao vivo agora" sai no horário real.
7. **B1, fila com freio:** quando o volume justificar.
8. **Decidir o caminho B** (Chatwoot, agente Dify, eventos de grupo) com custo na mesa.

**Bloqueio prático:** a sua chave do n8n do Grupo Participa não enxerga os workflows. Para os itens 1 a 7 você precisa de **permissão de edição num projeto do n8n do Grupo** ou de **um n8n seu**. Essa é a primeira decisão.

---

## 6. Cuidados antes de aplicar

- **Regras da casa valem acima do curso:** dado de lead fica no CRM e no AC, nunca no repositório. Disparo da Infobip só sobe depois da sua aprovação (fluxo de revisão).
- **Evolution por QR Code é não oficial.** Se usar, faça com número isolado e diga isso no contrato com o cliente. Para disparo em massa, continue na Infobip.
- **API oficial não tem grupo:** o SendFlow continua sendo o caminho para grupos.
- **Preços e versões são de 2022 a 2024** (Webshare, Meta Verified, Dify, n8n 1.29). Confira antes de usar.
- **Nada do curso foi executado.** Scripts, stacks e o instalador do professor só foram lidos.

---

## 7. Notas detalhadas por faixa

| Nota | Aulas | Tema |
|---|---|---|
| [[cursos/formacao-promova-web/notas/01-setup-typebot-chatwoot-evolution]] | #F083 a #F118 | Typebot, Chatwoot e Evolution: o que cada uma faz, eventos e fila |
| [[cursos/formacao-promova-web/notas/02-setup-dify-n8n-cal-metabase]] | #F119 a #F153 | Dify, n8n em modo fila, Cal.com, Metabase |
| [[cursos/formacao-promova-web/notas/03-n8n-core-nodes-e-expressoes]] | #F154 a #F183 | Nodes básicos e expressões |
| [[cursos/formacao-promova-web/notas/04-n8n-gatilhos-webhooks-e-http]] | #F184 a #F219 | Gatilhos, webhook, segurança e HTTP Request |
| [[cursos/formacao-promova-web/notas/05-n8n-code-bancos-redis-rabbitmq]] | #F220 a #F269 | Code, MongoDB, MySQL, Redis, RabbitMQ |
| [[cursos/formacao-promova-web/notas/06-n8n-erros-mautic-e-google]] | #F270 a #F330 | Erros, Mautic, Sheets, Gmail, Agenda, Contatos |
| [[cursos/formacao-promova-web/notas/07-n8n-escala-manutencao-e-backup]] | #F331 a #F378 | Escala, upgrade, usuários, backup no GitHub, básico |
| [[cursos/formacao-promova-web/notas/08-whatsapp-evolution-parte-1]] | #F379 a #F391 | Evolution: instâncias, chaves, anti-ban, proxy |
| [[cursos/formacao-promova-web/notas/09-whatsapp-chatwoot-eventos-e-filas]] | #F392 a #F404 | Chatwoot, eventos, RabbitMQ no n8n, node da Evolution |
| [[cursos/formacao-promova-web/notas/10-mautic-automacao-de-marketing]] | #F405 a #F438 | Mautic: visão geral (leitura parcial) |
| [[cursos/formacao-promova-web/notas/11-configuracao-vps]] | #F001 a #F039 | VPS: Hetzner, DigitalOcean, firewall, SSH |
| [[cursos/formacao-promova-web/notas/12-docker-swarm-traefik-wordpress-mautic]] | #F040 a #F082 | Stack do Swarm, bancos, WordPress, Mautic 4 |
| [[cursos/formacao-promova-web/notas/13-mautic-1-fundamentos-crons-configuracoes]] | #F405 a #F410 | Mautic: crons e configurações |
| [[cursos/formacao-promova-web/notas/14-mautic-2-contatos-campos-segmentos]] | #F411 a #F416 | Mautic: contatos, campos, segmentos |
| [[cursos/formacao-promova-web/notas/15-mautic-3-formularios-ativos-focus]] | #F417 a #F423 | Mautic: formulários, ativos, Focus |
| [[cursos/formacao-promova-web/notas/16-mautic-4-pontuacao-campanhas-optin-boas-vindas]] | #F424 a #F430 | Mautic: pontos, campanhas, opt-in, boas-vindas |
| [[cursos/formacao-promova-web/notas/17-mautic-5-ebook-webinar-newsletter-emails]] | #F431 a #F438 | Mautic: e-book, webinar, newsletter, e-mails |
| [[cursos/formacao-promova-web/notas/18-produtividade-segundo-cerebro-time-blocking]] | #F439 a #F460 | Segundo Cérebro e time blocking |
