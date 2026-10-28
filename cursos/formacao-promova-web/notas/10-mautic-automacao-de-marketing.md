---
tipo: nota-de-curso
curso: formacao-promova-web
faixa: "#F405 a #F438"
atualizado: 2026-10-28
---

> Parte do [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp|dossiê de automações n8n + WhatsApp]]. Lida das transcrições automáticas: termos corrigidos, o que não tem fonte está marcado como duvidoso. As ideias aplicadas são sugestões, não falas do professor.

# Notas 10: Automação de Marketing com Mautic (aulas #F405 a #F438)

> **Visão geral do módulo.** Esta nota foi feita com leitura parcial (ver o aviso abaixo). Em 2026-10-28 as 34 aulas foram lidas por inteiro nas notas 13 a 17, que valem mais que esta quando discordarem:
> [[cursos/formacao-promova-web/notas/13-mautic-1-fundamentos-crons-configuracoes|13 (crons e configurações)]] · [[cursos/formacao-promova-web/notas/14-mautic-2-contatos-campos-segmentos|14 (contatos e segmentos)]] · [[cursos/formacao-promova-web/notas/15-mautic-3-formularios-ativos-focus|15 (formulários, ativos, Focus)]] · [[cursos/formacao-promova-web/notas/16-mautic-4-pontuacao-campanhas-optin-boas-vindas|16 (pontos, campanhas, opt-in, boas-vindas)]] · [[cursos/formacao-promova-web/notas/17-mautic-5-ebook-webinar-newsletter-emails|17 (e-book, webinar, newsletter, e-mails)]]. Síntese: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/05-mautic-automacao-de-marketing|framework 05]].
> Correções da leitura completa: #F418 e #F420 são mesmo cópias de #F415 e #F416; a entregabilidade (SPF, DKIM, MAIL FROM do SES) aparece em #F437 e #F438.

**Aviso de leitura (leia primeiro).** A faixa tem cerca de 2,2 MB de texto, e o Whisper gerou muito trecho repetido ou sem sentido. O script já tira a repetição, mas sobra texto de aula ao vivo, com perguntas dos alunos e conversa solta. Não li as 34 aulas inteiras. Li a abertura de #F405 a #F409, trechos centrais de #F410, #F411, #F415, #F416, #F423, #F424, #F425, #F426, #F427, #F429, #F433, #F434, #F435, #F436 e #F437, e fiz uma varredura de frases-chave (n8n, WhatsApp, API, bounce, SMTP, opt-in, spam) em todas as 34 aulas.

Aulas só varridas por palavra-chave, sem leitura corrida: #F412, #F413, #F414, #F417, #F418 (parece repetir #F415), #F419, #F420 (parece repetir #F416), #F421, #F422, #F428, #F430, #F431, #F432 e #F438. Nada ficou ilegível por corrupção total. O que não consegui ler foi por tamanho, não por defeito.

Cuidados com a transcrição:
- "Maltic", "Malte" e "Mouse" querem dizer Mautic.
- "N2N", "N20" e "Eno20" querem dizer n8n.
- "Chrome" e "Crom" querem dizer cron.
- "Amazon 6" quer dizer Amazon SES.
- "PowerTik" e "PowerTica" são a empresa do professor (hospedagem de Mautic e n8n). Não gravei domínio.
- Não há aula de entregabilidade nesta faixa. O professor diz que ela vem depois, então o que sai aqui sobre SPF, DKIM e reputação é só o que ele cita de passagem.
- As aulas foram gravadas em 2022. Alguns detalhes de versão (Mautic 3 e 4) podem estar defasados.

## 1. Resumo da faixa

