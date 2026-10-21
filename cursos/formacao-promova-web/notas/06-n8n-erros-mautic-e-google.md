---
tipo: nota-de-curso
curso: formacao-promova-web
faixa: "#F270 a #F330"
atualizado: 2026-10-21
---

> Parte do [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp|dossiê de automações n8n + WhatsApp]]. Lida das transcrições automáticas: termos corrigidos, o que não tem fonte está marcado como duvidoso. As ideias aplicadas são sugestões, não falas do professor.

# Notas 06: n8n, erros, Mautic e Google (F270 a F330)

## 1. Resumo da faixa

A faixa tem quatro blocos. (1) Tratamento de erros no n8n (F270 a F275): o professor diz que o n8n tem pouco recurso nativo de erro e que a base de tudo é fila (RabbitMQ), validação de dados e conhecimento dos limites de terceiros. Mostra o Error Trigger (só alerta), o Stop and Error (erro proposital), o HTTP Request com "never error" mais Switch por status code, e a cópia do dado em banco antes de processar. (2) Nodes do Mautic (F276 a F289): credenciais, ativar a API, criar/ler/atualizar/apagar contato, pontos, Do Not Contact, busca, envio de e-mail por API, entrada/saída de campanha e segmento. (3) Google (F290 a F302, F305 a F306 e outras): projeto no Google Cloud, tela de consentimento OAuth2, uma credencial por serviço, Sheets (append, upsert, leitura filtrada, delete, trigger de mudança) e as cotas. (4) Gmail (F303 a F315), Agenda (F316 a F323) e Contatos (F324 a F330): enviar HTML/Markdown/anexo/rascunho, ler e filtrar, trigger de e-mail novo, marcar como lido, criar/buscar/alterar/apagar evento, trigger de evento, CRUD de contatos.

A mensagem repetida: o workflow tem de ser pensado para falhar. O que protege é a fila, a cópia do dado e a validação, não o alerta.

## 2. Capacidades concretas

### 2.1 Erros e resiliência
- **Error Trigger + "Error Workflow"**: um workflow separado com o node Error Trigger recebe nome do workflow, ID, node que falhou, código e mensagem do erro e link da execução. Configura-se em Settings do workflow de origem. Serve para montar alerta (HTML com link da execução, enviado por Gmail, Telegram ou Slack). Só dispara em produção (workflow ativo), não em execução manual. Não entrega os dados que falharam e não permite reprocessar. #F272
- **Stop and Error**: lança uma exceção própria quando o dado é inconsistente (e-mail ou telefone inválido, estoque negativo), sem nenhum node ter falhado. A mensagem aparece no Error Trigger. #F273
- **HTTP Request com Options > Response > "Never Error" + incluir cabeçalhos/status**: o node não quebra o fluxo e devolve o status code. Depois um IF/Switch roteia por código: 200/201/205 segue; 401 avisa e desativa; 429 espera (Wait) e tenta de novo; 5xx vai para outra fila ou banco. #F274
- **Desativar o próprio workflow por erro de autenticação ou crédito**: no ramo 401 usa-se o node n8n para desativar o workflow e avisar a pessoa responsável (WhatsApp/Telegram), para não ficar gerando erro em loop. Rate limit não desativa, só espera. #F274
- **Reprocessamento via fila (RabbitMQ)**: se o workflow falha, a mensagem volta para o fim da fila; nenhuma execução se perde. O "queue mode" do n8n é outra coisa e não dá controle de consistência. #F271, #F272
- **Cópia do dado em banco (ex.: MongoDB) como controle de estado**: salva o payload no início, atualiza o status a cada etapa (ok/erro) pelo ID e apaga ou marca como concluído no fim. Dá para montar painel (AppSmith) com o que falhou. #F275
- **Nodes de validação citados**: Filter, IF, Code, Compare Datasets, node de comunidade JSON Schema (barra o fluxo se o input não bate com o esquema), node de datetime para normalizar datas. #F271
- **Wait + Split in Batches para respeitar rate limit**: processa um item por vez, espera 1 s entre eles e volta ao loop. #F271, #F296

