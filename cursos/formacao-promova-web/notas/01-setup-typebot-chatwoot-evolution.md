---
tipo: nota-de-curso
curso: formacao-promova-web
faixa: "#F083 a #F118"
atualizado: 2026-10-21
---

> Parte do [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp|dossiê de automações n8n + WhatsApp]]. Lida das transcrições automáticas: termos corrigidos, o que não tem fonte está marcado como duvidoso. As ideias aplicadas são sugestões, não falas do professor.

# Notas F083-F118: Setup do Typebot, Chatwoot e Evolution API 2

Aviso de escopo: esta faixa é quase toda de infraestrutura (Docker Swarm, Portainer, Traefik, Postgres, Minio, Redis, RabbitMQ). Quase não há aula de uso dos fluxos. O que interessa para automação está concentrado em F110 (eventos, webhook e fila), F112 e F115 (API oficial e integrações da Evolution), F107-F109 (o que a Evolution guarda) e nas decisões de arquitetura (F085, F097-F098, F102). Onde algo é inferência minha e não está dito na aula, marquei "(inferência)".

## 1. Resumo da faixa

- F083-F093: instalação do Typebot v2 (bot builder visual). São dois serviços: o editor (builder, só o dono acessa) e o viewer (endereço público onde o lead conversa com o bot e que a Evolution chama por API). Não tem worker em segundo plano, tudo acontece em tempo real. Banco só Postgres, anexos no Minio (S3). O login é por link mágico por e-mail, sem senha, o que obriga ter um SMTP funcionando.
- F086: o professor entrega um "SMTP para HTTP", que recebe o e-mail do Typebot/Chatwoot/n8n dentro da rede Docker e o converte num POST de webhook para um workflow do n8n. Assim o e-mail sai por API de qualquer provedor (SendGrid, Brevo, Amazon SES, MailerLite) e se contorna o bloqueio de SMTP das VPS.
- F094-F103: instalação do Chatwoot (central de atendimento com caixas de entrada). Dois serviços com a mesma imagem: o admin (interface web, Rails/Puma) e o Sidekiq (tarefas em segundo plano). Usa Postgres, Redis, Minio e SMTP opcional. Anexos (áudio, foto, vídeo) vão para o Minio, de forma assíncrona.
- F105-F118: instalação da Evolution API v2 (WhatsApp não oficial por QR Code e também oficial da Meta). Agora tem painel (Manager) junto da API, banco Postgres obrigatório, Redis, RabbitMQ opcional para eventos, Minio opcional, e integrações nativas com Typebot, Chatwoot, OpenAI e Dify. O professor posiciona a Evolution como um "framework" que fala com a API oficial e com a não oficial usando o mesmo conjunto de ferramentas.
- Tom geral: versão fixa nas imagens (nunca "latest"), guardar o stack fora do Portainer, chaves de criptografia que nunca mais se trocam, limite de CPU/memória, DNS antes do deploy, ler o log antes de pedir ajuda.

## 2. Capacidades concretas

### Typebot
- Bot conversacional visual com URL pública: o lead abre o link do viewer e conversa com o fluxo (web). O mesmo viewer é chamado pela Evolution para rodar o fluxo dentro do WhatsApp. #F085
- Upload de mídia no bot (imagem, etc.): o arquivo vai para um bucket S3 compatível (Minio) e o bot serve a URL pública do bucket. O professor testou subindo uma imagem, publicando e inspecionando a URL. #F092
- Workspaces e convite de pessoas: depois do primeiro usuário admin, dá para criar workspaces e convidar gente de fora (o convite sai pelo mesmo SMTP). #F091
- Cadastro público desligado (variável de desativar signup), com um e-mail admin que é o único que entra. Plano "Unlimited" aplicado a todo usuário. Útil para operar o Typebot para clientes sem virar SaaS aberto. #F087
- Escala: o viewer pode ter réplicas (suporta muitos acessos simultâneos), o editor não precisa. #F085, #F088
- Credenciais salvas no Typebot são criptografadas com um segredo de 32 caracteres que não pode mais mudar (perder essa chave = refazer todas as credenciais mesmo com backup do banco). #F087
- Sem fila interna: não há "job" agendado dentro do Typebot, tudo é síncrono. Para tarefa agendada é preciso um orquestrador externo (n8n). #F085 (inferência na conclusão)

### SMTP para HTTP (ponte e-mail para webhook)
- Receber e-mail SMTP interno (porta 25, sem exposição externa) e transformar em requisição POST com HTML, assunto, remetente e destinatário. Um workflow n8n recebe e dispara por qualquer API de e-mail. #F086
- Serve para n8n, Typebot e Chatwoot ao mesmo tempo, sem limite de envio por regra de provedor. #F086
- Permite controlar/auditar e-mails transacionais da própria stack e trocar o remetente. #F086

