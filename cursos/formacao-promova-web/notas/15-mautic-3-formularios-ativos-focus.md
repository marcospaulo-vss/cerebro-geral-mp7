---
tipo: nota-de-curso
curso: Formação Promova Web (Luiz Eduardo)
faixa: "#F417 a #F423"
atualizado: 2026-10-28
---
# Notas 15: Mautic 3, formulários, ativos e focus (aulas #F417 a #F423)
Volta para o [[cursos/formacao-promova-web/CURSO|curso]].

Lido das transcrições limpas do Whisper, todas por inteiro. Termos corrigidos pelo contexto ("Maltic/Malte/Mound" = Mautic; "N2N/Enotuene/Eno20" = n8n; "Chrome" = cron; "Captia" = captcha; "iBhook" = webhook; "Fox/focos" = Focus). Nomes de alunos, domínios e links do professor foram omitidos. As aulas são de 2022, com Mautic 4.4 na tela e comparações com o 3.

## 1. Resumo da faixa

Cinco aulas úteis e duas duplicadas:

- **#F417, #F419 e #F421 (Formulários 1 a 3):** formulário de campanha x autônomo, painel lateral (redirecionamento com tokens, publicação agendada, embed automático x manual, noindex, modo quiosque, temas), tipos de campo, validação e mensagem de ajuda, campo oculto, aba Comportamento (autopreenchimento, ocultar se já tem valor, mostrar após X envios) e a aba Ações (pontos, tags, segmento, gravar UTM, tirar do "não contatar", baixar ativo, e-mail ao contato/usuário, integração e "postar resultados" = webhook para o n8n).
- **#F422 (Ativos/Assets):** o ativo como redirecionador rastreado: registra o clique **antes** de redirecionar, mede interação com destinos externos (YouTube, Telegram, Calendly, checkout) e vira filtro de segmento.
- **#F423 (Focus/Pop-up):** os três objetivos do Focus (coletar dados, notificação, enfatizar link), gatilhos, frequência, estilos e o recado central: pop-up de formulário é o último recurso; teste e meça.
- **#F418 e #F420:** cópias de #F415 e #F416 (segmentação). Fora do escopo desta nota (ver seção 4).

O fio da faixa é a economia de cron e de campanha. O formulário autônomo faz sozinho o que antes pedia segmento + campanha. Esse trabalho roda no primeiro plano (servidor web), então só serve para volume baixo e sem picos de concorrência.

## 2. Aula a aula

### #F417 — Formulários do Mautic (Parte 01)

- **O que ensina:**
  - **Formulário é barreira.** Peça só o necessário, principalmente no primeiro contato (topo de funil): nome e e-mail. Sobrenome só serve se for usado; o certificado sai dos dados do checkout, porque no gateway de pagamento o comprador aceita dar tudo. Os outros dados vêm aos poucos (segundo webinar, e-book, outra landing). Casos citados: cliente advogado criminal cujo público não dava telefone; lead que xingou porque perguntaram empresa e cargo e ele estava desempregado.
  - **Telefone é outra permissão.** O e-mail é silencioso, enquanto WhatsApp e ligação "fazem barulho". Se não vai usar o telefone agora, não peça. Se for pedir, explique o uso e colete o consentimento: checkbox "aceito receber WhatsApp" gravado num campo booleano ou numa tag, consultado antes do disparo.
  - **Enriquecimento mal feito queima.** Exemplo: puxar a razão social e mandar "Olá, <sigla da empresa>"; mandar várias mensagens seguidas a 0 s de intervalo.
  - **Formulário do Mautic x formulário externo** (Elementor Pro etc.) não se conectam. O externo fala com o Mautic por API. Não crie o mesmo formulário nos dois lugares.
  - **Visual:** o Mautic entrega um formulário quase sem estilo, e quem formata é o tema do WordPress, um tema de formulário do Mautic ou CSS próprio. O professor tem modelos de CSS no GitHub (link não copiado).
  - **Campanha x autônomo** (decisão central):
    - *Formulário de campanha:* só serve de fonte de uma campanha. Injeta o contato direto nela e toda a lógica (pontos, e-mail, tag) mora na campanha. Limite: para entrar, é preciso preencher; não dá para colocar mil contatos já existentes nessa campanha.
    - *Autônomo* (o roxinho): não inicia campanha, mas executa ações próprias. Padrão dele: autônomo aplica tag → segmento filtra a tag (e outros filtros) → segmento inicia a campanha. "Acho que 100% dos meus formulários são autônomos." Os dois são cerca de 98% iguais; o autônomo tem mais ações.
  - **Primeiro x segundo plano:** ações do formulário (como enviar e-mail) rodam no servidor web, em tempo real. Com muitos envios no mesmo segundo (o exemplo foi cerca de 4 mil cadastros em 1 h), a memória pode estourar, e cada envio consome dezenas de MB por um ou dois segundos. O que pesa é a concorrência, não o total do dia. Em pico, mande o e-mail pela campanha (cron, segundo plano). Algumas hospedagens deixam a cron rodar de 1 em 1 ou de 2 em 2 minutos.