### 2.2 Mautic (node nativo)
- **Credenciais**: Mautic API (usuário e senha, exige ligar "autenticação básica" nas configurações de API do Mautic) ou OAuth2 (mais seguro, revogável, exige URL de callback do n8n e ligar a API no Mautic). Dica: aumentar o tempo de vida do token OAuth, porque o n8n não renova bem. Criar um usuário administrador só para o n8n (auditoria separada). #F276 a #F279
- **Contact > Create como "upsert coringa"**: enviando só o e-mail, cria se não existe e devolve o contato (com ID) se existe; com outros campos, também atualiza. Evita Get/Update. Campos extras via "Add Field" e "Custom Fields" (lista puxada da API do Mautic, inclusive tipos data, número, boolean). E-mail é chave única, não duplica. #F280
- **Contact > Get / Update / Delete**: exigem o ID do contato. Só compensam se o ID já chega de fora; senão usar Create para obter o ID. Delete apaga o histórico todo (útil para LGPD). #F281 a #F283
- **Edit Contact Points**: soma ou subtrai pontos (lead score) por ID; retorna success=1; aparece na linha do tempo do contato. #F284
- **Edit Do Not Contact List**: adiciona ou remove do canal e-mail com motivo (unsubscribed, bounce, manual) e comentário. Útil para receber webhook de bounce do provedor SMTP e marcar no Mautic. Dá para montar página de descadastro personalizada chamando isso por API. #F285
- **Get Many com Search**: usa a sintaxe de busca do Mautic (`tag:nome`, `segment:alias`, `!is:anonymous`, `email:`), com limite, order by (id, date_added, date_identified, date_modified) e direção asc/desc. #F286
- **Send Email**: envia por ID do contato um e-mail publicado do tipo "campanha", em tempo real, sem passar por segmento ou campanha (economiza 2 a 3 minutos de espera). #F287
- **Campaign > Add/Remove contact**: injeta ou tira o contato de uma campanha por API; ex.: compra aprovada remove da campanha de carrinho abandonado. #F288
- **Segment > Add/Remove contact**: idem para segmento (indicado em segmento estático, sem reprocessamento). Uma automação grande pode levar até 1 hora para recalcular segmentos; por API é imediato. #F289
- **Webhook Hotmart de carrinho abandonado** usado como gatilho de exemplo (nome, e-mail, telefone). #F280

### 2.3 Google em geral
- **Projeto no Google Cloud + tela de consentimento OAuth2** (tipo externo para Gmail comum, interno para Workspace). App em modo teste exige cadastrar até 100 e-mails de teste; a tela "Google não verificou" é esperada. Preferir OAuth2 a conta de serviço. #F291
- **Ativar cada API na Biblioteca**: Sheets e Drive (Drive permite escolher planilha e aba em lista), Gmail, Calendar, Contacts e People (as duas, no caso de Contatos). Esperar 1 a 2 minutos. #F292, #F293, #F305, #F317, #F325
- **Uma credencial OAuth (client ID/secret) por serviço**, nomeada com o e-mail conectado; o mesmo client pode ser reaproveitado entre contas, mas cada conta precisa ser autorizada. Sheets e Sheets Trigger têm credenciais separadas no n8n. #F294, #F300, #F306, #F318, #F326
- **Painel de cotas** (APIs e serviços > ativados > cotas): mostra consumo, erros e limites por minuto e por usuário. Sheets: cerca de 300 leituras e 300 escritas por minuto no projeto e 60 por usuário. Calendar: 10 mil por minuto no projeto, 600 por usuário. #F302