O curso é a "Universidade de Mautic", dada ao vivo em turma pequena.
- **#F405:** alinha expectativa. O Mautic é, antes de tudo, disparador de e-mail e ferramenta de automação de comunicação, de um para um, com segmentação. Não é bot, não é CRM, não é rede social e não guarda conversa de WhatsApp.
- **#F406 a #F411:** explicam a arquitetura (front-end mais back-end com crons), a configuração do servidor e os provedores de envio.
- **#F412 a #F416 e #F418 a #F420:** cobrem contatos, campos personalizados e segmentos (estáticos e dinâmicos).
- **#F417, #F419 e #F421:** tratam de formulários.
- **#F422 e #F423:** tratam de ativos (assets), que são links rastreados, e do Focus (pop-up).
- **#F424:** trata de gatilhos de pontuação (lead score).
- **#F425 a #F427:** ensinam o construtor de campanhas com ações, decisões e condições.
- **#F428 a #F435:** são campanhas prontas: double opt-in, boas-vindas, e-book, webinar e newsletter.
- **#F436 a #F438:** tratam de construção de e-mails (multicanal, fila, descadastro, tokens e snippets).

O tema que mais se repete é o professor integrar o Mautic ao n8n por API. O n8n cuida de dados e de eventos externos, e o Mautic cuida de segmento, jornada e e-mail.

## 2. Capacidades concretas

### Arquitetura e operação
- **Dois "Mautics" em um.** O front-end é o painel, os formulários, o tracking e a API. O back-end são as crons, onde ficam segmentos, campanhas, fila de e-mail e webhooks. O painel abrir não prova que nada está sendo processado. #F406
- **Crons como despertador.** Cada tipo de cron roda em intervalo próprio. O Mautic nunca roda duas vezes a mesma cron ao mesmo tempo: se a anterior ainda não acabou, a nova espera. O intervalo útil é, então, o tempo real de execução. O professor cronometra cada comando e usa esse tempo como intervalo. #F407
- **Ordem prática das crons.** Primeiro atualiza segmentos. Depois reconstrói campanhas (o rebuild põe e tira gente das campanhas). Depois dispara as campanhas (trigger). Por fim, processa a fila de e-mail. O tempo de uma campanha é a soma das etapas. #F407
- **Parada em erro.** Se a campanha 5 de 10 der erro, a 6 a 10 não rodam. O comportamento é de "tudo ou nada". #F407
- **Escalar disparo grande.** Dá para dividir um comando em faixas de contatos (por exemplo 1 a 30 mil, 30 mil a 60 mil) e rodar em paralelo. #F407
- **Itens novos entram por último na fila.** Um e-mail ou campanha recém-criado só é processado depois de todos os antigos. #F407
- **Desabilitar o que não usa.** Segmento, campanha ou e-mail desabilitado fica fora do processamento. Item expirado, mas ainda ativo, continua consumindo. Isso é o primeiro remédio para "o Mautic está lento". #F407
- **Cache de gráficos e filtro de datas.** Dá para aumentar o tempo de cache dos dados e reduzir o intervalo padrão dos gráficos (de 30 dias para 7 ou 14, por exemplo) em máquinas pequenas. #F409
- **Envio imediato versus fila.** A fila grava cada e-mail em disco (pasta de spool) e outra cron envia. Ela sobrevive a queda do servidor e tenta de novo. O envio imediato não tem retomada e estoura memória em base grande. #F410
- **Retentativa de falha.** Um e-mail que falha no envio pode ser reenviado de hora em hora, ou nunca, conforme a configuração. Em base grande e sem prazo, isso trava a máquina. #F410
- **SMTP versus API do provedor.** O Mautic 3 e o 4 trazem conectores de API para Amazon SES, SendGrid, Mailjet, SparkPost, Mandrill e Elastic Email. A API é mais rápida (lotes de dezenas por vez, contra um por conexão no SMTP). Outra vantagem é não depender de porta SMTP aberta, que alguns provedores de VPS bloqueiam. #F410
- **Limite de envio do SES.** Conta nova do Amazon SES começa com cerca de 14 e-mails por segundo, e o Mautic já se ajusta a isso. #F410
- **Teste de conexão.** Há botão de e-mail de teste nas configurações de envio. #F410
- **Remetente e caminho de bounce.** É possível definir remetente padrão, endereço de resposta e caixa para onde voltam os bounces. O professor deixa o campo de resposta em branco na maioria dos casos. #F410
- **Bloqueio de provedores gratuitos em formulário.** Dá para impedir cadastro com Gmail, Hotmail e semelhantes. O professor acha isso ruim para a maioria dos negócios, mas útil para quem vende só B2B. #F411
- **Credenciais OAuth2 de API.** É assim que n8n, Make, Zapier e plataformas como Hotmart (via integrador) se conectam. Dá para criar e revogar chaves. Ele recomenda trocar a cada 6 ou 12 meses e tratar como senha. #F408
- **Temas, categorias e descrição.** Temas (e-mail, landing page e formulário) viram arquivos .zip. No Mautic 4 o padrão é o editor GrapesJS, e os temas antigos (Legacy, Twig) deixam de funcionar no Mautic 5. Categorias e descrições servem para organizar e documentar. #F408, #F425
- **Fuso e paginação.** Fuso horário e itens por página são configuráveis. #F409

