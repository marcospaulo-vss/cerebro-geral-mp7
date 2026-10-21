---
tipo: nota-de-curso
curso: formacao-promova-web
faixa: "#F119 a #F153"
atualizado: 2026-10-21
---

> Parte do [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp|dossiê de automações n8n + WhatsApp]]. Lida das transcrições automáticas: termos corrigidos, o que não tem fonte está marcado como duvidoso. As ideias aplicadas são sugestões, não falas do professor.

# Notas 02: Dify, setup do n8n (modo fila), Cal.com, Metabase

## 1. Resumo da faixa

A faixa é de infraestrutura: como subir quatro ferramentas num Docker Swarm com Portainer e Traefik. As ferramentas são Dify (plataforma de agentes de IA com RAG e workflows), n8n em modo fila (editor, webhook e worker separados), Cal.com (agendamento) e Metabase (dashboards sobre bancos Postgres). O professor ensina pouco "como usar" cada uma. Ele ensina como cada uma é montada por dentro, e isso mostra o que elas fazem. O Dify tem web, API, worker, sandbox de código, Postgres, Redis (cache e fila), vector store e storage S3. O n8n separa o webhook (recebe) do worker (processa), com Redis no meio. O Cal só tem API e criação de agendamento no SaaS, no self-host só sai webhook. O Metabase só lê dados e monta relatórios e dashboards. A parte de instalação (DNS, SSL, variáveis) está resumida só no que muda a decisão de arquitetura.

Aviso: quase nada aqui é sobre fluxo de automação em si. O valor para o Marcos Paulo está nas decisões (SaaS ou self-host, o que cada peça entrega, onde escala, o que quebra), não no passo a passo.

## 2. Capacidades concretas

### Dify (#F119 a #F130)

- **Agentes e fluxos de IA com RAG e LangChain**: o Dify é tratado como evolução do Flowise, o "construtor" de bots com base de conhecimento, workflows e chat. Pode ser publicado como chat web para o usuário final. #F119, #F120
- **Base de conhecimento vetorizada**: sobe PDF e TXT, o worker processa em segundo plano (embedding) com barra de progresso. O arquivo só é usado no embedding e pode ser apagado depois. #F120
- **Vector store à escolha**: PGVector (escolha do professor: menos manutenção e mais rápido nos testes dele), Weaviate, Qdrant, Pinecone (SaaS, mais caro). Os vetores não têm "marca": o mesmo vector store pode ser lido por outra ferramenta (ex.: um workflow n8n com nó LangChain para Qdrant/PGVector/Pinecone) para reaproveitar a mesma base. Nota do professor: não havia nó n8n para Weaviate na época (duvidoso hoje). #F120, #F121
- **Cache de respostas no Redis**: perguntas repetidas são respondidas do cache (menos chamadas a vector store, embedding e modelo, menos tokens). Também guarda memória de modelo e de workflow. #F120
- **Fila de tarefas (Celery) em Redis**, separada do cache: usar bancos Redis diferentes (ex.: cache no banco 5, fila no 6, na mesma instância). #F120, #F124
- **API externa do Dify**: o serviço "API" expõe endpoints que integrações chamam (o professor cita a Evolution API chamando o Dify, ou seja, dá para pendurar o agente em WhatsApp). A mesma API alimenta a interface web. Pode ter várias réplicas; web e worker não. #F120
- **Sandbox para executar código** (Python, Node, outras linguagens) chamado pelo fluxo da IA/workflow: container isolado (sistema de arquivos e rede), com chave de API própria, timeout configurável (padrão 15 s, sugestão 30 s, subir só se precisar), até 50 requisições e 4 workers por réplica. Não tem acesso externo, só rede interna do Swarm. Opcional. #F123
- **Storage S3-compatível** (MinIO, Backblaze, S3, DO Spaces) só para os arquivos da base de conhecimento. #F120, #F124
- **E-mail transacional** (convite de usuário, recuperar senha) por SMTP real (SendGrid). Não funciona com o conversor SMTP→HTTP do professor. #F124
- **Multiusuário e administrador**: a primeira conta criada vira admin (a tela de cadastro fica aberta na internet até alguém criar). #F129
- **Versão SaaS** do Dify: plano grátis de 200 mensagens (só teste), plano pago ~US$59/mês com 10 mil mensagens (professor acha caro por mensagem). Recomendação dele: começar no SaaS para focar em montar fluxos e base de conhecimento, migrar para self-host quando o projeto provar valor. #F119
- **Atualização em ordem**: web, depois API (roda as migrações do banco), depois worker. Versões iguais nos três. #F130