### Chatwoot
- Central de atendimento (caixas de entrada, conversas, agentes). O professor a trata como a "cara" da Evolution: o cliente vê mensagens, fotos, áudios e acompanha o bot funcionando. #F115
- Armazenamento de anexos no Minio (modo path-style forçado): tudo que chega pelo WhatsApp (áudio, imagem, vídeo) fica no bucket, não no disco do Chatwoot. #F096, #F097
- Processamento assíncrono: o anexo sobe, o Sidekiq processa e troca a URL; leva até cerca de 1 minuto, não é tempo real. #F102
- WebSocket habilitado no roteamento: as mensagens novas aparecem na tela sem recarregar. #F097, #F111
- Importação em massa do histórico do WhatsApp: a Evolution se conecta direto no banco do Chatwoot e, ao conectar a instância, varre o celular e grava as conversas por SQL (sem passar por API). #F115
- Controle de abertura de contas (variável de habilitar criação de contas), idioma padrão inglês ajustável por usuário no perfil (pt-BR). #F097, #F102
- Escala: Puma aguenta bastante; primeiro se aumenta CPU/memória, só depois réplica. Sidekiq pode rodar em outra máquina porque o armazenamento é o Minio. #F097, #F098
- Atualização exige rodar o comando de preparação do banco (migrations) no console após cada troca de versão. #F100, #F103

### Evolution API 2
- Várias instâncias (números) no mesmo servidor, cada uma com sua chave própria, mais uma chave global que administra tudo. A chave global lista todas as instâncias e consegue enviar mensagem por qualquer número, por isso é o segredo mais crítico. #F108
- Endpoint de listagem pode ou não expor os tokens de todas as instâncias (variável). Em ambiente multi-cliente, deixar desligado. #F108
- Manager (painel web) no mesmo endereço da API: o cliente final pode escanear o QR Code da própria instância. Cerca de 50% das configurações se fazem no Manager e 50% em variáveis de ambiente. #F107
- Eventos por webhook ou fila: toda ação gera evento (mensagem enviada, recebida, lida/atualizada etc.), disponível por webhook em tempo real ou por RabbitMQ. Os dois podem ser globais (todas as instâncias) ou por instância (recomendado). #F110
- Fila no RabbitMQ: exchange com nome configurável (casar com o nome do serviço), virtual host configurável, uma só URI AMQP (usuário, senha, host, porta, vhost). A Evolution alimenta a fila e um workflow n8n a consome 24h, fora do tempo real. #F110
- Fila na Amazon SQS como alternativa ao RabbitMQ (primeiro 1 milhão de itens/mês grátis, depois cerca de 1 dólar por milhão). No n8n não existe trigger nativo de SQS (só community node). #F111
- WebSocket de eventos para quem constrói front-end em tempo real (chat próprio). #F111
- Persistência no banco: salvar dados da instância (obrigatório), novas mensagens, atualização de mensagem (lida etc.), contatos, chats, labels (etiquetas do WhatsApp Business) e histórico. Cada um é ligável/desligável. Tem um valor prático citado: exportar contatos como backup/relatório e medir contatos novos vindos de campanha. #F109
- Várias Evolutions num mesmo banco Postgres separadas por um "nome de cliente de conexão" (client name), e num mesmo Redis separadas por índice de banco (0-9) ou prefixo. Também compatível com MySQL e Supabase. #F109, #F113
- Criação automática do banco e das migrations (31 no 2.0.10) no primeiro start. #F109, #F117
- Cache em Redis (conexões, grupos, estado). Cache local e "Redis para instâncias" ficam desligados no início por falta de histórico em produção. #F113
- Mídia no S3/Minio opcional: com isso ligado, áudio/imagem/vídeo recebidos ficam no bucket e podem ser recuperados por API. Regra de ciclo de vida do bucket (ex.: expirar em 7, 30 ou 90 dias) faz o expurgo automático. #F114
- Transcrição de áudio por IA: o idioma vem da variável Language (padrão "en", precisa pôr pt-BR). O áudio chega ao seu sistema já como texto, o que dispensa guardar o arquivo. #F107, #F114
- Integrações nativas ligáveis: Typebot (versão da API configurável, manter bot aberto, enviar base64), Chatwoot (com importação via banco), OpenAI, Dify. Cada módulo desligado nem é carregado e responde 404. #F115
- API oficial da Meta (WhatsApp Business Cloud) pelo mesmo produto: o Manager cria a instância oficial; variáveis geram token do webhook, versão, URL da API e idioma dos templates. Funciona com webhooks e todas as integrações (Typebot, Chatwoot, OpenAI, Dify). Não tem gestão de grupos nem validação de número (até a gravação). #F112
- Migração suave da não oficial para a oficial: começar por QR Code como MVP e depois só trocar o número/tipo da instância, mantendo a estrutura. #F112
- Identidade da sessão (Client e Name, ex.: Windows/Chrome) que aparece em "aparelhos conectados" no celular, para parecer navegador comum. #F107
- Versão do WhatsApp Web simulada em variável de ambiente, atualizável sem esperar release da Evolution. #F107
- Limite de QR Codes por tentativa (padrão 30). No Chatwoot, o QR chega na conversa até conectar. #F107
- Remoção automática de instância não conectada (variável DEL_INSTANCE), deixada desligada. #F107
- Proxy por instância: uma só Evolution pode ter vários números, cada um saindo por proxy diferente, o que permite hospedar a máquina em qualquer lugar. #F116
- Tags de imagem: versão final, `homologue` (testes), `-rc` e `-beta`. O professor recomenda testar homologue para "estar um passo à frente" e esperar o veredito dele antes de atualizar em produção. #F106, #F118