### Contatos, campos e segmentos
- **Contato como base.** Entram contatos por formulário, API, importação (CSV com ponto e vírgula) ou manualmente. O professor marca a origem. #F406, #F412
- **Campos personalizados.** Há vários tipos (texto, número, data, seleção, booleano). Campos de data são atualizados quase sempre por API, e o n8n resolve a conversão de formato. Valores previamente cadastrados aparecem prontos na hora de montar segmento. #F413
- **Segmento estático.** Não tem filtro, não roda cron e não custa processamento. Entra gente por campanha, formulário, API ou importação. O professor recomenda para listas que mudam por evento externo (ex.: clientes ativos, que o n8n põe e tira). #F415
- **Segmento dinâmico.** Filtra por campos, tags, comportamento (páginas visitadas, e-mails lidos, sessões, contagens), data de criação, pontos e mais. O operador importa: "maior que 10" não inclui o 10, "maior ou igual" inclui. Campo vazio precisa ser tratado de propósito. #F416
- **Contadores de engajamento.** Há filtros por contagem de URL visitada, e-mails lidos e sessões de página. O professor prefere sessões a páginas, porque quem "maratona" tudo num dia distorce a métrica. #F416
- **Segmento como relatório.** O professor cria segmentos só para contar a base (engajados no mês, quem tem mais de um ano de casa), sem campanha. #F415
- **Filtro de segurança.** Ele sempre inclui "e-mail não vazio" para não entrar anônimo no segmento. #F429, #F434
- **UTM e sessões.** O tracking é por pixel e cookie de sessão (expira em um dia). Pela API dá para registrar UTM como checkpoint. #F416
- **Scroll da página.** O Mautic não mede rolagem. Dá para fazer com Tag Manager, registrando como page hit. #F415/#F416 (resposta a aluno)

### Formulários, ativos e Focus
- **Formulário Mautic** com campos mapeados para campo de contato, ação pós-envio (tag, pontos, redirecionamento, enviar e-mail) e inserção em site WordPress/Elementor via componente HTML. #F417, #F419, #F421, #F423
- **Pré-preenchimento por parâmetros de URL** (plugin de WordPress) e uso na central de preferências. #F419, #F437
- **Tags por formulário.** O professor usa uma tag geral (ex.: webinar) mais uma específica (ex.: webinar de WhatsApp) para segmentar interesse. #F421, #F432, #F434
- **Ativos (assets).** São links rastreados. Cada clique grava no contato e dispara decisão de campanha. Servem também para encurtar link (inclusive de WhatsApp) e marcar origem (ex.: LP do n8n pelo Facebook). #F422
- **Pesquisa de satisfação por clique.** Três links no e-mail registram três respostas no contato. #F422
- **Focus (pop-up).** Há pop-up configurável por CSS próprio. O professor testou: 1.000 acessos geraram 3 leads, e ele recomenda medir e remover se não render. #F423

### Pontuação (lead score)
- **Central de gatilhos de pontos.** É uma tela única para regras do tipo "quando X acontece, some ou tire N pontos". Substitui espalhar pontuação em formulário, campanha e API. #F424
- **Gatilho repetível.** Cada abertura de e-mail pode somar de novo. O professor tira 1 ponto ao enviar e dá 2 ao abrir, para o saldo ficar equilibrado. #F424
- **Pontos por acesso a página e por asset específico**, inclusive para anônimos. #F424
- **Pontos por campanha, API e manual** também existem. #F424
- **Ação por faixa de pontos.** Quem chega a 40 pontos entra em campanha de contato humano. #F424

