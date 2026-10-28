---
tipo: nota-de-curso
curso: Formação Promova Web (Luiz Eduardo)
faixa: "#F411 a #F416"
atualizado: 2026-10-28
---
# Notas 14: Mautic 2, contatos, campos e segmentos (aulas #F411 a #F416)
Volta para o [[cursos/formacao-promova-web/CURSO|curso]].

> Continua a [[cursos/formacao-promova-web/notas/10-mautic-automacao-de-marketing|Notas 10]], que só tinha passado por cima destas aulas. Desta vez li as seis transcrições inteiras. Na transcrição, "Maltic", "Malte", "Mouse" e "Mount" querem dizer Mautic, "N2N" e "N20" querem dizer n8n, "Chrome" e "Crom" querem dizer cron. "PowerTic" é a hospedagem de Mautic e n8n do professor. Aulas ao vivo de 2022, no Mautic 4 (com comparações com o 2 e o 3). Nomes de alunos e domínios pessoais foram trocados por papéis genéricos.

## 1. Resumo da faixa

- **#F411:** fecha a tela de Configurações. Vê o bloqueio de domínios gratuitos em formulário, as colunas da lista de contatos, o operador E/OU dos identificadores únicos, a importação em segundo plano, o alerta de segmento parado, a empresa (ABM), as notificações, os scripts de landing page, o rastreamento (IP, cookie, URL), o SSO e a fila de webhooks.
- **#F412:** traz a filosofia do contato. No Mautic o contato é global e não pertence a lista. Daí vem a regra de usar um Mautic por cliente ou produto. Explica para que serve um campo personalizado (guardar atributo para segmentar e personalizar a copy) e passa por cima dos tipos de campo.
- **#F413:** detalha cada tipo de campo e cada opção da tela (pseudônimo, grupo, valor padrão, nulo, publicar, obrigatório, visibilidade, disponível em segmento, atualizável publicamente, identificador único) e mostra como desduplicar.
- **#F414:** é a operação do dia a dia: importação de CSV, histórico, anônimos e o comando de limpeza, ações por linha e em lote, e o perfil do contato (linha do tempo, notas, integrações, auditoria).
- **#F415:** apresenta o segmento (estático e dinâmico) e todos os operadores de texto, com o E/OU.
- **#F416:** cobre segmento por número, pelos contadores de comportamento, por data fixa e relativa, por lista/seleção e tag, o "membro de segmento" (que ele manda evitar) e a exclusão de quem não pode receber e-mail.

## 2. Aula a aula

### #F411 — Configurações do Mautic (parte 3)