### 2.4 Google Sheets
- **Append e Append or Update (upsert)**: Append duplica; Append or Update exige coluna-chave única (ID, e-mail, telefone). Mapeamento manual coluna a coluna dá mais controle do que automático. #F296
- **Read Rows com filtro** (uma ou mais colunas) ou ler tudo (pesado e gasta cota). Retorna `row_number`. #F297
- **Delete Rows**: pede a linha inicial e quantas apagar. Primeiro ler com filtro para obter `row_number` (linha 1 é cabeçalho). Pegadinha: quantidade errada apaga o resto. #F298
- **Google Sheets Trigger**: eventos "linha adicionada", "linha atualizada" ou "adicionada ou atualizada", com intervalo de verificação (polling de 1 minuto em diante), e opção de devolver só a versão nova, só a antiga ou as duas (mostra qual campo mudou, valor antigo e novo). Só funciona com o workflow ativo. Transforma a planilha em banco reativo. #F299 a #F301
- **Operações de documento** (criar/apagar planilha) ainda são fracas; melhor ter a estrutura pronta. #F295, #F296
- Alternativa citada: Baserow como meio-termo entre planilha e banco. #F290

### 2.5 Gmail
- **Send Message em HTML**: node HTML (gerar template) com `{{ $json.name }}`, depois Gmail Send com tipo HTML. Aceita templates de repositórios e de editores visuais. Fica registro na pasta Enviados. #F307
- **Markdown para HTML** (node Markdown, "documento completo") para e-mail textual, com tom mais pessoal. #F308
- **Anexos**: precisam ser binário (campo "data"); vários anexos; origem pode ser download, Drive, Dropbox, PDF gerado. #F309
- **Draft > Create**: grava rascunho para revisão humana antes do envio (ex.: texto gerado por IA). #F310
- **Get Many Messages**: limite, "Simplify" desligado traz cabeçalhos, HTML e texto. Filtros: lido/não lido, spam/lixeira, labels, texto de busca igual ao do Gmail, intervalo de datas, remetente. #F311, #F312
- **Gmail Trigger (Message Received)**: polling a cada X minutos, executa um workflow por mensagem não lida, com os mesmos filtros. #F313
- **Get a Message** por ID, com download de anexos e corpo completo (o Trigger e o Get Many costumam trazer versão resumida). #F314
- **Mark as Read / Unread**: obrigatório depois de processar, senão o item volta e entra em loop. Não marcar se outro sistema (CRM) lê a mesma caixa. #F315
- **Limites de envio**: 500 por dia em Gmail gratuito, 2 mil por dia em Workspace; estourar penaliza com mais 1 dia sem enviar. Recomendação: no máximo 80% do limite. #F304

### 2.6 Google Agenda
- **Create Event**: start e end obrigatórios; opções de attendees (e-mail, Google envia convite), summary (título), descrição, local, ocupado/disponível, evento de dia inteiro, permitir convidados editarem ou convidarem, ocultar lista de convidados, recorrência, limite de convidados, enviar atualização ou não, lembretes padrão. #F319
- **Get Many com intervalo de datas + query** (busca em título, descrição e participantes), opção "single events" para ignorar recorrentes. Retorna ID e status de resposta de cada convidado (`needsAction`, etc.). #F320
- **Update Event** (precisa do event ID, obtido por pesquisa): mesmo conjunto de campos da criação. Pegadinha: o campo attendees é lista separada por vírgula e substitui os existentes. #F321
- **Delete Event**: sem lixeira. #F322
- **Google Calendar Trigger**: evento criado, atualizado, iniciado e terminado, com filtro por palavra-chave. Em teste devolve o último evento. #F323
- **Padrão "front-end em outra ferramenta"**: gestão no Baserow, webhook dele aciona o n8n que cria ou atualiza o evento. #F321

### 2.7 Google Contatos
- **Create Contact** com nome, sobrenome, e-mails e telefones (arrays com tipo), endereço, aniversário, empresa, campos custom, notas, relações. Retorna foto de perfil e IDs. #F327
- **Get Many com query** (starts-with; usar e-mail, evitar telefone por causa de DDD e 55); exige informar quais campos ler. Combinar com IF "is not empty" para "se existe atualiza, se não cria". Marcar "Always Output Data" no node. #F328
- **Update** por ID e **Delete** por ID (pela API não vai para a lixeira). #F329, #F330

