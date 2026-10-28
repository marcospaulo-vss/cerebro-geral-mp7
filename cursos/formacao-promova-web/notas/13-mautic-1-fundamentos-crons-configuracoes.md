---
tipo: nota-de-curso
curso: Formação Promova Web (Luiz Eduardo)
faixa: "#F405 a #F410"
atualizado: 2026-10-28
---

# Notas 13: Mautic 1, fundamentos, crons e configurações (aulas #F405 a #F410)

Volta para o [[cursos/formacao-promova-web/CURSO|curso]]. Visão panorâmica do módulo inteiro (com leitura parcial) em [[cursos/formacao-promova-web/notas/10-mautic-automacao-de-marketing|Notas 10]]; esta nota é a leitura completa das seis primeiras aulas.

> Lidas por inteiro as seis transcrições limpas. O Whisper escreve "Maltic", "Malte", "Mouse", "Maldica" e "Mount" para Mautic, "Chrome" para cron, "N20/N2N/Enotuene" para n8n, "Out/Alt" para OAuth, "100 de grid/sindicato" para SendGrid e "Amazon 6/CS" para Amazon SES. Já está corrigido abaixo. As aulas são de 2022 (Mautic 4.x). A empresa do professor é a Powertic (aparece como "PowerTik", "Portico", "Partic").

## 1. Resumo da faixa

Seis aulas ao vivo da "Universidade de Mautic", primeira semana, chamada de nivelamento.

- **#F405** alinha expectativas: o que o Mautic é (disparador de e-mail com automação, segmentação, rastreamento, ativos e webhooks) e o que ele não é (bot, CRM completo, CMS, SMTP). Fala de custo real e de por que open source pesa em LGPD.
- **#F406** mostra a arquitetura: front-end leve e back-end pesado (crons), com três entradas, três motores e três saídas de dados, e três jeitos de rodar (tradicional, otimizado, escalável).
- **#F407** é a aula de crons: o que é cada cron, a ordem certa, por que o Mautic não roda a mesma cron duas vezes ao mesmo tempo, como medir o intervalo e os parâmetros escondidos no `-h` (lote, faixa de contatos, threads, kickoff).
- **#F408** percorre o menu da engrenagem: temas, credenciais de API, categorias, informações do sistema (PHP, permissões, log), usuários, funções/permissões, webhooks globais, marketplace, campos e plugins.
- **#F409 + #F410** são a tela "Configurações". Os títulos são iguais, mas o conteúdo **não é duplicado**: #F410 começa no meio da frase em que #F409 termina (a gravação da aula foi partida em dois arquivos). Juntas cobrem URL do site, caminhos, fuso, cache de gráficos, CORS, proxies confiáveis, geolocalização, API (validade do token), ativos, nova tentativa de campanha, SMTP x API, fila de e-mail, regra de frequência, rastreamento e preferências de descadastro.

## 2. Aula a aula

### #F405 — Alinhando expectativas com Mautic

