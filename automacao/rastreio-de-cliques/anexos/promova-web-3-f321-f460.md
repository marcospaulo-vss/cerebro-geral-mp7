---
tipo: mapa-de-aplicacao
curso: Formação Promova Web (Luiz Eduardo Fonseca)
escopo: transcrições #F321 a #F460 + notas 08 a 18
atualizado: 2026-10-28
---

# Promova Web, parte 3: o que serve para rastrear clique por pessoa e pontuar engajamento

**O que foi lido**
- 140 arquivos de transcrição, de #F321 a #F460. Dois são cópia exata de outros: #F418 repete #F415 e #F420 repete #F416. Restam 138 aulas distintas.
- Cada transcrição foi lida pela versão "integral contínua". A versão com carimbo de tempo tem o mesmo texto.
- As 11 notas, de 08 a 18.
- Algumas aulas vêm em duas partes com o mesmo título: #F379/#F380, #F381/#F382, #F409/#F410, #F428/#F429, #F431/#F432 e #F433/#F434.

**Caso de uso**
- Canais: e-mail pelo ActiveCampaign (AC), API pela Infobip e grupos pelo SendFlow.
- Links curtos no Switchy, que só dá o total de cliques por link.
- n8n self-hosted (Data Tables, Webhook, Respond 302) gravando no Sheets via IMPORTDATA.

O curso não ensina Infobip, SendFlow, Switchy nem AC. Onde aparece "Como aplicar", é tradução do método das aulas para essas ferramentas.

---

## 0. Em uma frase

