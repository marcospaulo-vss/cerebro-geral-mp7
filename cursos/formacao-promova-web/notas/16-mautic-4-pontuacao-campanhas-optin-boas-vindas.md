---
tipo: nota-de-curso
curso: Formação Promova Web (Luiz Eduardo)
faixa: "#F424 a #F430"
atualizado: 2026-10-28
---
# Notas 16: Mautic 4, pontuação, campanhas, double opt-in e boas-vindas (aulas #F424 a #F430)
Volta para o [[cursos/formacao-promova-web/CURSO|curso]]. Visão geral do módulo Mautic: [[cursos/formacao-promova-web/notas/10-mautic-automacao-de-marketing|Notas 10]].

> Lida das transcrições limpas, as 7 aulas inteiras. Aulas ao vivo de 2022, no Mautic 3/4 (interface em português). Nomes de alunos, domínios e links do professor foram tirados. O que é inferência minha está marcado "(inferência)".

## 1. Resumo da faixa

Sete aulas que vão do lead scoring à montagem de campanhas reais:

- **#F424:** a central de pontos do Mautic: **Ações de pontos** (dar e tirar ponto por evento) e **Gatilhos de pontos** (fazer algo quando o contato chega a X pontos).
- **#F425 a #F427:** o "manual" do construtor de campanhas, em três partes:
  - **Parte 1:** configurações da campanha e pegadinhas de execução: snapshot, reinício, clonagem, pausa, janela de datas, origem por segmento ou por formulário.
  - **Parte 2:** todas as **ações**.
  - **Parte 3:** **decisões** (o que a pessoa fez) e **condições** (o que o contato tem).
- **#F428 e #F429:** **não são a mesma aula.** Têm o mesmo título ("19. Montando uma Campanha de Double Opt-in"), mas a #F429 começa exatamente onde a #F428 termina ("vamos montar primeiro essa campanha aqui... vou montar um segmento"). A #F428 é a teoria do opt-in, com o desenho do campo de status e do ativo de confirmação. A #F429 é a montagem: dois segmentos, duas campanhas e conteúdo dinâmico nas newsletters. Resumo as duas.
- **#F430:** campanha de boas-vindas (onboarding). A parte longa é a teoria, com exemplos de onboarding de RankMath e Buffer. A montagem prática usa segmentos por "data identificado" relativa.

O fio condutor da faixa é a tese dele: **campanha grande é frágil; quebre em campanhas pequenas ligadas por tag, campo ou segmento.**

## 2. Aula a aula

### #F424 — Gatilhos de pontuação (lead scoring)

**O que ensina**

- O lead score dá e tira pontos conforme a interação, e algo é disparado quando o contato atinge uma faixa. A pontuação **flutua**: sobe com interação e cai sem ela. Isso o diferencia da gamificação, em que o selo conquistado não se perde.
- Dá para pontuar em vários lugares: API, formulário, ação de campanha, manual e a central **Pontos**. O problema é perder o controle quando há ponto em todo lugar (formulário, n8n, campanhas). A pontuação vira "2 mil pontos que ninguém sabe medir".
- **Recomendação dele:** concentrar todas as regras de pontuação na tela **Pontos > Ações**. Assim as campanhas ficam menores, os formulários mais rápidos e existe um lugar só para auditar.
- Comece a pontuar **o quanto antes**, mesmo sem campanha que use o score. O histórico é o ativo.

**Passo a passo / configurações**

1. **Pontos > Ações > Novo.** Campos:
   - nome (ex.: "-1 por ter recebido e-mail");
   - delta de pontos (negativo para tirar);
   - tipo de ação;
   - itens específicos (opcional; vazio = qualquer item);
   - "é repetível" (sim/não);
   - categoria, publicado e janela de início e fim.
2. **Tipos de ação mostrados:**
   - **E-mail enviado:** a estratégia clássica é -1 por e-mail recebido e +2 por e-mail aberto (devolve o ponto e soma um).
   - **E-mail aberto:** pode ser repetível. Abrir o mesmo e-mail 10 vezes dá 10 pontos.
   - **Ativo baixado:** ele prefere este ao "aberto", porque robô também abre e-mail. Para ponto único, especifique o ativo e marque não repetível.
   - **Formulário enviado:** escolha o formulário.
   - **Visita a landing page do Mautic.**
   - **Visita a URL específica:** serve para páginas fora do Mautic, como WordPress/Elementor.
     - Aceita **coringa `*`** no fim da URL (cobre UTMs e subcaminhos).
     - Pode exigir **número de acessos** (ex.: 10 acessos à página do curso = 5 pontos).
     - Pode exigir **retorno dentro de um intervalo** em horas ou dias (ex.: mais 10 páginas em menos de 12 h = mais 10 pontos). É útil para e-commerce.
     - Pode exigir **tempo na página** (o tracking inicia um timer; "ficou 30 min na página da aula").
3. **Anônimos:** só as regras de visita a landing page e a URL pontuam visitante anônimo. E-mail, ativo (salvo ativo público) e formulário só valem para contato identificado. Ele prefere registrar anônimos só para histórico e não processá-los, porque sobrecarregam o Mautic.
4. **Pontos > Gatilhos > Novo.** Campos:
   - pontos mínimos (ex.: 50);
   - "engatilhar contatos existentes aplicáveis": sim pega quem já tem 50 ou mais; não vale só a partir de agora;
   - cor do contato (um quadradinho discreto na listagem);
   - categoria, publicado e janela de datas (ex.: "só neste mês, quem tiver X pontos ganha campanha especial").
5. **Eventos do gatilho:** alterar tags; adicionar ou remover de segmento; enviar e-mail a usuário (equipe); enviar e-mail ao contato; enviar para integração (CRM); adicionar a campanha.
6. **Checkpoint por tag:** crie gatilhos que só marcam tag ("chegou-50", "chegou-100"). Como o score cai, quem tem a tag "chegou-50" e hoje tem 10 pontos está **desengajando**. Esse é o público de reaquecimento (webinar para desengajados, cupom).