- **O que ensina:**
  - **O Mautic é um disparador de e-mail com automação.** O e-mail é o canal principal porque é onde ele tem mais controle: clique, horário, cliente de e-mail, sistema. WhatsApp, SMS e push funcionam, mas com menos rastreio. Regra dele: "se o e-mail faz parte da sua estratégia, o Mautic serve; se você é 100% WhatsApp, ele atende, mas entenda o limite".
  - **Não é bot.** Não lê conversa, não filtra resposta e não guarda o histórico do chat. Consegue iniciar uma conversa e registrar que a mensagem foi enviada, mais nada.
  - **Automação em vez de disparo em massa.** O erro mais comum é subutilizar: montar um segmento e mandar um e-mail para todo mundo. O certo é cruzar comportamento (página visitada, e-mail aberto, link clicado, tag) e mandar três ou quatro versões do mesmo assunto para públicos diferentes. Até numa newsletter dá para trocar a matéria do topo por público.
  - **A segmentação é o pilar.** Os contatos não ficam presos a listas, como no Mailchimp: ficam livres e você aplica filtros por dado (campos, tags, estágios, e no futuro custom objects) e por comportamento. Exemplos de clientes: academia que registra a passagem na catraca e manda e-mail após X dias de ausência; venda de shake que segmenta por peso, idade e evolução. O exemplo dele: a base tem dois públicos (Mautic e n8n), e live de n8n mandada para o público de Mautic não converte.
  - **Segmentar também serve para excluir.** Quem não abriu 15 e-mails "está comendo porcentagem": tirá-lo sobe a taxa de abertura. Vale ter um segmento de desengajados que não recebe mais nada.
  - **Ativos (assets)** são links redirecionáveis. O e-mail enviado não muda mais, mas o destino do ativo muda. Usos: depois da Black Friday, apontar o mesmo link para o Cyber Monday; link de grupo que depois vai para o WhatsApp; link de agenda que mostra intenção (quem clicou em "agendar" recebe um e-mail de "precisa de ajuda?"); promoção até as 19h, com o link redirecionando ou parando de funcionar depois disso. Funciona como um encurtador com rastreio.
  - **Gestão de contato e rastreamento avançado.** Os campos são tipados (número, data, texto), o contato tem linha do tempo, e o tracking aceita eventos customizados via Tag Manager: rolou até o call to action, clicou no botão, viu o vídeo. Para SaaS e área de membros: cliente que nunca abriu a página de configurações, ou que não loga há dois meses (risco de churn), entra numa campanha específica. Também rastreia o visitante **anônimo antes da conversão**: quando ele preenche o formulário, já chega com histórico, pontos e tags.
  - **Webhooks: o Mautic também é saída.** São dois tipos: webhook de campanha (100% customizável) e webhooks globais (eventos como e-mail aberto e envio). Caso dele: o formulário do curso manda para o n8n, que cria um negócio no HubSpot; os IDs (contato no Mautic, contato no CRM, negócio) ficam guardados num banco intermediário (Mongo); quando o webhook de compra da Hotmart chega, ele procura o ID e move o negócio de etapa sem precisar varrer o CRM.
  - **O que ele não é:** SMTP (quem entrega é SendGrid, SES etc.), CMS (isso é o WordPress) nem CRM completo (não se compara a HubSpot, Agendor, Pipedrive). Analogia do carteiro: se a carta não chegou ou não foi lida, a culpa não é do Mautic.
  - **Custo: "não é barato, é mais em conta".** Um Mautic pequeno roda numa VPS de US$ 10 (1 CPU, 2 GB) mais uns R$ 20–30 de envio, ou seja, menos de R$ 100 por mês sem suporte e sem backup. A recomendação para um Mautic "bom" em VPS é a partir de US$ 20. O SES custa US$ 1 por 10 mil e-mails. Muitos sistemas caros (Mailchimp, RD) usam o SendGrid por trás. Na AWS dá para desligar a máquina nos meses sem campanha.
  - **Open source.** Pesa em LGPD: dá para rodar na infraestrutura do próprio cliente ou no Brasil, e por isso a maior parte das empresas de cobrança usa Mautic. É mantido pela Acquia (que vende como "Campaign Studio") com comunidade; a licença impede "fechar o parquinho"; o lado ruim é a transparência (quando trava, você vê no log). O Brasil está entre os países que mais usam Mautic.
  - **Martech componentizado.** Mautic para disparo e automação, editor externo para layout (Unlayer, Topol, Dragget/BeeFree), Buffer/mLabs para redes, n8n para integrar, SMTP bom, CRM. Peça que não serve é trocada sozinha.
- **Passo a passo / configurações:** nenhum comando. Sugere montar o e-mail num editor externo e colar o HTML no Mautic (o Grapes ainda é imaturo).
- **Pegadinhas e avisos dele:**
  - **Abertura não é mais métrica confiável.** O Gmail pré-carrega o pixel por um proxy com o mesmo user agent do usuário, então aparece "aberto" segundos depois do disparo. O Apple Mail também carrega tudo, e a Microsoft faz o contrário (bloqueia). Regra dele: **o clique é o que vale**, e todo e-mail deve pedir uma ação.
  - Se a entrega está ruim, geralmente o problema é estratégia, público ou copy, não a parte técnica. Num teste dele, o e-mail curto teve muito mais engajamento que o longo.
  - **Base pequena precisa investir mais em entrega**, porque tem "menos gordura para queimar". Ele defende o aquecimento de IP e também o **aquecimento de base**: separar quem interage, quem abre de vez em quando e quem nunca abre.
  - Na consultoria, defender a proposta abrindo a calculadora de preço dos concorrentes para a mesma base. Mesmo sendo mais barato, não jogar o preço lá embaixo, porque o Mautic exige manutenção.
- **Comparação com ActiveCampaign:** ele diz que o ActiveCampaign é a ferramenta "que mais se aproxima do Mautic em recursos", e que o Mautic sai "3 a 4 vezes" mais barato. Os valores foram cotados ao vivo por um aluno (2022): 5 mil contatos ≈ R$ 739/mês no plano anual; 10 mil ≈ R$ 1.179/mês anual ou R$ 1.474 mensal. Contra isso: o Mautic com SMTP da Powertic custava cerca de R$ 120. Ele também cita que a RD tem planos baratos, mas com poucos recursos. Outro argumento dele: com o Mautic dá para trocar o SMTP, o que ferramentas como o HubSpot não permitem (você fica preso ao SMTP delas, mesmo tendo IP próprio aquecido).

### #F406 — Como o Mautic funciona