### n8n em modo fila (#F131 a #F142)

- **Três serviços**: editor (interface, não escala), webhook (recebe chamadas, escala e vira load balancer via Traefik round-robin), worker (executa os nós seguintes, escala). O nó Webhook roda no container webhook, os nós seguintes rodam no worker. #F133, #F137, #F138
- **Fila em Redis**: o webhook grava no banco e o worker consome. Se o worker cair ou for atualizado, os jobs esperam na fila e rodam depois. Webhook fora do ar perde chamadas. #F138
- **Concorrência do worker**: parâmetro de comando (padrão 10) define quantos workflows em paralelo por worker. Cada réplica soma (2 réplicas × 10 = 20). #F138
- **Desligamento limpo**: o Docker avisa o worker, ele termina as execuções em andamento antes de reiniciar. #F138
- **Atualização sem downtime dos webhooks** (`update_config`): paralelismo 1, 30 s de espera, start-first, rollback em falha. Serve também para mudar CPU/memória durante um lançamento sem derrubar nada. #F137
- **Multiusuário em silos** no self-host: cada usuário vê só os próprios workflows e credenciais (sem compartilhamento entre usuários, que só existe no n8n Cloud). Exige SMTP configurado. #F136
- **Conversor SMTP→HTTP (do professor)**: serviço interno que recebe e-mail do n8n e dispara um webhook, para contornar bloqueio de SMTP dos provedores de VPS. Dá para ligar a um workflow próprio que envia pelo provedor que quiser. O n8n só envia e-mail por SMTP, não por API. #F136
- **Recursos de IA do próprio n8n** no self-host: variáveis para informar chave da OpenAI. Habilita assistente de IA nos nós Code e HTTP Request (gera código/configuração). É outra coisa que os nós LangChain. Usa o modelo genérico, não o treinado para o n8n Cloud, então conferir o resultado. #F135
- **Nó Code com bibliotecas Node externas**: variável de ambiente permite liberar pacotes npm (ex.: dois pacotes de exemplo, separados por vírgula). #F135
- **Limpeza automática de execuções** (prune): ligada por padrão, mantém 336 h (2 semanas), ajustável em horas. Sem isso o banco cresce até lotar o disco. #F135
- **Configurar salvamento global de execuções com sucesso/erro**, também por workflow. #F135
- **Ocultar** página de uso, templates, dicas, aviso de nova versão e Swagger da API (útil ao entregar para cliente). #F135
- **Tamanho máximo de payload**: padrão 16 MB. Se precisar de mais, o professor diz que o workflow está mal desenhado. #F135
- **Fuso horário** via variável (America/Sao_Paulo), importante para gatilhos de agenda. #F135
- **Timeouts de execução** configuráveis (padrão 1 h, máximo 2 h). #F135
- **Métricas** em endpoint próprio (desligado por padrão). #F135

### Cal.com (#F143 a #F148)