**Pegadinhas e avisos dele**

- Não existe ação de ponto por **clique em link de e-mail**, só por abertura. Há duas saídas:
  - pontuar na campanha (decisão "clicou");
  - transformar o link em **ativo** e pontuar o download do ativo.
- Para pontuar "assistiu 30 min do vídeo", use o **Tag Manager** disparando um **page hit virtual** (uma URL fictícia como `video-xyz-30min`) no tracking do Mautic, e pontue esse "URL" na ação de visita. O detalhe fica para a aula de tracking avançado.
- Dá para fazer o mesmo com segmento (filtro de pontos maior ou igual a 50) mais campanha. O gatilho economiza campanha e segmento.
- Quem dá consultoria encontra principalmente **desorganização**. Centralizar o score já resolve metade.

**Comparação com ActiveCampaign:** ele não faz. (inferência) Equivale às regras de Lead Scoring do AC, que também somam e subtraem com expiração. O "gatilho" equivale à automação disparada por "score muda". A diferença é que no Mautic a ação do gatilho é nativa na tela de pontos.

### #F425 — Campanhas do Mautic, parte 1 (configurações e funcionamento interno)

**O que ensina**

- **Nome e descrição** sempre. O nome diz o que a campanha faz ("Envia lead para integração"). A descrição diz o fluxo em linhas gerais ("pega o segmento X, espera 1 h, envia para..."). É documentação para consultor e para quem herda.
- **"Permite que os contatos reiniciem campanhas"** (surgiu no Mautic 3, ou no fim do 2):
  - Só funciona se o contato for **removido explicitamente** da campanha: por ação de campanha, API ou saída do segmento.
  - **Terminar a campanha não conta como remoção.**
  - Use sim em cobrança, carrinho abandonado, produto recorrente e cupom por webinar.
  - Use não em boas-vindas e em cupom de 20% "só uma vez".
  - Defina **antes de publicar**. Mudar depois "tem grande chance de dar errado".
- **Snapshot:** quando o contato entra, a campanha vale como estava naquele momento. Edição posterior só atinge quem ainda **não passou** pelo ponto editado. Quem já passou, ou terminou, não recebe o passo novo.
- **Campanhas modulares (a tese central):**
  - Em vez de uma campanha de 6 e-mails, faça 3 campanhas de 2. Uma campanha de 7 dias vira 7 campanhas.
  - A última ação de cada uma marca tag, campo ou segmento ("Campanha X, etapa 2"), e isso puxa o contato para a próxima.
  - **Ganhos:**
    - editar as etapas futuras à vontade, porque ninguém entrou ainda;
    - pausar só a entrada e deixar o resto terminar;
    - pôr gente direto na etapa 3 (pular conteúdo já visto, ex.: aluno de outro curso);
    - reenviar um passo;
    - debugar uma unidade pequena.
  - O custo é mais trabalho de montagem. Ele cita a antiga série "60 dias de Mautic" (30 segmentos, 30 campanhas), que permitia reenviar o e-mail 15 ou começar alguém no dia 10.
- **Planeje no papel antes:** papel e caneta, Miro, Funnelytics ou mapa mental. Defina landing page, dados a coletar, e-mails com **copy pronta**, tempos e integrações. A campanha exige pré-requisitos: o e-mail e o segmento precisam existir antes.
- **Janela de publicação** (início e fim): use sempre em campanha sazonal (Dia dos Namorados, Black Friday, Natal). Sem ela, chega e-mail de festa junina em dezembro.

**Passo a passo / configurações**

1. Crie a campanha **despublicada**. Monte, revise e só publique quando estiver "100%".
2. **Origem:** segmento ou formulário de campanha.
   - **Segmento (preferido):** atende ao mesmo tempo a base antiga com a tag e os novos que preenchem o form e ganham a tag.
   - **Formulário de campanha:** só serve para "apenas novos contatos" (ex.: entrega de e-book).
   - Dica respondida a aluno: use **formulário autônomo** com ação "alterar tags". A tag joga o contato no segmento, e o segmento puxa a campanha. O form de campanha tem poucas ações.
3. Um segmento pode alimentar várias campanhas. Entrar no segmento faz entrar em todas; sair do segmento faz sair de todas.

**Pegadinhas e avisos dele**

- **Publicar e ir montando:** todo mundo do segmento entra imediatamente e recebe só o que existia (um e-mail). O segundo e-mail adicionado depois vale só para novos. Essa é a origem clássica de "minha campanha não funciona".
- **Clonar:** o controle é pelo **ID**, não pelo nome. O clone tem ID novo e recomeça do zero para todo mundo do mesmo segmento, o que gera e-mail duplicado.
  - Clone sempre **despublicado** e troque o segmento.
  - Para a base atual, filtre por data de entrada ou tag nova.
  - No checklist de suporte dele: "e-mail duplicado → verificar campanha clonada"; "contato duplicado → verificar se há mais de um campo único".
- **Pausar e retomar:** eventos relativos já agendados **são enviados ao religar**, mesmo atrasados. Um cliente pausou, religou e recebeu tudo de uma vez. Só não envia se a data for fixa. Com campanhas modulares dá para pausar só a entrada.
- O Mautic é open source, então os bugs de campanha estão à vista no GitHub. "Transparente para o bem e para o mal."

**Comparação com ActiveCampaign:** ele cita o Lead Lovers ("máquinas", pequenas automações) e diz que RD, Lead Lovers e MailChimp também têm bugs, só que fechados. (inferência) No AC, editar uma automação ativa também não reprocessa quem já passou do ponto, e "permitir que contatos entrem mais de uma vez" é a mesma chave do reinício. A modularização equivale a encadear automações com "Iniciar automação" e tags de etapa.

### #F426 — Campanhas do Mautic, parte 2 (ações)

**O que ensina:** o catálogo de **ações** (o que o Mautic executa) e para que cada uma serve. Ele insiste que os recursos são subutilizados.