## 3. Padrões e boas práticas do professor

- Fixar a versão da imagem (ex.: 2.26, v3.10.2, 2.0.10), nunca "latest" nem "develop"/"next", para controlar breaking changes e testar antes de produção. #F087, #F097, #F106
- Componentes do mesmo sistema sempre na mesma versão (builder e viewer; admin e sidekiq). Em atualização, admin primeiro, depois sidekiq. #F088, #F103
- Guardar o stack na máquina própria e só colar no Portainer; nunca editar direto no Portainer. #F087, #F097, #F118
- Segredos de criptografia (Typebot 32 caracteres; Chatwoot secret key base) são definidos uma vez e não mudam. #F087, #F097
- Não usar o nome do sistema no subdomínio (evita "marcar" o servidor). Escolher nome neutro para a API, que o cliente verá no Manager. #F084, #F107
- Lançar o DNS antes de tudo e verificar propagação antes do deploy. Let's Encrypt penaliza após 4 falhas em 15 min com bloqueio de 1 dia. #F084, #F095
- Padronizar nomes: nome do serviço = nome do stack = nome do banco = nome da exchange = client name. #F110, #F117
- Separar o Postgres/Redis do n8n dos demais sistemas, porque o n8n cresce mais; juntar o resto e observar. #F109
- Evolution roda sempre com uma única réplica (duas replicas = dois aparelhos com a mesma sessão = ban/desconexão). #F116
- Limite inicial de 1 CPU e 1 GB e ajustar olhando o gráfico do Portainer. #F087, #F098, #F116
- Habilitar só o que usa: webhook e Rabbit globais desligados, ligar por instância no Manager; integrações não usadas = false. #F110, #F115
- Fila em vez de webhook quando houver volume: webhook é "uma tentativa" e exige receptor escalável; fila bufferiza e é consumida no ritmo do n8n. #F110
- Evitar duplicar armazenamento: se o Chatwoot já guarda mensagens e mídia, não salvar mensagem/mídia também na Evolution. #F109, #F114
- Pergunta de custo antes de ligar Minio: "preciso mesmo?" e depois "meu tempo de manutenção custa mais que um storage externo". #F114
- Segurança da chave global: 20 a 30 posições (ou UUID), sem caractere especial, nunca em print/fórum/workflow compartilhado, trocar a cada 3 a 6 meses e atualizar integrações. #F108
- Não vazar credenciais ao postar stack na comunidade (apagar usuário/senha no print). #F087
- Ler o log (aumentar linhas, desligar auto-refresh) antes de pedir ajuda; a Evolution mostra erros em vermelho e a ordem de verificação (banco, migrations, Redis, RabbitMQ, S3). #F117
- Ambiente didático usa senhas fracas de propósito; trocar sempre. #F109, #F110

## 4. Ideias aplicadas ao Marcos Paulo

(Todas são sugestões; nada disso foi dito pelo professor com este uso.)

1. Ponte de e-mail transacional para o ActiveCampaign/SendGrid
   - Gatilho: qualquer e-mail interno do Typebot/Chatwoot/n8n.
   - Passos: SMTP para HTTP, webhook no n8n, node de envio por API.
   - Resultado: avisos operacionais sem depender de SMTP da VPS.

2. Triagem de leads da live no Typebot via WhatsApp
   - Gatilho: lead responde à mensagem do disparo de API ou entra no grupo.
   - Passos: instância Evolution, integração Typebot, perguntas de qualificação, webhook de saída para n8n, grava tag/campo no CRM e na planilha de leads.
   - Resultado: lista qualificada antes da live, sem atendimento manual.

3. Fila de eventos da Evolution para contagem em tempo quase real
   - Gatilho: evento de mensagem recebida/atualizada (fila RabbitMQ por instância).
   - Passos: workflow n8n consome a fila, filtra palavras-chave ("quero", "link"), grava contadores.
   - Resultado: painel de interação durante a live e régua de reativação por quem respondeu.