- **Página de agendamento** com link público, disponibilidade, foto, integração com Zoom/Google Agenda (no SaaS é muito mais fácil). #F143, #F147
- **Webhook ao agendar**: no self-host, ao marcar horário sai webhook (o professor usa muito, "o tempo inteiro"). Esse é o gatilho para n8n. #F143
- **Criar agendamento por API**: no self-host só com licença comercial cara (plano business). No SaaS a API existe até no plano grátis. Logo, agendar pelo WhatsApp ou por agente de IA (Dify, n8n) exige o Cal SaaS. #F143
- **Healthcheck** nativo no container (rodando e saudável). **310 migrações** na primeira subida. Imagem de ~1,3 GB só AMD64 (sem ARM). #F146
- **2FA** com app autenticador, e aviso de que perder o segundo fator trava o acesso. #F147
- Aplicativos (agendas, videoconferência) ativáveis no setup inicial. #F147

### Metabase (#F149 a #F153)

- **Relatórios, gráficos, estatísticas e dashboards** sobre bancos (o curso usa o banco do Postgres da Evolution, do Typebot, do Chatwoot e do próprio n8n para acompanhar workflows). #F149
- **Somente lê dados** (não grava no banco de origem). Tem um "CRUD" simples com formulários para criar e alterar registros (limitado). #F149
- **Multi-cliente**: uma instalação pode atender vários clientes, cada um só vê o que tiver permissão. O professor sugere vender como extra, "como se fosse um SaaS" de dashboards. Contra-indicação: não colocar muitos clientes numa instalação grande. #F149, #F150
- **Perguntas (consultas) com parâmetros** e dashboards; cache pré-aquecido que atualiza consultas de tempos em tempos (por isso consome memória). #F149, #F150
- **Interface em português do Brasil**. Configuração toda pelo painel, quase sem variáveis de ambiente. #F152
- **Usa o Postgres** como banco interno (MySQL não é recomendado). #F151

## 3. Padrões e boas práticas do professor