**Passo a passo / configurações**

1. **Adicionar a "Não entre em contato" (DNC):**
   - por canal: e-mail, e SMS se houver plugin de SMS/WhatsApp;
   - com motivo registrado na linha do tempo ("remoção por inatividade").
   - Uso: base "peso morto" (6 meses ou mais sem abrir) depois de uma campanha de repescagem. "É melhor perder lead do que perder reputação."
   - Também serve para número que não é WhatsApp (sem confirmação de entrega).
2. **Níveis de DNC:**
   - **manual** (você bloqueou): removível;
   - **unsubscribe** (a pessoa pediu): **não remova**, por lei;
   - **bounce**: ele diz que o bounce é removível, mas na mesma fala diz que o hard bounce fica vermelho e não se remove. Ver seção 5.
   - Caso típico de remoção: e-mail digitado errado ("gmail.com.br") corrigido à mão.
3. **Empresa (ABM):** adicionar ou remover contato da empresa, pontuar a empresa, atualizar dados da empresa, mudar a empresa principal. É para B2B; a associação costuma ser por domínio ou API.
4. **Ajustar pontos do contato:** só soma ou subtrai. O formulário permite multiplicar e dividir.
5. **Alterar campanhas:** adiciona o contato a outra campanha ou remove de uma campanha (inclusive da própria; é assim que se habilita o reinício).
   - **Pula o rebuild do segmento e o rebuild da campanha** (cada cron leva uns 5 min). O contato entra direto no trigger, então é mais rápido para fluxos sensíveis a tempo.
   - O padrão dele para campanhas encadeadas é **segmento estático vazio** como origem, alimentado por "alterar campanhas" ou "alterar segmentos".
6. **Alterar tags (etiqueta):** adicionar e remover na mesma ação. É o jeito "seguro" de encadear ("Campanha 12, etapa 7" lido na ficha do contato).
   - Regra prática dele: **quer rapidez, troque a campanha; quer segurança e rastreabilidade, marque tag.**
7. **Alterar segmentos:** contato posto **manualmente** ignora o filtro e só sai **manualmente**. Contato que entrou por filtro sai por filtro. Não misture filtro e inclusão manual no mesmo segmento.
8. **Atualizar contato:** define valor fixo de campo (ex.: `grau = 2`, `sequencia = 8`). Serve como alternativa a tag ou segmento para marcar etapa.
   - **Limites (Mautic 4):** não grava data de hoje e não incrementa (+1).
   - Contorno: **webhook → n8n → API do Mautic** atualiza o campo. "Se funciona, não é gambiarra, é recurso técnico."
9. **Alterar dono (proprietário):**
   - O dono precisa ser usuário do Mautic.
   - Ao mudar o dono, muda o **nome e o e-mail do remetente** (ex.: vendas para nutrição e de volta para vendas).
   - É usado para entregabilidade ("entregabilidade é o SEO dos remetentes"); evite remetente departamental ("contato@", "atendimento@").
   - Teste qual pessoa abre mais com cada parte da base.
   - Cita o BIMI (logo no inbox), assunto do módulo de entregabilidade.
10. **Enviar e-mail (ao contato):**
    - **Agendamento:**
      - imediato;
      - relativo (X minutos, horas ou dias **após o passo anterior**, não após a entrada; intervalo mínimo de minutos);
      - data fixa: quem entra depois da data recebe na hora;
      - relativo com **horário** e **dias da semana** (ex.: seg a qui, 9h às 15h). Fora da janela, espera a próxima abertura; inscrito no sábado recebe segunda às 9h.
    - **Humanização:**
      - template só texto, sem layout;
      - atraso "quebrado" (22 min, 15 min) para parecer que alguém escreveu;
      - copy do tipo "só vi agora sua solicitação".
      - Ele faz o mesmo com delay de segundos entre mensagens de WhatsApp.
    - **Tipo do e-mail:**
      - **transacional** pode ser enviado várias vezes ao mesmo contato, por campanhas diferentes;
      - **marketing** é enviado **uma vez por contato**, mesmo que outra campanha chame. A ação roda, mas o e-mail não sai. Uso: e-mail "quem sou eu" que não deve se repetir em vários e-books.
      - Ele usa transacional por padrão.
      - O e-mail precisa ser do **tipo campanha** (não broadcast) para aparecer na lista.
    - **Prioridade e tentativas:**
      - prioridade alta fura a fila das regras de frequência (ex.: máx. 3 e-mails/dia);
      - "tentativas" é quantas vezes reenviar se falhar.
      - Recomenda tentativas baixas (deixar 3, ou até 1). Com valor alto, uma falha de SMTP faz a campanha "andar em loop" e atrasar as campanhas seguintes, porque o Mautic roda as campanhas em sequência.
11. **Enviar e-mail a usuário:** notificação interna. Ele desaconselha porque gasta o SMTP. Prefira Slack, Telegram, WhatsApp, Google Chat ou planilha via n8n.
12. **Enviar para integração (plugin CRM, ex.: HubSpot):** é melhor na campanha que no formulário quando há volume, porque o form fica lento (10 s para redirecionar é feedback ruim). As integrações nativas só salvam dados do contato.
13. **Webhook:**
    - URL (n8n, Zapier, Make), método (geralmente POST), cabeçalhos ou autenticação;
    - dados com **tokens** (`contactfield=id`, e-mail, nome);
    - **timeout alto (60 s)**. Se demorar perto disso, o workflow precisa de upgrade; o ideal é menos de 1 s. Erros aparecem na campanha e no sininho.
    - O webhook é a **saída de dados** do Mautic; a API, o tracking e o form são entradas. Exemplo: criar negócio no HubSpot via n8n, coisa que a integração nativa não faz.
