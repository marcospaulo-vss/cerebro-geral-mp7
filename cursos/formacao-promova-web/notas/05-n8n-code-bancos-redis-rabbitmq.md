---
tipo: nota-de-curso
curso: formacao-promova-web
faixa: "#F220 a #F269"
atualizado: 2026-10-21
---

> Parte do [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp|dossiê de automações n8n + WhatsApp]]. Lida das transcrições automáticas: termos corrigidos, o que não tem fonte está marcado como duvidoso. As ideias aplicadas são sugestões, não falas do professor.

# Notas 05: n8n Code, bancos, Redis e filas (aulas #F220 a #F269)

## 1. Resumo da faixa

Cinco blocos do curso do Luiz Eduardo (Formação Promova Web). (1) Processamento de dados com o Node Code do n8n (JavaScript): modos "uma vez por item" e "todos os itens", strings, números e arrays. (2) MongoDB como banco padrão para guardar JSON: inserir, upsert, find-and-update, find-and-replace, limit/skip/sort, delete, buscas por número, texto, regex, array e existência de campo. (3) MySQL: credencial, query simples e dinâmica, query montada no Metabase, paginação, insert e update direto no banco (caso Mautic). (4) Redis: cache de chave/valor com expiração, cache de token de API, contador, JSON em string, lista (push/pop) e pub/sub em tempo real. (5) RabbitMQ: teoria de filas, criação de fila, credencial, publicar, consumir com confirmação só no sucesso, paralelismo, filas encadeadas e instalação/atualização do servidor pelo painel do curso.

A tese do professor que atravessa tudo: o n8n é uma ferramenta de ETL (entra dado, transforma, sai para algum destino). Quem não trata o dado acumula "débito técnico" e vai ser "cobrado como programador". Tratar tipo, formato e padrão logo no começo do fluxo, guardar o dado certo, e nunca perder mensagem (fila + confirmação).

---

## 2. Capacidades concretas

### 2.1 Node Code (JavaScript)

- **Node Code substitui Function e Function Item.** Mesmo editor, dois modos de execução. Quem migrou do Function Item sente que a linha ficou maior (`$input.item.json.campo`), mas ganhou flexibilidade e autocompletar. #F221, #F222
- **Modo "Run Once for Each Item"** (antigo Function Item): o código roda uma vez por item, o n8n entrega um item por vez. Menos memória, menos carga no servidor, é o modo recomendado no dia a dia, inclusive com dezenas de milhares de itens. Dentro dele se usa `$input.item.json`. Devolve-se sempre o item (`return $input.item`). #F222
- **Modo "Run Once for All Items"** (antigo Function): recebe tudo de uma vez via `$input.all()`, você mesmo faz o loop e pode devolver qualquer array; o n8n converte para o formato interno. Consome muito mais memória (clona tudo), serve para casos específicos como cálculo que depende de todos os itens. #F223
- **Truque de produtividade:** logo no início, jogar o JSON numa variável curta (`let aluno = $input.item.json;`), trabalhar nela e, no fim, devolver (`$input.item.json = aluno`). Evita erro de digitação e linhas gigantes. #F222, #F224
- **Criar propriedade nova no JSON** é só atribuir (`aluno.passou = aluno.nota >= 9`). Sem declarar nada. Entra 2 campos, sai 5. #F222
- **Buscar dados de outro node** dentro do código (ex.: `$('NomeDoNode').all()` / método de itens do node), sem depender de ser o node anterior. Exemplo da aula: somar notas de um node anterior para calcular média e marcar quem ficou acima da média. Serve para somar pedidos de um cliente e gravar total gasto. #F222
- **Variáveis embutidas que aparecem no autocompletar:** `$runIndex` (posição do item no loop, útil para numerar sequência de mensagens e ordem de envio), `$today` (data de hoje), informações do workflow, referência a outros nodes. #F222
- **Bibliotecas externas no Code** (Lodash, Moment) já vêm habilitadas no instalador do curso, via variável de ambiente; expressões não aceitam import, o Code sim. Python no Code estava "em implementação" pelo n8n na época. #F221
- **Expressão vs Code:** expressão (`{{ }}`) roda via `eval`, uma linha, sem import, ideal só para ligar um node ao outro. Processamento de verdade vai para o Code. #F221
- **Três loops em modo "todos os itens":** `forEach` (mais legível, usa closure), `for...of` (menos memória), `for` clássico por índice (o mais econômico, pode alterar o array direto). Índice começa em 0. #F223
- **Strings:** `toLowerCase()`, `toUpperCase()`, `trim()` (remove espaço antes/depois, útil em CSV sujo), concatenar com `+`, `replace(busca, troca)`, `split(separador)` (nome e sobrenome; separar e-mail do domínio com `split('@')[1]`), `join`. JavaScript não tem "capitalizar" nativo (primeira letra maiúscula), o professor entrega um snippet na página da aula. Toda alteração precisa ser reatribuída. #F224
- **Números:** converter com `Number(x)`; se não for número devolve `NaN` sem derrubar o fluxo (depois você trata). Tudo em JS é float. Sempre converter antes de calcular, comparar ou gravar. `toLocaleString('pt-BR')` e `Intl.NumberFormat` (moeda BRL) formatam valor para exibir (mensagem de WhatsApp, e-mail), nunca para gravar no banco (banco usa ponto decimal, formato ISO). #F225
- **Arrays:** declarar `[]`, `push()` (acrescenta no fim), acessar por índice (`cursos[0]`), `splice(indice, quantidade)` remove (sem o 2º argumento remove do índice até o fim), `join(', ')` transforma lista em texto natural para mensagem. Usado para montar tags no formato que APIs de CRM/marketing pedem (adicionar tag em contato é por array). #F226
- **n8n sempre trabalha com array de itens:** mesmo "uma pessoa" é um array com 1 item. #F226
- **Node Set (com "Keep Only Set") e Rename Keys** como alternativa sem código para montar o modelo de dados antes de gravar (manter só campos desejados, renomear `id` para `customer_id`). #F230, #F245
- **Customer Datastore (node de exemplo do n8n)** gera dados fictícios para testar workflows. #F230