- **Passo a passo / configurações:**
  - Componentes → Formulários → Novo → escolher Campanha ou Autônomo.
  - **Nome** legível ("Interesse no curso X", "Inscrição no webinar Y"), nunca código. **Descrição** documenta a origem.
  - **Atributos** do formulário (name, class etc.): só para dev.
  - **Depois do envio:** permanecer no form (limpa), redirecionar para URL ou exibir mensagem. Recomenda **sempre redirecionar** para uma página de obrigado. A mensagem no topo parece erro, porque o usuário associa mensagem de formulário a validação. Aluno lembra que o redirecionamento também é o que permite disparar evento de conversão do Facebook e do Google.
  - **URL de redirecionamento com tokens do Mautic** como parâmetros (ex.: `?firstname={token}&email={token}`). Usos: personalizar a página de obrigado ("Obrigado, <nome>"), pré-preencher checkout (cita a Hotmart) ou gateway. No WordPress: plugin "URL Params" (shortcode) ou, no Elementor, tag dinâmica → **Parâmetro de consulta** (tipo GET), com texto antes/depois. Plugins de lógica condicional (Unlimited Elements, JetEngine, If-So) mostram ou ocultam seções conforme o parâmetro (ex.: `comunidade=sim`), o que também permite copy diferente por origem de anúncio. Não passe dado sensível (CPF) na URL.
  - **Categoria:** categorize (campanha, mês, Black Friday) para organizar.
  - **Publicado + datas de publicação:** o formulário só aparece dentro da janela (ex.: das 15h às 18h). O horário usado é o do servidor. Serve para abrir inscrição só a partir de uma hora.
  - **Embed automático (script) x manual (HTML copiado):** use o automático. Motivos: respeita publicado/despublicado (no manual o form aparece e dá erro ao enviar); toda edição vale na hora (o manual exige colar de novo); e é mais seguro contra bots, porque o `<form>` e a URL de envio não ficam no HTML cru e só aparecem depois da renderização. No Elementor, cole no widget **HTML**, onde o formulário deve aparecer.
  - **Desativar indexação de pesquisa = Sim** (padrão; deixe assim). Quem deve ser indexada é a landing, não a URL do formulário.
  - **Modo quiosque:** o Mautic rastreia **dispositivos**. Se várias pessoas preenchem no mesmo aparelho (evento presencial, tablet de captação, rede corporativa atrás de proxy/IP único), sem quiosque cada envio sobrescreve o contato anterior. Com quiosque ele ignora o dispositivo e cria um contato por pessoa, mas deixa de associar o aparelho ao lead. Fora desses casos, deixe **Não**: o envio é o momento em que o Mautic liga a navegação anônima anterior à pessoa.
  - **Estilo de renderização / tema:** temas nativos (ex.: Oxygen, Neopolitan) ou tema próprio. Baixe um tema em Configurações → Temas (zip), edite o `.css`, renomeie no `config` e suba de novo; um dev faz isso em uma ou duas horas. Um tema próprio padroniza todos os formulários.