14. **Enviar mensagem de marketing:** um item que agrupa e-mail, SMS e notificação. O Mautic manda por todos os canais que o contato tiver, sem ramificações "tem telefone? tem e-mail?". Ele não soube dizer se leva o cabeçalho de e-mail em massa.
15. **Excluir contato:** apaga de verdade. Ele prefere DNC, porque um contato excluído pode voltar numa importação de CRM e reclamar ou marcar spam.
16. **Mudar estágio:**
    - Estágios com **peso maior que 0 só avançam**; voltar gera exceção.
    - Recomenda **peso igual (0) para todos** e a ordem na descrição, para poder regredir (ex.: lead sumido 6 meses volta ao início).
    - O estágio é só um campo; é útil para segmentar.
17. **Remover de "Não entre em contato":**
    - Uso: o e-mail "última chamada" com decisão "se abrir, remove DNC". Também cabe uma campanha que reabilita.
    - Dica de aluno: pôr "remover DNC" como primeira ação da campanha de entrada, para quem volta e preenche o form. (Atenção: ver seção 5.)
    - Ele acrescenta: antes de marcar inativo como DNC, **verifique se é cliente**. Cliente que não abre e-mail continua recebendo.

**Pegadinhas e avisos dele**

- Os tempos são sempre relativos à **etapa anterior**.
- Uma ação sem tempo dispara no mesmo segundo junto com a de cima.
- Um aluno configurou só o horário, sem marcar dias da semana, e nada foi enviado durante uma semana de anúncio. Marque os dias.
- **Envio para quem não abre:**
  - Segmento de newsletter: só quem abriu algo nos **últimos 3 meses**; 6 meses a 1 ano é demais.
  - Antes de cortar, mande 2 ou 3 e-mails de aviso ("vou te tirar da lista").
  - O RD manda para uma fatia da base primeiro. O Mautic permite imitar isso por segmentação.
- SMTP que para de enviar: em ~90% dos casos é **falta de crédito ou pagamento** no provedor (SES, SendGrid); o resto é bloqueio por bounce ou complaint. Olhe o SMTP antes de cada campanha.

**Comparação com ActiveCampaign:** (inferência)

- "Alterar campanhas" equivale a "Iniciar outra automação" / "Encerrar automação".
- "Atualizar contato" equivale a "Atualizar campo"; o AC grava data atual e faz contas, que é exatamente o que falta no Mautic 4.
- DNC equivale a "Desinscrever" / "Excluído".
- "Webhook" equivale à ação Webhook do AC.
- "Mudar dono" lembra "Atribuir proprietário", mas no AC o remetente não muda sozinho.

### #F427 — Campanhas do Mautic, parte 3 (decisões e condições)

**O que ensina**

- O poder do Mautic é **verificar**, e não só disparar.
- **Decisão (verde):** o que a pessoa **fez**. Vem depois de uma ação e tem caminho sim/não com prazo.
- **Condição (vermelho):** o que o contato **tem** (campo, tag, segmento, campanha, dispositivo, dono). Costuma vir antes de uma ação.
- Use tags de checkpoint por e-mail ("clicou-univ-email-01", "...-02") para medir **qual e-mail converteu**:
  - mostra se a copy funciona;
  - mostra o **tempo de compra** de cada contato: quem compra no 1º e-mail vai para promoção relâmpago e Black Friday; quem precisou do 5º tem ciclo longo.
  - Alinha expectativa. "O Mautic não vende; quem vende é a copy."

**Passo a passo / configurações**

1. **Decisões em e-mail:**
   - **abriu** (não confiável: robôs abrem);
   - **clicou link**: vazio vale qualquer link; dá para limitar a uma URL e aceita `*`. O clique é "intenção real";
   - **baixou ativo**: vazio vale qualquer ativo do e-mail;
   - **respondeu**: exige caixa monitorada. Funciona mal porque Gmail/Workspace e Microsoft 365 alteram cabeçalhos; ele não usa.
2. **Outras decisões:**
   - **enviou formulário** (ex.: já preencheu o form de webinar?);
   - **visitou página**: landing do Mautic ou URL com pixel, aceita coringa. Exemplo: `*n8n*` para qualquer página com "n8n";
   - **dispositivo**.
3. **Mecânica do prazo:**
   - O caminho "sim" não tem delay: o clique dispara na hora.
   - O caminho "não" recebe o tempo de espera (ex.: 1 ou 3 dias). Até o prazo, um clique ainda cai no "sim". **Depois do prazo, a máquina avançou e não volta**: o clique no 4º dia não executa o ramo verde.
4. **Fluxo de recuperação:**
   - e-mail 1 → clicou? sim: +1 ponto e tag "e-mail 1"; não, após 1 dia: e-mail 2, que deve ter **copy e assunto diferentes** e até oferta diferente (ex.: "liberei aulas grátis") → clicou? → ... até o e-mail 5.
5. **"Clicou no e-mail" e "visitou a página" são coisas diferentes:**
   - "clicou" verifica o link daquele e-mail;
   - "visitou" verifica o histórico por qualquer caminho.
   - Combine os dois ("não clicou, mas já visitou a página de termos? segue").
   - Casos citados: uma empresa de crédito que considera "leu os termos" como filtro de qualificação; um software que encurta o e-mail para quem já viu a página de requisitos.
6. **Condições:**
   - **Valor do campo do contato:**
     - igual, diferente, contém (ex.: e-mail contém "@gmail.com");
     - data (atividade desde 1º de janeiro);
     - pontos = 0, porque o lead novo nasce com 0 (sequência de novo lead ou de lead antigo).
     - Melhor ainda é filtrar no segmento: "só entra quem merece estar na campanha".
   - **Possui e-mail válido:** verifica **se o domínio existe e tem registro MX**. Não abre conexão SMTP; é "a rua e o número existem", não "o morador está em casa". Elimina erros de domínio inválido (bounces da série 5.x de DNS). Se for inválido: DNC, ticket no HubSpot via n8n ou só WhatsApp.
   - **Membro de campanha:** já está ou já esteve na campanha X? Usos:
     - não sobrecarregar contato e Mautic (3 campanhas do mesmo produto = 15 e-mails, spam garantido);
     - ou exigir pré-requisito ("não passou pela de webinar? põe nela").
     - A verificação é **pelo ID** e vale mesmo com a campanha despublicada.
   - **Dispositivo** (desktop, smartphone, tablet): copy curta e link de loja de app para mobile; link de software de desktop para quem usa PC.
   - **Tags:** copy A para quem tem a tag "n8n", copy B para quem não tem. Também serve para pular etapas.
   - **Dono do contato.**
   - **Membro de segmento:** cliente recebe o link direto da live; não-cliente vai para a página de cadastro.
   - **Valor de campo de formulário:** em campanha de origem formulário, dá para checar um campo enviado mesmo sem salvá-lo no contato (raro).