- **O que ensina:** as opções de configuração que sobraram depois de e-mail. Quase tudo é igual do Mautic 2 ao 4, e ele aponta o que mudou no 3 e no 4.
- **Passo a passo / configurações:**
  - **Bloquear domínios de e-mail no formulário** (entrou no Mautic 3; nome exato da opção: transcrição incerta). Barra cadastros com gmail.com, hotmail.com, live.com e parecidos. Só faz sentido em público estritamente corporativo (B2B) ou quando um serviço de enriquecimento precisa de domínio de empresa. Ele cita um serviço de enriquecimento de dados pago, cujo nome saiu mal transcrito, que devolve dados da empresa a partir do domínio. Na base dele mais de 90% é Gmail, então não bloqueia. Se for usar, teste antes e meça se a taxa de leads cai.
  - **Colunas da lista de contatos** (Mautic 3 em diante): arraste e solte para pôr ou tirar campos da tabela (ex.: celular depois do e-mail, estágio, campo próprio). Assim a lista vira um "micro-CRM" sem precisar abrir o contato.
  - **Operador dos identificadores únicos (E/OU)** (novo no Mautic 4, em contato e em empresa). Com mais de um campo-chave (ex.: e-mail e telefone, ou CPF):
    - **E:** toda importação ou chamada de API tem que trazer todos os campos-chave. Se faltar um, o Mautic cria contato novo e duplica.
    - **OU:** basta um campo-chave bater para achar o contato. É o que ele recomenda sempre que houver mais de uma chave.
  - **Importar automaticamente em segundo plano** quando o CSV tem mais colunas que o limite definido. Ele cita "5" e depois "3" (transcrição incerta). Segundo plano roda pelo cron, com mais memória e CPU e sem timeout. Em primeiro plano (navegador) é sempre lento.
  - **Alerta de segmento não reconstruído** (novo no Mautic 4): depois de X horas sem rodar, aparece uma exclamação vermelha no segmento. Serve para diagnosticar cron parado. Recomenda **1 hora**. Com muitos segmentos (ele tem 113 num Mautic), use 2 horas ou mais. Campanhas e broadcasts dependem de segmento: se o segmento parou, parou tudo.
  - **Empresa (ABM, marketing por contas):** pontua e segmenta a empresa, não a pessoa. Assim o histórico não se perde quando o funcionário sai (venda longa, governo, equipamento hospitalar, curso corporativo). Também tem E/OU nos campos-chave da empresa. O OU é mais flexível.
  - **Notificações** (novo no 4): o sininho avisa o autor quando uma campanha ou um webhook falha. Por e-mail ainda não manda. Ele mantém uma checklist diária de verificação, de 9h às 10h.
  - **Landing page:** scripts globais (Clarity, Analytics, Tag Manager) vão aqui nas configurações, nunca dentro da página. O Mautic remove o script da página e pode quebrar o editor GrapesJS. O tracking do Mautic já vem embutido nas LPs do próprio Mautic. Opção "mostrar categoria na URL". Ele prefere LP externa (Elementor/WordPress) para tirar tráfego do Mautic e ter mais design.
  - **Rastreamento:**
    - "identificar visitante pelo IP": o Mautic usa cookie primeiro e IP só sem cookie.
    - "identificar pela URL de rastreamento dos canais" (clique em e-mail cria ou renova o cookie).
    - "anonimizar IP": usa o IP para geolocalizar e descarta.
    - "não registrar 404 de anônimos" (novo no 4).
    - Desligar IP e URL deixa o tracking dependente só do formulário: fica mais conforme à LGPD/GDPR, mas o rastreamento cai muito.
    - Campos de Facebook Pixel e Google Analytics: não use se já usa Tag Manager, para não duplicar.
  - **Relatórios:** aspas na exportação CSV. **SMS:** fica para a aula do plugin. **SAML/SSO:** suportado, uso corporativo.
  - **Webhooks globais:** "processar eventos imediatamente" deixa o Mautic lento, porque o formulário só redireciona depois que o webhook termina. Mantenha o padrão: fila pelo cron, ordem cronológica (o primeiro que entra sai primeiro). A ordem reversa deixa o primeiro por último. Webhook de campanha sai na hora e não usa essa fila.
  - **Social (Twitter):** identifica pelo @ ou pelo e-mail. Na prática não funciona, porque a rede não libera o app.
- **Pegadinhas e avisos dele:**
  - Criar uma segunda chave já é "meleca". Se for inevitável, use Mautic 4 com OU.
  - Desduplicar 10 mil contatos depois é um inferno: qual apagar, o antigo com histórico ou o novo?
  - Importe só os campos que vai usar hoje. O resto fica num data lake e volta quando precisar.
  - O erro de CSRF token em contadores AJAX depois de relogar não é bug: aperte F5.
- **Comparação com ActiveCampaign:** ele diz que boa parte de quem chega na PowerTic vem do ActiveCampaign, porque "o modo como a maquininha funciona é bem parecido", só o visual muda. Um aluno compara o E/OU dos filtros com o do Active.

### #F412 — Visão geral da gestão de contatos

- **O que ensina:**
  - **O contato é independente da lista.** No MailChimp e no MailerLite o contato mora dentro da lista e precisa ser atualizado em cada uma. No Mautic o segmento só filtra e relaciona. O contato pertence à conta (à instalação).
  - Consequência: **um Mautic por cliente** e, dentro da mesma empresa, **um Mautic por produto ou público que não se cruza** (sabonete e shampoo, caminhão e carro, um por infoprodutor ou até por lançamento grande). Três motivos:
    - o descadastro (unsubscribe/DNC) é **global**: quem sai de um cliente sai de todos;
    - o risco de mandar e-mail do cliente A para o B;
    - desempenho: dois Mautic de 50 mil rodam melhor que um de 100 mil, inclusive no backup.
  - Persona diferente **não** justifica dividir. Só divida quando o público de um nunca compra o outro.
  - Quem estiver nos dois públicos entra nas duas instâncias pela integração (n8n), com SMTP e domínio diferentes em cada uma.