- **Pegadinhas e avisos dele:**
  - Formulário de campanha prende a entrada ao preenchimento.
  - Ações do autônomo em pico de acessos derrubam o servidor web.
  - O plugin próprio dele de design do formulário no Elementor ("Mautic Form Designer", transcrição incerta) estava quebrado nas versões novas do Elementor.
- **Comparação com ActiveCampaign:** ele não faz. *(inferência)* O autônomo com ações equivale ao formulário do AC que já inscreve em lista e aplica tag; o "formulário de campanha" lembra a automação disparada por "enviou formulário". No AC não há cron para esperar, então o argumento de velocidade pesa menos lá.

### #F418 — DUPLICADA de #F415 (Segmentação de Contatos, Parte 01)

Só muda o cabeçalho; o corpo é idêntico (diff conferido). Não resumida aqui.

### #F419 — Formulários do Mautic (Parte 02): campos e comportamento

- **O que ensina:**
  - **Case o tipo do campo do formulário com o tipo do campo do contato.** E-mail → tipo e-mail (o navegador valida e autocompleta); data → tipo data (calendário e máscara); número → tipo número (bloqueia letras; setas sobem e descem); lista → "selecione". A validação de formato é do **navegador**, não do Mautic.
  - **Campo "selecione" ligado a um campo de lista do contato:** marque **"usar as opções do campo"**. As opções vêm do campo personalizado; mudar a lista no campo (incluir "nível 4", remover "nível 1") atualiza todos os formulários e os filtros de segmento de uma vez. Valor fora da lista do campo **não é gravado**. Padroniza a base.
  - **Faixa numérica (ex.: 5 a 10):** o Mautic não valida faixa nem tamanho; a única validação nativa é "obrigatório". Alternativas: JavaScript ou um "selecione" com faixas pré-definidas.
  - **Captcha nativo:** pergunta e resposta ("quanto é 1+1" → "2"). Funciona, mas é arcaico e irrita o usuário. Ele prefere filtrar bots no Cloudflare e deixar o formulário sem captcha.
  - **Campo URL:** exige `https://`; quem digita "site.com" é barrado. Só use com público que cola URL.
  - **Caixa de seleção para termos/LGPD:** obrigatória e com **"não salvar"** (sem campo de contato), funcionando só como trava. Ou mapeie para um campo de consentimento se quiser registrar o aceite.
  - **Campo arquivo** (desde o Mautic 3): limite de tamanho (ex.: 1 MB) e extensões (ex.: `.json`). Ruim para arquivar: os arquivos ficam na pasta pública, com nome codificado, difíceis de achar; o download fica num botão na linha do tempo do contato. Para receber arquivo, use outra ferramenta.
  - **Campo oculto:** grava um valor sem o usuário ver nem editar. Exemplos: "interessado em n8n = sim" em todo webinar de n8n; DDI fixo (+55) quando o público é só do Brasil; código de afiliado lido da URL por JavaScript; **página de conversão** ou referrer gravados por script; percentual de vídeo assistido preenchido via Tag Manager.
  - **Rótulo e copy do campo:** seja explícito ("Informe seu melhor e-mail"). **Não use valor padrão**: o usuário deixa o valor errado ("0 funcionários", "seu@email.com").
  - **Mensagem de validação** personalizada (em vez de "Isso é obrigatório"): "Preciso do seu e-mail para enviar o e-book".
  - **Mensagem de ajuda** (texto fixo sob o campo): previne o erro em vez de acusar depois. Use também para explicar o uso do telefone ("para receber pelo WhatsApp"; "um vendedor pode ligar"). A LGPD pede explicar por que o dado é pedido.
  - **Mapear para o campo do contato** (não do campo de empresa) no seletor de destino.