**Pegadinhas e avisos dele**

- Editar uma decisão já criada às vezes dá "bugzinho" na tela.
- O segmento é o primeiro filtro. A condição dentro da campanha é o remendo quando o segmento não filtrou.
- "Capricho" é copy adequada para cada grupo, não landing page bonita.

**Comparação com ActiveCampaign:** (inferência)

- "Decisão com prazo" equivale a "Aguardar até... (com limite de tempo)" mais "Se/Senão".
- "Condição" equivale ao bloco "Se/Senão" sobre campo, tag ou automação.
- "Possui e-mail válido" não tem equivalente direto no AC.

### #F428 — Montando uma campanha de double opt-in (parte 1: teoria e desenho)

**O que ensina**

- **Opt-in:** a pessoa pede para entrar. **Double opt-in:** um e-mail intermediário pede a confirmação antes de qualquer outra entrega.
- **Histórico:** nasceu como defesa técnica contra e-mails digitados errado, bots e sabotagem. Esses casos geravam bounce e queimavam a reputação no SES, que era mais rigoroso em 2016 e 2017.
- **Hoje** a validação de e-mail (API, n8n) e o bounce por webhook em tempo real resolvem a parte técnica. O opt-in virou **medida de interesse e de qualidade da base**: quem nem confirma um material grátis tem expectativa de compra baixa.
- **Alinhamento de expectativa:**
  - "Entraram mil, confirmaram 400": planeje vendas sobre os 400.
  - Se a base ativa é 300 de 10 mil, a meta é sobre os 300.
  - Disparo em massa sem opt-in (o "10 milhões a 0,5%") é caminho de alto risco.
  - No SES, cerca de 10 marcações de spam em mil já geram alerta.
- **Contra o opt-in:** ele atrasa a entrega em públicos impacientes (ex.: e-book de ansiedade, quem vem do YouTube querendo o workflow agora). Pode matar o funil. Exemplo: um cliente de crédito cuja campanha "não funcionava", mas era porque ninguém clicava. Avalie caso a caso.
- **Opt-ins implícitos:**
  - agenda com horários só para o dia seguinte (quem marca está interessado);
  - formulário em etapas, uma pergunta por vez (Fluent Forms);
  - bot de triagem antes do humano;
  - **opt-in por assunto** (ex.: e-mail com botão "também quero receber sobre low-code").
- Não precisa botão "não": silêncio é não.

**Passo a passo / configurações**

1. **Campo personalizado** "opt-in e-mail" (alias `optin_email`), do tipo **seleção**, com 3 status:
   - **pendente** (padrão: todos, inclusive a base antiga, em branco conta igual);
   - **realizado**;
   - **não realizado** (passou pela campanha inteira e não clicou).
   - **Por que campo e não tag, segmento ou estágio:**
     - campo funciona no **conteúdo dinâmico** do e-mail (tag e segmento não);
     - facilita relatório no **Metabase** (taxa de abertura de quem confirmou × de quem não confirmou, sem join extra);
     - permite **opt-in por canal** (campos `optin_email`, `optin_whatsapp`).
   - Ele mostra 3 status. Na #F429 cita um 4º possível, "intermediário": não confirmou, mas abriu 10 ou mais e-mails.
2. Ponha o campo como **coluna na listagem de contatos** (Configurações > Contatos).
3. **Ativo "Confirma opt-in"** apontando para uma página de obrigado no seu site. Baixar o ativo = realizou o opt-in. Esse **link do ativo** vai em todos os e-mails que pedem confirmação.

**Pegadinhas e avisos dele**

- Opt-in não substitui validação de e-mail. Valide antes de mandar o primeiro e-mail.
- Quem confirma "deu um passo a mais". Quem não confirma continua recebendo, mas em outra "caixa" de expectativa e de métrica. Não misture os dois nas estatísticas.

**Comparação com ActiveCampaign:** (inferência) O AC tem double opt-in **nativo por lista**, com e-mail de confirmação automático, status "não confirmado" e bloqueio de envio. No Mautic tudo é montado à mão (campo, ativo, segmento, campanha). Em troca, o Mautic permite continuar falando com quem não confirmou e medir os dois grupos. No AC, contato não confirmado não recebe nada.

### #F429 — Montando uma campanha de double opt-in (parte 2: montagem)

**O que ensina:** separar em **duas campanhas** a captura do clique e o envio dos pedidos. Assim o opt-in pode ser obtido **por qualquer e-mail em qualquer momento** (newsletter, convite, gravação), não só pela sequência inicial.

**Passo a passo / configurações**

1. **Segmento "Baixou o ativo de opt-in":** e-mail não vazio (ele põe esse filtro em todo segmento, para barrar anônimo) **e** ativo baixado = "Confirma opt-in".
2. **Campanha "Aplica marcação de opt-in confirmado"**, origem no segmento acima:
   - ação "Ajustar pontos" **+10** (log "10 pontos por confirmar o opt-in");
   - ação "Atualizar contato": `optin_email = realizado`.
