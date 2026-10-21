---
tipo: nota-de-curso
curso: formacao-promova-web
faixa: "#F379 a #F391"
atualizado: 2026-10-21
---

> Parte do [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp|dossiê de automações n8n + WhatsApp]]. Lida das transcrições automáticas: termos corrigidos, o que não tem fonte está marcado como duvidoso. As ideias aplicadas são sugestões, não falas do professor.

# Notas, Formação Promova Web: Evolution API 2, parte 1 (#F379 a #F391)

Aviso de escopo: esta faixa é de **setup, infraestrutura, anti-ban, instâncias, Manager, QR Code e proxy**, mais a abertura do Chatwoot (#F391, só visão geral). **Não há aula de endpoints de envio, tipos de mensagem, lista de eventos de webhook, grupos via API, Typebot, n8n, Dify ou OpenAI nesta faixa.** O professor só os cita como "vem depois no curso". Onde ele menciona algo, marquei com a aula. O que for inferência minha está marcado como tal.

## 1. Resumo da faixa

O professor (Luiz Eduardo) abre o curso da Evolution API 2 avisando que ela deixou de ser um container único e virou um ecossistema (Evolution + Postgres + Redis obrigatórios; RabbitMQ, Sentry, proxy e storage S3 opcionais ou recomendados; integrações Chatwoot, Typebot, Dify, OpenAI, n8n por cima). Ele insiste em estabilidade e versionamento (não atualizar na sexta, nem em véspera de lançamento, testar em ambiente separado). Depois dá uma aula longa (com convidado) de **como reduzir risco de banimento no WhatsApp**: perfil, tipo de conta, aquecimento de chip, volume por dia, opt-in/opt-out, LGPD, lista quente vs fria, proxy. Em seguida explica **instâncias** (uma conexão = uma instância, ~300 MB de RAM cada), as **duas API keys** (global e de instância), os dois "canais" (Baileys não oficial e WhatsApp Cloud API oficial), e o **Manager** oficial (criar, configurar, conectar via QR Code, reiniciar, desconectar, apagar). Fecha com **proxy** (conceito, Webshare, como configurar por instância, planos e custo) e a abertura do Chatwoot como painel/central de atendimento e depuração.

## 2. Capacidades concretas

### Arquitetura e infraestrutura
- **Pilha mínima da Evolution 2**: Evolution + Postgres (dados) + Redis (cache na frente do banco). Sem Redis ou Postgres a Evolution não sobe. #F379
- **RabbitMQ opcional**: serve para receber eventos em fila (processamento assíncrono: estatística, gravar em CRM, atualizar campo "última mensagem"). Webhook é para tempo real; RabbitMQ para o que pode esperar. Serve também ao n8n. #F380, #F385
- **Sentry opcional (variável de ambiente)**: registra exceções da aplicação com traço (qual linha, qual mensagem, que hora). Útil para quem vive de Evolution. #F380
- **Storage compatível com S3**: MinIO local, Backblaze B2, DigitalOcean Spaces ou S3. Evolution, Chatwoot, Dify e Typebot compartilham o mesmo bucket. Recomendação: terceirizar (centavos) em vez de MinIO na VPS, porque disco é o ponto fraco da VPS. #F380
- **Redis e Postgres por cliente/instalação**: não por falta de capacidade (Redis 7 aguenta ~10 mil conexões, Postgres do setup padrão do curso até 200 conexões), mas por estratégia: um cliente derrubando o serviço não derruba os outros. #F379/#F380
- **Estimativa de recurso**: ~300 MB de RAM por instância (3 instâncias ~ 1 GB). Não há limite de instâncias por instalação, só o da máquina. #F383
- **Integrações nativas por instância**: Chatwoot, Typebot, Dify, OpenAI, Flowise, e um "bot Evolution" genérico, todas configuradas no menu Integrações da instância, e funcionam igual no canal oficial e no não oficial. #F384, #F385, #F383
- **Multiplexação de webhook da API oficial**: a Meta só aceita um webhook por app; apontando a Meta para a Evolution, ela redistribui para Typebot, Chatwoot etc. Grande vantagem prática. #F383

### Canais e tipos de instância
- **Três canais ao criar instância**: Baileys (não oficial, QR Code), WhatsApp Cloud API (oficial: pede número, Business ID e token da Meta) e um canal "Evolution" genérico para construir chat próprio sem WhatsApp (novo, fora do curso por ora). #F384, #F385
- **Gestão de grupos só no canal não oficial** (criar grupo, adicionar e remover gente). O professor cita promessa da Meta de liberar grupos na oficial (aula gravada em 26/08/2024). Dica dele: use API oficial para atendimento e um aparelho/chip velho só para grupos. #F383
- **A Evolution se comporta como WhatsApp Web**: tudo o que o Web faz, ela faz; o que o Web não faz, ela não faz. #F383
- **API oficial não precisa de proxy, não cai, não usa QR Code**, mas o banimento é de conta (punição mais séria). #F383

### Autenticação e autorização
- **API Key global**: autentica E autoriza tudo (criar, apagar, listar todas as instâncias, enviar mensagem por qualquer número, mudar foto e nome, configurar integrações). Único acesso aceito no Manager. #F383, #F385
- **API Key de instância**: só enxerga e opera a própria instância (listar devolve só ela). É a que vai no n8n/Chatwoot/cliente. #F383
- **Regra do professor**: nunca entregar a global a cliente; se for dar acesso, dar a da instância. Workflows de n8n compartilhados em fóruns já vazaram keys globais. #F383
- **Cofre de senhas** (1Password/Bitwarden) para tokens e chaves. #F384

### Manager (interface oficial da v2)
- Login com URL do servidor + key global; mostra a **versão da API** (Manager acompanha a API). #F384
- **Lista de instâncias** com filtro por status (desconectada, conectando, conectada), foto, nome, número, contagem de contatos, chats e mensagens. #F384
- **Criar instância**: nome em minúsculas, sem acento nem espaço (vira parte de URL); escolher canal; gerar/definir token da instância. #F384, #F385
- **Configurações de comportamento por instância**: rejeitar chamadas (com mensagem automática), **ignorar grupos**, sempre online, marcar mensagens como lidas, marcar status como visualizado, **sincronizar histórico completo** (grava no Postgres). #F384, #F385
- **Webhook por instância**: URL, ativo/inativo, escolha dos eventos. Mesmo conjunto de eventos para RabbitMQ. Os eventos citados nominalmente nesta faixa: QR Code atualizado e atualização de conexão ("Connecting Update"); mensagens recebidas, presença, entrada e saída de grupo, resposta, áudio, primeira mensagem são citados como possibilidades, sem lista formal (a lista completa deve estar em aula posterior). #F380, #F384, #F385
- **Proxy por instância** (protocolo, host, porta, usuário, senha); vale na hora de salvar, sem reiniciar. #F389
- **Ciclo de vida**: gerar QR Code (muda status para "conectando"), desconectar (preserva dados e configurações; bom para bloquear cliente inadimplente), reiniciar (recarrega configurações, não desconecta; recomendado após mexer direto no banco), excluir (apaga mensagens salvas, configurações e integrações, sem lixeira, agora com confirmação). #F384, #F386
- **Interface em português e modo escuro.** #F384
- O Manager cobre só o uso básico; o Postman (coleção oficial documentada) dá acesso a 100% da API. Aula futura de Postman. #F383, #F384

### Proxy e Webshare
- Proxy faz a Evolution (VPS) falar com o WhatsApp por IP/país diferente; o IP da VPS some da conversa. #F387
- **Proxy por instância**: cada cliente com IP próprio; quem erra queima só o seu IP. #F383, #F387
- **Webshare**: plano grátis (10 proxies datacenter), pago ~US$2 a 4/mês para 100 proxies datacenter no Brasil; residencial estático (~US$6 por 20); residencial rotativo (~US$7/GB, sem Brasil na estático). #F388, #F390
- **Três modos de conexão**: *Direct* (IP explícito, cai e precisa trocar à mão), *Backbone* (endereço fixo, IP atribuído até cair), *Rotating* (endereço único, IP muda sozinho). Preferência do professor: Rotating ou Backbone; evitar Direct. #F389
- **Painel do proxy como depurador**: banda consumida, taxa de erro, log de atividade (IP usado, tempo da requisição, erro). Dá para provar ao cliente que "a mensagem saiu". #F388
- **Refresh automático de IPs** (mensal no plano dele; diário custa ~US$19). #F390
- Orçamento citado: ~1 GB por dia por instância como base; 50 GB por instância é generoso. #F388

### Chatwoot (só visão geral)
- Central de atendimento omnichannel (WhatsApp, e-mail, Telegram, site, Messenger), com equipes, app móvel, automação e API. O WhatsApp entra pelo canal "API genérica". Mesmo sem atendimento humano, serve como **tela de depuração**: mostra Typebot, Dify, OpenAI e n8n respondendo. #F391

## 3. Padrões e boas práticas do professor

**Operação e versionamento**
- Quem opera open source é o responsável pela estabilidade: não atualizar só porque saiu versão; atualizar só se houver ganho claro; testar antes em ambiente separado (VPS de ~US$10 com fluxos de teste que enviam texto, imagem, áudio e verificam webhook e resposta da IA). #F379
- Nunca atualizar sexta, fim de semana, feriado ou véspera de lançamento. Não usar versão beta em produção. #F379
- Cobrar manutenção recorrente (sugestão quinzenal: disco, memória, CPU, logs, serviços) e pôr no contrato. São 12 a 13 serviços para manter. #F379
- Mapa de compatibilidade: Chatwoot mudou endpoint entre versões e quebrou integração; por isso um cliente por instalação, para segurar versão. #F383
- Mexeu direto no banco: reiniciar a instância. Reinício mensal opcional. Na v1 havia o problema "No Session"; na v2 está estável. #F386

**Configurar antes de conectar** (regra do professor): criar instância, definir comportamento, webhook/RabbitMQ, integrações e proxy, e só por último ler o QR Code. Evita chuva de eventos sem destino. #F384, #F385, #F386

**Conexão**
- Abrir "conectar dispositivo" no celular só na hora de escanear (tela aberta muito tempo piora a chance). QR Code expira e se renova; não dá para mandar foto dele ao cliente: usar compartilhamento de tela. #F384, #F386
- Dar nome ao dispositivo ("atendimento"), preferir WhatsApp Business (até 4 dispositivos), preencher o perfil real. #F386
- Desconectar pelo Manager antes de remover pelo celular; desconectar e reconectar a cada 2 a 3 meses (teoria dele). #F383, #F386
- Nome da instância semântico (departamento ou pessoa). #F385

**Anti-ban (resumo operacional, #F381/#F382)**
- Perfil: foto, nome, descrição, site, e-mail, verificação em duas etapas; Business em vez de Messenger. Link da conta Business (em vez de wa.me).
- Plano Business pago (Meta Verified, ~R$53 a 59/mês, 4 a 10 dispositivos) dá "crédito" extra segundo relatos (duvidoso, sem documentação).
- Separar números por departamento e por dia/evento; rotacionar número em eventos grandes. Receber volume grande pela Cloud API oficial; atender conversa depois em outro número.
- Chip novo: sem QR Code por 1 semana, usar normal no celular (texto, foto, áudio); não entrar em grupos nos primeiros dias; evitar chip reciclado de operadora (pode vir "sujo"); número com histórico longo "vale ouro". Serviços de aquecimento por conversa (não por grupo) ajudam.
- Volume: referência de ~100 contatos por dia e ~300 mensagens por chip (média da comunidade, não é regra oficial); iniciar conversa com menos de 50% do teto; fazer envio em blocos ao longo do dia; atingir primeiro quem engaja.
- Copy: sem erro, sem assinatura de bot ("Promovweb:" antes da mensagem), induzir resposta (até um "obrigado" ajuda), variar texto (spintax) para lista fria; para lista quente, o professor/convidado discordam se variar ajuda.
- Conversa iniciada pelo cliente (inclusive vinda de anúncio ou de link em e-mail) é o melhor sinal. Truque citado: pagar anúncio mínimo apontando para o número (duvidoso).
- Opt-in claro, **opt-out fácil** ("digite SAIR") com saída limpa; renovar o aceite LGPD a cada atendimento; cuidar de sistemas do cliente que mandam "cessate" automático e o reinscrevem. Limpeza periódica de base. Base menor e engajada vale mais que base grande.
- Lista fria é spam por definição; evitar totalmente. Em massa: só com lista quente, pequeno volume na não oficial, médio ou grande na oficial.
- Utilidade/transacional: usar a API oficial.
- Ao banir, a Meta avalia as últimas cinco mensagens trocadas.

## 4. Ideias aplicadas ao Marcos Paulo

(Ligações com SendFlow, Infobip, ActiveCampaign, CRM e planilhas do projeto ATM; tudo é sugestão minha a partir das aulas.)

1. **Instância de grupos só para gestão de grupo**: gatilho: novo inscrito na live → n8n chama a Evolution (instância não oficial dedicada a grupos) para adicionar a pessoa ao grupo; envios de template continuam na Infobip. Resultado: SendFlow como principal e a Evolution como reserva ou para casos que o SendFlow não cobre. Observação: exige número isolado, pois é o canal com risco de ban.
2. **Painel de saúde do envio** (inspirado no proxy e no Manager): n8n consulta de 5 em 5 min o status das instâncias (conectada/conectando) e avisa no WhatsApp/Slack se alguma cair antes da live.
3. **Webhook "mensagem recebida" → CRM**: gatilho: lead responde → n8n grava no CRM (nota/etiqueta "respondeu") e atualiza campo "última interação" no ActiveCampaign. Resultado: segmentar quem engaja (a aula manda priorizar quem responde).
4. **Pré-aquecimento por engajamento**: antes do disparo de "falta 1 hora", enviar primeiro para quem respondeu ou clicou nos últimos 7 dias (lista quente ordenada), depois o restante em blocos. Aplica diretamente a ideia de #F382 aos disparos de API.
5. **Opt-out automático**: gatilho: palavra "SAIR" (ou "0") em qualquer canal → tag "descadastrado" no ActiveCampaign/CRM, remoção do grupo e exclusão das listas de disparo. Resposta única "cadastro removido".
6. **Convite por e-mail para o WhatsApp**: e-mail da live com botão "dúvida? fale no WhatsApp" para gerar conversas iniciadas pelo lead e subir a reputação do número (#F382). Medir cliques por lista.
7. **Plantão de conversa durante a live**: número separado de "suporte da live"; bot (Typebot ou IA) responde às perguntas de horário/link e passa para humano no Chatwoot. Evita concentrar tudo no número dos disparos.
8. **Rodízio de números por dia de evento** com link curto redirecionador (ideia de #F381): `atm-marcio-N` já existe; cada link aponta para um número diferente e o n8n troca o destino conforme o dia.
9. **Checklist de pré-lançamento/congelamento**: regra "não mexer em servidor na véspera" vira check na planilha de controle do projeto (versão da Evolution, disco, Redis, Postgres, proxy, QR válido).
10. **Dashboard de custo e erro de proxy** (se um dia usar não oficial): ler a API de estatística do Webshare e registrar banda/erro na aba NOTAS do projeto.
11. **Teste de fumaça semanal**: workflow que envia texto, imagem e áudio para um número de teste, valida o webhook e a resposta da IA, e escreve OK/FALHA no notas.md. Direto de #F379.
12. **Modelo de oferta de serviço**: pacote "instalação + manutenção quinzenal" como produto para clientes do Marcos (ligar ao que já vende em negócios/).

## 5. Limites e pegadinhas citados

- Banimento não é eliminado por nenhuma dessas práticas; "o que mais gera banimento é denúncia". Quase tudo da aula de anti-ban é **experiência e teoria da comunidade, não regra documentada** (duvidoso: números de 100 contatos/dia e 300 mensagens/chip; benefício do Business pago; truque de anúncio mínimo; spintax; spoof de logs no pedido de desbloqueio).
- O desbloqueio por e-mail antigo não destrava mais; o caminho é pelo próprio aparelho.
- Cada instância ocupa ~300 MB; sincronizar histórico e não ignorar grupos pode estourar disco e CPU (um grupo de 900 pessoas gera milhares de mensagens por dia).
- Apagar instância é irreversível (sem lixeira); desconectar não apaga.
- QR Code não é fixo; instância conectada não mostra QR Code (precisa desconectar e gerar de novo).
- Manager só entra com key global (naquela versão); key global exposta = controle de todas as instâncias de todos os clientes.
- Atualização de Chatwoot pode quebrar integração (mudança de endpoint entre versões); atualização da Evolution pode quebrar Typebot/Chatwoot de outro cliente na mesma instalação.
- Proxy Direct do Webshare: IPs caem; com auto refresh mensal precisa reconfigurar. Residencial estático não tem Brasil. Houve bug de proxy na 2.1 corrigido no mesmo dia (não atualizar cego).
- Reinício e desconexão: o aparelho oficial pode cair numa segunda à tarde e as mensagens do intervalo se perdem; a oficial não tem esse problema, mas custa por mensagem e exige aprovação (lenta, burocrática; houve caso de dois meses para aprovar um nome).
- Canal oficial perde gestão de grupos; Evolution não é "oficial" quando usada via Baileys (risco assumido pelo cliente; informar no contrato).
- Chatwoot e demais módulos da Meta (Messenger, Instagram) exigem app homologado, fora do escopo do curso.
- Valores de preço (Webshare, Meta Verified) são da data da gravação (agosto a setembro de 2024) e podem ter mudado.

## Lacunas desta faixa (para o dossiê)
Não aparecem aqui: lista de endpoints (`/message/sendText` etc.), tipos de mensagem, lista oficial de eventos de webhook, endpoints de grupos, configuração concreta de Typebot/Dify/OpenAI/n8n/Chatwoot. Procurar nas aulas seguintes do módulo.