- **O que ensina:**
  - **São dois sistemas.** O front-end (admin, formulários, landing pages, tracking, API, Focus/pop-ups) é leve. O back-end (crons e webhooks de saída) é o pesado. **Logar no Mautic não prova que ele funciona**: ele pode estar navegável e sem disparar e-mail, sem rodar segmento nem campanha. O inverso também acontece. Por isso o diagnóstico é duplo: no front, abrir telas, editar contato e formulário, mandar e-mail de teste; no back, ler o log.
  - **Três entradas de dados:** API (n8n, Hotmart/ListBoss), importação CSV e formulário (o melhor cenário: o próprio lead cadastra). Gravar direto no banco é possível, mas é "atalho perigoso" porque **perde a auditoria**. O Mautic registra quem alterou, quando, o valor antigo e o novo. Caso dele: uma integração do HubSpot sobrescreveu os telefones bons com números velhos e em formato errado, e ele só achou o culpado porque cada integração usava um usuário próprio.
  - **Três motores de processamento:** segmentos (filtrar), campanhas (trabalhar) e gatilhos globais de ponto e ação (por exemplo, ao chegar a X pontos ou ao abrir um e-mail).
  - **Três saídas:** e-mail, SMS e webhook. O webhook é o mais flexível. Um grande cliente da Powertic nunca mandou e-mail pelo Mautic: usava o Mautic só para escolher as pessoas e disparava um ping num URL.
  - **Três modos de deploy.** A escolha depende mais do **uso** (tráfego, requisições) que do número de contatos. Ele tem um Mautic de 10 mil contatos sobrecarregado pelo tráfego do site.
    1. **Tradicional:** uma VPS com cron, HTTP e MySQL juntos; escala vertical (mais CPU e RAM). Atende a maioria e roda bem até 20–50 mil contatos com 8 GB e 4 CPUs. O teto é duplo: o da máquina e o do software (MySQL tem limite de leitura e escrita; o servidor web tem limite de requisições paralelas; com muita CPU, o `top` mostra a máquina ociosa).
    2. **Otimizado:** banco gerenciado (DigitalOcean, RDS, Linode, Azure) mais uma máquina só para crons e outra para admin, tracking e API. "Menos estressado", não mais rápido. Ele tem casos de sucesso até cerca de 200 mil contatos ainda em "modo econômico".
    3. **Escalável:** autoescala (AWS e Azure; ele cita o Fargate, cobrado por segundo). Ao bater uns 80% de CPU, cria outra instância; depois do pico, apaga. É ideal para quem tem pico (dia de live) ou precisa de prazo, por exemplo "200 mil e-mails em 15 minutos" (fintech) ou "500 mil em uma hora". O custo é variável: carga o mês todo sai caro. Dá até para criar a máquina de envio só para o broadcast semanal e depois apagar.
- **Passo a passo / configurações:**
  - Mínimo recomendado: VPS de US$ 10. A de US$ 5 (1 GB) não serve para Mautic, embora sirva para n8n.
  - Monitorar o gráfico de CPU e disco do provedor: **acima de 90% é hora de fazer upgrade**.
  - Um sistema por máquina (Mautic, WordPress e n8n separados). No mesmo servidor, só com Docker e limites de recursos. "Nunca ponha todos os ovos no mesmo cesto."
  - WordPress fica num host próprio para WordPress (ele elogia a Hostinger com LiteSpeed) e Mautic numa VPS. Inverter piora os dois.
- **Pegadinhas e avisos dele:**
  - **Queda de abertura com máquina sobrecarregada:** quando a cron come a CPU, o front não consegue registrar o pixel de abertura nem salvar contatos que chegam pela API. A informação **se perde**, não fica na fila. É um dos problemas que ele mais vê em consultoria.
  - Mautic lento "de tempos em tempos" quase sempre é uma cron rodando.
  - Uma data inválida salva pela API pode impedir que o contato seja aberto ou editado. O n8n ajuda a tratar datas antes de mandar.
  - Rodar comando no terminal com o usuário errado altera permissões e derruba o front.
- **Comparação com ActiveCampaign:** não faz. (inferência) No ActiveCampaign o "back-end" é invisível e gerenciado; no Mautic, a infraestrutura e as crons são responsabilidade sua, e isso explica boa parte da diferença de preço.

### #F407 — Conhecendo as crons do Mautic