### 2.2 MongoDB

- **Banco de documentos JSON.** Banco = conjunto de coleções; coleção = "tabela". Precisa de pelo menos uma coleção, senão o Mongo descarta o banco vazio. Cliente visual usado: Studio 3T (IntelliShell para consultas). #F228
- **Credencial:** host (nome interno na rede Docker), nome do banco, usuário, senha, porta. Dica: usar o nome do banco no nome da credencial (cada credencial é amarrada a um banco). #F229
- **Operação Insert:** insere sempre, mesmo duplicando. Bom para log e histórico. #F231
- **Operação Update com Upsert:** define um campo-chave (e-mail, telefone, CPF, número do pedido, ID); se existir atualiza, se não existir cria. Pode rodar quantas vezes quiser sem duplicar. É a forma recomendada para cadastro de lead/contato. #F231
- **Mapeamento dinâmico de campos:** em vez de listar campo por campo, usa-se um snippet de expressão com `Object.keys($json).join(',')` no campo "fields", para gravar todas as propriedades que chegarem (útil para webhooks sem padrão fixo, como pedidos que ganham campos extras). Padrão fixo: listar manualmente. #F231
- **Date Fields (opções):** informar quais campos devem virar data de verdade no Mongo; sem isso a data fica como string e não dá para operar. #F231
- **Campo `_id` é interno** do Mongo (não editável). Não criar campo chamado `id`; renomear para algo como `customer_id`. #F230, #F231
- **Find and Update:** pesquisa por um campo único e adiciona/atualiza campos sem apagar o resto (ex.: criar array `tags` num contato vindo de formulário). Aceita upsert. #F232
- **Find and Replace:** troca o registro inteiro pelo que você mandou (apaga o que não foi enviado). #F232
- **Find com Limit, Skip e Sort:** `limit` = quantos pegar, `skip` = quantos pular (paginação: limit 100 / skip 0, depois skip 100...), `sort` em JSON (`{"campo": 1}` crescente, `-1` decrescente). Query vazia traz tudo e pode travar o n8n. #F233
- **Delete:** consulta de igualdade (`{"customer_id": 123}` número sem aspas, texto com aspas). Retorna quantos removeu. #F234
- **Buscas:** por número (igualdade), por texto (igualdade exata, forma completa com `$eq` ou forma curta), por `_id`, por **regex** (equivalente ao LIKE do SQL, mais poderoso: por parte do e-mail, domínio, nome). #F235, #F236
- **Busca em array:** campo = valor (traz quem tem aquele item), `$in` (tem qualquer um da lista, "OU"), `$all` (tem todos da lista, "E"). Ideal para segmentação por tags num CRM próprio. #F237
- **Existência:** `$exists: true/false` (tem/não tem o campo) e `null` (campo ausente OU valor nulo). Usado para enriquecimento: achar quem ainda não tem informação X e ir buscar. #F238
- **Casos de uso citados:** guardar ID do contato do Mautic, guardar mensagem de WhatsApp enviada (histórico), data lake de leads, base para telas no AppSmith/ToolJet (cursos seguintes). #F231, #F238

