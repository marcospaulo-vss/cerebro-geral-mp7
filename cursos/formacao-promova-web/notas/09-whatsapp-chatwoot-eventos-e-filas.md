---
tipo: nota-de-curso
curso: formacao-promova-web
faixa: "#F392 a #F404"
atualizado: 2026-10-21
---

> Parte do [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp|dossiê de automações n8n + WhatsApp]]. Lida das transcrições automáticas: termos corrigidos, o que não tem fonte está marcado como duvidoso. As ideias aplicadas são sugestões, não falas do professor.

# Notas 09: Automação WhatsApp, parte 2 (aulas #F392 a #F404)

Faixa lida por inteiro (13 aulas). Observação: esta faixa NÃO cobre Typebot, Dify, OpenAI direto, disparo em massa, aquecimento nem regras anti-ban em profundidade. Ela cobre Chatwoot + Evolution API 2, eventos da Evolution (Webhook x RabbitMQ), consumo de fila no n8n e o community node da Evolution. Typebot/Dify/Flowise aparecem só de passagem como "bots que rodam em paralelo". Anti-ban aparece em 2 menções soltas (#F397, #F402).

## 1. Resumo da faixa

- #F392 a #F401: curso de Chatwoot (central de atendimento open source) ligado à Evolution API 2. Mostra o porquê (API/webhook, histórico como backup, relatórios, "lead é da empresa e não do vendedor"), o Super Admin, o uso como SaaS multi-conta, as configurações (agentes, equipes, caixas de entrada, marcadores, atributos personalizados, automações, macros, respostas prontas), a conexão com a Evolution (todas as opções), a gestão da caixa de entrada e das conversas.
- #F402: eventos da Evolution API. Compara Webhook (uma chance só, nota 5/10) com RabbitMQ (fila, recomendado) e lista quais eventos vale marcar e para quê (CRM, segmentação por engajamento em grupo).
- #F403: como consumir a fila do RabbitMQ no n8n (credencial, trigger, "apagar da fila quando", JSON parse body, pin data, limite de paralelismo).
- #F404: community node da Evolution API 2 no n8n (instalação, credencial com API Key Global, operações disponíveis, envio de texto/imagem/áudio/enquete, limitações frente ao node HTTP).

## 2. Capacidades concretas

### 2.1 Chatwoot como produto

- **API aberta**: criar contato, criar mensagem, gerenciar conversa, receber webhook de conversa. Tudo que a Evolution faz no Chatwoot é só API (canal tipo "API", sem hack) #F392.
- **Hierarquia**: Conta (empresa/departamento) > Usuários (associados a contas) > Caixas de entrada (número WhatsApp, e-mail, widget de site). Usuário em várias contas troca de conta por um select no topo #F393.
- **Super Admin Console**: dashboard com total de contas, usuários, caixas e conversas; criar/ativar/desativar contas; criar usuário com senha e data de confirmação preenchida (evita exigir SMTP para o primeiro login) #F393.
- **Impersonate User** (só super admin): entra como o agente, sem pedir senha, para reproduzir um problema dele. Toda ação fica em nome do agente #F393.
- **Painel Sidekiq** (jobs em segundo plano: filas, tentativas, agendadas, fila morta, tempo médio, falhas) e **Instance Health** (versão, Redis conectado, conexões, memória, Postgres, migrations pendentes) #F394.
- **Papéis**: administrador (mexe em tudo) x agente (só atende e edita o próprio perfil). Recomendação: cliente final como agente #F395.
- **Equipes**: subgrupos de agentes; a caixa de entrada é associada a pessoas/equipe, e quem não faz parte nem vê a caixa #F395, #F398.
- **Canais de caixa de entrada**: website (widget), WhatsApp oficial (token Business), Messenger (precisa app Meta), SMS, e-mail (IMAP, Office 365 e Google via API), Telegram, Line, e "API" (usado pela Evolution) #F395.
- **Marcadores (labels)** em contato e em conversa, com cor, filtráveis na lista; podem ser aplicados por API (ex.: n8n categoriza ao final da conversa) #F395, #F400.
- **Atributos personalizados** em contato e em conversa: tipos texto, número, link, data, checkbox, lista (ex.: estágio do lead: assinante, lead, MQL, SQL, cliente, promotor; "sistema" da conversa). Preenchidos manualmente, por macro ou por API #F395, #F400. Aparecem na barra lateral do atendente (LTV, nº de compras, tempo de casa) #F392.
- **Automações** (disparam sozinhas). Eventos: conversa criada, conversa atualizada, mensagem criada, conversa aberta. Condições: status, assunto de e-mail, país, telefone (prefixo, ex. +5512), e-mail, caixa de entrada, conteúdo da mensagem (igual/contém). Ações: atribuir agente, atribuir equipe, adicionar/remover label, enviar e-mail à equipe, enviar transcrição ao contato, mutar conversa, mudar prioridade, **enviar webhook** #F396, #F401.
- **Macros** (disparam por botão "play" do atendente): atribuir agente/equipe, add/remove label, enviar transcrição, enviar mensagem, criar nota, mudar prioridade, mutar, resolver. Podem ser públicas #F396, #F401.
- **Respostas prontas (canned responses)**: acionadas por "/" ou botão; para padronizar tom de voz, cartas de venda, instruções de acesso #F396.
- **Integração OpenAI** nativa do Chatwoot: resumir conversa, sugerir resposta para o atendente #F396.
- **Ações na conversa**: bloquear contato, enviar transcrição por e-mail, resolver/adiar/marcar como pendente, adiar (snooze) até hora/dia, atribuir a mim/outro agente, prioridade (urgente/alta/média/baixa/nenhuma), participantes múltiplos, ver conversas anteriores do contato, mesclar contatos duplicados, excluir contato e conversa, editar nome/e-mail/país #F399.
- **Abas da lista**: Minhas, Não atribuídas, Todas, filtro por pendentes #F399.
- **Pesquisa de satisfação (CSAT)** automática ao resolver a conversa; **saudação inicial**; **atribuição automática por rodízio** entre agentes da caixa; **horário comercial** (só mostra no widget do site) #F398.
- **Bot agent / conversa pendente**: o Chatwoot cria a conversa como "pendente" para um agente-bot filtrar antes do humano #F397, #F399.
- **Humano assume do bot**: quando o atendente envia mensagem, o bot da Evolution para #F392.

### 2.2 Evolution API 2 + Chatwoot (opções da integração, tela única no Manager)

- **Habilitar** a integração + URL do Chatwoot (sem barra final) + ID da conta + token de acesso do perfil do usuário #F397.
- **Assinar mensagens**: prefixa "Nome:" e quebra de linha. Opcional; o professor desliga e cita que é facilmente detectável (teoria de banimento) #F397.
- **White label do conector**: nome e logo do usuário que posta os QR Codes (padrão aparece "Evolution API"); sugere nome tipo "Conectar QR Code" #F397.
- **Conversa pendente**: deixar DESLIGADO (maior pegadinha: a conversa some da lista) #F397.
- **Reabrir conversa**: ligado reaproveita a mesma conversa do contato (padrão da Evolution); desligado cria conversa nova a cada atendimento (melhor para métrica) #F397.
- **Importar contatos / importar mensagens**: precisa estar marcado ANTES de escanear o QR Code; o professor não recomenda (suja métrica) #F397.
- **Ignorar grupos**: não leva grupos para o Chatwoot; quem não ignora gerencia grupo pelo Chatwoot (uma conversa com várias mensagens) #F397.
- **Ignorar JIDs**: lista de números (formato 55DDDNÚMERO@s.whatsapp.net; grupo @g.us) que nunca aparecem no Chatwoot #F397.
- A Evolution cria sozinha a caixa de entrada; a URL de webhook da caixa é `<evolution>/chatwoot/webhook/<nome-da-instância>` (saída Chatwoot→Evolution); a entrada Evolution→Chatwoot é configurada no Manager #F398.
- Se a instância já está conectada, o Chatwoot avisa; se não, posta QR Codes na conversa #F397.
- Instância ligada à Evolution 2 pode ser Baileys (QR Code) ou API oficial. Dica: usar o Chatwoot via Evolution mesmo na API oficial, para não perder IA, webhooks e demais recursos #F397.
- Nome da instância = função do aparelho (financeiro, suporte, atendimento) #F397.
- Token da instância gerencia só aquele número; o token global gerencia tudo #F397, #F404.
- WhatsApp Business permite até 3 dispositivos conectados (além do celular) #F397.

### 2.3 Eventos da Evolution API (Webhook / RabbitMQ)

- **Webhook**: Evolution faz um POST por evento, sem reenvio se o destino estiver fora do ar. Nota do professor: 5/10 #F402.
- **RabbitMQ**: a Evolution publica direto na fila. Variáveis do stack: habilitar RabbitMQ, URI de conexão no formato `amqp://usuario:senha@host:5672/<vhost>`, e NÃO ligar a opção global (que mistura eventos de todas as instâncias) #F402.
- Com RabbitMQ global desligado, os eventos são escolhidos por instância no Manager (marcar quais e ativar). As filas são criadas automaticamente com o padrão `<instância>.<grupo>.<evento>` (ponto no lugar de underscore: `pessoal.chats.update`, `connection.update`, `messages.update`, `messages.upsert`) #F402.
- Eventos citados e usos sugeridos #F402:
  - `messages.upsert`: mensagem enviada/recebida. Gravar "data da última interação" no CRM; ranking de quem mais fala no grupo.
  - `messages.update`: mudança de status (pending, entregue, lida). Detectar mensagem que não chega (bloqueio) e limpar base.
  - `presence.update`: contato online/digitando. Callback automático; sinal de bloqueio (quando bloqueado, não recebe presença, a confirmar).
  - `groups.upsert/update` e `group-participants.update`: entrada e saída de participantes; permite saber há quanto tempo a pessoa está no grupo.
  - `contacts.update/upsert`: mudança de foto/perfil.
  - `chats.update/upsert`.
  - `qrcode.updated`: QR Code muda a cada ~30 s (pouco útil por fila, só histórico).
  - `connection.update`: conexão caiu/voltou.
  - `application.startup`: a Evolution reiniciou.
  - `call`: alguém ligou.
- Professor promete colinha com todos os eventos (não vista na faixa).

### 2.4 RabbitMQ no n8n (node Trigger)

- Credencial RabbitMQ no n8n: hostname = nome do serviço Docker, porta 5672, usuário, senha, virtual host (o do professor é "default", o padrão do Rabbit é "/"). O n8n faz teste real de conexão ao salvar #F403.
- **RabbitMQ Trigger**: informa o nome da fila (ex. `pessoal.chats.update`). A versão atual do node deixou de exigir argumentos da fila (não roda mais em modo estrito; antes exigia tipo quorum, durável etc.) #F403.
- **Delete from queue when** (apagar da fila quando): imediatamente (padrão) / quando a execução terminar (qualquer resultado) / **somente quando a execução terminar com sucesso**. Com "sucesso", qualquer node com erro devolve o item ao fim da fila e o Rabbit reentrega até funcionar #F403.
- **JSON Parse Body**: o corpo do Rabbit é só string/blob; ligando essa opção, campos JSON aninhados (como `content`) viram objeto, dispensando node Code/Set #F403.
- **Pin data** no trigger para desenvolver o workflow sem consumir mais itens da fila #F403.
- **Parallel Message Processing Limit**: padrão -1 (puxa tudo ao mesmo tempo e pode travar o n8n). Recomendado 5; só subir se a API de destino (Mautic, HubSpot) aguentar, para evitar rate limit #F403.
- Payload do evento traz: nome da instância, evento, remoteJid (quem), URL do servidor, chave da instância, data, sender (número da instância) #F403.

### 2.5 Community node da Evolution API 2 no n8n

- Instalação: Settings > Community Nodes > nome do pacote (n8n-nodes-evolution-api, de autoria de membro da comunidade, código aberto e forkável) > aceitar riscos. Funciona sem customizar a imagem a partir do n8n 1.5x #F404.
- Não funciona com Evolution 1 #F404.
- Credencial: URL da Evolution + **API Key Global** (ainda não há suporte a chave por instância) #F404.
- Operações listadas #F404:
  - Instância: criar, conectar, buscar, listar, definir comportamento (settings), **definir presença**, reiniciar, desconectar, apagar.
  - Mensagens: enviar texto, imagem, vídeo, áudio, documento, enquete, status.
  - Configurações: webhook (por evento), RabbitMQ, proxy, bot, Chatwoot, Typebot (configuração via node).
- Envio: nome da instância, número do destinatário (55 + DDD + número), texto com quebras de linha respeitadas. Imagem/áudio por **URL** (preferível) ou base64 (infla o banco do n8n) #F404.
- **Marcação fantasma** (menciona todos do grupo sem mostrar): existe, mas o professor diz para evitar, só dono/admin ou aviso muito importante #F404.
- Mensagem enviada nasce `pending` até o aparelho do destinatário receber; o `messages.update` na fila confirma #F404.
- Truque: Schedule + "definir presença" (indisponível sexta 17h, disponível segunda de manhã) #F404.
- Caso SaaS: pagamento (Stripe) → webhook → criar instância → pegar token → enviar token ao cliente por WhatsApp → definir proxy #F404.

## 3. Padrões e boas práticas do professor

- Para n8n, vá direto de Evolution para RabbitMQ; webhook só se não houver n8n. Webhook = duas chances de perder (entrega e processamento); fila = nenhuma #F402, #F403.
- Desligue o RabbitMQ global; escolha só os eventos de que precisa por instância #F402.
- Tratar sistemas de destino com limite de paralelismo e "apagar só com sucesso" para dados que não podem se perder (CRM, campanhas) #F403.
- Nunca usar usuário/senha triviais em Rabbit/Postgres; cuidado com painel Rabbit exposto #F403.
- Nomear credenciais (ex. "WSAPI Promova Web") #F404.
- URL em vez de base64 para mídia #F404.
- Print de erro: tela inteira do node + "Other info"; o erro 404 "instância não existe" aparece em vermelho no n8n #F404.
- Node pronto para começar, node HTTP (API direta) para controle de erro/parâmetros/alertas. Se uma falha de envio não pode passar em branco (ex.: contrato), use HTTP #F404.
- Chatwoot: antes de ligar qualquer opção, conversar com o cliente (saudação, CSAT, reabrir, importar, auto-atribuição). Não ligar tudo por ligar #F397, #F398.
- Chatwoot: configurar SMTP desde o início (obrigatório em SaaS). Provedores que bloqueiam SMTP (DigitalOcean, Hetzner) exigem SendGrid etc. #F394.
- SaaS Chatwoot: poucas contas por instalação (~10) para escalonar atualizações; avisar com calendário porque a mudança de API entre versões do Chatwoot e da Evolution quebrou integrações (ex. endpoint de busca de contato) #F394.
- Roteamento e labels por palavra-chave (boleto, segunda via, erro, travado, parou) com automação; macros para o resto #F401.
- Chatwoot não é só para humano: serve de log, backup e auditoria de bot/RAG (ver o que o bot respondeu na madrugada, assumir a conversa) #F392.
- Venda a decisores (dono/gerente): relatórios, histórico protegido, métricas de primeira resposta; atendente tende a resistir a avaliação #F392, #F398.
- Conferir dados em tabela: salvar `pending/entregue/lido` para sanear base #F402.
- Chatwoot não tem permissão por conversa (só por caixa), isso é filosofia "lead é da empresa" #F398.

## 4. Ideias aplicadas ao Marcos Paulo

1. **Radar de engajamento nos grupos da live (RabbitMQ `messages.upsert`)**: gatilho: mensagem em grupo do ATM → filtrar pelo JID do grupo → gravar "data da última mensagem" (campo no ActiveCampaign ou CRM) → resultado: segmentar quem interage x quem só lê, e convidar os engajados para a próxima live ("grupo já nasce com gente").
2. **Quem entrou, quando entrou (`group-participants.update`)**: gatilho: entrada no grupo → gravar data e grupo no CRM → mensagem de boas-vindas no privado com link da aula → no futuro, oferta para quem está há mais de 60 dias.
3. **Higiene de base por status (`messages.update`)**: gatilho: disparo do dia → ler pending/entregue/lido → quem nunca entrega em N tentativas recebe tag "não entrega" e sai das réguas (poupa custo da Infobip e risco de número).
4. **Ranking de presença na live**: `presence.update` + mensagens durante a live → pontuação → lista quente de compradores para o time comercial.
5. **Painel de atendimento pós-live no Chatwoot**: números de suporte/pré-venda como caixas de entrada, equipes (vendas, suporte), automação por palavras ("link", "valor", "parcelar", "boleto") → label + prioridade + atribuição. Gera relatório de tempo de 1ª resposta e volume por dia da live.
6. **Gestão de pico**: Chatwoot mostra quantas conversas dá para atender por dia; usar o relatório para dimensionar quantos leads empurrar de uma vez no disparo (lição "se vierem 500 e atendo 25...").
7. **Webhook do Chatwoot para n8n**: ação "enviar webhook" em automação (ex.: mensagem contém "quero") → n8n cria/atualiza negócio no CRM/ActiveCampaign com origem e tag → resultado: lead qualificado sem o time digitar.
8. **Atributos de contato como espelho do CRM**: via API, empurrar "estágio do lead", "live em que entrou", "base de origem" (ex-alunos, Acelera, pré-checkout) para o painel lateral do atendente.
9. **Detector de bloqueio**: combinar `messages.update` (nunca entregue) e `presence.update` (nunca chega) para marcar "provável bloqueio" e excluir de disparos futuros.
10. **Onboarding automático de número (modelo SaaS do #F404)**: gatilho: novo cliente da mensageria assina → node Evolution cria instância → define proxy → webhook/RabbitMQ → envia token ao cliente → conecta ao Chatwoot (white label "Conectar QR Code").
11. **Presença programada**: Schedule no n8n para marcar número de atendimento como indisponível fora do horário e disponível no início (cobrir o horário comercial do suporte).
12. **Fila como seguro de campanha**: tudo que alimenta o CRM durante a live (entradas, mensagens, reações) entra pela fila com "apagar só no sucesso" e limite de paralelismo 5, para não perder dado se o ActiveCampaign/CRM cair no meio do evento.
13. **Respostas prontas da live**: cadastrar no Chatwoot os textos padrão (como acessar, link de replay, política, cupom) na voz do Marcio; macro "play" que aplica label, prioridade e responde.
14. **Enquetes por API**: node Evolution "enviar enquete" em grupo de lead para qualificar interesse e depois ler as respostas pelo evento `messages.upsert` (ideia minha, nas aulas só a operação está listada).

## 5. Limites e pegadinhas

- Evolution 1 x Evolution 2: o community node e várias opções só valem para a v2 #F404.
- "Conversa pendente" ligada na integração faz as conversas sumirem (parece que a integração quebrou) #F397.
- Habilitar a opção de identificação/validação avançada de contato na caixa quebra a Evolution #F398.
- Importar contatos/mensagens precisa ser marcado antes do QR Code #F397.
- URL do Chatwoot sem barra no final #F397.
- Token de acesso é o do perfil do usuário (não o do Super Admin da console) e o ID da conta pode não ser 1 #F397.
- Sem SMTP, usuário precisa de data de confirmação preenchida na criação, ou não loga #F393.
- Horário comercial do Chatwoot só aparece no widget do site, não no WhatsApp #F398.
- Chatwoot não tem permissão por conversa, só por caixa de entrada e equipe #F398.
- Atualizar Chatwoot sem rodar migration deixa pendências (visível em Instance Health) #F394.
- Quebras de API entre versões Chatwoot/Evolution afetam todos os clientes de um SaaS compartilhado #F394.
- Webhook da Evolution não tem reenvio; mensagem perdida não volta #F402.
- Fila: depois de apagada, a mensagem não volta; "apagar imediatamente" é padrão perigoso #F403.
- Parallel limit -1 pode derrubar o n8n e causar rate limit nos sistemas de destino #F403.
- Teste step no trigger consome itens da fila; usar pin data #F403.
- RabbitMQ: a Evolution usa ponto no nome da fila (fora do padrão), sem impacto prático #F402.
- Community node: usa só API Key Global (risco de segurança), sem tratamento de erro fino, sem mais endpoints que a API oferece; para controle usar node HTTP #F404.
- Mídia em base64 incha o banco do n8n #F404.
- Marcação fantasma é mal vista pelos membros #F404.
- "Assinar mensagem" com nome do atendente pode ser sinal facilmente detectável para banimento (duvidoso, é teoria citada, sem fonte) #F397.
- Reabrir conversa x nova conversa afeta relatórios de métrica #F397.
- Promessa de "colinha com todos os webhooks" não está nesta faixa (pendente em outra aula) #F402.
- Conteúdo ausente nesta faixa: Typebot, Dify, Flowise, OpenAI via Evolution, disparo em massa, aquecimento, regras anti-ban em detalhe e grupos além de ignorar/gerenciar via Chatwoot. Procurar nas outras partes do módulo.