- **Aba Comportamento** (motivo pelo qual ele aceita o form "feio"; ele compara a "arroz, feijão e ovo"):
  1. **Sempre exibir** sim/não.
  2. **Autopreencher:** se o Mautic identifica o visitante (cookie, por exemplo depois de clicar num e-mail), o campo já vem preenchido.
  3. **Ocultar se já houver valor:** o campo existe mas não aparece para quem já tem o dado. Use quando não quer que a pessoa atualize o dado; ele prefere mostrar o telefone preenchido para a pessoa corrigir.
  4. **Mostrar após X envios** (perfil progressivo): no mesmo formulário reutilizado (ex.: o formulário padrão de webinars), pergunte site no 2º envio, cargo no 3º, "usa Mautic?" no 4º. Só conta envios **daquele** formulário.
  - Esses recursos só funcionam com o formulário nativo no **modo automático**. Plugins Elementor↔Mautic via API não necessariamente autopreenchem.
- **Pegadinhas e avisos dele:**
  - Não faça o contato preencher de novo o que você já tem: ou peça um dado novo, ou mande o link direto (ex.: Zoom) sem landing.
  - Material rico (relatório, e-book denso) justifica formulário longo; live comum não. Cita o Litmus (relatórios com 15 campos) e a RD.
  - POST externo direto no endpoint do formulário do Mautic tende a ser bloqueado (token CSRF). Use a API.
  - Dois formulários na mesma página: no Mautic 4 o automático aceita múltiplos. Para um botão que abre o formulário, faça um pop-up do Elementor Pro com o form do Mautic dentro, ou uma âncora.
  - Telefone e WhatsApp: esgote o e-mail primeiro (ex.: e-mails 1 a 3, depois WhatsApp no 4º) ou só mande direto se houve opt-in explícito. WhatsApp sem contexto vira bloqueio. A API oficial reduz o risco de bloqueio, mas "se fizer errado, bloqueia em qualquer lugar".
  - Telegram (canal = broadcast sem resposta; histórico visível para quem entra depois) x grupo de WhatsApp como "sala de espera".
- **Comparação com ActiveCampaign:** ele não faz. *(inferência)* O "mostrar após X envios" não existe nativo no formulário do AC; campo oculto e pré-preenchimento por parâmetro de URL existem lá também.
- **Desvio fora do tema** (meia aula): checkout próprio com Formcraft + Stripe e fluxo n8n (webhook da Hotmart/Stripe → cria usuário → libera curso → Mautic + HubSpot → e-mail de boas-vindas); renovação anual manual em vez de recorrência automática, para evitar estorno; e conselhos para reaquecer base fria: se reapresentar, fazer curadoria de conteúdo de terceiros por cerca de 15 dias antes de vender, storytelling e lives para descobrir o que o público quer.

### #F420 — DUPLICADA de #F416 (Segmentação de Contatos, Parte 02)

Só muda o cabeçalho; o corpo é idêntico (diff conferido). Não resumida aqui.

### #F421 — Formulários do Mautic (Parte 03): ações do formulário autônomo

- **O que ensina:**
  - A aba **Ações** (só no autônomo) executa tudo **durante o envio**, antes do redirecionamento. Economiza campanha e cron. Regra de desempenho: volume normal (ele tem cerca de mil cadastros por semana) cabe no formulário; campanha grande e concorrente vai para a campanha. Tudo que o formulário faz, a campanha também faz.
  - Dê **nome** a cada ação: ele aparece na linha do tempo do contato (ex.: "+2 pontos: baixou o e-book").