### 2.3 MySQL

- **Credencial** (host interno da rede Docker, banco, usuário, senha, porta 3306). Acesso remoto vem desativado por padrão no MySQL; o painel do curso tem opção para habilitar. #F240
- **Operação "Execute Query":** SQL livre. Se a consulta voltar vazia, o fluxo para (comportamento padrão do node, atenção). Exemplo: ler a tabela de leads do Mautic. #F241
- **Query dinâmica via expressão:** monta o SQL concatenando campos de outros nodes. Texto com aspas, número sem, data com aspas e em formato ISO (usar node Date). Ex.: `LIKE '%dominio%'`. #F242
- **Metabase como gerador de SQL:** monta a pergunta visualmente, usa "ver SQL", cola no n8n. Ideal para quem não sabe SQL; o resultado alimenta notificação, e-mail, Telegram, WhatsApp. #F243
- **Paginação de leitura:** query com `FLOOR(id/50)` agrupando para gerar a lista de páginas, Split In Batches para percorrer página por página, e outra query com `LIMIT 50 OFFSET (pagina*50)`. Evita carregar tabela grande. Ideia final do professor: jogar cada página como mensagem numa fila RabbitMQ. #F244
- **Insert:** escolhe tabela, lista as colunas que serão gravadas (as demais são descartadas), nomes precisam bater com as colunas (usar Rename Keys). Opção **Ignore**: com índice UNIQUE (ex.: e-mail), ignora erro de chave duplicada sem derrubar o fluxo. Não devolve a linha, devolve info (linhas afetadas, ID inserido). #F245
- **Update:** escolhe chave de atualização (ID, e-mail, CPF) e colunas. Retorna linhas encontradas e alteradas (se nada mudou, diz que rodou mas não alterou). #F246
- **Atualizar direto no banco do Mautic** em vez de chamar a API: lote mais rápido e menos carga no servidor (com cuidado: respeitar estrutura, índices, tipos). #F246
- **Limite prático:** até uns 10 mil registros por carga no n8n; acima disso paginar; com muitas colunas, menos ainda. #F241

### 2.4 Redis

- **O que é:** banco chave/valor em memória RAM, muito rápido, só guarda **string** (até 512 MB por chave). Já vem instalado nas instalações do curso; o próprio n8n em modo fila usa Redis. #F247, #F249
- **Credencial:** host interno, porta padrão, sem senha (rede Docker, não exposto na internet). Número do banco: usar de 10 para cima (1 a 4 são usados por sistemas). #F248
- **SET com expiração (TTL em segundos):** guarda valor e apaga sozinho. Retorna o próprio input, funcionando como "cache intermediário". #F249
- **Chave composta** (ex.: `lead_<id>` guardando o e-mail) para não consultar API/banco toda hora; **chave fixa** (ex.: `ultimo_lead`, `token_hotmart`) para trocar informação entre workflows. #F249
- **GET:** busca a chave e escreve numa propriedade do item; se expirou ou não existe devolve nulo (tratar com IF). Sempre volta string. #F250
- **Padrão "cache de credencial":** GET na chave do token, IF vazio, se vazio chama a API para gerar o token, SET com TTL, volta ao GET; se tem, segue. Pode ser sub-workflow chamado por Execute Workflow. Evita bloqueio por muitas gerações de token, rate limit e custo de crédito de API. Também serve para cachear validação de e-mail por 24h para não pagar duas vezes. #F251
- **INCR (increment):** contador atômico de 1 em 1. Padrão: contar chamadas do dia, IF "ainda abaixo do limite", seguir ou parar; um Cron à meia-noite (ou de hora em hora) zera a chave. Serve para cota diária de API, limite de envios de WhatsApp, limite de alertas por hora. #F252
- **JSON no Redis:** `JSON.stringify` para gravar e `JSON.parse` (no Code) para ler; permite passar objeto inteiro de um workflow para outro. #F253, #F254
- **PUSH / POP (lista):** PUSH acrescenta item numa lista (chave), POP lê e remove o primeiro (FIFO como descrito na aula). Usado para "digest": acumula ao longo do dia e dispara tudo num horário (resumo de leads, pedidos). Não é fila robusta como RabbitMQ (sem confirmação). #F255, #F256
- **Pub/Sub:** node Redis **Publish** publica em um canal; **Redis Trigger** em outro workflow escuta o canal e roda na hora. Opções: converter o corpo para JSON e receber só a mensagem. Não guarda nada (se ninguém escuta, perde). Vários workflows ouvindo o mesmo canal rodam em paralelo; 10 mensagens x 5 ouvintes = 50 execuções simultâneas. Diferente do Execute Workflow, que é síncrono (espera terminar). #F257, #F258