- **Fixar versão da imagem, nunca `latest`** (tag fixa no stack, atualiza só quando você muda). Quem vende como consultor deve guardar a versão de cada cliente (CRM, ClickUp) e fazer follow-up de upgrade como segunda venda, cobrando o serviço. Evitar tags `main`, `deploy-dev`, `nightly` em produção; `next` só em laboratório. #F124, #F135, #F141, #F144
- **Não atualizar no meio de campanha ou lançamento.** Testar antes num ambiente paralelo ("laboratório") com os workflows e nós principais. Atualizar só quando há motivo real (bug que atrapalha). #F141, #F144, #F148
- **Backup antes de cada update** (VPS e banco) e olhar o log para confirmar migrações. #F130
- **Chaves de criptografia são insubstituíveis**: `N8N_ENCRYPTION_KEY`, secret key do Dify (exatamente 42 caracteres), chaves do Cal. Backup do banco sem a chave não adianta. Guardar o stack fora do Portainer (Drive, Git) e copiar/colar para ele, nunca editar só lá. #F124, #F133, #F135, #F146
- **Não reutilizar a mesma chave/senha entre instalações**, usar gerador de senha longo, nunca senha fraca em produção. #F122, #F135
- **Separar editor, webhook e worker em stacks diferentes** para atualizar em etapas e evitar duas migrações simultâneas. Sempre subir e atualizar o editor primeiro (ele roda as migrações). #F135, #F140, #F141
- **Mesmas variáveis de ambiente nos três stacks** do n8n (editar em um e copiar). Idem no Dify: editar no web, copiar para API e worker, mudando só o modo e a imagem. #F124 a #F126, #F137
- **Ordem de escala do worker**: aumentar recurso, depois concorrência, por último réplica (cada réplica carrega a aplicação inteira na memória). Webhook, ao contrário, vale ter duas réplicas desde cedo. #F137, #F138
- **Limite de recursos (não reserva)** em cada serviço, para um sistema não derrubar o servidor. Pontos de partida: Dify web/API 1 CPU e 2 GB, worker começar igual e subir primeiro, PGVector 2 CPU e 2 GB, sandbox 1 CPU e 2 GB, Metabase 1 CPU e 2 GB, Cal 1 CPU e 1 GB, n8n editor 1 CPU e 1 GB. Monitorar pelo painel de estatísticas do Portainer e ajustar. #F122, #F123, #F127, #F150
- **Um Postgres e um Redis compartilhados** nas primeiras versões e para clientes pequenos. Instância dedicada só para cliente com carga alta (ex.: 20 bases de conhecimento) ou para o n8n. Redis é efêmero, Postgres não. Mais de um n8n no mesmo Redis exige índice de banco diferente. #F121, #F138
- **Não usar o nome do sistema no subdomínio** (evita varredura automática). **Criar o DNS antes do stack** e conferir propagação antes do deploy; erro de SSL (Let's Encrypt) gera punição de 15 minutos e depois 24 horas. Proxy do Cloudflare desligado no começo. #F134, #F143
- **Seguir os logs a cada subida/atualização**: esperar o fim das migrações antes de abrir a interface (Metabase leva cerca de 1 minuto, Dify/Cal muitas migrações). #F128, #F140, #F146, #F152
- **Primeiro acesso**: a tela de criar admin fica aberta na internet; criar a conta logo após subir. #F129
- **Pensar estratégia SaaS x self-host**: SaaS compensa no começo (tempo vale mais que servidor), self-host quando o projeto cresce e o cliente paga pelo cuidado. Não ficar monitorando de graça para o cliente. #F119
- **Adicionar `update_config` e healthcheck** em serviços críticos (webhook) para atualizar sem queda. #F137, #F146
- **Contexto decide a ferramenta**: o mesmo MinIO ou Redis é problema numa ferramenta e tranquilo em outra. #F120
- **Privacidade**: telemetria/diagnóstico do n8n desligada por padrão por causa de LGPD/GDPR. #F135

## 4. Ideias aplicadas ao Marcos Paulo

1. **Agente de dúvidas da live no WhatsApp (Dify RAG)**: gatilho: mensagem do lead num número de atendimento (API oficial) → n8n recebe no webhook e chama a API do Dify com a pergunta → Dify consulta a base (aula, FAQ, copy aprovada, regras do lançamento) → n8n devolve a resposta. Resultado: suporte pré-live 24 h sem time. Usar o cache do Dify para perguntas repetidas ("que horas começa?", "como entro no grupo?").
2. **Base de conhecimento por projeto/professor**: uma base no Dify por lançamento (ex.: ATM do Prof. Marcio) com material oficial. O mesmo vector store (PGVector/Qdrant) pode ser lido por um workflow n8n LangChain, evitando duplicar custo de embedding.
3. **Agendamento de consultoria pela conversa**: gatilho: lead pede reunião no WhatsApp → agente de IA (Dify/n8n) consulta disponibilidade e cria o evento pela API do Cal SaaS (self-host não permite) → confirmação por template Infobip. Usar o webhook do Cal ao agendar para: tag no ActiveCampaign, negócio no CRM e aviso no Slack.
4. **Lembretes e no-show**: webhook do Cal (marcou/cancelou) → n8n agenda mensagens "falta 1 hora" e recuperação para quem não apareceu.
5. **Dashboard de lançamento no Metabase**: ligar na base onde os leads e eventos ficam (ou numa tabela alimentada pelo n8n com contagens de inscritos, tags, entregues/falhas dos disparos Infobip e custo) para um painel ao vivo por projeto em vez de planilha. Dashboard por cliente/professor com permissão separada, vendido como extra.
6. **Painel de saúde das automações**: Metabase sobre o Postgres do n8n (execuções com erro, tempo de execução por workflow) e aviso no Slack/WhatsApp quando erro passa de um limite.
7. **Estrutura de n8n resiliente em dia de live**: webhook com 2 réplicas + worker com concorrência ajustada e fila Redis para absorver pico de inscrições/respostas sem perder chamada; atualização sem downtime (`update_config`) mesmo no meio do lançamento. Regra: congelar versões em semana de lançamento.
8. **Sandbox para tratamento de listas**: nó de código (Dify sandbox ou nó Code do n8n com biblioteca externa) para normalizar telefones/planilhas de bases (ex-alunos, pré-checkout) antes de importar no SendFlow/AC.
9. **Triagem e classificação de respostas**: respostas dos leads aos disparos entram por webhook → Dify (ou nó de IA do n8n) classifica intenção (quer comprar, dúvida, descadastro, suporte) → n8n aplica tag no AC, move negócio e responde ou chama humano.
10. **Geração assistida de copy com a voz do professor**: base de conhecimento com copies aprovadas e regras de marca ("padrão das peças") para o agente sugerir variações de template, com revisão humana antes de qualquer subida (fluxo de revisão que ele já usa).
11. **Oferta de "infra + automação" como serviço**: o professor sugere vender dashboard e acompanhamento de versões como segunda venda; o Marcos Paulo pode empacotar Metabase + n8n + agente como entrega mensal para projetos de professores.
12. **Cadastro ao agendar**: Cal → n8n → ActiveCampaign (lista e tag "agendou") → grupo de WhatsApp (SendFlow) com link de acesso automático.

## 5. Limites e pegadinhas

- **Dify**: sistema em versão 0.x, muda e quebra bastante. O mais pesado em recurso do curso (campeão de consumo). Exige acompanhamento constante e monitoramento. Mantém Postgres + vector store + Redis + MinIO. A tela de criação de admin fica exposta até alguém criar a conta. Sandbox: timeout fixo (padrão 15 s), sem acesso externo.
- **Dify SaaS**: 10 mil mensagens por mês no plano pago é considerado caro pelo professor. Grátis só 200 mensagens.
- **Dify e PGVector**: PGVector não tem interface para inspecionar. Secret key tem que ter 42 caracteres e nunca pode mudar.
- **Weaviate/Qdrant** sem interface web no stack do curso (autenticação fraca, só rede interna).
- **n8n**: licença não é open source tradicional. Pode instalar quantas quiser e para clientes, mas não pode revender como SaaS nem fazer white label. Multiusuário no self-host é em silos (sem compartilhar workflow/credencial) e exige SMTP. O n8n só envia e-mail por SMTP (não por API). Provedores de VPS bloqueiam SMTP (SendGrid costuma ser liberado em Hetzner e DigitalOcean). Webhook fora do ar perde chamadas, worker fora do ar não. Payload de 16 MB. Migrações não podem rodar em paralelo nos três serviços. Chave de criptografia nunca muda. As URLs do editor e do webhook precisam de barra final nas variáveis de URL. Trocar de versão sem fixar (`latest`) pode levar a uma versão major incompatível.
- **Cal.com**: licença própria, sem white label, concordância explícita via variável. Self-host sem API de criação de eventos (só com licença cara). A cada ~14 dias sai versão nova. Imagem grande e só AMD64. Variáveis mal documentadas (a lista oficial é incompleta). Perder o 2FA ou a senha trava o acesso. Bom uso: link público de agendamento + webhook.
- **Metabase**: não replica (Java), consome muita memória (terceiro maior do curso), demora cerca de 1 minuto para subir e aceita clique antes de terminar de carregar. Versionamento fora do padrão (4 níveis). Precisa de Postgres. Evitar colocar muitos clientes na mesma instalação grande.
- **Geral**: cada réplica carrega a aplicação inteira (memória multiplica). Limite de recursos não é reserva. Rate limit do Docker Hub pode deixar a baixa de imagens lenta. Tudo que o curso monta pressupõe Swarm + Portainer + Traefik + Cloudflare, ou seja, um servidor próprio com alguém que cuide (não existe "instalou e esqueceu"). Open source está migrando para SaaS pago e recursos bloqueados.
- **Sem fonte**: a afirmação de que o Dify é "evolução do Flowise" e a ordem de complexidade das ferramentas são opinião do professor, (duvidoso) como fato.