- **Ações, uma a uma:**
  1. **Pontuação da empresa:** pontos para a entidade empresa (B2B, pouco usado).
  2. **Pontuação do contato:** somar, subtrair, multiplicar ou dividir (ex.: ×2 para quem pegou cupom). É a entrada do lead score.
  3. **Alterar tags** (adicionar e remover; cria a tag digitando + Enter). O padrão dele em todo webinar usa três camadas: `webinar` (genérica) + `n8n` (tópico) + `integracao-n8n-whatsapp` (evento). Assim dá para filtrar "qualquer webinar", "webinar de n8n" ou "quem foi ao 1º, 6º e 7º". Remover tag, por exemplo: tirar `importado` de quem depois preencheu um formulário (virou lead de opt-in). Confissão dele: fez um lead magnet de aquecimento de IP de grande sucesso **sem tag** e precisou exportar os envios e reimportar para marcar.
  4. **Alterar segmentos:** coloca o contato direto num segmento (ignora o filtro) ou remove de outro. Ganha tempo e alivia o Mautic. Recomenda um segmento estático "Newsletter" alimentado por todos os formulários, para separar quem entrou por opt-in de quem foi importado ou entrou por API.
  5. **Gravar UTM:** salva utm_source, medium, campaign, term e content no contato (não sobrescreve: cada envio entra na linha do tempo). Depois dá para segmentar por UTM. Até o Mautic 3 a UTM só era gravada por formulário ou clique em e-mail; no **Mautic 4 o tracking normal já grava UTM**, até de anônimo. Ele usa o Campaign URL Builder do Google e campanhas padronizadas ("Webinar Mautic", "Webinar n8n"...). Diferença dita por ele: o Analytics mostra quantos; o Mautic mostra **quem**.
  6. **Remover da lista de não contatar:** quem já se descadastrou e volta a preencher um formulário não recebe nada sem essa ação. Recomenda colocá-la **em todos os formulários**.
  7. **Baixar ativo:** o download começa no envio. Ele desaconselha, porque e-mail falso basta para pegar o material. Mandar o link por e-mail garante e-mail real, contato salvo e uma abertura. Só funciona com ativo **local**.
  8. **Enviar e-mail ao contato:** sai na hora, sem segmento, campaign:rebuild e campaign:trigger. Pela cron seriam cerca de 3 × 3 min ≈ 9 min. Só lista e-mails do tipo **template/campanha** (não broadcast). Use para o que é sensível a tempo (confirmação, obrigado, e-book prometido "agora"). Ele mesmo prefere mandar pela campanha e reter a pessoa na página de obrigado com vídeo, artigos, grupo, outro material ou cupom, para registrar mais navegação. Mas, se o público é ansioso com o tempo, mande na hora.
  9. **Enviar e-mail ao usuário:** avisa alguém da equipe (vendedor, parceiro de co-webinar). Ele chama de jeito antigo de distribuir lead.
  10. **Enviar resultados do formulário:** o Mautic monta a mensagem com os dados do formulário e manda para endereços externos ou para o dono do lead. Também antigo.
  11. **Enviar lead para integração:** usa os plugins do Mautic (HubSpot, Pipedrive, Mailchimp, FullContact etc.). O plugin só cria ou atualiza o contato.
  12. **Postar resultados para outro formulário = webhook.** Coloque a URL de webhook do n8n, Make ou Zapier; há campo de autorização e **e-mail de alerta se o POST falhar** (n8n fora do ar ou workflow desativado). É o caminho que ele recomenda hoje: lá você cria negócio no CRM, avisa o vendedor no WhatsApp ou Slack, grava em planilha.
- **Pegadinhas e avisos dele:**
  - Não abuse: poucas ações por formulário ("cinco já não acho legal" em cenário pesado).
  - Identificação é por **dispositivo**: o PC fica identificado ao preencher, e o celular só ao clicar num link de e-mail ou preencher de novo. Por isso ele coloca CTAs de clique ("fale comigo no Telegram/WhatsApp") nos e-mails, para "cookiar" mais aparelhos. Limpou cookie, recomeça.
  - CRM não é espelho do marketing: só vai para o CRM quem está qualificado (pontuação ou pedido de contato), não quem só assinou a newsletter.
  - Página de obrigado não deve mandar a pessoa para fora (interação contínua, como o scroll infinito); ofereça o próximo passo ali.
- **Caso de aluno** (agência): webhook do formulário → n8n → mensagem no grupo de WhatsApp do cliente com o link do lead + e-mail + linha em planilha, com redundância de propósito para o vendedor não dizer que não viu.
- **Comparação com ActiveCampaign:** ele não faz. *(inferência)* Tags e lista na ação do formulário funcionam igual no AC. "Remover da lista de não contatar" não tem equivalente direto, porque no AC o descadastro é por lista e reinscrever exige um novo opt-in na lista. O webhook do formulário corresponde a automação "enviou formulário" → ação webhook.