### 2.5 RabbitMQ (filas)

- **O que é:** servidor de filas com protocolo AMQP. Produtor cria mensagem, consumidor processa; o n8n faz os dois papéis. #F259, #F260
- **Ciclo de vida da mensagem:** na fila (pronta) -> entregue ao consumidor (fica "pendente de confirmação", ninguém mais pega) -> ACK (sucesso, some da fila) ou rejeição (volta para a fila ou é descartada). #F260
- **Metadados em cabeçalho:** dá para mandar origem do lead (Facebook, Mautic, HubSpot, Hotmart) como cabeçalho, sem misturar com o dado. #F260
- **Tipo de fila Quorum:** moderna, sobrevive a reinício do servidor (persistida em disco). Criada no painel web (Queues, Add new queue). #F261
- **Credencial no n8n:** host interno, porta AMQP interna (não expor à internet), usuário, senha, virtual host `default`. #F262
- **Node RabbitMQ (envio):** modo Queue, nome da fila, **Send Input Data** (envia o que chega do node anterior; por isso montar um "modelo" com Set/Code antes), marcar **Durable**, e para fila Quorum informar o argumento/cabeçalho `x-queue-type: quorum`. Sem exchange: o roteamento é feito no próprio n8n (vários nodes RabbitMQ para várias filas). #F263
- **Envio em volume:** Split In Batches (ex.: 100 por vez) + Wait de 1 a 2 segundos para não sobrecarregar o Rabbit. #F263
- **RabbitMQ Trigger (consumo):** opções-chave:
  - **Acknowledge / remover da fila:** "quando a execução finalizar com sucesso" (nunca "imediatamente" nem "quando terminar" que conta erro como fim). #F264
  - **Parse JSON Body** e **Only Content** (sem os cabeçalhos do Rabbit). #F264
  - **Mensagens paralelas:** número fixo de execuções simultâneas (comportamento de stream, quando uma acaba pega outra); `-1` pega tudo e pode travar o servidor. #F264
  - Argumento da fila Quorum repetido no trigger. #F264
- **Node Wait** em todo consumidor (ao menos 1 segundo) para dar respiro e controlar vazão e rate limit. #F264
- **Stop and Error** para forçar erro quando a API responde "sem crédito"/resposta inesperada sem lançar exceção, impedindo que a mensagem saia da fila. #F264
- **Cabeçalho `x-delivery-count`** (ao tirar "Only Content"): mostra quantas vezes a mensagem foi reentregue. #F264
- **Filas encadeadas:** fila A -> workflow processa -> publica na fila B -> workflow processa -> fila C. Cada etapa só avança se a anterior deu certo (atomicidade parecida com transação). Se falhar, a mensagem volta e para naquela etapa, sem avançar com dado ruim. #F265
- **Exemplo real do professor (compra aprovada):** webhook do Hotmart cai em várias filas: liberar acesso, enviar senha, cadastrar no Mautic, cadastrar no HubSpot, planilha do financeiro, Mongo. Uns 10 workflows, ~12 filas. Se uma etapa quebra, ninguém perde informação e há alerta. #F259, #F261

### 2.6 Infra do curso (painel Promova Web)