### Campanhas
- **Construtor com origem, ações, decisões e condições.** As ações enviam e-mail, mensagem de texto (SMS), notificação, alteram tag, pontos e campo, e movem o contato entre segmentos e campanhas. As decisões esperam algo acontecer (abrir e-mail, clicar em link ou asset específico, enviar formulário). As condições checam estado (campo, tag, segmento, se já está em outra campanha). #F426, #F427
- **Ação "Chamar webhook".** Dispara chamada HTTP para n8n (ou outro) quando alguém clica, por exemplo para criar negócio no CRM ou avisar um vendedor. #F427
- **Ação "não contactar" (do not contact).** Para quem não abre por 6 meses, marca o contato e o Mautic para de mandar e-mail. O professor prefere perder lead a perder reputação. #F426
- **Canal SMS/mensagem de texto.** Com o plugin da empresa dele, o Mautic ganha um canal que, por baixo, chama um fluxo no n8n e envia por WhatsApp, Telegram ou SMS. Para o Mautic é só "mensagem de texto" com link rastreado. Retorno de entrega vem pelo n8n, e a falta de confirmação em 10 a 15 minutos conta como bounce. #F426, #F436
- **Reentrada em campanha.** Existe a opção "permite que os contatos reiniciem a campanha". Só funciona se o contato foi removido antes. Terminar a campanha não remove. É preciso remover por ação, API ou saída do segmento. #F425
- **Alimentação por segmento.** Entrou no segmento, entra na campanha. Saiu, sai. #F425
- **Divisão de campanha em campanhas pequenas** (uma que filtra, outra que marca opt-in, outra que cobra). Mais flexível de manter. #F425, #F429, #F430
- **Verificar canal já usado.** Condição para ver se o contato já está na campanha de WhatsApp antes de mandar e-mail. #F427
- **Marcos por tag** (ex.: "clicou no e-mail 1") como checkpoints de jornada. #F427

### Campanhas prontas ensinadas
- **Double opt-in:** o contato baixa um asset de confirmação, o segmento reconhece o clique, e uma campanha dá 10 pontos e marca o campo "opt-in realizado". Se ignora, manda 2 ou 3 lembretes e marca "não realizado". #F428, #F429
- **Boas-vindas / onboarding:** vários segmentos por tempo de casa (menos de 1 mês, 1 semana, 2 meses...). Um e-mail leva a um canal (ex.: link do WhatsApp). Quem não clica recebe uma sequência para insistir. #F430
- **E-book:** formulário, tag, pontos e entrega por e-mail. Serve também para medir quanto tempo a base leva para interagir. #F431, #F432
- **Webinar:** três segmentos (inscritos, participantes, não participantes), onde "participou" é aproximado por clique no link da sala. Há campanha de aquecimento antes e de replay depois. Quem se inscreve tarde pula etapas já passadas. #F433, #F434
- **Newsletter:** o professor desaconselha fazer broadcast em massa no Mautic. #F435

### E-mail
- **Tokens e campos dinâmicos** de contato. #F438
- **Campo de texto com HTML** guardando assinatura ou trecho de recomendação de produto, preenchido por API. O e-mail puxa o trecho do contato. #F438
- **Descadastro, formulário de saída e central de preferências.** São recursos instáveis. Preferência é pouco usada. #F437
- **Aviso:** e-mail de modelo (template) só sai por campanha ou API. #F437

## 3. Padrões e boas práticas do professor