### #F422 — Trabalhando com Ativos (Assets)

- **O que ensina:**
  - **Ativo = link redirecionador rastreado** (ou download de arquivo). Registra o clique **antes** e só depois redireciona. É o inverso do page hit, que precisa da página carregada com o script do Mautic. Serve justamente onde não dá para pôr tracking: YouTube, Telegram, WhatsApp, Calendly, LinkedIn, checkout, revista ou site de terceiro.
  - **Usos dele:**
    - Pesquisa de satisfação por clique (três links/carinhas = três ativos).
    - Link da aula ao vivo, um ativo fixo cuja URL ele troca todo dia para o Zoom novo. Assim segmenta quem comprou e nunca entrou.
    - Link do Calendly em todo e-mail. Cruzado com o campo "última consultoria", identifica quem viu a agenda e não marcou e dispara follow-up em dois dias.
    - Um ativo **por origem** para o mesmo grupo do Telegram (e-mail, site, Facebook, Meetup, webinar, app, WhatsApp), o que mostra por onde cada um entrou.
    - Link do webinar que leva ao Zoom antes da live e ao YouTube depois.
    - Ativo de "problema" (artigos de cache, cron, permissão) que marca candidato a cliente de hospedagem.
    - Funil de intenção: ativo da landing x ativo do checkout gera três e-mails diferentes (foi à landing e não ao checkout; foi ao checkout e não comprou; nenhum dos dois).
    - Ativo do arquivo do webinar: quem baixou o material além de assistir é o lead mais quente para o lançamento seguinte.
  - O Mautic chama o clique de "download" em todos os casos.
- **Passo a passo / configurações:**
  - Componentes → Ativos → Novo.
  - **Local:** sobe o arquivo (PDF, zip, planilha, imagem) e o clique baixa. Só ativo local funciona na ação "baixar ativo" do formulário e como **anexo** de e-mail (em provedores SMTP/API que aceitam). Anexo não tem rastreio de clique.
  - **Remoto:** URL de destino, que pode ser qualquer uma. Ele prefere hospedar PDFs no WordPress ou em CDN (ex.: Amazon) e usar remoto, porque muita gente não quer baixar arquivo, só ler no navegador.
  - **Título** (interno), **pseudônimo/alias** (vira o slug do link; mantenha curto, ex.: `lp-treinamento-n8n`) e **descrição** (documente para que serve).
  - **Idioma** (ele marca sempre; serve para variações de e-mail por idioma) e **categoria**. A categoria vai para as tabelas `assets` e `asset_downloads` e alimenta relatórios no Metabase. **Mudar a categoria depois não é retroativo**: os downloads antigos ficam sem categoria. Configure antes de publicar.
  - **Publicado + início/fim:** fora da janela o link não redireciona (ex.: Black Friday a partir de 00h). Normalmente ele prefere deixar ativo e mandar para outro lugar, para não perder o clique.
  - **Link gerado:** `<seu-mautic>/asset/<id>:<alias>`. É feio; encurte com Bitly ou um redirecionador do WordPress (Pretty Links, Redirection) para usar no **WhatsApp**. No corpo do e-mail use o link direto do ativo, sem empilhar redirecionamentos.
  - **Ativo com UTMs fixas para parceiro:** você controla as UTMs em vez de depender de o parceiro montá-las certo.
  - **Segmento:** filtro "Download de ativo" com incluindo / excluindo / vazio (nunca baixou nenhum) / não vazio (baixou algum). Exemplos: tag `ebook` sem download → reenvio; ativo → +10 pontos, tags ou campanha que manda para o n8n criar oportunidade para o vendedor.
  - Na tela do ativo: total de downloads e histórico por dia.