- Instalação gera Portainer + Docker + proxy reverso com SSL automático; exige Debian 11 limpo, regra de ~1 GB de RAM por aplicativo, disco NVMe preferível, **backup ligado em produção**, DNS apontado **antes** do script (Let's Encrypt pune tentativas falhas). #F266, #F267
- RabbitMQ instala por comando do instalador (aguardar ~5 min o primeiro boot) e atualiza com update do instalador + comando de update do app. #F268, #F269

---

## 3. Padrões e boas práticas do professor

- **Tratar dado no começo do fluxo** (logo após o webhook e a validação de segurança): converter tipos, padronizar texto, validar formato. Débito técnico "vem cobrar". #F220
- **Tipo certo no banco:** número como número, data como data, texto limpo; webhook do Hotmart manda tudo como string, converter sempre. #F225, #F230, #F231
- **Salvar formato ISO, exibir no formato local** (formatação só na hora de mostrar). #F225
- **Gravar só o que precisa** (Keep Only Set), nomes de campo padronizados, nunca um campo `id` no Mongo. #F230
- **Preferir Code a expressão** para processamento; preferir modo "each item" para poupar memória; escolher loop pelo consumo de memória em volume grande. #F221, #F223
- **Upsert por chave única** em vez de insert cego; no MySQL, índice UNIQUE + Ignore. #F231, #F245
- **Cuidado com operações destrutivas:** Find and Replace apaga o que não foi enviado; Delete sem filtro zera a coleção; sempre filtrar por registro específico. #F232, #F234
- **Limitar leituras** (limit/paginação; até ~10 mil registros por vez no n8n). #F233, #F241, #F244
- **Cache no Redis** para token, validações pagas, IDs resolvidos; usar TTL como auto-limpeza e para conformidade (não guardar token em banco durável). #F249, #F251
- **Usar fila para tudo que não precisa de resposta imediata** ("o máximo que puder usar fila, use"). #F244, #F264
- **Confirmar só no sucesso, sempre com Wait e paralelismo calculado** pela memória do servidor. #F264
- **Fila durável (Quorum + mensagem durable)** para dado que não pode perder (compra, aluno novo). #F261, #F263
- **Segurança de rede:** Redis, Rabbit e Mongo ficam só na rede interna do servidor, sem exposição à internet. #F248, #F262
- **Modularizar:** Execute Workflow (síncrono) para sub-rotinas; Pub/Sub ou filas para trabalho assíncrono/paralelo. #F251, #F258
- **Bancos para o dia a dia:** Mongo para quem usa no-code (guardar JSON), MySQL quando o destino já é relacional (Mautic, WordPress). #F245
- **Backup ativo em produção** e dimensionamento de servidor por aplicativo. #F267

---

## 4. Ideias aplicadas ao Marcos Paulo

1. **Fila de disparo com freio (Infobip).** Gatilho: lista de leads aprovada para a live. Passos: Split In Batches grava cada lead (já com telefone padronizado em E.164 pelo Code) numa fila Quorum; um consumidor com Wait e paralelismo baixo chama a API de template; confirmação só em sucesso, falha volta para a fila. Resultado: respeita rate limit, nada se perde se a API cair, e dá para retomar depois (como o "retomar às 19h").
2. **Contador de cota de envio no Redis.** Gatilho: cada chamada de envio. Passos: INCR na chave do dia/do número; IF abaixo do limite; Cron zera à meia-noite (ou por hora). Resultado: trava automática por número de envio, serve de anti-ban e de controle de custo por régua.
3. **Cache de token e de IDs.** Gatilho: qualquer workflow que precisa de token/ID de sistema externo (Infobip, ActiveCampaign, SendFlow, CRM). Passos: GET no Redis, se nulo gera e grava com TTL. Resultado: menos chamadas, menos risco de bloqueio, menos latência durante o pico da live.
4. **Upsert de lead no Mongo como base central.** Gatilho: lead entra por qualquer origem (página, grupo, API, e-mail). Passos: Code normaliza (telefone, e-mail minúsculo, trim), Mongo Update com upsert por e-mail/telefone, array `tags` e `origens`. Resultado: uma ficha por pessoa, sem dado de lead em arquivo do repositório.
5. **Segmentação por tags com `$in` e `$all`.** Gatilho: preparar disparo. Passos: consulta no Mongo (ex.: tem `acelera` E `nao_assistiu`), exporta lista. Resultado: listas de reengajamento ("quem se inscreveu e não entrou") sem planilha manual. Também achar quem NÃO tem a tag com `$exists: false` ou `null`.
6. **Digest com Redis PUSH/POP.** Gatilho: cada compra, inscrição ou resposta do dia. Passos: PUSH na lista; Cron às 18h faz POP em loop e monta um resumo com `join`. Resultado: relatório diário de inscritos/compras no WhatsApp do Marcos Paulo sem consultar nada na hora.
7. **Pub/Sub para "evento da live".** Gatilho: webhook de "live começou". Passos: Publish no canal; 3 workflows ouvintes em paralelo (mensagem de grupo, disparo para não inscritos, atualização do CRM). Resultado: tudo dispara no mesmo segundo, sem esperar um sub-workflow terminar. Cuidado com o pico de execuções.
8. **Filas encadeadas para pós-inscrição.** Gatilho: nova inscrição. Passos: fila 1 grava no Mongo, fila 2 coloca na lista do ActiveCampaign, fila 3 adiciona no grupo/avisa no SendFlow, fila 4 dispara o template de boas-vindas. Resultado: se o ActiveCampaign cair, o lead não segue para o disparo e nada se perde; corrige e a fila anda.
9. **Mensagem personalizada com arrays.** Gatilho: confirmação de inscrição em mais de uma live/curso. Passos: Code usa `join` para "você está inscrito em A, B e C", `Intl.NumberFormat` para valores. Resultado: texto natural em template e e-mail.
10. **Relatório automático de lista via SQL (Metabase + MySQL).** Gatilho: Cron diário. Passos: query montada no Metabase, executada no n8n, resultado vira mensagem de resumo. Aplicável se algum sistema usado tiver MySQL acessível; hoje o foco seria Mongo.
11. **Alerta com limite por hora (Redis INCR).** Gatilho: erro em disparo. Passos: INCR; só avisa os primeiros 5 por hora. Resultado: aviso no WhatsApp sem enxurrada.
12. **Validação de telefone/e-mail com cache de 24h** antes de gastar crédito de API de validação ou template. Resultado: não paga duas vezes pelo mesmo lead que entrou em mais de uma lista.
13. **Stop and Error como porteiro.** Quando a API do Infobip responde "saldo insuficiente" sem erro HTTP, o fluxo força erro e a mensagem volta para a fila até o saldo ser recarregado (padrão da aula sobre "crédito acabou").
14. **Histórico de mensagens enviadas no Mongo** (ideia do professor para WhatsApp): gravar cada envio (lead, template, hora, status) como base para o controle de custo e a planilha de controle do evento.

---

## 5. Limites e pegadinhas

- Node Code muda a sintaxe: `$input.item.json.campo`, não mais `item.campo`; sempre devolver o item no modo each item. #F222
- Modo "todos os itens" clona tudo na memória; com muitos itens trava, principalmente com n8n em modo fila (várias execuções ao mesmo tempo). #F223
- JavaScript não tem capitalizar nativo; `NaN` não gera erro, passa em silêncio e quebra depois. #F224, #F225
- Strings precisam ser reatribuídas; `string + número` vira texto; `número + número` soma. #F224
- `splice(2)` sem 2º argumento apaga do 2 até o fim. #F226
- Mongo: banco sem coleção é descartado; campo `id` confunde com `_id`; datas viram string sem "Date Fields"; Find and Replace apaga campos; Delete com query vazia apaga tudo; Find com query vazia em banco grande pode travar o n8n; texto precisa de aspas e igualdade exata. #F228 a #F238
- Upsert: se a chave escolhida não for única de verdade, vai mesclar ou duplicar de forma inesperada. (decorre das aulas) #F231
- MySQL: query vazia interrompe o fluxo; acesso remoto desligado por padrão; insert/update não devolvem a linha; datas em formato ISO; Insert sem UNIQUE duplica a cada execução. #F241, #F245, #F246
- Carga sem paginação acima de ~10 mil registros pesa o n8n. #F241
- Redis guarda só string (converter JSON); valor expirado volta nulo (tratar); Pub/Sub não guarda mensagem (ouvinte offline perde); PUSH/POP não tem confirmação nem controle de falha como o RabbitMQ; multiplicação de execuções no Pub/Sub. #F249, #F250, #F256, #F258
- Rabbit: fila Quorum exige cabeçalho `x-queue-type` no n8n (suporte nativo ausente na época); sem "remover só no sucesso" uma falha apaga a mensagem; com mensagem sempre falhando e sem limite de paralelismo ela volta em loop e pode sobrecarregar o servidor (o professor alerta para "-1"); a mensagem com erro fica reentregando indefinidamente (visível em `x-delivery-count`), ou seja, é preciso corrigir a causa ou haver alerta; mensagens grandes em lote sem Wait/batches sobrecarregam o Rabbit. #F263, #F264
- Primeiro boot do RabbitMQ leva ~5 minutos. #F268
- Servidor: Debian 11, máquina zerada, 1 GB por app, DNS antes do script, backup ligado. (versão do sistema operacional é do momento do curso; conferir se ainda vale.) #F267
- Itens que o professor deixa para aulas futuras (não cobertos nesta faixa): curso de data/timezone, API do Mautic, AppSmith/ToolJet, bibliotecas extras no Code, token do Hotmart em aula própria. #F220, #F225, #F251