## 3. Padrões e boas práticas do professor

- Pensar em fila desde o dia 1; fila não evita erro, mas permite replay. #F271
- Três fontes de erro: inconsistência de dados (campeã), escalabilidade/volume e limites de terceiros (rate limit, conexões de banco, crédito). #F271
- Consistência antes de velocidade; otimizar só depois de funcionar. #F271
- Nem todo erro gera exceção: dado errado gravado em silêncio também é erro; validar e lançar erro proposital. #F271, #F273
- Error Workflow só para alerta; tratamento real é fila e HTTP com roteamento por status. #F272, #F274
- Salvar cópia do dado no início e atualizar o status; dá auditoria e reprocesso. #F275
- Usar HTTP Request em vez do node nativo quando precisar de controle de resposta. #F274
- Mautic: usuário exclusivo para a integração; preferir OAuth2; Create no lugar de Get/Update quando só se tem o e-mail; enviar e-mail e entrar em campanha por API para ganhar tempo. #F278, #F280, #F287, #F288
- Google: um projeto por cliente (cotas e segurança), uma credencial por serviço, nome da credencial com o e-mail, ativar só as APIs usadas, guardar o JSON do client em local seguro. #F291, #F294, #F306
- Lotes pequenos com Wait entre itens para qualquer API. #F296
- Sempre marcar e-mail como lido após processar; limite de 80% do envio diário do Gmail. #F304, #F315
- Operações destrutivas (apagar linha, evento, contato) com muito cuidado; o professor evita automatizar apagar. #F298, #F322, #F330
- Planilha como banco só para volume pequeno; o acesso via API é limitado. #F290
- Mapear campos manualmente para manter controle. #F296

## 4. Ideias aplicadas ao Marcos Paulo

1. **Painel de falhas de disparo (Error Workflow + WhatsApp)**: gatilho: qualquer workflow de mensageria do ATM falha em produção. Passos: Error Trigger monta mensagem com nome do workflow e link da execução e manda para o WhatsApp ou Telegram do Marcos Paulo. Resultado: sabe na hora que um envio da Infobip parou.
2. **Fila com cópia do lead antes do disparo**: gatilho: lead entra (webhook da página). Passos: grava cópia numa tabela/planilha com status "recebido", dispara o template, atualiza para "enviado" ou "erro". Resultado: reenvio apenas dos que falharam, sem depender da execução do n8n.
3. **Roteamento por status code na API da Infobip**: HTTP Request com "never error", Switch: 2xx segue e registra; 429 espera e repete; 401/403 desativa o workflow e avisa; 5xx volta para reenvio. Resultado: menos perda em lote grande, e o registro do disparo (skill registro-disparo-api) alimentado com status real.
4. **Validação do telefone e do e-mail antes de enviar**: gatilho: lead na base. Passos: IF/JSON Schema checa formato (55 + DDD + número, e-mail válido); reprovado vai para uma aba "descartados" via Stop and Error ou ramo separado. Resultado: menos falha por dado ruim e menos custo por envio inválido.
5. **Sincronizar ActiveCampaign com sinais de fora (equivalente ao Mautic)**: o padrão ensinado (criar/atualizar contato só com e-mail, adicionar a lista, tag ou automação por API, marcar descadastro por webhook de bounce) vale para o ActiveCampaign. Gatilho: webhook de compra ou presença na live → upsert do contato → tira da automação de recuperação → coloca na de boas-vindas. Resultado: sem esperar segmento recalcular.
6. **Bounce e descadastro automático**: gatilho: webhook de bounce do provedor de e-mail. Passos: localizar o contato, marcar como "não contatar" com motivo. Resultado: lista limpa e menos risco de reputação.
7. **Lead score por comportamento**: gatilho: entrou no grupo, clicou no link da live, assistiu X minutos, abriu o checkout. Passos: soma pontos no CRM ou na planilha. Resultado: priorização do pós-live (quem vai para conversa individual).
8. **Planilha de leads ATM reativa (Sheets Trigger)**: gatilho: linha nova ou status alterado na planilha de leads da live. Passos: Trigger com "both versions" → IF mudou de "inscrito" para "compareceu" → dispara o template certo ou notifica. Resultado: o time mexe na planilha e a automação reage; polling de 1 minuto, aceitável para essa rotina.
9. **Upsert de lead na planilha com chave telefone**: gatilho: webhook de inscrição. Passos: Append or Update com telefone como chave, em lotes com Wait. Resultado: base sem duplicata, sem estourar cota (60 por minuto por usuário).
10. **Agenda da live e das reuniões**: gatilho: live marcada. Passos: Create Event com título, link do Zoom na descrição, horário em UTC-3 corrigido; Calendar Trigger "evento iniciado" dispara o "ao vivo agora" e "evento terminado" dispara o replay. Resultado: lembretes e envios amarrados ao horário real do evento.
11. **Consultoria com Gmail**: gatilho: agendamento (Cal/Calendly). Passos: cria evento com convite, manda e-mail HTML de confirmação e depois e-mail de pesquisa. Resultado: rotina de venda de consultoria automática.
12. **Caixa de entrada vira tarefa**: gatilho: Gmail Trigger filtrado (ex.: respostas de lead). Passos: Get a Message → resumo por IA → cria tarefa/nota e marca como lida. Resultado: respostas de e-mail da live não se perdem.
13. **Rascunho de e-mail gerado por IA para revisão**: gatilho: pedido do Marcos Paulo. Passos: IA gera copy, Draft Create no Gmail. Resultado: revisa e envia (casa com o fluxo "aprovar antes de subir").
14. **Verificar antes de criar contato no Google Contatos**: Get Many por e-mail, IF vazio, Create. Resultado: agenda do celular com os leads quentes salvos (nome já aparece no WhatsApp), sem duplicata.
15. **Checar convidados que não confirmaram**: gatilho: toda segunda. Passos: Get Many da semana, filtrar `needsAction`, mandar lembrete. Resultado: menos falta em reuniões.