O "ativo" do Mautic é o modelo pronto do seu redirect (#F405, #F409, #F422, #F432, #F434, #F436): um link que primeiro grava o clique na ficha da pessoa e depois redireciona, com destino que pode ser trocado depois do envio. Vale também um link por origem (canal) para o mesmo destino.

Somando a isso a pontuação centralizada, com -1 por envio e + por clique (#F424), as faixas por data relativa (#F416) e a régua "não clicou → reenvia → muda de canal" (#F427, #F429, #F432), dá para montar tudo no n8n + Sheets sem Mautic.

---

## 1. Rastrear clique por pessoa (o redirect)

| Item | Aula | O que a aula ensina | Como aplicar | Armadilhas |
|---|---|---|---|---|
| Ativo = link rastreado | #F422, #F409, #F432 | O Mautic registra o clique e depois redireciona; no page hit é o inverso. Serve para destino externo (Zoom, YouTube, WhatsApp, checkout). O destino é trocado sem trocar o link: de Zoom para gravação, de Black Friday para Cyber Monday. | Link `/r/<slug>?p=<id_pessoa>&c=<canal>&d=<disparo>`. O Webhook grava na Data Table e responde 302 para um destino lido de uma tabela `links` (sala, replay, checkout), que você troca sem reenviar. | Categoria posta depois não vale para cliques antigos: defina tag do evento e canal antes do 1º envio. |
| Um link por origem | #F422 | Mesmo grupo do Telegram, um ativo por canal (e-mail, site, WhatsApp, webinar), para saber por onde cada um chegou. | Um link Switchy por canal × peça (o total já sai separado) e o redirect do n8n para o "quem". | — |
| Token por contato em cada link | #F436, #F411 | O Mautic tokeniza cada link do e-mail por contato; 10 links = 10 medições. Em SMS/WhatsApp também tokeniza, mas não sabe o canal. Fora do e-mail só existe clique, não abertura. "Identificar visitante pela URL da campanha" substitui o cookie. | O ID da pessoa no link é o que identifica, não o IP. Ponha o canal no próprio link. No AC, o token do contato no link; na Infobip, a variável no botão de URL do template. | Link tokenizado fica enorme: esconda atrás de botão. IP não identifica ninguém (muda no celular e na VPN; todos de uma empresa saem com o mesmo IP) (#F411). |
| Grupo não identifica a pessoa | #F409 (leitura do agente), nota 09 | O link mandado num grupo é o mesmo para todos. | No SendFlow, o clique fica anônimo (só o total). Para saber "quem" no grupo: eventos de entrada e mensagem (seção 5) ou link individual mandado no privado. | Não conte quem está no grupo e não tem clique como "não clicou". |
| Destino com janela | #F422, #F417 | O ativo só vale entre início e fim; o formulário tem horário de publicação. | Fora da janela, o 302 leva a uma página alternativa (replay, página do evento), nunca a um erro. | — |
| Errata por link editável | #F435 | Um link quebrado foi corrigido depois do envio, e a errata foi só para quem clicou antes da correção. | Destino editável na Data Table e consulta "clicou antes de HH:MM". | — |
| URL base exata | #F409 | Barra a mais ou `index.php` diferente quebra clique e pixel. | Teste o clique real (link curto, n8n, destino) junto com o teste no 1203 antes de todo disparo. | — |
| Robôs e IPs da equipe | #F409 | Lista de robôs e de IPs não rastreados; bloquear no Cloudflare é melhor. | No webhook, descarte por user-agent: prévia de link do WhatsApp/Gmail, scanners de segurança e os números ou IPs da equipe. | Senão aparecem "cliques" no segundo do envio e o lead vira quente sem ter clicado. |
| Fuso | #F409, #F372 | O Mautic grava em UTC. O workflow do n8n tem fuso próprio (`America/Sao_Paulo`). | Grave o horário em ISO/UTC e converta no Sheets; ajuste o fuso do workflow. | "Clicou ao vivo" fica 3 h errado. |
| Domínio e blacklist | #F422, #F435, #F438 | O problema não é o redirect, é o domínio em blacklist. Encurtador genérico divide domínio com spammer; com domínio próprio não é tratado como encurtador. | Switchy com domínio próprio; passe o domínio dos links no check do Spamhaus DBL. | Cadeia longa de redirect no e-mail piorou a entrega de um aluno com encurtador próprio. |
| UTM padrão | #F437, #F432, #F435, #F421 | source = plataforma, medium = canal, campaign = evento, content = peça ou botão. "O Analytics mostra quantos, o Mautic mostra quem." A UTM fica salva na linha do tempo da pessoa. | `utm_source=ac/infobip/sendflow`, `utm_medium=email/api/grupo`, `utm_campaign=<tag do evento>`, `utm_content=<peça>` no destino do 302, gravados junto com o clique. | UTM só mede algo com Analytics no destino. UTM vai nos links do seu site, não nos que saem para terceiros. |
| Abertura não vale | #F405, #F410, #F416, #F424, #F427 | O proxy do Gmail e o Apple Mail contam abertura sem leitura, e robô abre. Um banco cliente só podia rastrear clique, por ser ação explícita (defensável na LGPD). | Na pontuação, abertura do AC com peso 0 ou 1; o clique é o sinal. | — |

## 2. Pontuação (lead scoring) a reproduzir no n8n + Sheets

**Regras centrais (#F424, a aula principal)**
- **Todas as regras num lugar só** (tela "Ações de ponto"), senão aparecem contatos com 2.000 pontos que ninguém explica.
  - Como aplicar: Data Table `regras_pontos` (evento, canal, link_id opcional, pontos, repetível sim/não, vigência) e `eventos` (id_pessoa, evento, canal, link, disparo, ts). O score é sempre a soma calculada; nenhum workflow grava ponto por conta própria.
- **Modelo clássico: -1 por envio, +2 por interação.** A pontuação cai sozinha para quem não interage; esse é o decaimento.
  - Como aplicar: -1 por toque recebido em cada canal e + pelo clique daquele toque.
- **Valores citados**:
  - +1 por page hit ou aula;
  - +2 por clique no link da aula ao vivo;
  - +10 por clique na agenda/Calendly;
  - +10 por inscrição em webinar (#F433) ou download de e-book (#F432);
  - +5 na página de contato e +10 ao agendar (#F432);
  - multiplicar por 2 quem recebeu cupom.
- **Repetível ou não por item**: o download que só conta uma vez.
  - Como aplicar: chave única (pessoa + link) para o link da sala; cliques de conteúdo podem repetir.
- **Recência e frequência**: bônus se voltou em menos de X horas.
  - Como aplicar: "clicou em 2 ou mais disparos em 24 h: +5".
- **Gatilhos por faixa**: a partir de N pontos, tag, segmento, aviso à equipe, webhook ou campanha. A opção "engatilhar existentes" decide se vale para quem já estava acima. A cor do contato é só visual.
  - Como aplicar: faixas no Sheets com formatação condicional; ao cruzar a faixa, o n8n põe a tag no AC ou avisa o time.
- **Tag de pico ("chegou-50")**: quem já teve 50 e hoje tem 10 está desengajando.
  - Como aplicar: colunas `score_atual` e `score_pico`. "Esfriando" = pico ≥ quente e atual ≤ frio, que é o público da reativação dos grupos antigos.
- **Comece a pontuar já**: o histórico é o ativo.

**Faixas e combinações**
- **Faixas e operadores** (#F416):
  - faixas sugeridas 0–50, 50–100 e acima de 100;
  - "maior que 10" exclui o 10;
  - faixa fechada se faz com E;
  - vazio não é zero.
  - Lead quente da aula = pontos ≥ 10 E page views ≥ 20 E e-mails lidos ≥ 5.
- **Sessões contam mais que volume** (#F416): conte dias distintos com clique, não cliques brutos.
- **Datas relativas** (#F416, #F430): `-30 day` = quente; `≤ -90 day` = frio. A pessoa sai do frio sozinha quando volta.
  - Como aplicar: HOJE()-7, -30 e -90 sobre o último clique.
- **Recalcular sempre, nunca gravar rótulo uma vez** (#F416): o segmento recalcula e tira quem saiu da regra.
  - Como aplicar: a tag "quente" no AC é posta e tirada pela automação do n8n.
- **Peso por ação e por canal** (#F433, #F434): ao vivo vale muito mais que replay, e inscrição em live vale mais que e-book.

**Proposta inicial para o caso (minha, não é da aula; calibrar com dados)**
- -1 por toque recebido;
- +3 por clique no e-mail;
- +3 por clique na API;
- +2 por clique no grupo, quando houver link individual;
- +5 por resposta ou quick reply na API;
- +10 por clique no link da sala durante a live, não repetível;
- +3 por clique no replay.
- Faixas: frio < 10 ou sem clique há mais de 30 dias; morno de 10 a 29; quente ≥ 30 ou clique há até 7 dias. A aula não dá cortes para frio/morno/quente, só exemplos de 40, 50 e 100.

## 3. Segmentos e campos (o que vira coluna e aba no Sheets)

- **Pessoa única, segmento é filtro** (#F412): uma tabela `pessoas`; as listas são consultas. Não duplique a pessoa por canal.
- **Chave com OU, não com E** (#F411, #F413): e-mail OU telefone. Com E nascem cópias da mesma pessoa.
  - Como aplicar: `id_pessoa` interno; telefone normalizado em E.164 (55+DDD+número). A Infobip e o SendFlow trazem telefone, o AC traz e-mail.
  - Aviso relacionado em #F327–#F330: busque por e-mail, porque o 55 e o DDD variam.
  - Dedupe periódico juntando eventos no ID mais antigo.
- **Tipos de campo** (#F412, #F413):
  - data sempre AAAA-MM-DD (DD/MM pela API grava 0000-00-00 e trava o contato);
  - número como número;
  - lista fixa `frio/morno/quente`;
  - nulo ≠ "não": "clicou vazio" (sem dado) é diferente de "não clicou" (entregue e sem clique).
  - Campo obrigatório no nível do campo quebra a API.
- **Tag = comportamento, campo = atributo** (#F412): tag `<tag-evento>-clicou-api-d1`; campos com os acumulados (último clique, canal do último clique, nº de cliques, inscrito sim/não).
- **Datas nativas** (#F416): primeira entrada, identificação, última atividade e data de envio/leitura/visita.
  - Como aplicar: primeiro e último clique por canal. "Recebeu e não clicou" = enviados do disparo (bulkId Infobip, campanha AC, grupo) menos cliques do período.
  - Armadilha: última atividade vazia 1–2 semanas depois da entrada indica bounce ou spam trap.
- **Classificar pelo link clicado** (#F416, #F431, #F436): 2–3 links no mesmo e-mail, cada um uma resposta ou interesse ("quero ao vivo" / "quero replay"), ou o e-mail como enquete. Funciona igual em botão de template e no grupo.
- **Exclusões obrigatórias** (#F416, #F426): todo segmento de envio exclui bounce, descadastro e "não contatar".
  - Não apague o contato: ele volta numa importação e denuncia.
  - Limites citados na Amazon: cerca de 8% de bounce, 1% de spam e alerta com 10 denúncias em mil envios.
  - O denominador da taxa de clique conta só quem pode receber.
- **Não encadear "membro de outro segmento"** (#F416): trava. Calcule cada lista a partir dos eventos brutos.
- **Segmento estático alimentado por evento** (#F407, #F414, #F415): não gasta processamento.
  - Como aplicar: a lista "quem clicou" é alimentada pelo webhook, não recalculada por filtro.
- **Contadores calculados** (#F416): URLs distintas, sessões e lidos. No Sheets: CONT.SES/QUERY sobre a aba eventos, e combinações como "clicou em 2 ou mais disparos E em 2 ou mais canais".
- **Operadores de texto** (#F415): `%@gmail.com`; "termina com" não pega `.com.br`. Divida o envio por provedor (Gmail primeiro) e filtre e-mails de cargo (contato@, suporte@).

## 4. Réguas por comportamento (quem não clicou)

- **Ação, decisão e condição** (#F427): a decisão "clicou?" tem janela. Passado o prazo, a pessoa vai para "não clicou" e não volta.
  - Como aplicar: um Schedule no fim da janela marca "não clicou" quem não tem clique para aquele link e disparo. O reenvio vai só para essa lista.
  - Armadilha: clique tardio não reverte; capture com uma regra à parte.
- **Reenvio com outra copy e tag por toque** (#F427, #F432):
  - "clicou-email-01, -02…" ou "interagiu-tentativa-N";
  - exemplo: 1.000 contatos, 500 reagem no 1º toque, 250 no 2º, 100 só no 4º.
  - Como aplicar: grave `ordem_toque` e `minutos_ate_clique` (clique menos envio) por canal. É a métrica de PAINEL mais útil: define a antecedência da régua (#F433: "se a base demora uma semana, convite com 2 dias falha").
- **Régua do e-book como modelo de reenvio** (#F432):
  1. envio 1 na hora (se clicou rápido, +1);
  2. envio 2 em +1 dia, dia útil, das 8h às 16h, com assunto novo;
  3. envio 3 em +1 dia, das 18h às 22h;
  4. envio 4 no fim de semana, das 9h às 12h, como "última chance";
  5. sem clique: espera 3 dias, -5 pontos, tag "não baixou", e passa ao canal seguinte por tag ("campanha-whatsapp-…").
  - Como aplicar: o mesmo desenho entre AC, Infobip e grupo, variando horário e canal. A ordem por sensibilidade é e-mail, depois WhatsApp após cerca de 3 e-mails sem clique (#F419).
- **"Enquanto não clica, insiste"** (#F430): reenvio até 3 vezes; depois, uma campanha com o único objetivo do clique (entrar no grupo, ver a aula).
- **Double opt-in em duas campanhas** (#F428, #F429), a arquitetura mais reaproveitável:
  - Campanha A, "marcadora": qualquer clique soma pontos e muda o status para Realizado.
  - Campanha B, "disparadora": envia só a quem continua Pendente (3 envios espaçados em 1 dia, 1 dia e 7 dias, depois Não realizado).
  - Quem clica sai sozinho dos próximos envios.
  - Como aplicar: fluxo n8n "marcador" (o webhook de clique) separado do fluxo "disparador", que lê a tabela antes de cada toque. Status em campo por canal (`status_email`, `status_api`, `status_grupo`), não em tag. O mesmo CTA vai no rodapé de toda mensagem, e quem clica 30–40 dias depois sobe de nível.
  - Armadilha: não misture "não confirmou mas acompanha" com confirmado nas métricas. Com os dados da aula, 1.000 inscritos dão 400 confirmados; projete a live pelos 400.
- **Condições antes de cada toque** (#F427): "já recebeu esta oferta por outra régua ou canal", "tem e-mail/telefone válido", aparelho celular → copy curta.
  - Armadilha: 3 réguas × 5 e-mails = 15 mensagens para a mesma pessoa, que marca spam.
- **Teto de frequência** (#F410): N toques por pessoa por dia, somando os 3 canais, com exceção explícita para o "ao vivo agora".
- **Não contatar e reativação** (#F426, #F414, #F430, #F435):
  - "não contatar" para quem passou 6 meses sem abrir, depois de 2–3 avisos;
  - exceção: cliente não sai;
  - e-mail de reativação com dois links ("quero" / "não quero") separa morno de lixo;
  - envio em ondas: engajados primeiro, peso morto por último.
  - Como aplicar: o score define a ordem do disparo, o que protege número e domínio. Combina com a régua de grupo antigo.
- **Snapshot e reentrada** (#F425, #F435):
  - quem já passou de uma etapa não recebe o que foi adicionado depois;
  - clonar gera ID novo e reenvia a todos;
  - "permitir reiniciar" exige remover antes.
  - Como aplicar: réguas pequenas por dia (D-3, D-1, Dia, Replay), ligadas por tag ou campo `etapa`, com chave de idempotência pessoa + peça (#F430, #F437).
- **Rodapé fixo de links por intenção** (#F430): WhatsApp, agenda, planos, grupo. O clique em agenda/planos vai ao n8n e vira quente ou negócio no CRM.

## 5. Webinar = live (#F433, #F434), o caso mais próximo

- **Três segmentos**:
  - inscritos: tag + e-mail;
  - participantes: tag + clicou no link rastreado da sala;
  - ausentes: tag e sem esse clique.
  - O segmento de participantes fica desligado até o fim da live.
  - Como aplicar: link da sala individual por pessoa e canal, vindo do n8n. Presença = clique dentro da janela da live. Status por pessoa: inscrito, depois ao vivo, replay ou nunca. Bate com a regra: inscrito recebe o link da sala, não inscrito recebe a página.
  - Armadilha: clique é aproximação de presença, não prova.
- **Depois da live**:
  - o mesmo link passa a levar à gravação;
  - quem se inscreve depois conta como participante do replay;
  - ausentes entram numa régua de replay com várias copies, por até cerca de 3 meses;
  - quem clica migra de ausente para participante.
  - Métrica a acompanhar: % de ausentes convertidos em replay, por canal.
- **Armadilha principal, o aquecimento com espera relativa**: quem se inscreve meia hora antes recebe "não esqueça" uma semana depois do evento; com data fixa, recebe tudo de uma vez.
  - Solução da aula: despublicar a régua de aquecimento na hora da live.
  - Como aplicar: todo lembrete checa `agora < início_da_live` e tem validade (#F410: mensagem com prazo; #F437: e-mail com janela de envio). Reinscrição não reinicia a régua.
- **Inscrição**: tag global "live" + tag do evento + 10 pontos.
- **WhatsApp Sim/Não**: "Consegue participar ao vivo? Sim/Não". Quem responde Não sai; quem responde Sim recebe o link no dia.
  - Como aplicar: quick reply na Infobip via webhook do n8n; status confirmou/recusou/silêncio e +5 em "interage por API".
- **No dia**: 10 min antes, troque o parágrafo do e-mail que ainda está saindo para "já estamos ao vivo". Use o link de agenda ou .ics (o .ics depende do SMTP; teste).
- **Engajamento alto vira handoff**: quem assistiu a 5 webinars vira oportunidade no CRM.

## 6. WhatsApp: o que dá para medir (Evolution, Chatwoot, boas práticas)

**Eventos da Evolution, por instância** (#F402; notas 08 e 09)

| Evento | O que informa | Uso para engajamento |
|---|---|---|
| `MESSAGES_UPSERT` | Mensagem enviada ou recebida, inclusive em grupo | Quem fala no grupo, ranking, "data da última interação" |
| `MESSAGES_UPDATE` | Status pendente, entregue, lida | Limpar quem nunca recebe |
| `GROUP_PARTICIPANTS_UPDATE` | Entrada e saída de grupo | Quem entrou, quando, há quanto tempo está |
| `PRESENCE_UPDATE` | Online | Possível sinal de bloqueio (hipótese do professor) |
| `CALL`, `CONTACTS_*`, `APPLICATION_STARTUP` | Ligação, perfil, reinício | — |

- **Como aplicar**: um número Evolution (não oficial, dedicado, com proxy) dentro dos grupos do SendFlow dá o engajamento de grupo por pessoa: entrou, saiu, escreveu, última mensagem, "quem só olha" (campo vazio) e voto em enquete, que identifica a pessoa (#F404).
  - Na Infobip, o equivalente são os relatórios de entrega e leitura por mensagem e as mensagens recebidas (resposta = interage por API).
  - Mensagem não entregue sai da lista, para não pagar envio à toa.
- **Armadilhas**:
  - nada é retroativo;
  - "lida" depende da confirmação de leitura da pessoa;
  - configure os eventos antes de ler o QR, ou a enxurrada trava o servidor (#F385);
  - escutar grupos grandes gera milhares de mensagens por dia (exemplo da aula: 900 pessoas, 5–6 mil por dia) (#F384);
  - queda de conexão na não oficial perde as mensagens daquele intervalo (#F383, #F386). Registre a queda para não contar como "não interagiu".
- **Grupo só pela API não oficial** (#F383): criar grupo e gerenciar membros não existe na oficial. A aula sugere um aparelho velho com chip para grupos. A Cloud API aceita um único webhook, então o n8n deve ser o ponto central que recebe e repassa.
- **Webhook x fila** (#F385, #F402, #F403):
  - o webhook tem uma chance só (nota 5/10 do professor);
  - RabbitMQ não perde: `RABBITMQ_ENABLED=true`, `RABBITMQ_GLOBAL_ENABLED` desligado, filas `instancia.evento`;
  - no gatilho RabbitMQ do n8n: apagar da fila só ao terminar com sucesso, JSON Parse Body ligado, limite de paralelismo 5 (o padrão -1 trava) e pin data para não consumir a fila em teste.
- **Chatwoot** (#F395–#F401, #F391–#F392):
  - marcadores e campos personalizados (lista "estágio", datas "último clique" e "última resposta API") preenchidos por API;
  - automação "mensagem criada" + "contém X" pode pôr marcador e enviar webhook ao n8n (pontuar quem respondeu um template);
  - relatórios de conversas e tempos servem para dimensionar a equipe antes de um disparo.
  - Armadilhas: "conversação pendente" e "validação de identidade" devem ficar desligadas; assinar mensagens aumenta o risco de banimento (#F397, #F398).
- **Ritmo e reputação** (#F381, #F382; números de experiência, não oficiais):
  - cerca de 100 contatos e 300 mensagens por dia por chip;
  - 1 mensagem a cada 20 s passa; a cada 2–3 s, não;
  - 3 mil mensagens em 6 h num número = banido;
  - 1.000 envios, 50 respostas e 5 denúncias = spam.
  - A copy deve pedir resposta, e a conversa iniciada pelo lead dá crédito ao número.
  - Opt-out limpo ("SAIR" → "removido") e nunca reenviar para quem saiu.
  - Distribuir o pico de live entre 2–3 números por um redirect alternado. O seu 302 no n8n pode fazer isso e registrar o clique ao mesmo tempo.

## 7. Infraestrutura do webhook de clique (escala, falhas, manutenção)

**Escala e confiabilidade**
- **Respond to Webhook, "a grande armadilha"** (#F336):
  - nos modos "último nó" e Respond to Webhook, o container de webhook segura a requisição até o worker terminar;
  - cada réplica aguenta um número limitado de requisições paralelas (cerca de 20 no exemplo);
  - com o worker morto, a requisição ficou pendurada 50 s.
  - Como aplicar: o fluxo de clique é mínimo (Webhook → Respond 302); a gravação vem depois da resposta ou vai para outro fluxo ou fila. Nada lento antes do 302.
- **Webhook dedicado a um caminho** (#F335): duplicar o serviço de webhook com nome próprio e rota Traefik `PathPrefix(/webhook/<id>)`, com réplicas e memória próprias.
  - Como aplicar: um serviço só para o redirect e outro para callbacks Infobip/Evolution. Um pico de cliques não derruba o resto.
  - Armadilha: o nome do serviço tem que bater entre router e service.
- **Escala** (#F334, #F337, #F338): só escale com CPU ou memória acima de 70–80%.
  - Ordem: concorrência do worker (`--concurrency`, padrão 10), depois recurso (10 = 1 CPU/1 GB, 20 = 2/2), por último réplica.
  - Dimensione pelo pico do disparo (#F406).
  - Anote o consumo por nível de concorrência.
- **Sobrecarga perde dado em silêncio** (#F406, #F438): com CPU acima de 90%, abertura, clique e contato vindo da API somem sem fila nem erro. A "queda" na taxa pode ser a máquina.
  - Como aplicar: teste de carga antes da live e alerta de CPU e de erro no horário do disparo.
- **Processar em lote, não em tempo real** (#F411, #F407):
  - o webhook só grava e redireciona; pontuação e escrita no AC/Sheets rodam por Schedule, em ordem: atualizar cliques, recalcular pontos, mover faixas, disparar;
  - sem sobreposição: a mesma rotina nunca roda duas vezes ao mesmo tempo;
  - o tempo até a ação é a soma das etapas;
  - um erro no meio para o resto.
- **CSV do IMPORTDATA pré-agregado** (#F345, #F409/#F410):
  - gráficos e contagens são "o grande vilão de desempenho";
  - o CSV deve vir de uma tabela de resumo atualizada a cada X minutos, paginada, não de uma recontagem da tabela inteira;
  - `N8N_PAYLOAD_SIZE_MAX` padrão 16 MB; prefira Set/Filter ao Code; lotes de cerca de 200.

**Segurança e falhas**
- **Segurança do link público** (#F349): `n8n audit` lista webhooks sem autenticação e sem Filter.
  - Como aplicar: valide `p`, `d` e um token curto com Filter antes de gravar, para ninguém inflar cliques. Responda o 302 mesmo se a validação falhar, para não quebrar o link de quem clicou.
- **Tentativas limitadas** (#F409, #F410): repetição de hora em hora sem crédito "fica tentando 10 mil contatos" até alguém resolver. Limite a 3 tentativas e grave o resto numa tabela de falhas.
- **Tokens que expiram** (#F409: OAuth do Mautic em 14 dias; #F358: OAuth GitHub após cerca de 60 dias sem uso): alerta de erro 401 nas credenciais AC, Infobip e SendFlow.
- **Um usuário ou origem por integração** (#F406, #F408, #F414): grave `origem` e `fluxo` em cada escrita para auditar quem sobrescreveu o quê (caso de um HubSpot sobrescrevendo telefones novos com antigos).

**Configuração e manutenção**
- **Execuções** (#F343, #F372):
  - salve sempre os erros; não salve as execuções com sucesso do fluxo de clique (o registro mora na Data Table, não no histórico);
  - limpeza automática padrão: 336 h ou 10 mil execuções (com 10 mil cliques num dia, o histórico se apaga no mesmo dia);
  - workflow de erro e timeout (o professor usa 10 min).
- **Log** (#F344): `N8N_LOG_LEVEL` em info; verbose só para diagnóstico.
- **CLI de socorro** (#F346, #F347): `n8n update:workflow --id=<ID> --active=false` quando um workflow impede o n8n de subir.
- **Pinned data** (#F375): fixe um payload de clique e um de callback da Infobip para desenvolver sem disparar nada nem gastar crédito.

## 8. Versionamento, backup e atualização

- **Backup no GitHub** (#F355, #F358–#F365):
  - `n8n export:workflow --backup --output=<pasta>` dá um arquivo por workflow;
  - o workflow do curso faz Schedule de hora em hora → Execute Command → ler arquivos → loop → Wait 2 s → GitHub (cria o arquivo ou atualiza se mudou);
  - para voltar no tempo: History → View code at this point.
  - Como aplicar: versione o redirect, o marcador, o disparador e o gerador de CSV; exporte as Data Tables em CSV.
  - Armadilha: `export:credentials --decrypted` grava as credenciais em texto puro, o que viola a regra de nunca gravar credencial no repositório. Exporte só workflows. O backup no GitHub não substitui o backup completo da VPS e do banco.
- **Atualização** (#F340–#F342, #F379; notas 11 e 12):
  - versão fixa, nunca `latest`;
  - só atualize por bug ou recurso necessário, testando antes em outro ambiente;
  - ordem: editor, depois worker, depois webhook;
  - nunca na sexta nem na véspera de live;
  - snapshot antes;
  - Evolution e Chatwoot atualizados em sincronia (#F394).
- **Exportar e importar** (#F371): o workflow é um JSON que se copia e cola entre instâncias.

## 9. Segundo cérebro e rotina (resumo)

- **Método CODE** (#F440, #F447–#F450): capturar, organizar, destilar, expressar. Já bate com `inbox.md` e as pastas. Evento ativo = projeto; mensageria = área; templates aprovados e custos = recursos; evento encerrado = arquivo com as lições.
- **Time blocking** (#F453–#F459): blocos fixos de "disparo e teste", "métricas e planilha" e "templates e copies". Grupos só nos intervalos.
- **Sinal de sobrecarga** (#F455): errar o óbvio, que em mensageria significa disparo errado.
- **Tarefas** (#F460): tarefa atrasada volta como pendente para ser reagendada, o que combina com o painel feito/agendado/pendente.

## 10. Desenho mínimo proposto (síntese a partir das aulas)

1. **Data Tables**:
   - `pessoas` (id, email, telefone_e164, ids AC/Infobip, tag_evento, score_atual, score_pico, faixa, status_email/api/grupo, primeiro/último clique, último canal);
   - `links` (slug, destino, canal, peça, disparo/bulkId, janela_inicio/fim);
   - `eventos` (id_pessoa, tipo [envio, entrega, leitura, clique, resposta, entrou_grupo, saiu_grupo], canal, slug, disparo, ordem_toque, ts_utc, user_agent, utm);
   - `regras_pontos`.
2. **Fluxo `redirect`**: Webhook → Filter (valida, descarta robô e equipe) → Respond 302 para o destino de `links` (com UTM) → gravação assíncrona do evento. Serviço de webhook dedicado e sem salvar execuções com sucesso.
3. **Fluxo `callbacks`**: entrega, leitura e resposta da Infobip, webhooks de clique do AC e eventos de grupo (Evolution, se adotar), tudo gravando em `eventos` com a mesma chave.
4. **Fluxo `pontuacao`** (Schedule, sem sobreposição): recalcula o score a partir das regras, atualiza faixa e pico, e põe ou tira tags no AC.
5. **Fluxo `disparador`**: antes de cada toque checa status, validade (`agora < início`), teto diário e "já recebeu esta peça". Reenvio para "não clicou na janela" com outra copy e outro canal.
6. **Fluxo `csv`**: tabela de resumo (por disparo: enviados, entregues, clicaram, % sobre quem pode receber, mediana até o clique; por pessoa: faixa) servida como CSV para o IMPORTDATA da aba PAINEL.