- **Passo a passo / configurações:**
  - Prefira cada instância numa máquina separada, para uma não derrubar a outra.
  - Na lista de e-mails, o selo com o percentual mostra enviados, lidos e a taxa (ex.: 27%) e avisa os "pendentes" que entraram no segmento depois do envio.
  - **Tipos de campo** (visão geral; detalhe em #F413):
    - data / data e hora: o Mautic segmenta os dois igual, então ele **salva sempre como data**;
    - número: permite maior, menor e intervalo. Salvar número como texto mata a segmentação;
    - booleano (sim/não, 0/1);
    - seleção e seleção múltipla;
    - texto (até 255 caracteres) e área de texto (sem limite prático);
    - fuso horário, hora, país, local e região: quase nunca usados. O Mautic já controla o fuso sozinho.
- **Pegadinhas e avisos dele:**
  - Pergunte faixa, não número exato (idade "de 20 a 30").
  - Não peça o que não vai usar, mas colete tudo o que vai usar.
  - **Atributo vai em campo, comportamento vai em tag.** Gostar de camisa preta é campo; visitou a seção de esporte fino é tag ou filtro de URL visitada.
  - A informação guardada vira copy por segmento: grau do problema, carrinho abandonado há 1 ou 3 dias, aniversário de cliente, gasto atual com ferramenta concorrente.
- **Comparação com ActiveCampaign (inferência):** no AC também existe contato único com várias listas, mas o descadastro pode ser por lista. No Mautic o descadastro é global por instância, e é por isso que ele separa instâncias.
- O resto da aula é conversa (livros de marketing, Clarity, pop-up, "building in public") e não entra aqui.

### #F413 — Tudo sobre campos personalizados

- **O que ensina:** "muito Mautic dá certo ou errado por causa do tipo de dado escolhido". Configurações > Campos personalizados > Novo.
- **Passo a passo / configurações:**
  - **Data e data e hora:** grave sempre no formato **AAAA-MM-DD** (hora no formato único). Converta no n8n antes de mandar pela API. Com o formato brasileiro (dd/mm/aaaa) o Mautic aceita, mas o banco grava `0000-00-00`. Depois disso o contato não abre (aparece o robô roxo de erro), não atualiza e trava processos. O conserto é manual: abrir o banco e pôr os registros como NULL. Primeiro sintoma de contato que não abre: revise os campos de data.
  - **Número:**
    - precisão 0 é inteiro; dinheiro usa 2 casas; aceita até 8;
    - arredondamento: para cima, para baixo, metade para cima ou para baixo (com precisão 0, 1,7 vira 2 e 1,3 vira 1).
  - **Seleção:**
    - cada opção tem *legenda* (o que aparece, com acento e espaço) e *valor* (o que vai para o banco: sem acento, sem espaço, sem ponto; traço é aceito). Ex.: legenda "Já sei", valor `ja-sei`;
    - pela API, um valor fora da lista é **rejeitado com erro**, o que protege o banco;
    - aceita valor padrão;
    - a lista de opções aparece pronta no filtro de segmento.
  - **Seleção múltipla:** igual, mas aceita várias opções (ex.: "interesse: Mautic e n8n"). É o tipo preferido dele.
  - **Telefone:** guarda como texto, mas valida no formulário depois do envio. Ele prefere campo texto com máscara no formulário (melhor usabilidade).
  - **Texto:** até 255 caracteres. Passou disso, o formulário dá erro.
  - **Área de texto:** sem limite prático e pode **permitir HTML** (Mautic 3 e 4). Truque: guardar no contato um bloco HTML pronto (ex.: um CTA personalizado) e injetá-lo no e-mail pelo token do campo.
  - **Pseudônimo (alias):** nome físico da coluna. Salvar o campo roda um `ALTER TABLE` na tabela de leads. Só letras minúsculas, números e underline (evite número). Em branco, o Mautic gera a partir do nome (minúsculo, espaço vira `_`).
  - **Grupo:** em qual aba do contato o campo aparece (Principal, Social, Pessoal, Profissional). É só layout: a integração recebe tudo junto. Não dá para criar grupo novo.
  - **Valor padrão e nulo:** nulo não é "não". Nulo é "não sei, não respondeu". Num booleano "possui Mautic?" há três estados: sim, não, vazio. Para pesquisar a base, mire nos vazios. Para incluir os vazios num segmento de "não", faça isso de propósito.
  - **Publicado:** despublicar esconde da interface sem apagar o dado. É o jeito certo de sumir com fax, redes sociais e afins.
  - **Obrigatório:** vale para toda gravação do contato (API, importação, edição), não só no formulário. Ex.: marcar nome como obrigatório num domingo faz o n8n falhar na segunda ao tentar gravar só o telefone. Contatos sem nome passam a não salvar, e campanhas podem travar. Exija o campo no formulário, não no campo.
  - **Visível em formulários / visível em formulário simples:** o formulário simples é o "Adicionar rapidamente" da lista de contatos (ex.: recepção de academia). Campo alimentado só por API deve ficar invisível em formulários, para ninguém pôr num formulário por engano.
  - **Disponível em segmentos:** esconda do filtro os campos internos. Com 80 campos, isso ajuda muito.
  - **Atualizável publicamente:** o pixel ou tracking pode criar ou atualizar o contato. Marque no e-mail para o app logado mandar o e-mail pelo tracking e o Mautic criar o contato sem API, economizando requisição. Também atualiza outros campos marcados (área de membros, e-commerce). O detalhe fica para o módulo de tracking avançado.
  - **Identificador único:** "o grande vilão". O padrão é só o e-mail, e basta. Com e-mail e telefone em modo E, gravar só o e-mail ou só o telefone gera **três "Luiz"** (completo, só telefone, só e-mail).
- **Pegadinhas e avisos dele:**
  - **Nunca apague campo nativo** (ex.: fax). O código do Mautic conta com ele e você quebra a instalação. O botão existe, mas não clique.
  - Campo próprio: despublique primeiro, espere, e só então apague. Apagar perde o dado.
  - Para juntar duplicados: no perfil do contato, use "Mesclar" (um a um). Em massa, use o comando de desduplicação do console, existente desde o Mautic 2.14 (`mautic:contacts:deduplicate`; nome corrigido, ele lê "contacts dedup"). Antes, tire a marca de chave dos campos extras e deixe só o e-mail. O comando funde o ID mais novo no mais antigo e é lento.
  - "Prevenir é melhor que remédio": desenhe o processo para não precisar rodar a desduplicação toda semana.

### #F414 — Gerenciando contatos no Mautic

- **O que ensina:** importação, limpeza, operação em lote e leitura do perfil do contato.
- **Passo a passo / configurações:**
  - **Importar CSV** (Contatos > Importar):
    - **Delimitador:** vírgula é o padrão; ponto e vírgula quando os dados têm vírgula (ex.: endereço).
    - **Aspas:** se o arquivo é com ponto e vírgula e algum valor sem aspas tem vírgula, a importação quebra. Antes de importar, procure vírgula no arquivo (Ctrl+F) e ponha aspas ou tire a vírgula.
    - **Limite por lote** (100 por padrão).
    - **Cabeçalho:** a primeira linha precisa ser o cabeçalho.
    - **Mapeamento:** mapeie só os campos que vai usar.
    - **"Não sobrescrever o valor se já existir"** (Mautic 4): com "sim", preserva o dado que já está no Mautic.
    - **Proprietário (owner)** em lote, por exemplo o vendedor ou quem fez o webinar.
    - **Segmento** de destino: vira membro **estático**. Ele cria um segmento com o nome da origem (ex.: "Hotmart") ou da data da importação.
    - **Tags:** ele sempre aplica a tag `importado`, para depois validar ou fazer opt-in.
  - **Navegador x plano de fundo:** navegador só para 200 a 300 contatos. Acima de 2 mil, segundo plano (cron, sem timeout). O Mautic importa **um arquivo por vez**. Dá para paralelizar no arquivo de configuração, mas sobrecarrega o banco, e ele não recomenda.
  - **Validação na importação:** o Mautic 3 e o 4 checam se o domínio do e-mail existe e pulam a linha que não existe (aparece como "ignorados"). Por isso a importação é lenta: busca o contato, insere ou atualiza, aplica tag, segmento e dono.
  - **Histórico de importações:** mostra tempo, progresso, colunas, inseridos, atualizados, ignorados, autor e data.
  - **Divida para conquistar:** 10 mil contatos viram 10 arquivos de mil. Se o quarto der erro na linha 8, conserte e reimporte só ele.
  - **Hardware:** 4 vCPU é o ponto ideal para Mautic numa máquina só (MySQL, servidor web, cron e sistema, cada um num núcleo). Com 8 vCPU o ganho é pequeno, porque o PHP não é multithread. Melhor usar contêineres. "Melhor 4 a 80% do que 8 a 20%."
  - **Anônimos:** são visitantes rastreados sem e-mail. Quando a pessoa converte, o histórico anônimo é fundido no contato. No Mautic de teste dele havia **20 contatos e 3.045 anônimos**, comendo recurso.
    - **Limpeza:** `php bin/console mautic:maintenance:cleanup` apaga visitantes, page hits, notificações, audit log e tags UTM antigos. Aceita `--days-old` (padrão 365; ele sugere 30 a 90) e `--dry-run` (gera relatório, bom de mandar ao cliente). Na PowerTic roda toda madrugada mantendo 7 dias. Em máquina modesta (1 a 2 GB, 1 CPU), rode à mão num dia sem campanha.
    - O comando estressa o banco: faz uma consulta grande e um delete grande.
    - Regra de bolso: limpe quando os anônimos passarem do dobro da base.
  - **Data adicionada x data identificada:** dá para medir o tempo de conversão do lead no Metabase.
  - **Atualização ao vivo:** a lista se atualiza sozinha (para deixar numa TV no escritório).
  - **Ações por linha** (setinha do contato): editar, detalhes, **enviar e-mail** (a partir de um template ou avulso, com o remetente padrão do usuário logado, ambos editáveis; bom para e-mail frio de vendedor) e excluir.
  - **Ações em lote** (selecione os contatos e use o botão verde):
    - incluir ou remover de campanha;
    - alterar canais (marcar bounce ou não contatar);
    - categorias;
    - **estágio** (em lote só adiciona; para remover, edite o contato);
    - incluir ou remover de segmento (manual);
    - **"Não entre em contato"** (DNC, sem apagar);
    - exportar CSV ou Excel;
    - trocar dono;
    - selecionar todos da página (30 por página).
  - **Perfil do contato:**
    - gráfico de engajamento (o time de vendas gosta);
    - detalhes (o Mautic 4 esconde campos vazios);
    - lateral com segmentos, empresas, tags, estágio e pontos;
    - **linha do tempo**: page hits, UTMs, troca de IP, entrada e saída de segmento e campanha, custom objects;
    - **notas** (uso de CRM simples, inclusive via API; não dá para segmentar);
    - social;
    - **integrações** (se nenhum contato aparece com a integração um dia depois de ligar, ela não está funcionando);
    - **auditoria**;
    - abas de custom objects e de plugins.
  - **Auditoria:** mostra o valor antigo e o novo de cada campo, e quem mudou (System, usuário ou integração). **Crie um usuário de Mautic para cada integração** (n8n, HubSpot, Hotmart) e autentique cada uma com o seu. Assim o log diz quem bagunçou o telefone ou o e-mail. Ex. dele: o SMS parou no dia em que uma integração reformatou o telefone.
- **Pegadinhas e avisos dele:**
  - O audit log pesa (milhões de linhas com 50 mil leads). Ele zera de tempos em tempos. Antes de zerar, exporte o CSV dos contatos importantes ou com problema.
  - Membro estático (importado ou manual) não sai do segmento pelo filtro. Precisa sair manualmente ou por campanha.
- **Comparação com ActiveCampaign:** ele não faz nesta aula.

### #F415 — Segmentação de contatos (parte 1)

- **O que ensina:**
  - **Segmento é um filtro sobre o banco** que cria uma visão de contatos. Antes se chamava *smart list*.
  - O contato é global e entra e sai de vários segmentos conforme os dados mudam. Até 2015-2016 a maioria das ferramentas prendia o contato na lista.
  - **Todo broadcast e toda campanha precisa de pelo menos um segmento.** O Mautic não filtra na hora do envio.
  - O segmento também serve de **relatório**: quem entrou hoje, quem viu mais de 10 aulas, há quanto tempo está na base. Alguns segmentos ele usa só para olhar o número.
- **Passo a passo / configurações:**
  - **Estático:** sem filtro. O contato entra e sai por importação, API (o nó Mautic do n8n tem incluir e remover de segmento e de campanha, contribuição dele), formulário ou campanha. **O cron não processa** esse segmento, o que economiza CPU e memória e pode evitar upgrade. Ex.: lista de clientes, em que a API põe ao contratar e tira ao cancelar.
  - **Dinâmico:** filtros sobre campos do contato, campos da empresa, **comportamento do contato** (abriu e-mail, visitou página, data de envio) e, a partir do Mautic 4.3, custom objects.
  - O **aviso azul** no segmento quer dizer que quem foi posto manualmente fica, seja qual for o filtro.
  - **Operadores de texto:**
    - **igual / diferente:** valor exato, sensível a maiúscula e acento. Pouco usado em texto.
    - **vazio / não vazio:** vazio é nulo, não respondido. Regra dele: **todo segmento começa com "e-mail não está vazio"**, para tirar os anônimos.
    - **como (LIKE) com `%`:**
      - `%@dominio.com` = termina com;
      - `luiz%` = começa com;
      - `%luiz%` = em qualquer posição;
      - ponha o `@` para não pegar domínio parecido (phishing, "j" + domínio);
      - `%@gmail.com` não pega `gmail.com.br`.
    - **contém:** qualquer posição, sem `%`. É menos controlável que o como.
    - **não é como:** o contrário do como (ex.: todo mundo que não é Gmail).
    - **expressão regular:** a mais poderosa (DDD presente, nome e sobrenome, número no e-mail) e a mais pesada. Use regex pronta de site.
    - **começa com / termina com:** atalhos do como (ex.: código de produto que começa com "KB" ou termina com "2022").
  - **E / OU:**
    - E: todas as condições valem, para refinar ("lê e-mail E tem pontos E visitou página E é cliente");
    - OU: basta uma, para abrir o leque;
    - dá para misturar os dois.
- **Pegadinhas e avisos dele:**
  - **Disparo por provedor:** segmento Gmail primeiro (entrega melhor), depois Hotmail e iCloud (mais restritos), por último o resto. As métricas de Gmail e não Gmail são diferentes. O tema volta na aula de entregabilidade.
  - **E-mails de cargo** (*role-based*: contato@, atendimento@, suporte@, financeiro@, não-responda@): filtre com "começa com" e OU. Tem cliente que nem manda para eles.
  - **Lista fria** (de parceiro ou comprada): importe com campos (ramo, empresa) e mande uma copy por segmento (advogados, consultores), nunca uma só. A LGPD/GDPR ele trata com ironia ("estamos no Brasil"): não é recomendação.
- **Comparação com ActiveCampaign (inferência):** o "contém", o "começa com" e o E/OU existem nos segmentos do AC. O LIKE com `%`, a regex e o segmento estático sem custo de processamento são próprios do Mautic.

### #F416 — Segmentação de contatos (parte 2)

- **O que ensina:** filtros por número, contadores, datas, listas, tags, segmento-membro e higiene de envio.
- **Passo a passo / configurações:**
  - **Número:**
    - igual, diferente, maior que, maior ou igual, menor que, menor ou igual. "Maior que 10" exclui o 10; use "maior ou igual" para incluí-lo;
    - **intervalo** = dois filtros no mesmo campo com E (≥10 E ≤20);
    - OU com dois valores pega só os exatos (10 ou 20);
    - **vazio ≠ 0**: zero é preenchido. Pontos começam em 0; campo personalizado pode estar vazio;
    - like, regex, começa com e termina com existem para número, mas quase não se usam;
    - faixas de lead score: 0 a 50, 50 a 100, acima de 100.
  - **Segmento dinâmico tira e põe sozinho:** se os pontos caem de 20 para 19 (campanha que debita ponto de quem não abriu), o contato **sai do segmento e das campanhas ligadas a ele**. Se volta a 20, entra de novo. **Filtre no segmento, não dentro da campanha**: é a analogia de só deixar entrar na fila quem tem a carteirinha 5, e o Mautic processa menos.
  - **Contadores de comportamento** (calculados na hora, não são campos): contagem de URLs visitadas, de **e-mails lidos** e de **sessões de página**. A sessão é um cookie de cerca de 1 dia, e celular e computador contam como sessões separadas. Ex. de lead quente: pontos ≥10 E URLs ≥20 E e-mails lidos ≥5. **Sessões medem melhor o engajamento que páginas**: quem volta 10 dias diferentes viu mais banners e CTAs que quem maratonou 10 aulas num sábado.
  - **Abertura não é confiável:** o app Mail do iPhone e o proxy de imagens do Gmail carregam o e-mail e registram a abertura sem a pessoa ler. Use **clique no CTA** como métrica. Rolagem e "viu o CTA" entram pelo Tag Manager como page hit (módulo de tracking avançado).
  - O tempo de sessão e o tempo na página ficam gravados no banco, mas não dá para filtrar na interface. Caminho: SQL no banco pelo n8n, depois a API põe os contatos num segmento (ou Metabase).
  - Facebook: só pixel. A API de Conversões não existe no Mautic. Pela API do Mautic dá para registrar UTM como checkpoint.
  - **Datas nativas** (quatro):
    - **adicionado:** primeiro registro, ainda anônimo;
    - **identificado:** **primeiro** formulário; nunca muda depois;
    - **modificado:** última vez que o contato informou dados;
    - **última atividade:** último sinal de vida, seja e-mail, formulário ou tracking.
  - **Datas calculadas** (três): data de envio de e-mail, de leitura de e-mail e de visita de URL. Ex.: quem recebeu na Black Friday e não abriu; quem não entra no LMS há 15 dias; reaproveitar a Black Friday em janeiro, quando o cartão já aliviou.
  - **Campanha de recadastro:** a cada 6 meses sem "modificado", mande um formulário pré-preenchido para a pessoa revisar os dados.
  - **Data fixa:** escolhida no calendário; operadores igual, diferente, maior, maior ou igual, menor, menor ou igual.
  - **Data relativa:** texto em **inglês e no singular**, interpretado pelo PHP: `-7 day`, `-30 day`, `-90 day`, `+10 day`, `today`, `yesterday`, `tomorrow`. O parâmetro anda sozinho a cada dia.
    - "maior ou igual a `-30 day`" = quem interagiu nos últimos 30 dias (quente);
    - "menor ou igual a `-90 day`" = esfriando há mais de 3 meses. Ao abrir um e-mail, sai do segmento sozinho;
    - para datas futuras (agendamento, próxima reunião, dia escolhido para a live), use `+N day` e mande e-mail N dias antes.
  - **`anniversary`:** compara dia e mês e ignora o ano. Serve para aniversário e também para "1 ano de cliente".
  - **Última atividade vazia** em contato com mais de uma ou duas semanas na base = provável **spam trap** ou e-mail inexistente. A limpeza fica para a aula de entregabilidade.
  - **Campos de lista** (seleção, seleção múltipla, campos internos como sistema operacional, marca e modelo do aparelho): operadores vazio, não vazio, **incluindo** (funciona como OU entre os itens) e **excluindo** (não apaga, só tira do segmento). Ex.: mandar o link da loja de apps para quem navega em iOS ou Mac.
  - **Tags:** mesma lógica da seleção múltipla (incluindo, excluindo, vazio, não vazio). Quem não tem tag nenhuma interagiu pouco; mande uma newsletter com várias opções de clique para ele se marcar.
  - **Classificar sem formulário:** e-mail com 2 ou 3 links, cada um ligado a um perfil (ex.: grau do problema); o clique marca o contato por campanha. Ele também usa segmento por artigos visitados: quem leu "como atualizar", "como limpar cache" ou "como arrumar crons" do Mautic é "cliente em apuros".
  - **Membro do segmento:** **evite.** Para rodar, o Mautic reconstrói antes os segmentos referenciados. Em Mautic grande isso trava e estoura memória. Fora de um banco tipo RDS, "foge".
  - **Membro de campanha:** existe e não tem o mesmo alerta.
  - **Higiene de todo segmento de envio** (com E):
    - inscrição cancelada manualmente = não;
    - e-mail rejeitado (bounce informado pelo SMTP) = não;
    - e-mail removido (DNC manual) = não.
    O Mautic já não envia para eles, mas filtrar antes economiza processamento e corrige a estatística: 10% de bounce na base distorce a métrica em 10%.
  - **Não apague bounce nem descadastrado:** se uma integração reinserir o contato, você paga de novo em reputação. No descadastrado, o risco é a denúncia de spam.
  - **Hard bounce:** e-mail errado ou desativado. **Soft bounce:** caixa cheia ou DNS mexido. O problema é a recorrência: SES, SendGrid e SparkPost observam bounce repetido para o mesmo endereço.
  - Também existem: "domínio do e-mail" (Mautic 4, atalho do like), **UTM** (o Mautic 4 grava UTM também em visita de página; o 3 só no envio de formulário), clique em e-mail ou SMS por data, campos de dispositivo.
  - **Escala:** por padrão o Mautic roda num contêiner só. Divida em contêineres só para disparo muito rápido (200 mil e-mails em 20 min), para segmentos e campanhas com mais de 300 mil contatos, ou para tracking muito ativo (senão perde aberturas). O n8n, ao contrário, deve rodar distribuído (webhook, worker e interface separados).
- **Pegadinhas e avisos dele:** a "palavra bug anda junto com o Mautic". Ele não conseguiu criar um campo booleano ao vivo e prometeu mostrar depois.
- **Comparação com ActiveCampaign (inferência):**
  - a higiene de bounce e descadastro no AC é automática no envio;
  - data relativa no AC existe por presets ("nos últimos X dias") e não em texto livre como `-7 day`;
  - "membro de segmento" lembra condição de segmento dentro de segmento no AC, sem o mesmo custo para o usuário.

## 3. Ideias-chave

- Um Mautic por cliente, e um por produto quando os públicos não se cruzam: o descadastro é global por instância.
- Campo-chave é só o e-mail. Se precisar de outro, use Mautic 4 com operador **OU**, nunca E.
- Data entra sempre como AAAA-MM-DD. Número vai em campo número e opção fechada em seleção, nunca em texto.
- Não marque campo como obrigatório no campo (exija no formulário) e não apague campo nativo (despublique).
- Todo segmento de envio começa com "e-mail não vazio" E exclui descadastrado, bounce e DNC manual.
- Filtre no segmento, não na campanha. Segmento estático (API/importação) não gasta cron. "Membro de segmento" trava o Mautic.
- Engajamento se mede por clique e sessões, não por abertura. A data relativa (`-30 day`, `-90 day`, `anniversary`) faz o segmento andar sozinho.
- Higiene periódica: `maintenance:cleanup` para os anônimos, audit log enxuto, e um usuário de Mautic por integração para a auditoria dizer quem mexeu.

## 4. Duvidoso / datado

- Tudo é do Mautic 4 em 2022. Telas, nomes de opção e o comportamento "novo no 4" podem ter mudado no Mautic 5 e depois.
- O nome exato da opção de bloqueio de domínios e o número de colunas que dispara a importação em segundo plano ("5" ou "3") ficaram incertos na transcrição.
- Comando de desduplicação: ele lê "contacts dedup". O nome oficial que conheço é `mautic:contacts:deduplicate`. Confira com `php bin/console list mautic` antes de usar.
- Limites do Amazon SES que ele cita ("8% de bounce e 1% de spam") não batem com os de referência que conheço (revisão em torno de 5% de bounce e 0,1% de reclamação). Confira na documentação atual.
- A política comercial da PowerTic ("20 mil contatos somando instâncias") ele mesmo não confirmou.
- Os comentários sobre LGPD/GDPR ("caiu na área e o juiz não viu") são opinião em tom de piada, não orientação.
- Twitter/X e redes sociais no Mautic: a integração já era inviável em 2022.
- Facebook só por pixel e sem API de Conversões: verificar plugins atuais.