- **Pegadinhas e avisos dele:**
  - **Entregabilidade:** o redirecionamento em si não é problema (todo link do Mautic já é redirect). O problema é redirecionar para domínio em blacklist; confira na **Spamhaus DBL**. Aluno relatou piora com encurtador próprio, então evite cadeias de redirects no e-mail.
  - UTM: ele põe UTM nos links que **chegam** ao site, Analytics ou Mautic dele, não nos que saem para terceiros sem analytics (exceção: checkout tipo Stripe, que registra UTM).
  - Ele zera relatórios e itens do Mautic a cada início de ano, mas mantém a base (para ler o ano limpo).
- **Comparação com ActiveCampaign:** ele não faz. *(inferência)* No AC o equivalente é o rastreamento de link no e-mail ("clicou no link X") mais o site tracking; não há um "ativo" reutilizável fora do e-mail. Para medir um link no WhatsApp ou num post, o caminho no AC seria uma página própria com tracking ou um link com UTM. O ativo do Mautic é mais versátil nisso.

### #F423 — Trabalhando com Focus (Pop-up)

- **O que ensina:**
  - Focus = pop-up nativo do Mautic (Canais → Focus). Gratuito, contra o Elementor Pro e outros plugins pagos.
  - **Posição dele:** pop-up de coleta é "a última bala". Na experiência dele com o Microsoft Clarity, um dos pontos mais clicados do site era o **X do Focus**. Ele trocou para CTA de newsletter **no corpo do artigo** (template do Elementor injetado com o formulário do Mautic) e converteu mais.
  - Onde faz sentido: e-commerce (cupom), blog de textos curtos, saída da página, conteúdo com navegação contínua.
  - Onde evitar: **landing page** (concorre com o formulário principal) e logo na chegada.
  - Nunca dependa só do pop-up: mantenha um CTA fixo (final, sidebar, meio do texto), porque quem fecha o pop-up perde o caminho de conversão.
  - Modal e tela cheia podem gerar alerta no Search Console (interstitial intrusivo) e atrapalhar o SEO.
  - **Teste e meça:** ex.: mil acessos e três conversões no pop-up = tire o pop-up.
- **Passo a passo / configurações:**
  - **Nome e descrição; idioma; categoria** (vai para as tabelas de focus e `form_submissions`, útil no Metabase).
  - **Publicado + início/fim** (ex.: aviso de live das 8h às 18h).
  - **UTMs** aplicadas ao link do Focus; útil para pôr seu Focus no site de parceiro com as UTMs controladas por você.
  - **Builder:** URL do site para preview (às vezes falha por SSL ou frame; no Mautic 4.4 funcionou) e botão mobile.
  - **Objetivo:** (1) **Coletar dados** (formulário), (2) **Exibir notificação** (texto/HTML, sem formulário), (3) **Enfatizar link** (botão com URL; ele considera o melhor uso).
  - **Animação** sim/não (desligue para público sensível, ex.: epilepsia).
  - **Quando engajar** (escolha **uma** opção, com atraso opcional em segundos): ao chegar na página; ao rolar um pouco; ao rolar até o meio; ao rolar até o fim; **intenção de saída** (mouse sobe para fora da viewport). No celular a intenção de saída praticamente não funciona, então prefira rolagem. Calibre o atraso pelo tempo médio na página (Analytics/Matomo): se a média é 20 s e o atraso é 40 s, quase ninguém vê.
  - **Frequência:** toda página; **uma vez por sessão** (recomendado no mínimo); a cada 2 min, 15 min ou 1 h.
  - **Parar de engajar após a conversão** (enquanto o cookie identificar a pessoa).
  - **Estilo:** barra (topo ou rodapé; no topo cobre o menu), modal, notificação (canto) e página cheia (a pior). A barra tem opções de deixar ocultar, **fixa/"pegajosa"** (rola junto), **empurrar a página para baixo** (não cobre o rodapé) e tamanho médio/grande.
  - **Cores:** primária (contorno), texto, botão e texto do botão. Também título, subtítulo e fonte.
  - **Conteúdo:** modo básico (no-code), **editor** (com o token do formulário, `{focus_form}`, nome exato incerto; ele diz que "dá muito pau") ou **HTML/CSS** próprio (é renderizado dentro de um frame com o X em cima; desenhe considerando isso). Para customizar o CSS é preciso descobrir as classes do Focus.
  - **Instalação:** só por script (não há modo manual). Cole em qualquer lugar da página; a posição é definida pelo Focus, não pelo local do script. No Elementor use o widget HTML; para todo o site, ou por padrão de URL (blog x home x contato), use o **Google Tag Manager**. Página sem o script não exibe.