- **Entender expectativa antes de vender o Mautic.** Muitos clientes largam o Mautic porque ele prometeu o que não faz. #F405
- **Duas checagens de saúde.** Uma no painel e outra no servidor (cron e log). #F406
- **Medir o tempo real de cada cron** e usar como intervalo. Não adianta pedir 5 minutos para algo que leva 12. #F407
- **Limpar o que não usa** (campanhas de Natal, segmentos velhos). #F407
- **Provedor por API, não SMTP.** Mais rápido e imune a bloqueio de porta. #F410
- **Fila de e-mail, nunca envio imediato** em base de verdade. #F410
- **Segmento estático alimentado por evento externo** em vez de filtro dinâmico para o que muda pouco. Economiza CPU. #F415
- **Dois Mautics (separar canais).** Um conectado a SMTP barato ou self-hosted (Postal) para newsletter e e-mail frio, e outro com SendGrid ou SES para e-mail de campanha, entrega de e-book e venda. Se o primeiro queimar reputação, o segundo fica intocado. O primeiro serve para atrair o contato ao site. #F435
- **Newsletter fora do Mautic.** Mailchimp (ou similar) manda o broadcast e devolve cliques ao Mautic como page hits. O Mautic funciona melhor em drip do que em newsletter. #F435
- **Conhecer o ritmo da base** (em qual e-mail a pessoa costuma interagir) antes de planejar evento com data. #F433
- **Sempre medir pop-up e qualquer recurso invasivo.** #F423
- **Reputação acima de lead.** Não mandar para quem não abre há 6 meses. Pedir permissão antes de falar em WhatsApp ou ligação. Mostrar link de descadastro e deixar a pessoa sair fácil, para ela não marcar spam. #F426, #F429, #F437
- **Multicanal, mas e-mail como registro.** E-mail serve como documento e prova de envio. Não usar só um canal. #F436
- **Documentar:** descrição em toda campanha e nome padronizado (verbo + objeto, ex.: "envia lead para integração"). #F425
- **Trocar chave OAuth a cada 6 ou 12 meses.** #F408
- **Subir bounces do SES para o n8n** para processar (workflow citado como aula extra, fora desta faixa). #F423
- **Validação de e-mail por API** (serviços de validação) antes de entrar na base para reduzir bounce de domínio inválido. #F427
- **Tag geral mais tag específica** para facilitar segmentação. #F421, #F434

## 4. Ideias aplicadas ao Marcos Paulo

A base técnica é o Mautic, mas o cenário dele já tem ActiveCampaign (e-mail), SendFlow (grupos), Infobip (API de WhatsApp) e CRM (CRM). Servem como padrões a copiar para essas ferramentas. Não sugiro trocar de ferramenta.

1. **Régua de engajamento da live (lead score no n8n).** Gatilho: webhook de clique no link da live (SendFlow, Infobip ou AC). Passos: n8n soma pontos num campo do contato no AC (+1 clique, +5 entrou no grupo, +10 respondeu no WhatsApp). Resultado: faixa de pontos entra num segmento "quente" para a abordagem do Marcio. Padrão de #F424.
2. **Double opt-in de WhatsApp antes do disparo por API.** Gatilho: lead de formulário ou planilha. Passos: um link único confirma permissão (clique numa página ou botão). O n8n marca o campo "opt-in WhatsApp = sim". Quem não confirma em 2 lembretes fica marcado como "não". Resultado: só entram no disparo oficial quem aceitou, o que protege o número e a qualidade. Padrão de #F428 e #F429.
3. **Bounce de WhatsApp como "não contatar".** Gatilho: retorno de entrega da Infobip (falha ou sem confirmação em 10 a 15 min). Passos: n8n marca o número como inválido no AC e no CRM e o tira dos próximos disparos. Resultado: menos custo e menos risco. Padrão de #F426.
4. **Três segmentos de evento: inscritos, entraram, não entraram.** Gatilho: fim da live. Passos: "entraram" é quem clicou no link da sala ou entrou no grupo. Todo o resto de inscritos vira "não entraram". Resultado: replay para quem não veio e oferta para quem veio. Padrão de #F434.
5. **Janela de aquecimento antes do evento.** Gatilho: data da live. Passos: sequência fixa por dias, mas a pessoa que se inscreve tarde pula os passos já vencidos (condição por data). Resultado: ninguém recebe "falta 3 dias" no dia da live. Padrão de #F434.
6. **Medir o ritmo da base com um pequeno e-book ou aviso.** Gatilho: primeira ação da semana. Passos: ver em qual toque (1º, 2º, 3º) a base mais clica. Resultado: calibrar quando o lembrete "falta 1 hora" e o "ao vivo agora" saem. Padrão de #F433.
7. **Segmento estático alimentado pelo n8n.** Gatilho: compra aprovada ou entrada em grupo. Passos: o n8n põe o contato na lista de compradores ou de membros do grupo e o tira se pedir reembolso. Resultado: listas confiáveis sem filtro pesado. Padrão de #F415.
8. **Limpeza de base por inatividade.** Gatilho: rotina mensal. Passos: segmento "sem abrir há 6 meses", uma campanha de reativação com 2 toques, e quem não reage vira "não contatar". Resultado: melhor reputação do e-mail no AC. Padrão de #F426.
9. **Separar canal de atração do canal de venda.** Gatilho: planejamento. Passos: manter e-mail em massa e frio num remetente e o e-mail de venda e confirmação em outro (domínios ou subcontas distintos). Resultado: se um queimar, o outro não é afetado. Padrão de #F435 (a ideia vale mesmo sem dois Mautics).
10. **Pontuação por clique em asset com origem.** Gatilho: link encurtado por origem (grupo, e-mail, story, WhatsApp). Passos: cada link carrega a origem, e o n8n grava no contato qual canal trouxe cada clique. Resultado: saber qual peça da mensageria converte. Padrão de #F422 e #F416.
11. **Notificação ao closer por clique "armadilha".** Gatilho: clique em link de consultoria. Passos: webhook do AC/Mautic para o n8n, que cria negócio no CRM e avisa o responsável no WhatsApp. Resultado: contato rápido com quem demonstrou interesse. Padrão de #F427.
12. **Central de descadastro simples.** Gatilho: pedido de sair. Passos: uma página com botão único, e o n8n remove tag, tira da lista e do grupo. Resultado: menos denúncia de spam. Padrão de #F437.
13. **Trecho dinâmico por API.** Gatilho: segmentação do lead. Passos: guardar num campo de texto o bloco de HTML (ex.: depoimento do perfil dele) e usar o token no e-mail. Resultado: e-mail com bloco personalizado sem criar várias versões. Padrão de #F438.
14. **Ordem das crons como checklist de diagnóstico** quando o AC ou o n8n "não dispara": primeiro quem alimenta, depois quem processa, depois quem envia. Padrão de #F407.