3. **E-mail de campanha "Preciso da sua confirmação"** (template onboard, texto simples): "confirme sua inscrição na minha **lista VIP** para receber os materiais exclusivos" e botão "Confirmar inscrição" com o **link do ativo**.
4. **Segmento "Contatos que não realizaram opt-in":** e-mail não vazio **e** `optin_email` **diferente de** "realizado". Isso pega branco, pendente e não realizado.
5. **Campanha "Realiza opt-in padrão"** (descrição: "realiza todo o processo de opt-in padrão"), origem no segmento do passo 4:
   - e-mail "tentativa de opt-in 1" (imediato) → espera 1 dia → "tentativa 2" → espera → "tentativa 3" → **espera 7 dias** → atualizar contato `optin_email = não realizado`.
   - Na aula ele repete o mesmo e-mail por didática. O recomendado é variar assunto e copy, mantendo o link do ativo.
6. **Saída automática:** quando a pessoa clica no ativo, a campanha 2 marca "realizado", ela sai do segmento do passo 4 e é **removida da campanha de envio** antes da próxima tentativa.
7. **Conteúdo dinâmico em newsletters e broadcasts:**
   - bloco com filtro `optin_email` **diferente de** "realizado" → parágrafo "**Importante:** muitas pessoas pararam de receber meus e-mails porque não confirmaram a inscrição. Clique aqui e confirme" (link do ativo), personalizado com `{contactfield=firstname}`;
   - conteúdo padrão (quem já confirmou) → só "Um abraço".
   - Varie o apelo por contexto: gravação ("algumas pessoas reclamaram que não recebem..."), workflows de n8n, lives. Funciona como "banner de confirme seu e-mail" que fica até a pessoa agir.

**Pegadinhas e avisos dele**

- Ele não publicou a campanha na aula para não disparar para a base.
- **Lei:**
  - **GDPR (Europa):** a caixinha de consentimento no formulário é obrigatória, e sem confirmação nada sai além do pedido de confirmação. A caixinha marcada já vale como opt-in, mas ele ainda pode testar com um "triple opt-in".
  - **LGPD:** "a maioria faz vista grossa por enquanto". O conselho é já coletar opt-in de toda a base (antigos com copy de "estamos nos adequando"), porque "uma hora o cinto aperta".
  - O Mautic grava data, hora e IP do clique.
- **Consultor:** a decisão sobre lista fria e single × double é do cliente. **Documente em ata e no contrato** que o cliente foi orientado e que a responsabilidade legal é dele. Pergunte a **fonte dos contatos** antes de começar.
- Truques para conseguir a confirmação:
  - trocar o opt-in por algo (link da live, série de vídeos exclusivos só por e-mail, desconto);
  - CTAs dentro do próprio e-book;
  - perguntar no form o que a pessoa quer receber (opt-in por assunto).
- **Reopt-in para desengajados** (6 meses ou mais na base, sem abrir): dê opção de sair, ou de sair só de um assunto ("parar de receber Mautic, continuar com n8n"). Melhor descadastro limpo que marcação de spam.

**Comparação com ActiveCampaign:** (inferência) No AC o equivalente "rápido" é ligar o double opt-in no formulário. O padrão "conteúdo condicional na newsletter para quem não confirmou" sai com **conteúdo condicional** sobre campo ou tag. A campanha que "remove quando a condição muda" sai com **Objetivo** ("Goal") no topo, ou condição de saída.

### #F430 — Montando uma campanha de boas-vindas (onboarding)

**O que ensina**

- **Onboarding** (boas-vindas, "welcome aboard") é o período em que você se apresenta, diz o que faz, como ajuda, quais os canais e horários, e "pega a pessoa pela mão".
- **Benefício duplo:**
  - relação com o lead;
  - **entregabilidade**: respostas ao e-mail sobem sua reputação no provedor. Remetente que só envia e nunca recebe resposta vira "broadcaster" e cai na aba Atualizações do Gmail.
- **Teste dele:** cadastrou-se nas landing pages que os alunos mandaram e **nenhuma fez onboarding**.
- **RankMath:**
  - e-mail 1, só texto, assinado pelo fundador: "obrigado, meu e-mail é pessoal, responda";
  - e-mail 2, dias depois: artigo útil (checklist de SEO);
  - e-mail 3: "meus e-mails estão sendo úteis?", com **opt-out sugerido** e pedido de feedback **sem link**, só respondendo. Ele chama isso de "**replybait**".
  - Nenhum fala de preço.
- **Buffer (2015):**
  - double opt-in e depois um **minicurso por e-mail** ("dia 1 de 7"), com vídeo, transcrição e links;
  - convite para curso grátis.
  - Ensinar a usar gera a dor ("quero agendar mais posts"), e aí o CTA de assinatura converte. Educar é melhor que empurrar o plano.
- **Casos:**
  - corretor de plano de saúde que fez onboarding longo pelo WhatsApp e "ganhou" de quem respondeu só uma vez;
  - empresa de CRM com campanhas que insistem até a pessoa executar a ação (clicar no WhatsApp da equipe, assistir o vídeo grátis);
  - vendedor de elevadores (ciclo de 6 a 12 meses) que **refaz o onboarding** periodicamente e tem e-mails por cidade (leis locais).
- **Regras:**
  - onboarding **sem venda** (a venda vem depois ou em paralelo);
  - se muitos perguntam a mesma coisa, o onboarding falhou em explicar (o caso dele: faltava o cronograma do curso);
  - um onboarding por produto (curso, consultoria, hospedagem) mais um geral;
  - onboarding de **pós-venda** também;
  - **re-onboarding** para quem sumiu ou para cliente antigo quando o produto mudou.
- **Métricas dele:** e-mail de boas-vindas geral com **53% de abertura**; e-mail de grupo do Telegram para compradores com 49%; e-mail transacional de acesso (usuário e senha) com 79%.

**Passo a passo / configurações**

