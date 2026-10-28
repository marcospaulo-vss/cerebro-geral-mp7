---
tipo: mapa-de-curso
curso: formacao-promova-web
faixa: "#F161 a #F320 + notas 04, 05, 06, 07"
tema: rastreio de clique por pessoa (AC, Infobip, SendFlow) com n8n
atualizado: 2026-10-28
---

# Mapa Promova Web 2: clique por pessoa com n8n (#F161 a #F320)

Fonte: 160 transcrições (#F161 a #F320) lidas inteiras, mais as notas 04, 05, 06 e 07. Onde está escrito **(inferência)**, a ideia não vem do curso, é aplicação ou alerta meu. Nada das aulas foi executado.

Ressalvas da fonte:
- A #F235 tem o texto da #F234, então a busca numérica no Mongo não está transcrita.
- O módulo de Code pula as aulas 84 a 87 e 90.
- O curso **não** cobre: Data Tables, Switchy, GraphQL, 307, header Location, prévia de link do WhatsApp, IMPORTDATA nem SQL injection pelo nome.

## 1. Arquitetura que sai das aulas

```
link no disparo  ->  GET /clique/:canal/:evento/:lead?t=<token>        (#F199, #F198)
  Webhook (Respond = "Using Respond to Webhook node")                   (#F201)
  -> Respond to Webhook: Redirect para o destino (sala/página)          (#F202)
  -> [segundo plano] Filter bot/token -> normaliza -> grava clique bruto (insert)
     -> upsert do perfil da pessoa (cliques, score, último clique)
     -> (opcional) fila -> tag/score no ActiveCampaign
Schedule a cada 5-15 min -> consolida score + "não clicou" -> CSV        (#F187, #F223)
GET /csv?token=...  -> Respond to Webhook (Text, CSV)  <- IMPORTDATA do Sheets
```

Princípio do professor: depois do redirect, o lead não espera nada. No #F202 ele põe um Wait de 30 s depois da resposta, o navegador já foi redirecionado e o workflow continua.

## 2. Itens por tema

### 2.1 Entrada do clique (webhook)

| Item | Aula | O que é | Como aplicar |
|---|---|---|---|
| Redirect rastreado | #F202 | Respond to Webhook > Respond With = **Redirect** + URL. O fluxo segue depois da resposta. | Coloque o Redirect logo depois do Webhook e grave tudo depois dele. Substitui o Switchy quando você precisa do clique por pessoa. |
| Modos de resposta | #F201 | Webhook > Respond: Immediately / When Last Node Finishes / Using Respond to Webhook. Dá para escolher código e cabeçalhos. | Use o 3º modo. Para o CSV, Respond With = Text. |
| Ignore Bots | #F201 | Opção do Webhook que descarta bots conhecidos (Google, Bing, Ahrefs, SEMrush). | Ligue no link de clique. Não cobre o robô de prévia do WhatsApp nem scanner de e-mail **(inferência)**, ver armadilhas. |
| Parâmetros de rota | #F199 | Path `/:canal/:evento/:lead`. O valor chega em `params`. Com variável no path, o n8n acrescenta um hash na URL. | Um endpoint só para os 3 canais: `api`, `email`, `grupo`. |
| Query string | #F198 | `?id=...` chega em `query`. Funciona em todo método. GET não tem body. | No AC, merge tag do ID do contato. Na Infobip, variável do template. |
| Cabeçalhos | #F200 | `x-forwarded-for`, `x-real-ip`, user-agent, cookie, host. "Nunca descartar." | Grave IP + user-agent + horário. É a base para marcar bot e clique repetido. |
| GET x POST | #F197, #F203, #F192 | O clique pelo navegador é GET. Eventos de sistemas chegam por POST. Responda o código que o remetente espera (200/201/204). | Clique = GET. Webhook de evento do AC/Infobip = POST com resposta 200. |
| URL teste x produção | #F195 | A de teste só funciona com o editor ouvindo. A de produção só com o workflow ativo. Pin data é ignorado em produção. Mudou path/método/auth: desativar e reativar. | Nas peças vai sempre a URL de produção. Teste no 1203 com o workflow ativo. |
| Path | #F196 | Não pode haver o mesmo path em dois workflows. Mantenha o hash e só acrescente um sufixo. Um trigger por workflow. | Workflows separados para clique e para CSV. Nada de path adivinhável. |
| Gatilho de app | #F189 | Gatilhos de app são webhooks criados por API ao ativar. | **(inferência, conferir)** O AC tem webhook de "clicou em link", que daria o clique por pessoa no e-mail sem encurtador. |

### 2.2 Segurança do webhook

| Item | Aula | Aplicação |
|---|---|---|
| Basic Auth / Header Auth (não existe Query Auth) | #F193 | O link do lead não tem como autenticar, quem chama é o navegador. |
| Autenticação tardia: Filter logo depois do Webhook, comparando token, assinatura ou IP | #F194 | No CSV: `?token=` validado num Filter, porque o IMPORTDATA não manda cabeçalho. No clique: token opaco por lead. |
| `x-forwarded-for` pode mostrar o IP do Traefik se o proxy estiver mal configurado. O Cloudflare acrescenta `x-real-ip`. | #F194 | Confira qual cabeçalho traz o IP real no seu servidor antes de usar IP para dedup ou para marcar bot. |
| WAF do Cloudflare na borda, path com hash | #F195, #F196 | Barra abuso antes de gastar execução. |
| Dado sensível em query fica no log do proxy, do n8n e do destino | #F215 | Não ponha telefone ou e-mail em claro no link. Use um ID opaco ou hash e resolva no n8n (LGPD). |
| Query Auth é "super inseguro" | #F209 | Tokens do Switchy, Infobip e AC vão em Header Auth. |
| `n8n audit` acusa webhook sem auth e sem filtro | nota 07 (#F349) | Rode depois de montar os fluxos. |

### 2.3 Normalização, dedup e score

| Item | Aula | Aplicação |
|---|---|---|
| `.trim().toLowerCase()`, `toTitleCase` | #F174, #F224 | Aplique no e-mail antes de buscar ou de usar como chave. |
| `length`, `startsWith('55')`, `includes` | #F175, #F177 | Telefone com 12 ou 13 dígitos começando com 55. Se não começar, prefixe. |
| `removeSpecialChars`, `replace` | #F178, #F224 | Telefone só com dígitos: `replace(/\D/g,'')` **(regex é inferência)**. |
| `isEmail`, `isNumeric`, `isEmpty` | #F180 | Crie os campos `email_valido` e `fone_ok` e filtre por eles. |
| `$ifEmpty`, `$if` | #F171, #F172 | Preencha `canal` com "nao_informado". Faixa: `$if(p>=X,'quente',$if(p>=Y,'morno','frio'))`. |
| `$now` / fuso do workflow | #F173, #F187 | Defina America/Sao_Paulo no workflow antes de tudo. É o "campeão de tickets". |
| Conversão: `toFloat` (o `toNumber` cortou 171,50 para 171), `Number()` com `NaN` silencioso | #F181-#F183, #F225 | Converta pontos e contagens antes de somar. |
| Remove Duplicates (só dentro da execução). Nulo misturado com texto dá erro: use `{{ $json.campo \|\| "" }}` | #F164 | Para "primeiro clique da pessoa", consulte a tabela ou o Redis antes de gravar. O node não deduplica entre execuções. |
| Filter, Sort, Limit | #F162, #F163, #F161 | Filter para bot e token. Sort por score para o CSV. Limit para o tamanho do lote. |
| Code Each Item x All Items | #F222, #F223 | Normalizar cada clique: Each Item. Agregar cliques por pessoa e calcular o score: All Items com `for` indexado e um objeto acumulador por telefone ou e-mail. |
| Arrays: `push`, `length`, `join` | #F226 | `links_clicados[]` por pessoa. `length` dá os cliques únicos. Monte o array de tags para o AC. |
| Gerar CSV | #F224, #F225 | `linhas.map(l=>l.join(',')).join('\n')` **(inferência)**. Número com ponto decimal, ver armadilhas. |
| Pontuação somar/subtrair | #F284 | O Mautic soma e tira pontos por ID (+10, −5, fica na linha do tempo). Eventos pontuáveis: formulário, pedido, pagamento, webinar. No AC: campo numérico ou tag por faixa. Exemplo: +5 no 1º clique, +2 por repetição, −N por X disparos sem clique (valores a definir). |
| Upsert pelo e-mail ("Create" que devolve o existente) | #F280 | No AC, o sync de contato por e-mail. Melhor ainda: levar o ID do contato no link e evitar a busca. |
| Segmento e campanha por API (imediato, sem esperar recalcular, que no Mautic grande leva até 1 h) | #F288, #F289 | Clicou: tag de evento (`sem-atm-...-clicou-api`) ou entrada/saída de automação no AC na hora. |
| Do Not Contact / unsubscribe | #F285 | Antes de pontuar ou reenviar, cheque se a pessoa está descadastrada. |
| Delete apaga o histórico todo (LGPD) | #F283 | Monte um fluxo de exclusão LGPD que apague a pessoa da tabela, do Redis e da planilha. |

### 2.4 Armazenamento (escolha da base)

| Opção | Aula | O que ensina | Uso no caso |
|---|---|---|---|
| Padrão log + perfil | #F231, #F232 | Insert sempre duplica (log). Update com **Upsert** por chave única. Find and Replace apaga os campos não enviados. | Vale para Data Table também: clique = insert no log; perfil = upsert por telefone/e-mail; nunca replace. |
| MongoDB | #F228-#F238 | `$exists:false` para quem não tem o campo; `$all`/`$in` em arrays; `$regex`; Limit/Skip/Sort. Query vazia traz ou apaga tudo. | "Não clicou" = `{cliques:{$exists:false}}`. |
| MySQL/Postgres | #F240-#F246 | Query vazia **para o fluxo**. UNIQUE + "Ignore" evita duplicata. Insert não devolve a linha. Até ~10 mil registros por carga; acima disso, paginar. | Se a Data Table ficar pequena para o volume. Postgres já existe no modo fila do n8n. |
| Cópia do dado com status | #F275 | Salve o payload na entrada e atualize o status a cada etapa. | O clique bruto na Data Table com status é a fonte do CSV e do reprocesso. |
| Google Sheets como banco | #F290 | A API é "extremamente limitada". Para volume, banco ou Baserow. | O Sheets só lê (IMPORTDATA); não grava clique a clique. |

### 2.5 Redis (contador e cache)

| Item | Aula | Aplicação |
|---|---|---|
| INCR atômico (começa em 1). Exemplo de cota diária com reset por Schedule `SET 0` | #F252 | `INCR clk:<evento>:<lead>:<link>` e `clk:<evento>:<lead>`. Resposta rápida, cabe antes ou depois do redirect. A aula não mostra INCR junto com TTL: zere no fechamento do evento ou teste o Expire. |
| SET com TTL (segundos), GET devolve nulo quando expira | #F249, #F250 | Chave de dedup `first:<evento>:<lead>:<link>` com TTL da janela do evento. O TTL também reduz retenção (LGPD). |
| Cache de token/ID: GET → IF vazio → API → SET TTL | #F251 | Cache de `token → contato AC`, para o pico de cliques não fazer uma chamada ao AC por clique. |
| JSON (`stringify`/`parse` no Code) | #F253, #F254 | Perfil compacto: primeiro e último clique, canais. |
| PUSH/POP | #F255, #F256 | Buffer de cliques esvaziado por Schedule. **Sem ack:** quebrou depois do POP, perdeu. |
| Pub/Sub | #F257, #F258 | Não guarda nada. 10 mensagens × 5 ouvintes = 50 execuções. Não use para gravar clique. |
| Credencial: rede interna, banco ≥10 | #F248 | Nunca exponha o Redis. Confira se a VPS tem Redis (o modo fila usa). |

### 2.6 Filas e escala para o pico pós-disparo

| Item | Aula | Aplicação |
|---|---|---|
| Webhook não faz fila. 1.000 eventos em <10 s; ~20-25 conexões simultâneas por instância | #F191 | Disparo Infobip para milhares de pessoas gera rajada. Mantenha curto o caminho até o redirect. |
| RabbitMQ: fila Quorum + Durable + argumento `x-queue-type=quorum` | #F261, #F263 | O webhook publica o clique e responde. O consumidor grava e pontua. |
| Trigger: ack **"When execution finishes successfully"**, Parallel Messages = N (nunca −1), Wait ≥1 s | #F264 | Paralelismo de acordo com a VPS (10-15 em máquina boa). |
| `x-delivery-count`; a mesma mensagem pode voltar | #F264 | O consumidor precisa ser idempotente (dedup por id do clique) para não contar em dobro. |
| Filas encadeadas | #F265 | Fila 1 grava o clique; fila 2 atualiza o AC. Se o AC cair, a contagem está salva. |
| Stop and Error com "200 mas inválido" | #F264, #F273 | Resposta "sem saldo/sem crédito": força erro e a mensagem fica na fila. |
| Modo fila: editor + webhook + worker (Postgres + Redis) | nota 07 (#F332-#F338) | Se o webhook cai, nada se perde; o worker processa depois. Concorrência do worker = 2× o paralelismo do trigger. |
| **Respond to Webhook prende a conexão até o worker terminar** | nota 07 (#F336) | É o "campeão de afogamento". Ponha o endpoint de clique num **serviço de webhook dedicado** (PathPrefix no Traefik, com réplicas) e o Redirect como 2º node. Nunca deixe nós pesados antes dele. |
| Medir antes de escalar (70-80% CPU/RAM). Ordem: concorrência → recursos → réplicas | nota 07 (#F334, #F337) | Na janela do disparo, suba a concorrência do worker e volte depois. |
| Timeout do workflow (10 min); "salvar progresso" obrigatório com Wait | nota 07 (#F372) | Em todo fluxo do clique. |
| Pruning de execuções (336 h / 10 mil) e não salvar sucesso em fluxo de alto volume | nota 07 (#F343) | O fluxo do clique roda milhares de vezes: salve só os erros. |

### 2.7 Chamadas a APIs (Switchy, AC, Infobip)

| Item | Aula | Aplicação |
|---|---|---|
| HTTP Request: um request por item, para no 1º erro, a não ser com **Retry On Fail** + **On Error → Continue** | #F216 | Lote de tags ou score no AC: um contato ruim não derruba o resto. |
| Options > Response > **Never Error** + Include Headers and Status, depois Switch por `statusCode` | #F274 | 2xx segue; 401 avisa e desativa o workflow; 429 Wait 30-60 s; 5xx vai para outra fila. |
| Status: 301 permanente, 302 temporário; 429 rate limit; 503 no próprio webhook = hora de escalar | #F205 | No clique use **302**. O 301 fica em cache no navegador e os cliques seguintes não chegam ao n8n **(inferência)**. |
| PUT sobrescreve tudo, PATCH só o campo | #F206, #F218 | Grave o score sem apagar os campos do contato. |
| Credencial predefinida dentro do HTTP Request; Header Auth para quem não tem node | #F208, #F209, #F212 | AC: credencial nativa. Switchy e Infobip: Header Auth. GraphQL do Switchy = POST com `{query, variables}` **(inferência)**. |
| `N8N_ENCRYPTION_KEY` nunca muda; perdeu, perdeu as credenciais | #F210 | Backup da chave no `.env` do servidor. |
| Paginação com limit/offset (o nome varia por API); resposta grande trava o navegador, não o servidor | #F213, #F214, #F244 | Puxe métricas do AC e da Infobip paginadas e com filtro. |
| Schedule/cron: fuso primeiro, espaçar os workflows 5 min, só buscar o que dá para processar até a próxima rodada | #F187, #F188 | Consolidação e polling das métricas (AC, Switchy, Infobip) a cada 5-15 min no evento. |
| Polling para reconciliar o que o webhook perdeu | #F185 | Compare o total do Switchy por link com a soma dos seus cliques por pessoa. Se divergir, há perda ou bot. |

### 2.8 Google Sheets e metrificação

| Item | Aula | Aplicação |
|---|---|---|
| **Cotas Sheets: 300 leituras/min e 300 escritas/min por projeto; 60/min por usuário** | #F302 | Gravar um clique por requisição estoura no pico. Grave na Data Table e deixe o Sheets ler via IMPORTDATA, que é função da planilha e em princípio não usa a cota da API do n8n **(inferência)**. |
| Append duplica; **Append or Update** com coluna-chave única; mapeamento manual | #F296 | Se for gravar no Sheets: aba "pessoas" com upsert por telefone ou e-mail, em lote com Wait de 1 s. |
| Read com filtro (`row_number`); ler tudo gasta cota | #F297 | — |
| Delete Rows: linha inicial + quantidade (errar apaga o resto) | #F298 | Evite automatizar exclusão. |
| Sheets Trigger: polling ≥1 min, "Both Versions" mostra o que mudou, só com o workflow ativo | #F299-#F301 | Mudança manual de status na planilha dispara uma ação. Cada polling gasta cota. |
| Um projeto Google por cliente (a cota é do projeto); ativar Sheets + Drive API; uma credencial por serviço | #F291-#F294 | Projeto próprio para a mensageria. |
| Error Trigger + Error Workflow (só produção, sem os dados do erro) | #F272, #F190 | Alerta no WhatsApp do Marcos Paulo quando o fluxo do clique ou do CSV falhar. |
| Gmail: 500/dia grátis, 2.000/dia Workspace, usar até 80%; estourou, +1 dia bloqueado | #F304 | Não é canal de massa. Massa fica no AC. |
| Agenda: Get Many devolve o `responseStatus` (`needsAction`) dos convidados | #F320 | Confirmação de convite como sinal extra de engajamento. |

## 3. Armadilhas

1. **Clique falso de prévia ou scanner** **(inferência; o curso só tem o Ignore Bots, #F201).** O WhatsApp busca o link para gerar a prévia (user-agent tipo `WhatsApp/…`) e os scanners de e-mail abrem os links. Tratamento:
   - filtre pelo user-agent (#F200) e não pontue esses cliques;
   - considere ignorar cliques nos primeiros segundos após o envio, ou vários do mesmo IP de datacenter;
   - prefira contar quem completou o redirect.
2. **Latência do redirect.** Respond to Webhook prende a conexão até o worker responder e pode afogar todos os webhooks (#F336). API no n8n é mais lenta que código (#F201). Mitigação: Redirect como 2º node, serviço de webhook dedicado com réplicas, gravação pesada em fila (#F259, #F264).
3. **Rajada pós-disparo.** O webhook não faz fila (#F191). 503 no próprio n8n quer dizer que é hora de escalar (#F205).
4. **Contagem dobrada.** Reentrega do RabbitMQ (#F264), Remove Duplicates só dentro da execução (#F164), 301 em cache (#F205). É preciso idempotência por id do clique ou chave Redis.
5. **Cotas do Sheets** (60/min por usuário, #F302). Não grave clique a clique. O IMPORTDATA tem cache próprio do Google, então a atualização não é instantânea **(inferência)**.
6. **CSV e locale** **(inferência a partir do #F225).** Vírgula decimal num CSV separado por vírgula quebra o IMPORTDATA. Mande número com ponto e textos entre aspas.
7. **LGPD:**
   - dado na query fica em log (#F215), então use um ID opaco;
   - TTL no Redis (#F249);
   - exclusão completa (#F283) e respeito ao descadastro (#F285);
   - o CSV público do IMPORTDATA expõe dados se a URL vazar: use um token (#F194) e mande o mínimo (sem e-mail em claro, se possível);
   - dado de lead nunca no repositório (regra do CLAUDE.md).
8. **URL de teste nas peças** ou workflow inativo (#F195). Mudou o path: desative e reative.
9. **Fuso** não definido no workflow (#F173, #F187) desloca "clicou hoje" e os horários.
10. **SendFlow (grupo):** o link é o mesmo para todos, então não há identidade por pessoa **(inferência)**. Sai só o total, a não ser que o link seja por pessoa ou cruzado com outro sinal.
11. **Query vazia:** no MySQL para o fluxo (#F241); no Mongo traz ou apaga tudo (#F233, #F234). Use "Always Output Data" / IF.
12. **SQL injection** **(inferência; o #F242 só concatena expressão dentro do SQL)**: parâmetro vindo do link nunca entra concatenado no SQL. Use Query Parameters.
13. **OAuth Google em modo teste:** só os e-mails cadastrados conectam (#F291). O refresh token expira em ~7 dias **(inferência; não está na aula)**. Publique o app.
14. **Error Trigger** não roda em execução manual e não traz os dados (#F272). O reprocesso depende da fila ou da cópia com status (#F275).

## 4. Ordem sugerida de montagem (inferência)

1. Webhook GET `/clique/:canal/:evento/:lead` → Respond Redirect 302 → Filter de bot (user-agent) → normalização (Code Each Item) → Data Table `cliques` (insert) → upsert em `pessoas` (cliques, links[], score, ultimo_clique).
2. Workflow de erro + timeout + só salvar erros.
3. Schedule de 10 min: Code All Items calcula o score e a faixa e marca "não clicou" (base de envio menos `pessoas` com clique) → Data Table `score`.
4. Webhook GET `/csv?token=` → Filter token → Code gera CSV → Respond Text. A planilha usa `IMPORTDATA`.
5. Reconciliação com o Switchy (total por link) e com o AC (clique nativo por contato).
6. Se o pico doer: Redis INCR/dedup e depois RabbitMQ + webhook dedicado.