## 5. Limites e pegadinhas citados

- **Não é bot.** Não lê resposta de WhatsApp, não guarda a conversa no histórico e não responde. Quem quer conversa precisa de outra ferramenta. #F405
- **WhatsApp e SMS têm menos controle que e-mail.** No e-mail há clique, horário, cliente e sistema do leitor. Nos outros canais o Mautic só vê "mensagem de texto" com link rastreado. #F405, #F436
- **Abertura de e-mail não é confiável.** Robôs e provedores abrem. O professor prefere clique como sinal. #F427
- **Painel aberto não é Mautic saudável.** #F406
- **Cron sobreposta** e **parada em erro.** #F407
- **Campanha só reinicia se foi removida.** Terminar não remove. #F425
- **Operador de comparação** ("maior que" exclui o valor). #F416
- **Provedores seguram e-mail** por horas. Para aviso urgente (link de aula) o professor usa Telegram. #F410
- **SMTP em VPS** pode ser bloqueado (casos citados em DigitalOcean e Vultr). A API evita. #F410
- **Retentativa de envio** em campanha sem data pode tentar para sempre e travar a máquina. #F410
- **Gmail e Hotmail** têm poucos bounces, mas muito spammer cria conta lá. Bloquear gratuito só vale para B2B. #F411
- **Pop-up (Focus)** pode atrapalhar e render pouco. #F423
- **Descadastro, formulário de saída e central de preferências** são instáveis e pouco usados. #F437
- **Newsletter em massa** pesa o Mautic e queima reputação do IP. #F435
- **Temas Legacy** deixam de funcionar no Mautic 5. #F408
- **Sem rolagem de página nativa** e **tracking só por pixel** (sem API de conversões do Facebook). #F415/#F416
- **Reputação:** e-mail enviado para quem não abre prejudica a entrega. Detalhes (SPF, DKIM, aquecimento de IP, Spamassassin) ficam para aulas de entregabilidade fora desta faixa. #F426, #F438
- **Promessas sem fonte (duvidoso):** o professor diz que o SMS/WhatsApp via plugin dele funciona com "qualquer API paralela bem desenvolvida" e que dá para colocar botão em mensagem. O Mautic em si não mostra isso, depende do conector. (duvidoso)