4. Régua de resposta "entrei no grupo" com confirmação
   - Gatilho: evento de nova mensagem de contato que já comprou/inscreveu.
   - Passos: n8n confere o telefone na planilha de leads, responde com link da sala via Chatwoot.
   - Resultado: suporte de "onde está o link" automatizado no dia da live.

5. Transcrição de áudio de leads
   - Gatilho: lead manda áudio no WhatsApp.
   - Passos: variável Language em pt-BR com OpenAI na Evolution, texto chega no webhook, n8n classifica intenção (dúvida, compra, reembolso) e abre/atribui conversa no Chatwoot.
   - Resultado: ninguém precisa ouvir áudio para priorizar.

6. Migração controlada API não oficial para oficial
   - Gatilho: campanha cresce e o número da base corre risco.
   - Passos: começar a base de atendimento em instância QR, depois trocar para instância oficial mantendo Typebot/Chatwoot; templates em Utilidade conforme a skill existente.
   - Resultado: mesmo desenho, menos risco de ban (observação: aqui o disparo em massa já é pela API oficial Infobip; a Evolution seria para atendimento e bots).

7. Backup de contatos por exportação periódica
   - Gatilho: sexta à noite.
   - Passos: n8n lê a tabela de contatos salvos pela Evolution, exporta CSV e manda para a planilha.
   - Resultado: histórico de quem interagiu por lançamento, fora do CRM.

8. Expurgo automático para não encher o banco
   - Gatilho: agenda semanal.
   - Passos: limpar mensagens antigas via n8n e regra de ciclo de vida no bucket.
   - Resultado: custo de disco controlado. (Professor prometeu mostrar o expurgo pelo n8n em outra parte do curso.)

9. Oferta de pacotes por módulo
   - Cenário: se o Marcos vender mensageria como serviço, ligar/desligar Typebot, Chatwoot, OpenAI, Dify por cliente cria planos (só API, com Chatwoot, com IA).

10. Alarme de desconexão de número
   - Gatilho: evento de conexão/QR atualizado (via webhook por instância).
   - Passos: n8n avisa no Slack/WhatsApp pessoal que o número caiu.
   - Resultado: reconexão rápida antes do horário de envio. (Precisa confirmar o nome exato do evento no Manager.)

## 5. Limites e pegadinhas

- Typebot não envia e-mail sem SMTP e o login é só por link mágico; provedores de VPS bloqueiam a porta 25/587. A rota segura é SendGrid ou a ponte SMTP para HTTP. #F086
- O endereço de DNS tem que estar propagado antes do deploy; senão o Let's Encrypt trava por 24h. #F084, #F095
- A tela de cadastro do Typebot ainda aparece mesmo com signup desligado (só barra na hora). #F091
- Chatwoot: o comando de preparação do banco é obrigatório na instalação e a cada troca de versão. Mudança só de variáveis ou recursos não exige. #F100, #F103
- Chatwoot: mídia não aparece no Minio na hora (assíncrono), pode levar cerca de 1 minuto. #F102
- Chatwoot: só dá para espalhar admin e Sidekiq em máquinas diferentes porque o storage é o Minio. #F098
- Evolution: não existe migração oficial v1 para v2; é preciso desconectar e escanear QR de novo, o que costuma gerar transtorno. Versão 1 receberá só correção de segurança. #F105
- Evolution v2 é mais pesada de manter (Postgres, Minio, RabbitMQ, Redis) e foi descrita como nova e com pouco histórico de produção; o professor não confirmou a estabilidade de alguns caches. #F105, #F113
- Evolution com API oficial: sem gestão de grupos e sem validação de número (até a gravação). Isso é relevante para o Marcos Paulo, que usa grupos (SendFlow). #F112
- O professor afirma que a API oficial compensa mais do que a não oficial no futuro, mas é opinião dele (duvidoso como previsão). #F112
- Salvar mensagens na Evolution faz o banco crescer sem parar e não há expurgo nativo; duplica com o Chatwoot. #F109
- Se o Rabbit ou o webhook global estiverem ligados, todas as instâncias enchem a fila ou o endpoint. #F110
- Webhook é uma única tentativa: evento perdido não volta. #F110
- O SQS não tem trigger nativo no n8n. #F111
- Evolution não escala por réplica; só por instância/máquina e proxy. #F116
- Chave global vazada = perda total (listar, apagar e enviar por todos os números). #F108
- A versão simulada do WhatsApp precisa ser atualizada às vezes na variável (professor citou 2 vezes no ano). #F107
- Transcrição de áudio sai em inglês se a variável Language não for ajustada. #F107
- Promessas sem fonte: "o Typebot é muito escalável por natureza" e "a Evolution vai ser o futuro" são opiniões do professor, não medições (duvidoso). #F085, #F112
