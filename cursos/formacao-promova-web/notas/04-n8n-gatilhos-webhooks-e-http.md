---
tipo: nota-de-curso
curso: formacao-promova-web
faixa: "#F184 a #F219"
atualizado: 2026-10-21
---

> Parte do [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp|dossiê de automações n8n + WhatsApp]]. Lida das transcrições automáticas: termos corrigidos, o que não tem fonte está marcado como duvidoso. As ideias aplicadas são sugestões, não falas do professor.

# Notas 04: n8n triggers, webhooks e API HTTP (aulas #F184 a #F219)

## 1. Resumo da faixa

A faixa tem dois módulos. O primeiro (#F184-#F203) cobre os gatilhos do n8n: polling (Schedule), webhook e stream, os gatilhos de app, os "outros" (IMAP, Error Trigger, arquivo, Form, Chat, Execute Workflow) e um mergulho no node Webhook. O segundo (#F204-#F219) ensina o node HTTP Request: códigos de status, métodos, credenciais (predefinidas e genéricas), query string, cabeçalhos, body JSON e os verbos GET, POST, PUT, PATCH e DELETE. O CRM de exemplo é o Mautic, mas serve para qualquer API REST (CRM, ActiveCampaign, Infobip, SendFlow). O professor repete que o HTTP Request é o "canivete suíço" do n8n: quando o node nativo não cobre uma operação, o HTTP Request cobre. Pregação central: ler a documentação da API de cada sistema, nunca adivinhar. O módulo também traz segurança de webhook (autenticação nativa, autenticação tardia, URL com hash, firewall na borda) e como transformar o n8n em uma API (Respond to Webhook, redirect rastreado).

## 2. Capacidades concretas

### Tipos de gatilho
- **Três modelos de entrada**: polling (o workflow busca de tempos em tempos, conecta/pesquisa/desconecta), webhook (o sistema externo empurra o evento na hora) e stream (conexão aberta o tempo todo, para volume alto, ex.: RabbitMQ, Redis Pub/Sub). Proporção que ele usa: cerca de 90% webhook, 5% polling, 5% stream. #F185
- **Polling não é defasado**: ele consulta o Hotmart por polling mesmo havendo webhook, "porque é mais controlável". Serve para reconciliar o que o webhook perdeu. #F185
- **Primeira etapa é sempre um gatilho**: App Event, Schedule, Webhook, Form, Manual, Execute Workflow (modularização) e "Other ways". #F186
- **Trigger Manual** para desenvolver em modo teste. #F186
- **Form Trigger** (formulário dentro do n8n, ainda limitado na época): serviria para inserir manualmente um aluno/lead cujo evento travou, disparando o workflow. #F186, #F190
- **Gatilhos de app (On App Event)**: mais de 250 integrações. Por baixo, quase todos são webhooks: ao clicar em "testar" o n8n cria o webhook no sistema via API, ao ativar o workflow cria, ao desativar apaga. Equivale a usar o node Webhook e cadastrar à mão. Exceção: gatilhos de stream (RabbitMQ, Redis). #F189
- **Outros gatilhos**: Chat/LangChain Trigger (para agentes de IA), IMAP (caixa de e-mail monitorada por polling, com filtro de não lidos e pasta), Error Trigger (workflow B recebe os erros do workflow A), monitor de arquivo/pasta local, "quando a instância inicia ou reinicia" (alerta de queda), Form, SSE (em descontinuação), Execute Workflow Trigger (modularizar um workflow grande em vários). #F190

### Schedule Trigger
- **Regras visuais**: segundos, minutos, horas, dias, semanas (escolhendo dias da semana) e meses (dia do mês). Aceita várias regras no mesmo node e as soma (ex.: 14h40 mais "toda hora no minuto 15"). #F187
- **Cron**: 5 campos separados por espaço (minuto, hora, dia do mês, mês, dia da semana de 0=domingo a 6=sábado). Operadores: `-` faixa, `,` lista, `*` todos, `*/N` passo. Exemplos: `*/10 * * * *` a cada 10 min; horário comercial seg-sex em minutos irregulares. #F188
- **Cron como validador**: o site de apoio traduz a expressão em linguagem natural e acusa erro de sintaxe. #F188
- **Payload do Schedule**: traz timestamp, data legível, dia da semana, ano, mês, dia, hora, minuto, segundo e fuso, aproveitável ao longo do workflow. #F187
- **Uso mensal**: no dia 1 às 7h ele lê uma planilha de clientes e cria no ClickUp as tarefas de emissão de nota fiscal e cobrança do mês. #F187
- **Rotina semanal**: no domingo o n8n preenche a semana inteira do ClickUp com tarefas roteadas por pessoa, com base em consultas ao banco (clientes sem contato, tickets abertos há mais de uma semana). #F188
- **Sincronização de leads**: a cada 15 min consulta o banco, sincroniza novos leads com Mautic, HubSpot e planilha, e manda e-mail de boas-vindas. #F187

### Node Webhook
- **Métodos aceitos**: GET, POST, PUT, PATCH, DELETE e HEAD. Cada verbo tem convenção: POST cria (99% dos webhooks), GET busca, PUT substitui o objeto inteiro (perde campos não enviados), PATCH altera só o campo enviado, DELETE apaga, HEAD só verifica (monitores de uptime usam). #F192, #F206
- **Duas URLs**: teste (cai no editor, só recebe depois de clicar em "ouvir/testar workflow") e produção (só funciona com o workflow ativo). A URL de produção pode ir para instâncias separadas e escaláveis. Erro clássico: montar em teste e esquecer de trocar a URL no sistema de origem. #F194, #F195
- **Pin data**: depois de receber um exemplo real, fixar (pin) para não precisar disparar de novo. O pin só vale em modo teste; em produção ele é ignorado. #F194, #F195
- **Path customizável**: aceita texto fixo, subpastas e variáveis. Não pode haver o mesmo path em dois workflows; dentro do mesmo workflow é possível dois webhooks no mesmo path com métodos diferentes. #F196
- **Parâmetros de rota (`:variavel` no path)**: um único endpoint atende vários clientes/sistemas, e o valor chega em `params`. Ex.: `/novo-pedido/:cliente`. #F199
- **Onde chegam os dados**: `headers`, `params`, `query` e `body`. GET e DELETE não têm body (o que vier é ignorado). POST/PUT/PATCH têm body, query e params. Query serve para todos os verbos. #F197, #F198, #F203
- **Cabeçalhos úteis**: IP de origem (X-Forwarded-For, X-Real-IP), host, protocolo, assinatura/secret do sistema, cota ou créditos restantes, versão de plugin, página de conversão. Vale olhar sempre, nunca descartar. #F200
- **Código de resposta configurável** (200, 201, 204). Sistemas como o Mautic tratam 200 como sucesso e marcam erro com 400/404. Conferir na documentação qual código o remetente exige. #F203
- **Modos de resposta**: imediato, ao terminar o último node, ou delegado ao node Respond to Webhook. #F201
- **Opções do node**: CORS (domínios permitidos quando o chamador é navegador; não vale para chamadas de servidor), Ignore Bots (lista de bots como Google e Bing), Raw Body (corpo cru sem converter para JSON), Binary Property (receber arquivo: imagem, PDF, zip). #F201
- **Normalizar o payload**: o payload do Mautic passa de 200 campos; um Set logo depois mapeia só e-mail, nome etc. #F198, #F203

### Respond to Webhook
- **Responde com**: todos os itens, primeiro item, JSON específico, texto plano ("OK"), arquivo binário (imagem gerada), vazio, ou redirect. Código de resposta e cabeçalhos customizáveis. #F201
- **Mini-API em cima do n8n**: o chamador manda GET/POST com query ou body, o workflow roda os nodes e o último devolve a resposta. Mais lenta que código dedicado, mas funciona. #F201, #F197
- **Link rastreado com redirect**: o clique chega no webhook com o ID/e-mail do contato na query, o Respond to Webhook redireciona na hora para o destino (ex.: sala da live), e o workflow segue em segundo plano gravando o clique, dando pontuação no CRM, mandando mensagem de agradecimento. O usuário não espera. #F202

### Segurança do webhook
- **Autenticação nativa**: nenhuma (padrão), Basic Auth (usuário e senha) ou Header Auth (nome de cabeçalho e valor fixo). Não há Query Auth. #F193
- **Header Auth a partir de um secret**: se o remetente (Mautic, Hotmart, Stripe) manda um cabeçalho fixo, vira credencial Header Auth e o webhook rejeita o resto na entrada. #F194
- **Autenticação tardia**: webhook aberto, e o primeiro node é um Filter que compara token, assinatura ou IP de origem; se falhar, o workflow para. #F193, #F194
- **Validação por IP**: se o remetente sempre vem de um servidor fixo, um Filter no X-Forwarded-For basta. #F194
- **Firewall na borda (Cloudflare WAF)**: regras que barram a requisição antes de chegar ao servidor (custo zero de processamento). Possível por haver URLs de teste e produção separadas. #F195
- **Path com hash aleatório**: não trocar por nomes previsíveis (`/pedidos/hotmart`). Se quiser identificar, manter o hash e só acrescentar um sufixo curto. #F196
- **Desativar e reativar o workflow** depois de mudar método, path ou autenticação limpa o cache do webhook. #F195

### Node HTTP Request
- **Terceira versão do node**; versões antigas continuam funcionando em workflows importados. #F211
- **Todo node de integração é HTTP por baixo**: o HTTP Request dá acesso a endpoints que o node nativo omite (a equipe do n8n mantém os nodes enxutos de propósito). #F211
- **Credenciais**: predefinidas (uma por sistema, reutilizáveis tanto no node nativo quanto no HTTP Request) e genéricas (Basic Auth, Header Auth, Query Auth, OAuth). Troca a senha na credencial e todos os workflows atualizam. #F208, #F209, #F212
- **Credencial para sistema sem node nativo**: Header Auth com nome e token (caso típico: Evolution API usa cabeçalho de chave da API; Bearer token). #F209, #F212
- **Armazenamento**: credenciais ficam criptografadas no banco com a chave de criptografia da instalação. Perdeu a chave, perdeu as credenciais. Exportar/importar é possível via comando de backup (sem criptografia, com cuidado). #F210
- **GET com query**: `Send Query Parameters` (limit, offset, minimal etc.). O nome do parâmetro varia por API. Lista grande pode travar a exibição no navegador; limitar a quantidade resolve. #F213, #F214
- **Cabeçalhos customizados** em qualquer verbo. Dado sensível vai em cabeçalho (criptografado pelo TLS e fora dos logs de proxy), nunca em query (que fica em log). #F215
- **POST com body**: campos de formulário no próprio node ou JSON. Campos podem ser mapeados arrastando de nodes anteriores, em qualquer parte (URL, método, body). #F216
- **Envio em lote automático**: se a entrada tem N itens, o node faz N requisições em sequência. #F216
- **Body JSON direto**: `{{ $json }}` envia o objeto inteiro que chegou. Alternativa: um Set antes monta os nomes de campo exatos que a API pede e o HTTP só repassa. #F217
- **PUT/PATCH com ID na URL** via expressão (`/contacts/{{ $json.id }}/edit`). Mautic: PUT cria se o ID não existir; PATCH não. #F218
- **DELETE sem body**; segunda chamada ao mesmo recurso devolve erro 404. #F219
- **Retry On Fail** (engrenagem do node): número de tentativas e intervalo; combinado com "Continue" (on error: continuar) o lote segue para os itens seguintes mesmo com falha em um. Padrão sem isso: o workflow para no primeiro erro. #F216
- **Timeout configurável** (serviços lentos, ex.: Hotmart). #F205

### Códigos de status (referência)
- 1xx informativos (101 troca de protocolo para WebSocket); 2xx sucesso (200 ok, 201 criado, 204 sem conteúdo); 3xx redirecionamento (301 permanente, 302 temporário, 304 cache); 4xx erro do cliente (400 requisição inválida, 401 não autenticado, 403 autenticado sem permissão, 404 não existe, 408 timeout, 410 existiu e foi removido, 413 payload grande demais, 429 excesso de requisições/rate limit); 5xx erro do servidor (500 genérico, 502 bad gateway, 503 sobrecarga/indisponível, 504 gateway timeout). #F205
- 503 no próprio webhook do n8n indica que é hora de escalar. 502 aparece quando o serviço ainda está subindo. #F205
- Autenticação (quem é você) é diferente de autorização (o que você pode fazer); o n8n cuida só da autenticação, a autorização vive dentro do sistema consumido. #F207

## 3. Padrões e boas práticas do professor

- **Um trigger por workflow**, com uma única exceção aceita: GET e POST no mesmo path (ex.: verificação de webhook do WhatsApp Cloud API faz um GET com challenge e depois só POSTs). #F196
- **Fuso horário em primeiro lugar**: configurar o timezone do workflow (e da instância) antes de agendar qualquer coisa. Ele diz que é campeão de chamados de suporte. Perguntar o fuso do cliente. #F187
- **Escalonar horários de schedules**: não deixar vários workflows no mesmo minuto; espaçar de 5 em 5 minutos. #F187
- **Regra de ouro do polling**: buscar só o que dá para processar antes da próxima rodada. Respeitar rate limit do sistema consultado. Intervalo mínimo bom: 5 a 10 min; segundos só com infraestrutura forte. #F187
- **Ao mudar horário de um schedule, desativar e reativar** para reiniciar o relógio interno do n8n. O schedule roda no editor; réplicas do editor duplicam execuções. #F187
- **Embaralhar horários de envio de mensagens** com cron em minutos irregulares (1, 6, 13, 19, 24...) para o envio não ter ritmo robótico no WhatsApp, rodando só em horário comercial. A fila de mensagens fica numa planilha ou Baserow e cada rodada envia uma. #F188
- **Pin data** a cada novo tipo de evento para estudar a estrutura recebida. #F194, #F197
- **Responder o código certo ao remetente** (200, 201 ou 204) e conferir na documentação. #F203
- **Normalizar** logo após o trigger para reduzir centenas de campos aos que o workflow usa. #F198, #F203
- **Parâmetro de rota para identificar origem** (cliente, sistema) em vez de endpoint por cliente. #F199, #F203
- **Documentação primeiro**: caminho (`/api/...`), verbo, parâmetros, código de resposta esperado e autenticação saem da doc. #F213
- **Preferir o HTTP Request ao node nativo** quando precisa de controle fino; mapear no próprio node ou num Set antes. #F211, #F217
- **Credencial predefinida quando existir**, genérica quando não existir. #F212
- **"Milhagem"**: inventar workflows para ganhar prática. #F211
- **Chave de criptografia do n8n nunca muda** e deve ter backup. #F210
- **Defesa em camadas**: autenticação no webhook, validação tardia com filtro, WAF na borda, path com hash. #F193-#F196

## 4. Ideias aplicadas ao Marcos Paulo

1. **Webhook de eventos da Infobip (entregue/lido/falha/resposta) para a planilha de controle**. Gatilho: webhook POST com Header Auth. Passos: Set (número, status, template, horário) → Google Sheets (atualiza linha do envio) → contador por status. Resultado: custo e falhas do disparo atualizados sem digitar, alimentando o que hoje é feito pelo registro de disparo.
2. **Link rastreado com redirect nas peças do ATM**. Gatilho: webhook GET `/entrar/:evento` com `?tel=` ou `?id=`. Passos: Respond to Webhook (redirect para a sala do Zoom na hora) → registra clique no Sheets/CRM → adiciona tag "entrou na live" no ActiveCampaign. Resultado: sabe quem clicou, por qual canal (parâmetro de rota `:canal` = api, email, grupo) e quando, sem atrasar o redirecionamento.
3. **Webhook do ActiveCampaign (inscrição, abertura, clique) para o CRM**. Gatilho: webhook POST. Passos: Filter de assinatura → HTTP Request POST/PATCH no CRM criando/atualizando o contato com tag da origem → Respond 200. Resultado: lead de e-mail e de API na mesma base sem cadastro manual (respeitando que dado de lead fica no CRM, não no repositório).
4. **Reconciliação por polling dos leads da planilha**. Gatilho: Schedule a cada 15 min (cron `*/15`). Passos: HTTP GET na API da fonte → compara com a planilha → insere só os novos → dispara o template de boas-vindas. Resultado: cobre os eventos que o webhook perdeu.
5. **Régua de lembretes por cron em horários embaralhados**. Gatilho: Schedule com cron em minutos irregulares durante a janela de lembrete (ex.: 18h30 e 19h30 do dia da live). Passos: lê próxima linha "pendente" da fila → HTTP POST na Infobip → marca "enviado". Resultado: cadência humana, menos pico e menos risco de bloqueio.
6. **Workflow de erro centralizado**. Gatilho: Error Trigger. Passos: coleta nome do workflow e erro → HTTP POST no SendFlow/WhatsApp pessoal do Marcos Paulo ou Slack. Resultado: alerta imediato quando um disparo ou sincronização cai durante a live.
7. **Alerta de reinício da instância**. Gatilho: "quando a instância inicia". Resultado: aviso de que o n8n caiu e voltou, antes de um evento.
8. **Controle de grupos do SendFlow via HTTP Request**. Gatilho: Schedule a cada 10 min no evento. Passos: HTTP GET na API do SendFlow (participantes por grupo) → soma → grava no Sheets → se um grupo passar de X, avisa para abrir outro. Resultado: monitor de lotação sem abrir o painel.
9. **Recebimento de resposta do lead (WhatsApp) com triagem**. Gatilho: webhook POST da Infobip (mensagem recebida). Passos: Switch por palavra-chave ("quero", "link", "parar") → HTTP POST de resposta ou tag no CRM → opt-out imediato em "parar". Resultado: atendimento básico automático e lista limpa (importante para o anti-ban).
10. **Pré-inscrição por formulário próprio**. Gatilho: Webhook POST com CORS limitado ao domínio da página. Passos: valida campos → cria contato no ActiveCampaign (HTTP POST) e na Infobip (se aplicável) → Respond JSON com mensagem de sucesso. Resultado: página de captura sem plataforma terceira.
11. **Form Trigger para inclusão manual de aluno/lead** (quando a plataforma travar), disparando o fluxo completo de boas-vindas. #F186
12. **Caixa de e-mail monitorada (IMAP)** para respostas de campanha: classifica (interesse, dúvida, descadastro) e cria tarefa/tag no CRM.
13. **Painel de saúde de API por webhook GET**: um endpoint `/status` com Respond to Webhook devolvendo contagens de leads por base (ex-alunos, Acelera, pré-checkout), consultável por URL ou por agente de IA.
14. **Tag de reaquecimento em lote com tolerância a falha**: HTTP PATCH/POST em muitas linhas com Retry On Fail e continuar em caso de erro, para que um número ruim não pare 5.000 envios.
15. **Chat Trigger/agente de IA como atendente** que usa o HTTP Request como ferramenta para consultar o CRM ou o ActiveCampaign (base para a frente de IA e automação).

## 5. Limites e pegadinhas

- Webhook de teste só recebe após clicar em "ouvir" e fica no editor; o de produção só funciona com o workflow ativo. Trocar a URL no sistema de origem ao publicar é a principal causa de "funciona no teste e não em produção". #F195
- Pin data é ignorado em produção. #F195
- Mudou método, path ou autenticação do webhook: desativar e reativar. #F195
- Dois workflows não podem ter o mesmo path (o segundo não ativa). #F196
- A maioria dos remetentes (Hotmart, por exemplo) não autentica o webhook; sem filtro tardio ele fica aberto ao mundo. Header Auth só serve se o remetente mandar um valor FIXO (no teste, o Mautic mandava assinatura variável). #F193, #F194
- Não existe Query Auth no node Webhook. #F193
- GET e DELETE não têm body; enviar body em GET é ignorado (não é bug). #F197, #F216, #F219
- Responder o código errado (400, 404) faz o remetente marcar o webhook como com erro, mesmo tendo recebido os dados. #F203
- Schedule roda no editor: não replicar o editor; mudou horário, desativar e reativar. #F187
- Polling com volume acima da capacidade de processar no intervalo sobrecarrega; respeitar rate limit (429). #F187, #F205
- Fuso horário errado faz o disparo sair na hora errada. #F187
- HTTP Request em lote para no primeiro erro, a menos que se configure retry e continuar. #F216
- PUT sem todos os campos apaga os demais; usar PATCH para editar um campo. Alguns sistemas (Mautic) criam no PUT e não no PATCH, cada API tem seus truques. #F192, #F218
- Dado sensível em query string fica nos logs de proxy, do servidor e do próprio n8n. #F215
- Respostas grandes (ex.: lista de 30 contatos do Mautic, 200+ KB de JSON) travam a interface do navegador, não o servidor; limitar com `limit`/`minimal`. #F213, #F214
- API feita com Respond to Webhook é mais lenta que código dedicado. #F201
- Perder a chave de criptografia do n8n = perder todas as credenciais. #F210
- Dois nomes de parâmetro de paginação diferem por sistema (limit, offset, itens); a Hotmart "deveria ser REST e não é", o que não impede o uso. #F204, #F214
- O WhatsApp oficial devolve 413 para vídeo acima de 16 MB. #F205
- Features em beta na época da gravação (Form Trigger, Chat Trigger/LangChain) e SSE em descontinuação: conferir o estado atual antes de depender. #F186, #F190
- Promessas de performance e fórmulas de proporção (90/5/5) são impressões pessoais do professor, não medições (duvidoso como regra geral). #F185