- **O que ensina:**
  - **Cron é um despertador**: de N em N minutos, roda uma tarefa. Toda instalação vem com cron configurada; o problema costuma ser o **intervalo**.
  - **A mesma cron não roda duas vezes em paralelo** (há um bloqueio interno). Se a cron de segmentos demora 10 minutos, agendar de 5 em 5 não adianta. Crons **diferentes** rodam juntas, e é aí que a máquina pequena sobrecarrega.
  - **Como calibrar:** rodar o comando à mão com cronômetro e usar o tempo medido como intervalo (segmentos levam 8 minutos, então rodar de 8 em 8). A Powertic tem um robô que mede e ajusta sozinho.
  - **O processamento é sequencial, do item mais antigo para o mais novo.** O e-mail ou campanha criado agora é o último a rodar, e o tempo de espera cresce com tudo que está ativo. A lógica deles é que o e-mail de boas-vindas, criado antes, tem prioridade.
  - **Erro no meio para tudo** (atomicidade): se a campanha 5 de 10 dá erro, da 6 em diante nada roda. Sintoma típico: "o segmento de ontem encheu, o de hoje não".
  - **Ordem recomendada** (padrão da Powertic e do Docker oficial, "não é regra"): 1) segmentos; 2) rebuild de campanhas (quem entra e quem sai); 3) trigger de campanhas (executa os eventos); 4) envio de broadcasts (que também depende do segmento); 5) fila de e-mail. O tempo real de uma campanha é **segmento + rebuild + trigger**: com 10 minutos cada, são 30 minutos até a ação.
  - **Crons em desuso:** caixa monitorada (detectar respostas não é confiável porque não há padrão para resposta e o Gmail reescreve cabeçalhos; ele não usa) e download do banco MaxMind (atualiza só a cada ~7 dias e erra em IP móvel; ver #F409). A **limpeza do banco** (maintenance) é útil, mas em Mautic grande pode "pisar no banco"; avaliar antes de pôr na cron.
  - **Formulário autônomo x de campanha:** a ação "enviar e-mail" de um formulário autônomo sai **na hora**, sem fila. Pelo formulário de campanha, o contato entra direto na campanha (pula o rebuild), mas espera o trigger. Padrão dele: o "obrigado" ou e-book vai pela ação do formulário e o resto vai por tag, segmento e campanha.
  - **Segmento sem filtro não é processado pela cron.** Para listas praticamente estáticas (compradores de um evento), é melhor adicionar o contato direto (por ação de formulário, campanha ou API) do que usar filtro. Em Mautic grande isso é "praticamente obrigatório", com o segmento dinâmico só onde for preciso.
- **Passo a passo / configurações** (o curso descreve; não é para executar daqui):

  ```bash
  # Rodar sempre como o dono dos arquivos (no Docker oficial: www-data),
  # dentro da pasta do Mautic (no Docker: /var/www/html)
  sudo -u www-data php bin/console mautic:segments:update      # aceita abreviação: m:s:u
  sudo -u www-data php bin/console mautic:campaigns:rebuild
  sudo -u www-data php bin/console mautic:campaigns:trigger    # ele usa a abreviação m:c:t
  sudo -u www-data php bin/console mautic:broadcasts:send
  sudo -u www-data php bin/console mautic:emails:send          # processa a fila (spool)
  # Qualquer comando + -h mostra os parâmetros (a parte "não documentada")
  ```

  Parâmetros que ele mostrou (nomes longos completados por mim a partir do Mautic 4, conferir com `-h`):
  - **segments:update:** `-b` / tamanho do lote (padrão 300; ele já usou 1.000–2.000 em máquina forte, com CPU a 100% mas mais rápido); `-m` / máximo de contatos por segmento (ex.: 50); `-i <id>` roda um segmento só, o que permite um segmento crítico de 1 em 1 minuto e os outros de 10 em 10.
  - **campaigns:trigger:** `-i <id>` roda uma campanha só (dá para dedicar uma máquina a uma campanha gigante); `--min-contact-id` e `--max-contact-id` processam uma faixa da base (aquecimento de IP); `--max-threads` e `--thread-id` dividem a mesma campanha em N processos paralelos, cada um com uma fatia de contatos, na mesma máquina ou em máquinas separadas; `--kickoff-only` roda só o primeiro evento da campanha, é leve e a Powertic roda **de 1 em 1 minuto** para o primeiro e-mail sair rápido.
  - **broadcasts:send:** não tem threads, mas tem a faixa de IDs (aquecer a base por fatias: semana 1 do ID 1 ao 10 mil, semana 2 do 10.001 ao 20 mil) e limite e lote por execução. Ele cita um padrão de 30 por lote, que costuma travar no envio imediato; reduzir para 1 resolve (transcrição incerta sobre qual parâmetro e qual comando).
- **Pegadinhas e avisos dele:**
  - **Desative (toggle vermelho) campanha, segmento e e-mail que não usa mais.** "Expirado" ou "agendamento passado" ainda entra no processamento. A campanha de Páscoa e a de Natal continuam gastando tempo. É a primeira coisa a fazer quando reclamam de atraso ("se disparou, não tem erro; se demorou, tem coisa velha rodando").
  - **Auditoria mensal manual:** rodar os comandos à mão uma vez por mês e ver qual segmento trava (o contador para) ou fica vermelho. Anotar e refazer o segmento problemático.
  - **Ao contratar quem instale, peça duas coisas:** o usuário dono dos arquivos e o caminho da instalação. Sem isso não dá para rodar comando sem quebrar o cache.
  - Fora do Docker, cada instalador segue um padrão (Bitnami, Amazon Marketplace etc.) e o PHP pode estar configurado para esconder erros no log. Docker é um padrão universal. O Mautic precisa de técnico mesmo com Docker.
  - Threads: o PHP não é multi-thread; uma "thread" aqui é um processo com uma fatia distinta da base. **Dois processos sem divisão de fatia mandam e-mail duplicado.**
  - Uma cron do Mautic pode ser disparada pelo n8n via SSH, em vez da crontab do servidor.
  - O consultor não precisa saber executar; precisa saber que existe ("abre a porta, não necessariamente atravessa"). Ele não monta campanha nem copy para clientes, para não concorrer com as agências parceiras.
- **Comparação com ActiveCampaign:** não faz. (inferência) No ActiveCampaign não existe o atraso de segmento + rebuild + trigger; no Mautic, a latência de uma automação depende das crons e precisa ser desenhada (kickoff, ação de formulário).

### #F408 — Configurações do Mautic, parte 1 (menu da engrenagem)

- **O que ensina e passo a passo:**
  - **Temas:** são um zip com modelos de e-mail, formulário e landing page. "Legacy" (Twig) funciona até o Mautic 4; **o Mautic 5 abandona o legacy** e o padrão passa a ser o Grapes. O mercado de temas é fraco porque todo mundo usa Elementor e editores externos.
  - **Credenciais de API (OAuth2):** é onde ficam as chaves usadas por n8n, Make, Zapier e ListBoss. Trate como senha: nunca poste em grupo. Troque semestralmente, com tarefa na agenda.
  - **Categorias:** podem ser globais (aparecem em e-mail, segmento e campanha) ou por módulo. É uma boa prática organizar por iniciativa (webinar, onboarding, newsletter, curso), e isso vira filtro de relatório (por exemplo, no Metabase, abertura por categoria).
  - **Informações do sistema:** versão do PHP (o Mautic 4 é o último em 7.4; o 5 será PHP 8), memória do PHP (o exemplo dele usa **512 MB**, contra 30–40 MB de um WordPress), recomendações (alertas em vermelho são para corrigir), **permissões** (tudo tem que estar "gravável": cache, logs, mídia, config) e **log** visível no painel (só o de hoje; no disco ficam 7 dias). Os níveis são warning (seguiu), error (parou aquela execução) e fatal/critical (precisa corrigir). Exemplo de fatal: memória esgotada, que se resolve subindo o limite do PHP. Plugins como HubSpot e geolocalização escrevem warning o tempo todo, e isso é normal.
  - **Banco:** MySQL "puro" (Oracle, sem otimização), MariaDB (o padrão das distribuições, 99% dos casos) e Percona (o que ele usa, já otimizado). Para uso geral, qualquer um serve; acima de cerca de 100 mil contatos, faz diferença. Para ver a versão: `mysql -V` no servidor.
  - **Usuários:** um por pessoa e **um por integração** (por exemplo, "n8n" e "n8n-HubSpot"), porque a auditoria mostra quem mexeu. Nunca passe a sua senha; crie um login para o consultor.
  - **Funções (permissões):** o padrão é que todos sejam admin. Crie funções por módulo (ver próprios ou de outros, editar, excluir, criar). O essencial é **ninguém além de você gerenciar usuários**, para não apagarem você e você perder o acesso. Exemplos: copywriter só vê e-mails; vendedor só vê os próprios contatos (por proprietário); quem configurou plugins com token próprio pode bloquear "gerenciar plugins". Também é argumento de LGPD.
  - **Webhooks globais:** eventos como contato identificado, e-mail aberto e formulário enviado mandam todos os dados para um URL (n8n). O uso nº 1 dele é "contato identificado → validar o e-mail num serviço externo → devolver e marcar bounce se for inválido", porque dispara venha o contato de onde vier (API, formulário, importação ou manual). O nº 2 é o envio de formulário, que traz dados que o Mautic nem salva (página, data e hora).
  - **Marketplace:** é beta e depende de instalar o Mautic via Composer. É a aposta do Mautic 5 (plugins "como no WordPress", talvez até módulos do próprio núcleo). Não recomendado ainda.
  - **Campos personalizados:** terão aula própria de modelagem.
  - **Plugins:** os de rede social (Twitter, Facebook) estão defasados porque as plataformas não aprovam mais os apps. Custom Objects (Acquia), Grapes e Tag Manager são plugins. Custom Objects exige Mautic **≥ 4.3**. Instalar plugin é técnico (subir arquivos, limpar o cache, rodar comando); terá aula própria.
- **Pegadinhas e avisos dele:** mexer na permissão de usuários é o erro mais caro; log com "conexão perdida com o banco" é problema real, warning de plugin não é.
- **Comparação com ActiveCampaign / HubSpot:** a pergunta foi plugin nativo do HubSpot x n8n. Resposta: o **plugin só sincroniza contatos** (espelho de nome e e-mail); o **n8n manipula a API toda** (negócios, tickets, etapas). Se precisa só do espelho, use o plugin. Fluxo dele: formulário → Mautic → n8n → HubSpot cria negócio → compra (API) avança o negócio. O retorno CRM → Mautic, em geral, **só no fim do funil**: "ganhou" vira tag ou segmento "cliente" para o marketing parar de vender. As etapas intermediárias do CRM ficam no CRM.

### #F409 e #F410 — Configurações do Mautic, parte 2 (tela "Configurações")

Mesmo título, conteúdo contínuo: #F409 vai de "URL do site" até a explicação da nova tentativa de ações de campanha; #F410 retoma essa explicação e segue até o descadastro. Há só umas três frases repetidas na emenda.

- **O que ensina e passo a passo, na ordem da tela:**
  - **URL do site:** tem que ser **exatamente** o endereço que aparece no navegador (sem barra no fim e sem `index.php`, a não ser que o servidor exija). Todos os links de tracking, formulário e clique partem dela. Errada, gera abertura não registrada e link que leva a lugar nenhum. Já foi consultoria inteira só por isso.
  - **Caminhos de log, cache e imagens:** no Docker já vêm certos; fora dele, confira com quem instalou. Log sempre vazio pode significar que ele não consegue escrever.
  - **Página raiz e página 404:** em geral ficam em branco.
  - **Paginação:** quantos itens por página (o padrão é 30). Ajuste ao gosto do usuário.
  - **Fuso horário:** o banco grava em **UTC**; a tela converte (São Paulo = UTC−3). O Brasil tem quatro fusos. Fuso errado faz o e-mail "das 10h" sair em outra hora.
  - **Idioma:** a tradução pt-BR é incompleta (ele é o gerente da tradução e prefere o painel em inglês).
  - **Tempo de cache dos dados (minutos):** os **gráficos e contagens são o maior vilão de desempenho**. O padrão dele é 10; em máquina de 1–2 GB, use 30–60. Teste isso antes de pagar upgrade.
  - **Intervalo padrão do filtro de data:** o padrão é um mês; uma ou duas semanas aliviam a consulta.
  - **Formato de data:** é parâmetro do PHP. **Não mexa**, porque quebra as datas do Mautic todo.
  - **CORS (domínios restritos):** só aceita tracking vindo dos seus domínios (contra quem copia o seu script). Ele prefere bloquear antes, no **Cloudflare** ("trancar o portão em vez de pegar o ladrão dentro de casa"), porque no Mautic a requisição ainda consome recurso. Mesma lógica para captcha e reCAPTCHA contra bot de formulário. Sem Cloudflare, use o CORS do Mautic.
  - **Proxies confiáveis:** obrigatório quando há um proxy na frente (Docker com Nginx ou Traefik). Sem isso, o login cai em loop infinito de redirecionamento. Se o seu Mautic loga normalmente, não mexa; ele guarda backup do arquivo de config porque clientes apagam esse campo.
  - **Geolocalização por IP:** ele recomendava o IPStack (tempo real, preciso), mas descobriu ao vivo que o **plano grátis caiu para 100 consultas/mês** (o pago fica em torno de US$ 10). Concluiu: voltar ao **MaxMind GeoLite2**, que é grátis, exige cadastro e chave de licença, mas atualiza com atraso de ~1 semana. A localização vem de quem é o dono do IP (o provedor), então erra em cidade vizinha e em rede móvel. Só configure se usar o dado.
  - **Lista de bots ignorados:** é mantida pelo Mautic (Baidu etc.). Aqui faz sentido deixar no Mautic, porque a lista é grande.
  - **IPs não rastreados:** registra a visita, mas não grava o IP (ele usou uma vez, para um banco que não queria monitorar a própria rede). Para bloquear de verdade, use o Cloudflare.
  - **Tema padrão e extensões permitidas no tema:** é uma trava de segurança; um `.sh` é recusado. Para vídeo no tema, adicione `mp4`/`mov`.
  - **API:**
    1. "API habilitada = Sim", senão nada conecta.
    2. **Basic Auth** usa usuário e senha do painel, nunca expira e, se vazar, dá login no painel. **OAuth2** usa tokens revogáveis e é o mais seguro.
    3. **A pegadinha nº 1 de API:** o token de acesso OAuth expira em **14 dias** por padrão ("configurei a API, funcionou duas semanas e parou"). Ele sobe os campos de validade do access token e do refresh token para um valor enorme (ele digita vários 9).
    4. O novo prazo **só vale para credenciais criadas depois**, então gere a chave de novo.
    5. A boa prática é desligar o Basic Auth e usar só OAuth. Ele mesmo admite que usa Basic.
  - **Ativos:** ele usa "remoto" (redireciona para outro URL). O link do ativo fica fixo e o destino muda: o mesmo link do Telegram levou cada dia para uma sala diferente do Zoom e depois vai para a gravação. Também há extensões permitidas e **tamanho máximo de upload** (o exemplo usa 6 MB). Prefira hospedar fora ou compactar; dez pessoas baixando vídeo do seu Mautic derrubam o servidor.
  - **Campanha, "esperar antes de repetir uma ação que falhou":** quando um e-mail, webhook ou mudança de estágio falha (crédito do SendGrid acabou, token do HubSpot trocado, limite de leads do Pipedrive estourado, banco em backup), o Mautic tenta de novo após o intervalo. O risco: 10 mil contatos retentando de hora em hora durante semanas deixam o Mautic lento. **Ele usa "nunca"**: falhou, segue o jogo, e nada urgente vai pelo Mautic (o link urgente vai pelo Telegram, porque provedores seguram e-mail por horas). Quem quer entregar "a qualquer custo" põe uma hora ou um dia. Vale só para ações de campanha (não para broadcast) e respeita o prazo da campanha. Os erros aparecem no **sininho de notificações** (e às vezes no log); olhe ao logar.
  - **Estatísticas resumidas e filtro de data na campanha** (Mautic 4): no Mautic grande, desligue os gráficos de campanha ao vivo para que use o cache em vez de recontar a cada abertura.
  - **E-mail, remetente:** nome, endereço, "responder para" (por exemplo, sai como o especialista e a resposta vai para o suporte ou o assessor) e caminho de bounce (pouco usado hoje; em geral fica em branco).
  - **Transporte: SMTP x API.** SES, SendGrid, Elastic Email, SparkPost, Mailjet, Mandrill e Momentum têm opção por API.
    - **API é mais rápida** porque manda em lote (ele cita algo como 25–35 por chamada; o SES começa com limite de 14 e-mails/s), enquanto o SMTP abre uma conexão por vez.
    - **API não sofre bloqueio de porta.** A DigitalOcean bloqueia SMTP de entrada, e ele viu a Vultr bloquear a saída. Com SMTP, o provedor da VPS pode cortar a porta.
    - Com API dá para rodar vários processos de envio em paralelo.
    - Abaixo de cerca de 50 mil contatos, SMTP funciona bem (ele manda 10 mil em 3–4 minutos); só vale migrar se estiver lento ou bloqueado.
    - SES por API exige um usuário IAM com permissão; é mais trabalhoso.
    - Ele prefere SendGrid, Elastic Email ou SparkPost a SES para quem não é técnico, porque o SES não tem painel de bounce.
    - "Enviar e-mail de teste": a frase fixa "aplique alterações..." é normal; erro aparece em vermelho no topo.
  - **Fila x envio imediato:** **use fila.**
    - O imediato roda tudo em memória: dá erro de memória, não retenta e, se o servidor cair, você não sabe o que saiu.
    - A fila grava um arquivo por e-mail na pasta *spool* e outra cron envia. Retenta, sobrevive a queda e dá para auditar (pasta cheia significa não enviado).
    - A Powertic deixa 2 GB de memória no PHP por causa de cliente que insiste no imediato.
    - **Limite de mensagens por execução da fila:** em branco envia tudo. Um número pequeno faz o "conta-gotas" para aquecimento de IP ou troca de provedor (ex.: 20 por rodada × cron de 10 minutos), ou para espalhar a carga do site. Combine com a cron só em horário comercial. Depois de uma ou duas semanas, volte para branco.
    - **Tempo para nova tentativa** (ex.: 900 s) **e tempo máximo na fila** (ex.: 1.800 s, depois apaga): ele deixa o padrão. Seria útil para promoção com hora marcada.
  - **Regra de frequência (global, vale para tudo):** máximo de e-mails por contato por dia, semana ou mês. Excedeu, e o e-mail fica agendado para o dia seguinte, no mesmo horário. É uma armadilha quando vários times mandam: **o Mautic não sabe o que é urgente**. Ele zera e limpa o campo; a ideia é ser um alarme que nunca deve tocar.
  - **Rastreamento:**
    - O link "ver na web": se alguém precisa dele, o e-mail quebrou. Exemplo: texto forçado em preto, que fica invisível no dark mode; o certo é não definir cor.
    - **"Anexar código de rastreamento"**: o pixel de abertura pode ser desligado para cliente que, por contrato ou lei, não pode medir abertura (um banco do Nordeste só mede clique).
    - **Também dá para desligar o rastreio de URLs.** Na Europa, por GDPR, há quem não rastreie nada.
    - **Imagens embutidas em base64: marque "não"**, porque prejudica entrega e reclamação de spam e desrespeita quem bloqueia imagens.
  - **Descadastro e preferências:** a página pode deixar a pessoa escolher segmentos e frequência. Cuidado: **ela mostra o nome real dos segmentos** (um segmento chamado "clientes mala" aparece para o contato). Ele prefere o descadastro total: quem clicou em cancelar não quer mais, e sai mais barato e melhora a taxa. O Mautic não tem, por princípio, "encaminhe a um amigo" (seria opt-in em nome de terceiro).
- **Pegadinhas e avisos dele:**
  - Troca de e-mail pelo próprio contato não é nativa. Ideias discutidas: uma página com formulário Mautic em modo automático, tracking na página e "autofill" nos campos. O cookie identifica o contato, mas **ninguém testou se o campo e-mail sobrescreve sem duplicar** (ver seção 4).
  - **Campanha de atualização ou reengajamento** periódica para contatos com mais de um ano: "quer continuar recebendo? escolha assuntos; ou cancele". O objetivo é que o desinteressado saia antes de um lançamento com um ou dois e-mails por dia, em que ele marcaria spam.
  - E-mail corporativo muda com a troca de emprego e vira bounce; Gmail e Hotmail abandonados demoram a dar bounce.
  - Caso de aluno: o formulário pré-preenchido pelo cookie, com "componente dinâmico" chamando pelo nome ("é só clicar no botão verde"), elevou a conversão de um convite de webinar numa base de cerca de 13 mil.
- **Comparação com ActiveCampaign:** só de passagem, no bloqueio de bots do Gmail: "no ActiveCampaign, para quem eu ligo pedindo isso?". No Mautic, alguém da comunidade pode criar a solução. (inferência) Fila, frequência global, validade de token e transporte por API, que no ActiveCampaign são gerenciados e invisíveis, no Mautic são decisões suas.

## 3. Ideias-chave

- **Painel abrindo não é Mautic funcionando.** Sempre diagnostique as duas camadas: telas no front, log e crons no back. Máquina acima de 90% de CPU perde aberturas e contatos da API em silêncio.
- **O atraso de uma automação é segmento + rebuild + trigger.** Desenhe a primeira ação crítica pela ação do formulário ou com `--kickoff-only` de 1 em 1 minuto, nunca esperando três crons.
- **Desative o que acabou.** Campanha, segmento e e-mail velhos ainda são processados, em ordem do mais antigo, e um erro no meio para tudo o que vem depois. Faça uma auditoria mensal rodando os comandos à mão.
- **Configure no dia 1:** URL do site exata, fuso, fila (nunca imediato), cache de gráficos de 10–60 minutos, token OAuth com validade longa (o padrão de 14 dias derruba integrações) e proxies confiáveis se houver proxy.
- **Um usuário por pessoa e por integração; só você gerencia usuários.** A auditoria do Mautic só ajuda se cada fonte tiver nome.
- **Clique vale mais que abertura.** O Gmail e a Apple inflam aberturas. Todo e-mail pede uma ação, e quem nunca abre sai da base (ou vai para o segmento de desengajados).
- **Escale pelo uso, não pelo número de contatos:** tradicional, depois otimizado (banco gerenciado e crons separadas), depois escalável (autoscale, threads por fatia de ID). Aqueça IP e base com faixa de IDs e limite de fila.
- **O Mautic é peça de um stack:** não é bot, CRM nem SMTP. Webhook ou n8n para o CRM (só "ganhou" volta ao Mautic), SMTP por API trocável, editor de e-mail externo.

## 4. Duvidoso / datado

- **Preços (2022):** ActiveCampaign R$ 739 (5 mil contatos, anual) e R$ 1.179/1.474 (10 mil); SendGrid US$ 14,95 para 45 mil envios/mês, com plano grátis de 100/dia; SES US$ 1 por 10 mil; Mautic da Powertic cerca de R$ 120. Todos precisam ser cotados de novo.
- **IPStack:** o plano grátis era de 10 mil/mês e virou 100/mês. O próprio professor mudou a recomendação ao vivo para MaxMind GeoLite2. Confira o estado atual dos dois.
- **Versões:** Mautic 4.4 recém-lançado; Mautic 5 prometido com PHP 8, fim dos temas legacy e marketplace via Composer ("fevereiro"). Hoje o Mautic 5 já saiu; confira se o que ele diz de temas, marketplace e Grapes se confirmou.
- **Nomes exatos de flags:** ele mostrou `-b`, `-m` e `-i` em segmentos e `-i`, faixa de IDs, threads e `--kickoff-only` no trigger, mas a transcrição não deixa claro o padrão de 30 por lote nem a qual comando ele pertence. Confira com `php bin/console <comando> -h` na versão instalada.
- **Ordem das crons:** é "padrão da casa", não documentação oficial.
- **Troca do próprio e-mail via formulário com cookie:** **não testado**. A dúvida em aberto é se o campo e-mail (identificador único) sobrescreve ou duplica o contato.
- **Opiniões dele, não fatos:** SendGrid como "o melhor de longe"; Gmail com o mesmo user agent para robô e usuário; "Brasil entre os maiores usuários do Mautic" (citado junto com a Índia, sem fonte).
- **Atitude sobre LGPD:** em duas aulas ele brinca que no Brasil "se o juiz não viu, não foi pênalti" a respeito de rastreio e consentimento. É fala informal; **não é orientação**. Para clientes regulados (banco, cobrança), as opções de desligar pixel e rastreio de URL são o caminho correto.
- Promessas do curso (instalador próprio do Mautic com Docker, aulas de plugin e upgrade, manual de crons em e-book, modelo de contrato para agências) ficam para conferir nas aulas seguintes.