- **Pegadinhas e avisos dele:**
  - "Não use o recurso só porque a ferramenta tem."
  - Formulário em pop-up na chegada vira clique no X por instinto.
  - A intenção de saída dispara em quem só vai ao menu do topo.
  - O preview do builder pode não carregar (bug conhecido, melhor no 4).
- **Comparação com ActiveCampaign:** ele não faz. *(inferência)* O AC tem formulário do tipo "modal/floating bar/floating box" com regras de exibição mais simples; não tem notificação nem link enfatizado com UTMs automáticas e agendamento de publicação como o Focus.

## 3. Ideias-chave

- **No primeiro contato, nome e e-mail.** O resto vem por perfil progressivo ("mostrar após X envios") ou nos materiais seguintes, e o checkout pega o que falta.
- **Use formulário autônomo, não de campanha.** Ele aplica tag em camadas (genérica + tópico + evento), põe em segmento e grava UTM; o segmento inicia a campanha. Assim qualquer contato da base pode entrar depois.
- **Toda ação do formulário roda no servidor web.** Volume baixo cabe nele e economiza cerca de 9 min de cron; pico concorrente (vários envios por segundo) vai para a campanha.
- **Coloque "Remover da lista de não contatar" e "Gravar UTM" em todo formulário.** Sem a primeira, quem voltou não recebe nada; sem a segunda, você perde o "quem veio de onde".
- **Embed sempre automático, noindex = sim, quiosque = não** (exceto em aparelho compartilhado). Redirecione para uma página de obrigado que segure a navegação; não use mensagem na tela.
- **Para destino externo (YouTube, Telegram, Calendly, checkout), crie um ativo, um por origem.** O filtro "download de ativo" vira segmento, lead score e follow-up.
- **Configure categoria e idioma antes de publicar** formulário, ativo e Focus. A categoria não é retroativa e é ela que permite o relatório no Metabase.
- **Pop-up de coleta é o último recurso.** Prefira CTA no corpo do conteúdo ou o Focus de link/notificação, uma vez por sessão, com atraso, e meça no Clarity antes de manter.

## 4. Duvidoso / datado

- **Duplicadas:** #F418 é cópia exata de #F415 e #F420 é cópia exata de #F416 (só mudam o submódulo, a tag e o message_id do cabeçalho). Provável erro de upload ou numeração no canal de origem. A segmentação fica nas notas de quem cobre #F415/#F416.
- **Versões:** aulas de 2022 com Mautic 4.4. O comportamento "UTM pelo tracking normal só no 4", o bug de preview do Focus e "múltiplos formulários automáticos na mesma página no 4" podem ter mudado no Mautic 5/6.
- **WhatsApp:** a fala sobre a API oficial ("mil conversas grátis por mês, janela de 24 h cobrando só a primeira") está **datada**. A Meta mudou para cobrança por template/mensagem em 2025; não use como referência de custo.
- **Nomes incertos:** plugin dele "Mautic Form Designer"; token do formulário no editor do Focus; o plugin de shortcode "URL Params"; o livro citado o tempo todo ("Não Me Faça Pensar", de Steve Krug, pelo contexto); o livro de storytelling para copywriters (título não identificado).
- **Valores de referência dele, não regras:** cron a cada 3 min (≈ 9 min até o e-mail), cerca de 30 MB de memória por envio no servidor web, "mais de uma pessoa por segundo" como limite prático para ações no formulário.
- Ferramentas citadas que podem estar descontinuadas: Google Optimize (encerrado em 2023), Juno (pagamentos), plugin dele para Elementor.