1. Use o campo nativo **"data identificado"** (o dia em que o anônimo virou contato conhecido). Não use "data adicionado", que é o 1º registro, ainda anônimo. Outros: data modificada, data da última atividade.
2. **Segmento "Onboard 01 – contatos com 1 dia"** (categoria "onboard"): e-mail não vazio **e** data identificado **≤ "-1 day"** (data relativa, recalculada todo dia).
   - Motivo do 1 dia: no dia da entrada vai só o que foi pedido (o e-book). As boas-vindas chegam no dia seguinte.
3. **Segmento "Onboard 02 – contatos com 3 dias"**: data identificado ≤ "-3 day".
4. **E-mail de campanha** com nome interno **`onboard 01-01`** (onboard 1, e-mail 1; o seguinte seria `01-02`). Assunto "Bem-vindo ao [produto]". Corpo em texto:
   - apresentação ("eu desenvolvo a ferramenta, aberto a feedback");
   - lembrete de opt-in com conteúdo dinâmico (ver #F429).
   - Ele salva o e-mail primeiro e preenche depois ("é o Mautic, tenha ressalvas").
5. **Campanha "Onboard 01"**:
   - **reinício = não** ("trava para quem é esquecido"; boas-vindas e opt-in só uma vez);
   - origem no segmento Onboard 01;
   - ação **enviar e-mail 01-01 imediato** (o atraso já está no segmento).
6. **Segmento cumulativo × faixa:**
   - **"≤ -3 dias" é cumulativo:** pega quem tem 3 dias **e toda a base antiga**. Use quando quiser dar boas-vindas retroativas a todos, como ele fez num sistema novo para os beta testers.
   - **Faixa** (maior que X e menor que Y, ex.: "entre 8 e 9 meses"): pega só quem está naquele mês. O contato sai do segmento ao passar para o próximo. Ele mantém segmentos mensais (menos de 1 semana, menos de 1 mês, 2, 3... 12 meses, mais de 1 ano) que servem também de relatório.
7. **Regra de ouro:** **a janela do segmento limita a duração da campanha.**
   - Segmento mensal permite até cerca de 4 e-mails semanais.
   - Segmento de 3 dias não comporta 10 dias de mensagens, senão encavala com o segmento de 7 dias.
8. Variações:
   - campo personalizado de data (assinatura, fechamento, último orçamento) para onboarding sazonal ou de recomeço;
   - combinar com outro filtro (ex.: "3 dias **e** tem cupom": "vai perder seu cupom").
9. **Rodapé fixo com links-ativo** em todos os e-mails (vídeos grátis, WhatsApp, blog, planos de hospedagem, grupo do Telegram, agendar horário).
   - Cada clique revela a intenção: vídeo indica MQL do curso; hospedagem ou reunião cria **oportunidade no HubSpot via n8n** e marca uma tag no Mautic dizendo "tem negócio aberto".
   - Agendamento no Calendly também cria negócio pelo n8n.

**Pegadinhas e avisos dele**

- Sem o sinal de menos ("-1 day") o filtro vira uma data fixa e para de ser dinâmico.
- O Mautic 4 não mostra vários campos de sistema na ficha do contato ("data identificado" some da tela, mas existe no filtro).
- O e-mail transacional de acesso (usuário e senha) usa **tokens virtuais**: o n8n passa os valores na requisição da API, e a **senha nunca é salva** em campo do Mautic.
- Ele "zera" o Mautic todo ano (reimporta só contatos e campos) para não carregar processamento. Contato a mais custa processamento.

**Comparação com ActiveCampaign:** um aluno compartilhou **modelos de e-mail de onboarding do ActiveCampaign** e do LiveAgent como referência. Ele achou bons e vai pôr na referência da aula. (inferência) No AC a sequência de boas-vindas costuma ser uma automação única disparada por "inscreve-se na lista" com esperas internas. O modelo dele de **segmentos por idade do contato** se aproxima de segmentos por "data de inscrição" ou de campo de data com automação "baseada em data".

## 3. Fluxos prontos

**A. Gatilho de pontos com checkpoint (#F424)**

```
Pontos > Ações (globais):
  e-mail enviado ............ -1 (repetível)
  e-mail aberto ............. +2 (repetível)
  ativo X baixado ........... +1 (não repetível)
  formulário Y enviado ...... +1
  URL "/curso/*" 10 acessos . +5
Pontos > Gatilhos:
  ≥ 50 pts (aplica a existentes) → tag "chegou-50" → [opcional] e-mail "agende 15 min comigo" / e-mail p/ atendente
  ≥ 100 pts → tag "chegou-100" → enviar p/ integração (CRM)
Segmento "desengajados": tag chegou-50 E pontos < 20 → campanha de reaquecimento
```

**B. Campanha modular encadeada por tag (#F425/#F426)**

```
Segmento "Camp X – etapa 1" (tag camp-x-etapa-1)
  → Campanha X.1: e-mail 1 → espera 1d → e-mail 2 → espera 1d
       → tags: +camp-x-etapa-2, -camp-x-etapa-1
Segmento "Camp X – etapa 2" (tag camp-x-etapa-2)
  → Campanha X.2: e-mail 3 → ... → +camp-x-etapa-3
(variação rápida: "alterar campanhas → adicionar à X.2" a partir de segmento estático vazio)
```

**C. Recuperação por clique com checkpoints (#F427)**

```
Segmento → e-mail 1 (copy A)
  → decisão "clicou link /universidade*"
       sim (imediato) → +1 pt → tag "clicou-univ-email-01"
       não (após 1 d)  → e-mail 2 (copy B, assunto novo, oferta nova)
            → decisão "clicou"
                 sim → +1 pt → tag "clicou-univ-email-02"
                 não (após 1-3 d) → e-mail 3 ... até e-mail 5
```

**D. Filtro de entrada com condições (#F427)**

```
Segmento → condição "membro da campanha 'WhatsApp'?"
              sim → fim (não sobrecarregar)
              não → condição "possui e-mail válido?"
                       não → DNC (ou só WhatsApp / ticket via webhook n8n)
                       sim → condição "dispositivo = smartphone/tablet?"
                                sim → e-mail curto mobile (link loja do app)
                                não → e-mail completo desktop
```

**E. Double opt-in em duas campanhas (#F428/#F429)**

```
Campo optin_email: pendente (padrão) | realizado | não realizado
Ativo "Confirma opt-in" → página de obrigado

Campanha 1 "Realiza opt-in padrão"   (reinício: não)
  origem: segmento [email não vazio E optin_email ≠ realizado]
  → e-mail "Preciso da sua confirmação" (tentativa 1, link do ativo)
  → espera 1 d → tentativa 2 → espera 1-2 d → tentativa 3
  → espera 7 d → atualizar contato optin_email = não realizado

Campanha 2 "Aplica marcação de opt-in confirmado"
  origem: segmento [email não vazio E baixou ativo "Confirma opt-in"]
  → +10 pts → atualizar contato optin_email = realizado
  (efeito: sai do segmento da Campanha 1 e para de receber tentativas)

Toda newsletter/broadcast:
  bloco dinâmico [optin_email ≠ realizado] → "Importante: confirme sua inscrição" + link do ativo
  padrão → "Um abraço"
```

**F. Boas-vindas por idade do contato (#F430)**

```
Seg "Onboard 01" [email não vazio E data identificado ≤ -1 day]
  → Campanha Onboard 01 (reinício: não) → e-mail onboard 01-01 (imediato): apresentação + "responda" + lembrete de opt-in
Seg "Onboard 02" [data identificado ≤ -3 day]
  → Campanha Onboard 02 (reinício: não) → e-mail 02-01: conteúdo útil / canais
Variação por faixa (não pega base antiga):
Seg "Mês 8" [data identificado entre -9 month e -8 month]
  → Campanha (≤ 30 dias de duração) → até 4 e-mails semanais
Rodapé fixo em todos: links-ativo (vídeos, WhatsApp, blog, planos, Telegram, agenda)
  → clique em planos/agenda → webhook n8n → negócio no HubSpot + tag "tem-negocio"
```

## 4. Ideias-chave

- **Pense em módulos:** uma campanha por etapa, ligadas por tag, campo ou segmento. Edição, pausa, pulo de etapa e debug só são viáveis assim, por causa do snapshot.
- **Nunca monte uma campanha publicada, e clone sempre despublicado.** Publicar no meio da montagem trava quem já entrou numa versão incompleta. O clone tem ID novo e reenvia tudo para o mesmo segmento.
- **Segmento como origem, formulário só para "apenas novos".** Para encadear rápido use "alterar campanhas"; para encadear com rastreabilidade use tag.
- **Reinício exige remoção explícita; terminar não basta.** Decida "permitir reinício" antes de publicar. Em boas-vindas e opt-in, deixe "não".
- **Centralize o lead score em Pontos > Ações** e marque picos com tag pelos gatilhos. O score que cai a partir de um pico é o melhor sinal de desengajamento.
- **Decisão "clicou" vale mais que "abriu"**, e o prazo do ramo "não" é definitivo. Use tags por e-mail para descobrir com qual e-mail cada contato converte.
- **Opt-in como campo de status (pendente/realizado/não realizado) mais um ativo de confirmação** em todo e-mail via conteúdo dinâmico. Isso mede interesse, alinha expectativa e já prepara a base para a lei.
- **Onboarding em texto puro, sem venda, pedindo resposta.** Use segmentos relativos de "data identificado" e mantenha a campanha mais curta que a janela do segmento.

## 5. Duvidoso / datado

- **Versão:** tudo é Mautic 3/4 (aula de 2022). No Mautic 5 ou mais novo, a interface e algumas ações mudaram. Confira antes de reproduzir:
  - ação de pontos por clique;
  - atualizar campo com data atual ou token;
  - grupos de pontos;
  - nome exato das opções.
- **Cabeçalho do e-mail de marketing:** ele diz que o Mautic aplica um cabeçalho chamado "**Book**" (transcrição incerta) que sinaliza envio em massa. Provavelmente é `Precedence: bulk` ou `List-Unsubscribe`, mas ele mesmo disse que precisava testar. Também é incerto que o Outlook mostre a "exclamação" de prioridade.
- **Prioridade e tentativas:** a fala mistura "marketing = prioridade alta" com "prioridade alta fura a fila de frequência". Ele recomenda tentativas baixas (3 ou 1). Trate como (transcrição incerta) e confira na documentação.
- **DNC por bounce:** ele diz que o bounce é removível e, na mesma fala, que o hard bounce "fica vermelho e não se remove". O unsubscribe não deve ser removido. Confira no Mautic atual.
- **"Remover DNC" como primeira ação da campanha de entrada** (dica de aluno, que ele endossa por alto): é arriscado. Pode reabilitar quem pediu descadastro e violar a LGPD. (inferência) Restrinja ao DNC manual ou por inatividade, nunca ao unsubscribe.
- **Agendamento com horário e dias da semana:** houve bug no Mautic 2. No Mautic 3, um aluno não recebeu envio quando só o horário estava definido. Ele acha que marcar os dias é obrigatório. Teste antes.
- **Responder e-mail (caixa monitorada):** ele considera pouco confiável por causa de mudança de cabeçalho em Gmail e Microsoft 365.
- **"Book", "Mountbot" ("Maltibot")** e outros nomes de tela vêm de transcrição automática. Nomes como "Funnelytics" ("Funeolíticos") estão corrigidos pelo contexto.
- **Números de mercado** ("10 spams em mil já geram alerta no SES", "90% das falhas de SMTP são falta de crédito", "80% smartphone") são opinião ou experiência dele, sem fonte.
- **LGPD:** "a maioria faz vista grossa" e "a lei vai apertar" são comentários de 2022, não orientação jurídica.
- Ele também cita a "aula de CRM", a "aula de newsletter sequencial", o "tracking avançado" e o "módulo de entregabilidade" como aulas futuras. Esses assuntos não estão nesta faixa.