## 5. Limites e pegadinhas

- Error Trigger não funciona em execução manual e não traz os dados que falharam. #F272
- Mautic: a API vem desligada por padrão; precisa ligar OAuth2 ou autenticação básica conforme o modo. Token OAuth expira (aumentar prazos). #F277
- Mautic Get/Update/Delete exigem ID; Delete apaga tudo do contato. #F281 a #F283
- Mautic Send Email só lista e-mails publicados do tipo campanha. #F287
- Google: API precisa ser ativada antes e leva 1 a 2 minutos; em modo teste só e-mails cadastrados conseguem conectar; Contatos exige Contacts e People. #F294, #F305, #F325
- Cotas do Google são por minuto e por usuário; ler a planilha inteira pesa. #F297, #F302
- Sheets: Append duplica; Delete Rows tem a pegadinha do número de linhas; linha 1 é cabeçalho; Sheets Trigger só em produção e usa polling. #F296, #F298, #F301
- Gmail: 500 por dia (grátis) e 2 mil (Workspace); anexo precisa ser binário; Get Many e Trigger não trazem anexos nem corpo completo; marcar como lido para evitar loop. #F304, #F309, #F314, #F315
- Agenda: na gravação (março de 2023) o node não tinha fuso horário, tudo era UTC, então somava 3 horas (verificar se ainda é assim na versão atual, duvidoso hoje); attendees é lista separada por vírgula e sobrescreve; Delete sem lixeira; Trigger em teste devolve o último evento. #F319, #F321, #F322, #F323
- Contatos: busca é "começa com", não "contém"; telefone é frágil; Delete pela API não vai à lixeira; o node exige informar os campos lidos. #F328, #F330
- Gmail e Agenda não são canais de disparo em massa (o professor mesmo diz que são e-mails pontuais). #F307
- Nenhuma promessa sem fonte relevante nesta faixa; as dicas de performance dependem da instalação (duvidoso generalizar).
