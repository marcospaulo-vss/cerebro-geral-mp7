---
tipo: nota-de-curso
curso: Formação Promova Web (Luiz Eduardo)
faixa: "#F431 a #F438"
atualizado: 2026-10-28
---
# Notas 17: Mautic 5, campanhas de e-book, webinar e newsletter e construção de e-mails (aulas #F431 a #F438)

Volta para o [[cursos/formacao-promova-web/CURSO|curso]].

## 1. Resumo da faixa

Oito gravações de aulas ao vivo do submódulo "Automação de Campanhas do Mautic", com muita conversa estratégica com alunos e a construção feita na tela (Mautic 4, layout antigo — ver seção 5).

- **E-book (#F431 + #F432, aula em duas partes):** e-book serve mais para reengajar a base do que para captar; duas campanhas (base primeiro, depois lead novo); perfilar por clique em vez de formulário; preferir página a PDF. No Mautic: formulário autônomo (+10 pontos, tag específica + global), ativo apontando para arquivo fora do Mautic, segmentos "pediu" e "baixou", e-mail com UTM, campanha de **4 tentativas** em horários diferentes e marcação final `baixou`/`nao-baixou` com −5 pontos.
- **Webinar (#F433 + #F434, aula em duas partes):** conhecer o tempo de reação da base antes de marcar data; segmentar e escrever copy por perfil; três segmentos (inscritos, participantes = clicou no ativo da sala, ausentes); **a trava do Mautic**: esperas relativas + despublicar a campanha de aquecimento na hora do evento; depois do evento o formulário redireciona direto para a gravação (ativo) e ausentes entram em campanha de recuperação; links de agenda e `.ics` em anexo.
- **Newsletter (#F435):** o snapshot da campanha impede "ir adicionando e-mails"; newsletter evergreen = campo `sequencia` + uma campanha por edição; newsletter datada = e-mail de segmento com janela publicar/despublicar; envio em levas; separar massa em outro sistema/segundo Mautic; alinhamento do MAIL FROM.
- **Construção de e-mails (#F436 a #F438):** parte 1 é conceitual (canal certo, multicanal, rastreamento, reputação); parte 2 mostra tipos de e-mail, "pendentes", não duplicação, editores, janela de envio, UTM padrão e teste A/B por `utm_content`, texto plano; parte 3 mostra tokens com valor padrão, conteúdo dinâmico, campo HTML por contato, imagens fora do Mautic, Mail Tester, MAIL FROM do SES e tokens globais.

## 2. Aula a aula

### #F431 + #F432 — 21. Montando uma Campanha para um E-book (aula em duas partes)

> As duas tags têm o mesmo título, mas **não são a mesma gravação**: #F432 começa exatamente na frase em que #F431 termina ("vamos supor que [uma aluna] contrata [um aluno]..."). #F431 é quase toda estratégia/discussão; #F432 tem o fechamento da estratégia e toda a construção no Mautic (Mautic 4, layout antigo).

**#F431 — estratégia (sem tela de Mautic)**

- **O que ensina:**
  - E-book não precisa rodar eternamente: ele usa o e-book dele "estrategicamente" (quando percebe muita gente com um problema) e liga/desliga a campanha. Conteúdo **evergreen** (não datado) pode ficar rodando; conteúdo datado não.
  - O e-book serve mais para **reengajar a base morta** do que para captar lead novo. Caso dele: e-book sobre aquecimento de IP rendeu poucos leads novos, mas enviado para um segmento da base (quem visitou páginas de SMTP/contato) deu ~80% de abertura, muitos cliques e clientes.
  - Regra: **sempre monte duas campanhas** — uma para a base que você já tem (copy de "conteúdo novo/prioridade para você") e outra para lead novo (tráfego/landing page, copy de apresentação). E mande **primeiro para a base**: é consideração com quem já está ali e dá uma métrica limpa.
  - Truque de métrica: **clonar o e-mail** — uma versão para a base, outra para os novos — para ter duas estatísticas de abertura/clique separadas; misturar públicos no mesmo e-mail "bagunça" o relatório.
  - "Gate" (portão): mandar a base passar de novo por formulário ou entregar direto? Discussão aberta. Ele descreve o padrão RD/Litmus/SparkPost: 1º formulário só com e-mail → e-mail com link → 2ª página com formulário maior (pré-preenchido pelo tracking) → material. Ele e os alunos acham exagerado ("too much"); o objetivo deles é garantir ao menos o **lead básico** (só e-mail) no 1º passo.
  - **Progressive profiling:** pedir pouco por vez, completar o perfil a cada interação. Preferência dele: perfilar pelo **clique** e não pelo formulário — índice clicável no e-book, links "checklist", "quero falar com vendedor", "estou precisando de X". Cada clique marca/qualifica sem formulário.
  - Sequência de qualificação por eliminação (exemplo "semana do Mautic"): e-mail 1 "como criar seu 1º segmento" (pega iniciante), e-mail 2 "Mautic vs RD" (pega quem compara), e-mail 3 "como migrar para o Mautic" (pega quem está em outra ferramenta), e-mail 4 "como resolver o problema de cron" (pega quem já sofre e pode comprar consultoria), e-mail 5 com CTA de consultoria. Quem pula um e-mail também informa algo.
  - Prefira **página (HTML) a PDF**: o PDF acaba o "Big Brother" no clique de download; a página deixa medir rolagem/% lido, cliques internos, tempo. Opção de um aluno que ele adotou: página com o conteúdo e, no fim, "baixe o PDF para guardar para sempre" (mais um sinal de interesse).
  - Multicanal: o mesmo texto do e-book vira artigo, vídeo (com capítulos = H1/H2 do texto), áudio/podcast, sequência de e-mails. Ele diz que hoje escreve artigo "para o Google" e o consumo real é vídeo.
  - Formulário ideal da landing page de e-book: título, capa do e-book, **um campo e-mail** com autocomplete do navegador, sem rolagem ("Não me faça pensar").
  - Ferramenta citada para transformar posts em e-book: Beacon (beacon.by) — plano free monta, mas não baixa PDF; pago ~US$ 50/mês (achou caro; sugere assinar um mês e produzir tudo).
- **Pegadinhas e avisos dele:**
  - O SMTP vira o "vilão" de tudo, mas campanha ruim, copy ruim e título ruim são a causa mais comum. IP dedicado/Postal (SMTP self-hosted) exige **aquecimento de IP** contínuo.
  - Pedir cargo ou bloquear Gmail/Hotmail no formulário de e-book é pedir demais para o momento; deixe para uma interação posterior (reunião).
- **Comparação com ActiveCampaign:** não faz. (inferência) A lógica "duas campanhas, base primeiro, e-mail clonado para métricas separadas" se aplica igual no AC.

**#F432 — construção no Mautic**

- **O que ensina:** montar a entrega do e-book com formulário autônomo + tags + segmentos + ativo + e-mail com UTM + campanha de tentativas com lead score, marcando quem baixou e quem não baixou.
- **Passo a passo / configurações:**
  1. **Tags:** uma específica (`ebook-aquecimento-ip`) e uma global (`ebook`). Opcional: tag de origem `form` (ele marca a fonte de todo contato: `form`, `hubspot`, `hotmart`, `monetize`...).
  2. **Formulário autônomo** "E-book aquecimento de IP": só campo e-mail, obrigatório, com mensagem de validação amigável ("Preciso do seu e-mail para enviar o e-book" no lugar de "isso é obrigatório"), **auto-preencher** ligado (Mautic preenche quem já é rastreado), não indexar, categoria do projeto, redirect para página de obrigado.
     Ações do formulário: **+10 pontos** (lead score), adicionar tags específica + global. Opcional: ação **"Enviar e-mail ao contato"** direto do formulário.
  3. **Formulário vs campanha para enviar o 1º e-mail:** pela campanha você espera 3 ciclos de cron (rebuild do segmento → rebuild da campanha → trigger da campanha); com crons de 5 em 5 min, ~15 min até o e-mail chegar. Pelo formulário é imediato, mas o redirect fica mais lento se o servidor for modesto e você perde a lógica de "abriu/não abriu" da campanha. Regra dele: **"quer rápido, manda pelo formulário."**
  4. **Segmentos** (nome com tracinhos, descrição preenchida): `leads-ebook-aquecimento-ip` (e-mail não vazio + tag do e-book) e, clonando, `leads-ebook-download` (tag + **download do ativo** do e-book). Assim separa "pediu" de "baixou". "Nome público" do segmento = nome exibido no centro de preferências (ex.: interno "clientes mala", público "clientes VIP").
  5. **Ativo (asset)** do e-book: sempre usar ativo, porque o download fica na linha do tempo do contato e vira filtro de segmento. Ele **não hospeda o PDF no Mautic**: aponta o ativo para URL remota (WordPress atrás de Cloudflare, CDN, Amazon) para não pesar no servidor nem no limite de tráfego da hospedagem; o ativo só registra o clique e redireciona.
  6. **E-mail de campanha** "Aqui está o seu e-book sobre aquecimento de IP" (assunto direto, sem erro), tema Trulli, **UTM**: source `newsletter`, medium `email`, campaign `aquecimento-ip`, content `ebook-aquecimento-ip`. Conteúdo diferente (ex.: `webinar-aquecimento-ip`) na mesma campanha permite comparar no Analytics/registro do contato qual material trouxe o resultado (ex.: agendamentos no Calendly vindos do e-book). Token `{contactfield=firstname}`; o link do ativo vai no texto (o slot de texto não aceita botão). Gerar a versão texto.
  7. **Campanha "Entrega e-book aquecimento de IP"** (sem permitir reentrada, para o contato não voltar ao e-mail 1 cada vez que preencher o form). Ver fluxo na seção 3.
  8. **Marcação final:** em cada "sim" de "baixou o ativo?", tag `baixou-ebook-aquecimento-ip` (opcional `interagiu-tentativa-1..4`). No último "não": **−5 pontos** e tag `nao-baixou-ebook-aquecimento-ip`.
- **Pegadinhas e avisos dele:**
  - Mautic desloga por inatividade; se aparecer o erro de **token CSRF** em loop ("CRF token" na transcrição), é sessão da tela diferente da sessão do Ajax: deslogar, limpar cookies, logar pela própria tela do Mautic e forçar recarga (Ctrl+F5).
  - No formulário de ativo o campo de cima é a URL, não o nome (ao contrário dos outros formulários do Mautic).
  - Só "abriu o e-mail" não basta para e-book: a condição deve ser **baixou o ativo**.
  - Não use "Alterar campanha" (mover contato direto para outra campanha): fica opaco. Prefira marcar uma tag (ex.: `campanha-whatsapp-ebook-aquecimento`) que alimenta o segmento da próxima campanha — tudo fica visível na ficha.
  - Quem baixa 30 dias depois continua com a tag "não baixou" — é proposital: o histórico mostra que ele **não respondeu dentro da janela da campanha**. Se muita gente baixa depois do fim, a campanha está curta para o "tempo" da base: alongue os intervalos (1 → 3–4 dias).
  - Campanha grande mas simples (só e-mail + condição) não precisa ser quebrada; quebre quando entrar multicanal (WhatsApp, webhook).
  - Ordem de envio por reputação: primeiro quem interage, depois os mornos, por último o "peso morto". Base fria importada nunca vai pelo IP/domínio oficial (caso de cliente que queimou um IP de 2 anos no primeiro disparo de um negócio novo).
- **Comparação com ActiveCampaign:** não faz. (inferência) No AC o equivalente é: form → tag → automação com "aguardar até" + condição de clique no link do e-book; sem ativo, o "baixou" vira clique em link específico ou visita de página com site tracking.

### #F433 + #F434 — 22. Montando uma Campanha para um Webinar (aula em duas partes)

> Mesma lógica: #F434 começa na frase em que #F433 para ("na parte de ações, como eu estou num formulário autônomo..."). #F433 = estratégia + começo do formulário; #F434 = ações do formulário, segmentos, ativo, campanha de aquecimento e a trava de despublicar, seguida de longa conversa sobre contratação de freela, ClickUp, Pomodoro, links de agenda e Calendly.

- **O que ensina:**
  - Webinar tem data: não dá para "ficar uma semana tentando entregar" como no e-book. A dificuldade não é montar no Mautic, é **conhecer o tempo de reação da base** (o que a marcação `interagiu-tentativa-N` da aula de e-book mede). Base dele: ~10 mil contatos, ~250 que aparecem em qualquer webinar; público dele lê e-mail em ~2 h; B2B pode precisar de 3 tentativas.
  - A receita pronta do YouTube ("uma semana antes, duas semanas antes") é ponto de partida com expectativa zero; o primeiro evento serve para medir. Exemplo de janela: semana 1 atinge todos; semana 2 só quem não se inscreveu.
  - Antes do evento, **segmente**: copy diferente por perfil (tag `agencia`, `saas`, `empreendedor`...) todas levando ao mesmo evento. Use o Metabase para ver dia da semana/horário com mais abertura.
  - Ao vivo vale mais que gravação (pergunta respondida na hora gera confiança e venda). Quem se inscreve e não vai geralmente indica falha de comunicação/autoridade — o webinar depende de relacionamento prévio (boas-vindas, onboarding, conteúdo).
  - Canal: WhatsApp para contato **segmentado** e com contexto (inscrito no evento) é incômodo médio/baixo; WhatsApp frio é alto risco (botão bloquear em destaque). Sugestão: mensagem com botões "Consegue participar ao vivo? Sim/Não"; quem diz não, não recebe mais; quem diz sim, recebe o link no dia.
  - **Um formulário por assunto ou por webinar:** se faz webinar toda semana do mesmo tema, use um formulário só (senão vira uma pilha de forms); formulário próprio só para evento grande/específico ou para webinar **evergreen** (sem data, sem "novidade", sem relógio na tela), que depois vira página indexada que manda direto para a gravação.
  - Página de obrigado é oportunidade: incorporar (embed) a gravação do webinar anterior, capas de outros materiais, link de agenda, grupo do Telegram — "interação contínua" (Não Me Faça Pensar). Não mande o lead para fora (Facebook/YouTube); incorpore na sua página, onde o Mautic continua rastreando.
  - Pode redirecionar o inscrito direto para a sala do Zoom (sala de espera) ou para a estreia do YouTube, para ele já ativar lembrete/sininho.
  - Formulário maior se justifica quando o material "custa" (ex.: webinar que resolve problema que seria consultoria): pedir site da empresa, nº de funcionários. "Valor do material x tamanho do formulário."
- **Passo a passo / configurações:**
  1. Tags: global `webinar` + específica `webinar-entregabilidade`.
  2. Formulário autônomo "Webinar Entregabilidade": e-mail obrigatório + auto-preencher, não indexar; ações: **+10 pontos** (mais que um clique, porque assistir exige esforço dos dois lados) e as duas tags.
  3. **Ativo "link para a sala – webinar entregabilidade"** apontando para o Zoom/YouTube: o clique nele = "participou".
  4. Três segmentos: **inscritos** (e-mail não vazio + tag), **participantes** (tag + download do ativo da sala) e **ausentes** (tag + excluindo o download do ativo). Opcional: incluir no "inscritos" as tags de webinars anteriores do mesmo tema (público cumulativo).
  5. Deixar o segmento **participantes despublicado** até o fim da live (segmento não tem data/hora; ligar manualmente depois do evento para não disparar campanha antes).
  6. E-mail 1 (agradecimento imediato): sempre com **data e hora do evento**; aproveitar para dar links diretos (gravações anteriores, ativo de um e-book) sem passar por formulário. No dia, pode editar um parágrafo para "já estamos ao vivo, entre por este link".
  7. Campanha **"Webinar Entregabilidade – Aquecimento – Inscritos"**: sem reentrada; e-mail 1 imediato; e-mail 2 após 7 dias (relativo); e-mail 3 após mais 7 dias. **Despublicar a campanha no horário de início do evento** — é a trava.
  8. Depois do evento: trocar o redirect do formulário para o **ativo** (que agora aponta para a gravação). Quem se inscreve a partir daí já cai como inscrito + participante; não existe mais "ausente" novo.
  9. Campanha para **ausentes** (como a de entrega do e-book): várias tentativas, cópias diferentes, dias diferentes, até ele clicar no ativo e migrar para "participantes". Participantes viram público para ofertas (ex.: cupom de Black Friday).
  10. **Link de agenda** (gerador de link "Add to calendar": título, local/link, fuso, início/fim, descrição "reserve um tempo... a gravação será enviada no mesmo dia") com versões Google, Outlook, Office 365 e arquivo **.ics**. O .ics sobe como ativo e vai como **anexo** do e-mail (Gmail/Outlook oferecem "adicionar à agenda").
- **Pegadinhas e avisos dele:**
  - **A pegadinha central:** com esperas relativas de 7 dias, quem se inscreve meia hora antes do evento receberia "aquecimento" uma semana depois do evento. Com data fixa é pior: quem entra depois da data recebe na hora todos os e-mails "atrasados". O Mautic não tem "esperar X dias, mas no máximo até a data Y". Solução: **datas relativas + despublicar a campanha de aquecimento no início do evento** e tratar pós-evento em outra campanha (modularizar).
  - Não permitir reentrada: um inscrito que volta por anúncio recomeçaria a sequência do e-mail 1.
  - Anexo depende do SMTP: (segundo ele) SendGrid só envia anexo em plano maior ("100 de grito" na transcrição = SendGrid, transcrição incerta), Elastic Email não envia, Amazon SES envia em qualquer plano. Teste; o link sempre funciona.
  - Plugin do HubSpot no Mautic sincroniza todo mundo e bagunça o CRM; ele envia para o HubSpot só quem vira oportunidade (via campanha/webhook, ex.: assistiu os 5 webinars → cria negócio), e daí em diante o contato é manual e "enriquecido" pelo vendedor.
- **Comparação com ActiveCampaign:** não faz. (inferência) No AC a trava existe nativa: "Aguardar até data/hora" e "Aguardar até condição" com limite; e dá para encerrar a automação por meta (goal). A gambiarra de despublicar não é necessária lá.

### #F435 — 23. Montando uma Campanha de Newsletter

- **O que ensina:**
  - **Por que não "uma campanha só, adicionando um e-mail por semana":** o Mautic tira um *snapshot* da campanha quando o contato entra; e-mail acrescentado depois não roda para quem já estava dentro, só para quem entrar daí em diante. Newsletter no Mautic exige outro desenho.
  - A newsletter "clássica" (pacote de links do blog para a base inteira) perdeu efetividade para ele (a Powertic parou): sem segmentação, o leitor recebe assunto que não pediu. A "newsletter 3.0" é **por tópico, pedida pelo leitor** (ex.: Revue, plataforma ligada ao Twitter; compilado semanal do Laravel por e-mail/Telegram).
  - Newsletter que funciona (Litmus Weekly, Holistic Email Marketing, MongoDB, depoimento de uma aluna jornalista, que opera newsletters de um jornal e de clientes): **começa com algo de valor** (convite para evento, material para download, aula liberada) — reduz o impulso de marcar spam — e depois vem a lista de artigos. Estrutura citada pela aluna: tema principal → desdobramentos → final mais leve. Formato texto, links no meio da frase com resumo reescrito para e-mail (não colar título/thumbnail do post), "leia mais" no texto em vez de botão grande. Newsletter com nome de marca (ex.: "Litmus Weekly") cria expectativa de recebimento.
  - **Separar a operação de massa:** Mautic é ótimo para *drip* (sequência por gatilho); para disparo em massa, considere outro sistema (Mailchimp sincronizado via n8n) ou **um segundo Mautic** com SMTP descartável (self-hosted tipo Postal) para newsletter/base fria, e o Mautic "nobre" com SendGrid para entrega de e-book, vendas e reuniões. O descadastro da newsletter fica no outro sistema e não mata os transacionais; se queimar IP lá, não afeta cá. O Mautic de massa serve para levar a pessoa a uma landing page; quem converte entra no Mautic principal. A Powertic vende planos que permitem mais de um Mautic exatamente para isso.
  - Domínio separado para campanhas de risco (ex.: `marca.net` para testes, ou domínio com nome do produto). O pior cenário não é IP queimado (troca-se o IP), é o **domínio em blacklist** (DBL) — aí nenhum provedor entrega.
  - Conteúdo sensível (política, sexo, saúde, cripto/finanças com valores) é barrado pelas políticas de SendGrid, SES, SparkPost, Elastic Email; nesses casos só self-hosted.
  - Alguns enviam newsletter **sem pixel de rastreamento** (teoria de que pixel piora entrega) e medem só por UTM no site; registram apenas unsubscribe, bounce e complaint.
  - Tipos de newsletter que ainda vendem: curadoria/clipping paga (ações, política, no-code, "guia de preços da 25 de Março" de um cliente que vende excursões).
- **Passo a passo / configurações:**
  - **Modelo A — newsletter evergreen sequencial (todo mundo começa da edição 1):**
    1. Campo personalizado `sequencia_newsletter` (deveria ser número; no Mautic 4.4 a criação de campo booleano/número estava com bug e ele criou como texto).
    2. Segmento `newsletter-seq-0`: e-mail não vazio + `sequencia_newsletter` **vazio** (nunca recebeu nada).
    3. Campanha `newsletter-seq-001`: enviar e-mail "edição 01" (opcional: só em terça-feira, restringindo dias/horário no bloco) → esperar 7 dias → **Atualizar contato** `sequencia_newsletter = 1`.
    4. Segmento `seq = 1` → campanha 002 envia a edição 2 → espera 7 dias → grava `2`. E assim por diante: **uma campanha por edição**.
    5. Você só vai acrescentando edições na ponta; quem entra hoje começa na 1. Com 30 e-mails, dá um a cada ~10 dias por um ano; 52, um por semana. Edição que ficou datada é simplesmente removida da sequência.
    6. **"Opt-out falso"** da sequência: link que é um ativo; segmento de quem baixou o ativo → campanha grava `sequencia = -1` (sai da newsletter, mas continua contato ativo, sem "não contatar").
    7. O campo dá relatório de graça: quantos contatos estão em cada edição; se o engajamento cai a partir da edição N, ajuste o espaçamento.
  - **Modelo B — newsletter datada (broadcast):** e-mail **de segmento**, segmento escolhido, assunto ("Newsletter 001"), UTM (source `newsletter`, medium `email` — ou medium = nome da lista), e preencher **Publicar em / Despublicar em** (janela de envio: ex. começa dia 22 às 16h, para dia 23). Quem entrar na base dentro da janela também recebe; depois do "despublicar", nunca mais (evita mandar "festa junina" em dezembro). Disparar pelo cron é mais rápido que pelo botão da interface.
  - **Envio em levas** para proteger reputação: primeiro segmento de quem abriu nos últimos 3–6 meses, depois o resto da base, por último quem não interage há um ano; ou "picadinho" segunda/terça/quarta. Caso da aluna jornalista: disparo oficial na terça, reenvio na quarta para quem não abriu, quinta para quem não abriu nenhum (o 3º ainda dá ~13% de abertura, contra 25–27% do 1º).
- **Pegadinhas e avisos dele:**
  - Remetente com subdomínio de envio (ex.: o Litmus envia de um subdomínio `e.` do próprio domínio) para **alinhamento DKIM/SPF**. No Amazon SES, se não configurar o *MAIL FROM* customizado, o envelope sai com domínio da Amazon e a Microsoft (Hotmail/Outlook) tende a não entregar. Domínio raiz igual nos dois = aceito.
  - Link quebrado em e-mail (caso real de e-mail do MongoDB): se o link for um **ativo**, troca-se o destino depois do disparo e quem clicar a partir dali vai ao lugar certo; mande errata só para quem clicou antes da correção.
  - Base herdada sem opt-in (caso da aluna jornalista): spam e bounce altos, domínio de envio "sujo além da recuperação". Solução que funcionou: bloco dinâmico no topo "Você está recebendo porque a empresa X informou seu interesse em Y" por 4–5 meses.
  - Links: não há limite de quantidade; verifique se os domínios linkados não estão em blacklist (consulta no Spamhaus). Esconder URL atrás de texto é o padrão; exceção: link "estranho" de terceiro (ex.: `t.me`) às vezes é melhor mostrar.
  - Bug do Mautic 4.4 citado: criação de campo booleano falhando ("Esse formulário não deve conter campos adicionais").
- **Comparação com ActiveCampaign:** não faz. (inferência) No AC a newsletter datada é uma Campanha (broadcast) agendada para lista/segmento; a evergreen sequencial é uma automação única onde **e-mails adicionados ao final** são recebidos por quem ainda está no fluxo — o AC não tem o problema do snapshot, então o truque do campo `sequencia` + uma campanha por edição é específico do Mautic.

### #F436 — 24. Construção de E-mails – Parte 01

- **O que ensina (aula conceitual, sem configuração no Mautic):**
  - E-mail é barato (SES ~US$ 1 por 10 mil) e universal (todo mundo precisa de e-mail para ter celular/app), mas **não serve para tudo**. Ele usa Telegram para mandar o link diário das aulas; e-mail para convite de webinar e texto longo (curso explicado em 10–12 parágrafos) com links rastreados.
  - Hoje o e-mail é **canal de notificação e primeiro contato**. Quando o lead "levanta a mão" (clicou, preencheu interesse), mude de canal (WhatsApp, bot de conversa, consultor). Para conversar, use bot, não e-mail.
  - Multicanal: o texto longo vai por e-mail; para quem clicou, um reforço curto no WhatsApp (3–4 parágrafos). O site também é canal (Focus Items). Muitos contatos marcam "não contatar" no e-mail e continuam consumindo no site — só e-mail = nunca fala com eles.
  - Rastreamento: o Mautic aplica token em **cada link** (cada contato tem seu link) e pixel de abertura (GIF 1×1). Em SMS/WhatsApp/Telegram o Mautic trata tudo como "mensagem de texto" (abstração): **só mede clique, não abertura** (há um pull request antigo para marcar mensagem como lida). O link rastreado é longo — esconda em botão/preview com thumbnail no WhatsApp ou recursos do Telegram.
  - Usos além de vender: enquete por clique (três assuntos de live no e-mail; o mais clicado ganha), observar comportamento (caso real: comprador que consumiu todo o curso em um dia e pediu reembolso; o Mautic no app mostrou isso).
  - E-mail tem valor de prova (comprovação de envio/leitura) — informação importante, mande também por e-mail.
  - E-mail sobrevive a banimento: se a Amazon bloqueia, vai para SendGrid, depois SparkPost, depois self-hosted — diferente de WhatsApp/Facebook. Por isso política, conteúdo adulto e medicina alternativa preferem e-mail. Mas o **SpamAssassin** pontua conteúdo e estrutura, e cada provedor aplica regras diferentes (fintech com valores em R$ e frações, farmácia com nome de composto caem em filtro).
  - **Reputação:** medida por quem recebe, como você trata bounce, frequência e interação. Hotmail usa a interação interna do Outlook: muito envio sem leitura degrada até "não entrega mais nada". Gmail, Hotmail, Yahoo e provedores nacionais antigos (BOL, UOL, IG, transcrição incerta) se comportam de modo diferente. iCloud é rigoroso com conteúdo sensível.
  - Lista de terceiros/importada: mesmo validando bounce, derruba a entrega para quem já recebia bem. O maior risco não é a LGPD, é o provedor e o botão de spam. Caso: empresa grande perdeu o domínio de anos por blacklist de domínio.
  - "O SMTP não é o problema": quem vende é a pessoa te conhecer e querer o produto; trocar de ferramenta (RD, Mautic) não conserta lista ruim.
- **Passo a passo / configurações:** nenhuma (ele adia tipos de e-mail, tokens e configurações para a parte 2).
- **Pegadinhas e avisos dele:** antes de fechar consultoria de e-mail, pergunte **o que o cliente manda** (conteúdo define provedor viável). Não coloque todos os provedores "no mesmo saco".
- **Comparação com ActiveCampaign:** não faz. (inferência) Tudo aqui é independente de ferramenta; no AC vale o mesmo, com a diferença de que o envio é pela infraestrutura compartilhada do AC (não dá para trocar de SMTP para fugir de bloqueio).

### #F437 — 25. Construção de E-mails – Parte 02

- **O que ensina:** a tela de e-mails do Mautic, os dois tipos de e-mail, editores, e todos os campos do formulário de e-mail (Mautic 3 e 4).
- **Passo a passo / configurações:**
  - **Listagem:** ícone de pizza = e-mail de segmento (broadcast). Badges: enviados, lidos, % de leitura e **pendentes** = contatos que entraram no segmento depois do envio (novos ou que passaram a casar com o filtro). Não é erro. Para mandar só a eles: abrir o e-mail → **Enviar** (vai só para os pendentes; o Mautic mostra sempre "um a mais", bug visual). Se o e-mail era datado (promoção vencida), ignore.
  - **E-mail de segmento nunca duplica:** o Mautic compara o ID do contato com o ID do e-mail; trocar ou somar segmentos não reenvia para quem já recebeu (contato em dois segmentos recebe uma vez). **Clonar gera ID novo** → o clone vai para todo mundo de novo.
  - **Despublique** e-mails que já cumpriram o papel (inclusive os expirados, com relógio vermelho): o cron continua processando e-mails publicados com data, consumindo CPU/memória.
  - Colunas novas no Mautic 4: criado em, modificado em, autor. Ações em massa (editar, clonar, enviar, apagar).
  - **Apagar e-mail:** no Mautic 3 a estatística de envios ficava na tabela de enviados (só zerava o ID); no **Mautic 4 apagar o e-mail apaga também o histórico de envios** (cascata). Despublique em vez de apagar se quiser manter estatística.
  - **Dois tipos:** **Template** (usado por campanha, ação de formulário, API — o "drip") e **Segmento/broadcast** (escolhe segmento; envio manual pelo botão ou agendado). São 99% iguais; a diferença é o campo de segmento. Pegadinha comum (a aluna caiu): e-mail de segmento **não aparece** na lista do bloco "Enviar e-mail" da campanha — clone escolhendo o tipo template.
  - **Temas e editores:** Mautic 4 usa **MJML** como padrão; o Twig virou legado e sai no Mautic 5 (templates antigos em Twig param). Modo **código** (cola HTML pronto de Topol, Unlayer, Dragit, Bee Free — "BeFree"/"Drag It"/"One Layer" na transcrição); modo tema + **builder GrapesJS**. O Grapes é "pato" (propósito geral): bom para e-mail textual; responsividade depende do **tema**, não do editor (Blank não é responsivo; Brienz se sai melhor). Editor externo traz continuidade (mesmo HTML serve no Mautic, RD, AC), trabalho em equipe, blocos salvos. Ele prefere Topol; o próprio e-mail dele é tema sem margens, só texto + link azul ("parece que abri meu e-mail e mandei").
  - **Campos:** Assunto (o que o lead vê) x Nome interno (ex.: `campanha-dia-dos-pais-2022`); categoria (sempre — ajuda relatório no Metabase); **idioma + "tradução de"** (cria variações por idioma; o Mautic manda a versão do idioma do contato, ou a padrão).
  - **Publicar em / Despublicar em** (janela de envio): sem data, broadcast só sai pelo botão (tela aberta, servidor web sofrendo com 100 mil e-mails); com data, o cron envia sozinho (relógio amarelo = agendado; vermelho = janela vencida). Despublicado com data = não sai e o cron ignora. **Em e-mail de campanha, a janela do e-mail prevalece:** se a campanha tentar enviar fora dela, dá erro — trava útil para equipes (quem cria o e-mail limita até quando ele vale).
  - **Unsubscribe feedback form** e **Preference center** (landing page do Mautic onde o contato escolhe segmentos/frequência): instáveis no Mautic 3, melhores no 4, "não ponha a mão no fogo". Alternativa: página própria no WordPress que, via API/n8n, atualiza tags/campos ou marca "não contatar". Não crie barreira para sair: quem não acha a saída clica em spam. Depois de importar lista, deixe o descadastro direto.
  - **UTM padrão do e-mail:** aplicada a todo link sem UTM (link que já tem UTM é preservado). Convenção dele: source = plataforma (`newsletter`/`mautic`), medium = `email`, campaign = nome da campanha (ex.: `universidade-mautic`), **content** para distinguir links do mesmo e-mail. Exemplo de **teste A/B por conteúdo**: três chamadas no mesmo e-mail (texto + botão A, botão B, foto da praia + botão C) para o mesmo destino, cada uma com `utm_content` próprio; o Analytics mostra qual "pescou" mais e quem clicou na praia recebe e-mail seguinte sobre a praia. O Mautic 4 grava UTM na linha do tempo e permite segmentar por UTM. Exige Google Analytics no site para valer.
  - **Preheader** (pré-cabeçalho): o Mautic não tem nativamente; precisa vir no tema ou no HTML do editor externo (texto oculto). Sem ele, o cliente de e-mail usa as primeiras palavras ou o `alt` da primeira imagem.
  - **Aba Avançado:** From name/From address por e-mail (no Mautic 3 o override não funcionava, corrigido no 4); Reply-to; BCC; **anexos** (ativos locais — depende do SMTP; Amazon, SparkPost e SendGrid aceitam); **texto plano → "Auto Generate"**.
  - **Texto plano é obrigatório na prática:** o e-mail é multipart (HTML + texto); Hotmail/iCloud e filtros usam a versão texto; mandar sem ela "dá um coringa ao provedor". Regenere a cada edição (no Mautic 3+ em branco ele gera; SendGrid e Elastic Email também podem gerar no servidor; SES não mexe). Os **links do HTML têm de estar no texto**.
- **Pegadinhas e avisos dele:**
  - Anexo não é rastreável; prefira ativo/link. Exceção válida: manual de produto (arquivável, não quebra).
  - Busca de contatos com duas tags ao mesmo tempo (interseção) **não funcionou** na tela de contatos — tentaram vírgula, parênteses, `or`, `+`; ficou sem solução (sugestão de abrir issue).
- **Comparação com ActiveCampaign:** cita o AC só como exemplo de migração (gente vai do AC para o Mautic e volta) — motivo para montar e-mail em editor externo. (inferência) "Pendentes" não existe no AC: lá a campanha (broadcast) é um envio único; o equivalente do "drip" é a automação.

### #F438 — 26. Construção de E-mails – Parte 03

- **O que ensina:** personalização (tokens, valor padrão, conteúdo dinâmico, campo HTML), imagens e links, teste no Mail Tester, alinhamento do MAIL FROM no SES, e tokens globais (ver na web, descadastro, assinatura, dono do contato).
- **Passo a passo / configurações:**
  - **Token de campo:** `{contactfield=alias}` (ex.: `{contactfield=firstname}`, `{contactfield=grau}`). Desde o Mautic 3.1, `{leadfield=...}` foi aposentado (e-mails antigos quebraram). O *alias* do campo é o que vai no token (faça uma "colinha"; o atalho de inserir token no builder sumiu).
  - **Valor padrão com pipe:** `{contactfield=firstname|amigo}` — se vazio, usa o padrão. Sem pipe, fica vazio ("Olá, , tudo bem?"). Por isso, campos que podem aparecer no corpo devem ter **valor padrão** no cadastro do campo. Tokens não deixam o envio mais lento (contato é carregado uma vez). Teste se o pipe funciona no assunto (aluno ficou de testar; transcrição sem confirmação).
  - **Não há `if` no corpo** (o plugin de condicionais em Twig acabou no Mautic 3+). A saída é o bloco **Conteúdo Dinâmico** do builder: conteúdo padrão + variações com filtro por campo do contato (ex.: booleano = true → variação 1; pontos ≥ 10 → variação 2; nenhuma → padrão, que pode ficar vazio). Uso real de aluno: um bloco por "dor" do lead em vez de vários e-mails. Exemplo dele: aluno do curso de Mautic vê oferta do curso de n8n e vice-versa; cliente ativo vê "você não paga o curso".
  - **Campo "Área de texto" com "Permitir HTML"** (Mautic 4): grava um trecho HTML por contato (via API/n8n) e injeta com `{contactfield=assinatura_consultor}` — ex.: assinatura HTML do consultor responsável, ou recomendação de produto personalizada calculada fora (n8n/Make) e salva no contato.
  - **Campo data** sai no formato americano no token; plugin para formatar existe, mas ele evita plugin em área crítica (envio).
  - **Imagens:** não suba imagens no Mautic. Cada abertura = 1 requisição do pixel + 1 por imagem servida pelo Mautic (8 mil envios × 50% abertura × 3 = 12 mil requisições). Servidor sobrecarregado deixa de **registrar aberturas** — causa real de "minha taxa de abertura caiu". Hospede no WordPress atrás de Cloudflare, ou S3/CDN; comprima (TinyPNG). Bônus: e-mails antigos continuam carregando imagem anos depois (exemplo da Apple). Em projeto para cliente, deixe as imagens em local que o cliente controle. **Evite WebP** em e-mail (quebra); use PNG/JPG. SpamAssassin olha a **proporção imagem x texto em peso**.
  - **Links:** cheque domínios de todos os links (inclusive de terceiros/afiliados) no Spamhaus (check.spamhaus.org / DBL). Evite encurtador público (bit.ly): o domínio compartilhado pode estar em blacklist (caso About.me). Encurtador com **domínio próprio** (Bitly com domínio custom, plugin Pretty Links no WordPress) não é tratado como encurtador.
  - **Mail Tester (mail-tester.com):** copie o endereço que o site dá → no e-mail do Mautic, **Enviar exemplo** para ele → ver nota. ≥ 9 ok; 8 "manda e finge que não viu"; abaixo disso, problema. Ele mostra SPF/DKIM/DMARC, conteúdo (sem iframe/JS), encurtadores, cabeçalho `List-Unsubscribe` (o Mautic põe sozinho), links quebrados e blacklists. Em **envio de teste**, "ver na web" e "descadastro" aparecem quebrados — normal (teste não tem contato associado). Blacklist em **IP compartilhado** (SES rotaciona IPs) é momentâneo; em **IP dedicado** é grave. SpamAssassin tem 700+ regras (até link de baixo contraste perde ponto).
  - **SES — MAIL FROM customizado:** no console do SES → domínio → *Custom MAIL FROM* → subdomínio (ex.: `ses.seudominio`/`mailer`) → publicar no DNS o **MX** e o **TXT (SPF)** que ele fornece **para o subdomínio** (não mexer no SPF da raiz) → marcar como padrão. Sem isso o envelope-from fica na Amazon e o alinhamento DMARC falha (resolvido ao vivo para dois alunos).
  - **Configurações > E-mail settings:** texto do `{webview_text}` ("Problemas para ver este e-mail? Clique aqui", traduzir) — se alguém precisa clicar, o e-mail está errado; `{unsubscribe_text}` — obrigatório por lei e para reputação (melhor sair limpo do que pelo botão de spam); `{signature}` com `|FROMNAME|` dinâmico. Opção **"Mailer is owner"**: contatos com dono recebem com o remetente do dono (ex.: a vendedora) e a assinatura acompanha via FROMNAME. Tokens de contato dentro da assinatura global aparentemente não renderizam (aluno não conseguiu pôr o e-mail do contato no rodapé de compliance).
- **Pegadinhas e avisos dele:** listadas acima; resumo: imagem no Mautic derruba registro de abertura; WebP quebra; encurtador público é risco de blacklist; sem MAIL FROM no SES não entrega bem na Microsoft.
- **Comparação com ActiveCampaign:** não faz. (inferência) No AC: token `%FIRSTNAME%` (valor padrão para campo vazio: conferir na versão atual) e **conteúdo condicional** por bloco (equivalente ao conteúdo dinâmico); imagens ficam na CDN do AC (o problema de servidor sobrecarregado não existe); o alinhamento de domínio é feito por "custom domain/DKIM" no AC.

## 3. Fluxos prontos

### 3.1 Entrega de e-book (#F432)

```
[Formulário autônomo "E-book X"]  (campo e-mail, auto-preencher)
   ações: +10 pts | tag ebook-x | tag ebook | (opcional) tag form
          (opcional, se quiser entrega imediata) Enviar e-mail ao contato
   redirect -> página de obrigado (com outros materiais)
        |
[Segmento leads-ebook-x]  = e-mail não vazio + tag ebook-x
        |
[Campanha "Entrega e-book X"]  (sem reentrada)
  E-mail 01 imediato ("Aqui está o seu e-book sobre X", link = ATIVO, UTM content=ebook-x)
  -> espera 1 dia -> [Baixou o ativo?]
        SIM -> +1 pt (respondeu rápido) | tag baixou-ebook-x | (opc.) tag interagiu-tentativa-1 | FIM
        NÃO -> E-mail 02 (clone com outro assunto/copy)
               bloco: espera 1 dia, só seg-sex, 08h-16h
               -> espera 1 dia -> [Baixou?]
                     SIM -> tag baixou-ebook-x | tentativa-2 | FIM (sem ponto extra)
                     NÃO -> E-mail 03 (seg-sex, 18h-22h)
                            -> espera 1 dia -> [Baixou?]
                                  SIM -> tag baixou | tentativa-3 | FIM
                                  NÃO -> E-mail 04 "última tentativa" (sábado/domingo 09h-12h)
                                         -> espera 3 dias -> [Baixou?]
                                               SIM -> tag baixou | tentativa-4 | FIM
                                               NÃO -> -5 pts | tag nao-baixou-ebook-x
                                                      (opc.) tag campanha-whatsapp-ebook-x
                                                      -> segmento -> nova campanha em outro canal
Segmento extra: leads-ebook-download = tag ebook-x + download do ativo.
```

Ajuste fino: se muitos baixam depois do fim, alongue as esperas (1 → 3–4 dias). Os segmentos `tentativa-N` dizem quanto tempo a base leva para reagir — isso calibra o webinar.

### 3.2 Webinar (#F433/#F434) — o fluxo que ele monta, com horários e a trava

```
ANTES DO EVENTO
[Formulário autônomo "Webinar Y"] (e-mail + auto-preencher)
   ações: +10 pts | tag webinar | tag webinar-y
   redirect -> página de obrigado com gravação anterior embutida, outros materiais,
               link de agenda, grupo do Telegram
               (alternativa: redirecionar direto para sala do Zoom em espera / estreia do YouTube)
[Ativo "link-para-a-sala-webinar-y"] -> URL do Zoom/YouTube   (clique = "participou")
Segmentos: inscritos (tag) | participantes (tag + download do ativo, DESPUBLICADO até o fim da live)
           | ausentes (tag + EXCLUINDO download do ativo)

[Campanha "Webinar Y – Aquecimento – Inscritos"] (sem reentrada; segmento inscritos)
  E-mail 01 imediato: obrigado + DATA E HORA do evento + links diretos (gravações, e-book)
                      + "adicionar à agenda" (Google/Outlook/Office 365) + .ics em anexo
  -> espera 7 dias (RELATIVO) -> E-mail 02 aquecimento (lembrete + conteúdo de valor)
  -> espera 7 dias (RELATIVO) -> E-mail 03 aquecimento
  ** DESPUBLICAR esta campanha no horário de início do evento **
     (sem isso, quem se inscreve 30 min antes recebe "aquecimento" depois do evento;
      com data fixa seria pior: quem entra tarde recebe todos os atrasados de uma vez)
  No dia: editar o parágrafo do e-mail 01 para "já estamos ao vivo, entre por este link (ativo)".

DEPOIS DO EVENTO
1. Publicar o segmento "participantes"; esperar o cron; conferir inscritos x participantes x ausentes.
2. Trocar a URL do ativo para a gravação e o redirect do formulário para o ativo
   (novo inscrito já cai como participante; não surgem ausentes novos — vira webinar evergreen).
3. [Campanha "Webinar Y – Ausentes"] = lógica da entrega de e-book:
   gravação em várias tentativas, cópias e horários diferentes; ao clicar no ativo ele migra
   para "participantes" e sai da campanha.
4. Participantes -> público de ofertas (ex.: cupom de Black Friday); assistiu N webinars ->
   webhook cria negócio no CRM (HubSpot) e o vendedor assume manualmente.
```

O que ele **não** define na aula: horário exato de lembrete no dia (ex.: 1 h ou 15 min antes) — só cita "torcer para que uma ou duas horas antes muita gente clique no ativo" e o reforço por WhatsApp com botões Sim/Não para quem é segmentado. (inferência) Quem quiser lembretes no dia precisa de e-mails de **segmento agendados** (publicar em / despublicar em) para "inscritos" no dia D, já que a campanha relativa não acerta hora de relógio.

### 3.3 Newsletter evergreen sequencial (#F435)

```
Campo sequencia_newsletter (numérico)
[Seg newsletter-seq-0: e-mail não vazio + sequencia vazio]
   -> [Campanha seq-001] Envia Edição 01 (opc.: só terça) -> espera 7 dias -> Atualizar contato: sequencia=1
[Seg sequencia=1] -> [Campanha seq-002] Envia Edição 02 -> espera 7 dias -> sequencia=2
...
[Seg sequencia=N] -> [Campanha seq-N+1] ...  (você só acrescenta edições na ponta)
Saída da sequência sem descadastrar: link-ativo "não quero mais" -> segmento -> sequencia=-1
```

### 3.4 Newsletter datada (broadcast) (#F435/#F437)

```
E-mail de SEGMENTO "Newsletter 0NN"
  segmentos: abriu nos últimos 3–6 meses (1ª leva) -> resto da base (2ª leva, horas depois)
             -> inativos há 1 ano (por último, se mandar)
  UTM: source=newsletter, medium=email, campaign=<nome>
  Publicar em: D 16h | Despublicar em: D+1 (janela; quem entrar na base dentro dela também recebe)
  Variante "reenvio a quem não abriu" (caso da aluna jornalista): ter -> qua (não abriu) -> qui (não abriu nenhum)
```

## 4. Ideias-chave

- **Meça o tempo da sua base antes de marcar data.** Marque em que tentativa cada contato interage (`tentativa-1..4`); o segmento é o melhor relatório do Mautic e define o tamanho das campanhas de webinar e lançamento.
- **Toda ação vira marca no contato:** tag específica + tag global, ativo para tudo que for clicável, tag de "fez" e de "não fez" no fim de cada campanha. Campanhas seguintes nascem desses segmentos (recuperação de quem pediu e não baixou, inscreveu e não assistiu).
- **Passe o contato de uma campanha para outra por tag**, nunca por "Alterar campanha" — a ficha precisa explicar sozinha por que ele recebe cada coisa.
- **Campanha com data não confia em espera relativa:** use espera relativa e **despublique a campanha** no limite; pós-evento é outra campanha. Janela publicar/despublicar no e-mail é a trava equivalente para envios avulsos.
- **No Mautic, campanha publicada é congelada para quem já entrou** (snapshot) e e-mail de segmento nunca vai duas vezes ao mesmo contato — mas o clone vai para todos de novo.
- **Arquivo e imagem fora do Mautic** (CDN/WordPress com Cloudflare/S3): o ativo só redireciona e registra; imagem servida pelo Mautic derruba o registro de aberturas.
- **Antes de culpar o SMTP:** canal certo, lista certa, reputação, alinhamento SPF/DKIM/DMARC (MAIL FROM customizado no SES), versão texto, links e domínios fora de blacklist, nota ≥ 9 no Mail Tester.
- **Disparo em massa e drip não moram juntos:** newsletter fria vai por outro sistema ou segundo Mautic com outro SMTP/domínio; o Mautic principal fica para o que gera venda.

## 5. Duvidoso / datado

- **"Mautic 5" no título desta nota é só o rótulo da faixa:** tudo é demonstrado em **Mautic 4** (cita 4.2.2 e 4.4 com bug ao criar campo booleano/número) e compara com Mautic 3; o Mautic 5 aparece apenas como futuro ("vai tirar o Twig"). Telas, nomes de menu e comportamentos (preference center, override de From, cascata ao apagar e-mail, conteúdo dinâmico) devem ser conferidos no Mautic 5.
- **#F436–#F438 parecem de outra turma/gravação** que as aulas de campanha: no fim de #F437 ele diz "amanhã falamos de estágios e terminamos o primeiro módulo do curso" e #F438 também anuncia "estágios" — ou seja, são aulas do início do curso numeradas aqui depois das campanhas.
- **Pares de mesmo título não são duplicatas:** #F431/#F432 e #F433/#F434 são continuações exatas (a segunda começa na frase em que a primeira termina).
- Ferramentas datadas: **Revue** (newsletter do Twitter, encerrada em 2023); Beacon (preço US$ 50 citado em 2022); "100 de grito" = SendGrid sem anexo em plano baixo (transcrição incerta e regra de plano pode ter mudado); Elastic Email "não envia anexo" (afirmação dele, conferir); plugin antigo de Mail Tester para Mautic removido; plugin de condicionais Twig extinto.
- Aula gravada em 2022 (cita Copa e eleição "este ano", dólar acima de R$ 5): contexto de mercado e preços desatualizados.
- Opiniões dele, não regras: "newsletter clássica perdeu efetividade", "pixel de rastreamento piora entrega" (ele mesmo chama de teoria da conspiração), "não mostrar URL crua no e-mail".
- Termos corrigidos pelo contexto: "Maltic/Mauro/Mount" = Mautic; "N2N/Eretuene" = n8n; "Dequim" = DKIM; "The Mark" = DMARC; "Span House" = Spamhaus; "expansa assim" = SpamAssassin; "CES" = Amazon SES; "CRF token" = token CSRF; "Chrome" = cron; "Trulli" = tema Trulli; "Brins" = tema Brienz; "Topo" = Topol; "Orkana" = Workana (transcrição incerta); "PririLinks/PrisLink" = Pretty Links.
- Falta na aula o que o pedido esperava sobre **teste A/B nativo do Mautic** (variantes de e-mail com peso/critério de vencedor): não é mostrado; o único "A/B" é por `utm_content` medido no Analytics.
