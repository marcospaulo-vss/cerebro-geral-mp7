---
tipo: spec
projeto: sem-07-2026-12
atualizado: 2026-11-24
---

# Painel ao vivo do Seminário 07/12

> Documentação do sistema (arquitetura, telas, dados, operação, projeto novo): [[automacao/sistema-mensageria/README]]. Este arquivo guarda o detalhe técnico de cada versão.

Pedido do Marcos Paulo em 24/11. Endereço: `https://n8n.grupoparticipa.app.br/webhook/painel-seminario#<chave>`; a chave fica só em `~/.config/painel/sem-07`. A página não traz dado nenhum sem a chave, e nunca traz dado de pessoa (só contagens).

| Fluxo no n8n | O que faz |
|---|---|
| `PAINEL · tela` (hO1I6Xqv8kzLMVyL) | entrega `tela.html` |
| `PAINEL · dados` (8WJgiLWM1Iheyjwv) | confere a chave, junta as tabelas (`agrega.js`) e responde; guarda o resumo por 12 s |
| `PAINEL · coleta` (myHQ72kO2NGIovM8) | e-mail a cada 2 min (`coleta_ac.js`); planilha, templates, número e saldo a cada 10 min (`coleta_lenta.js`); link de entrada de hora em hora, 8h às 23h (`coleta_link.js`) |
| `ONBOARDING · LEADS` (GJrngcnDNPAi10GO) | ganhou um ramo lateral só de contagem (`coleta_leads.js`), a cada 2 min; o envio segue igual, `LIGADO = false` |

Tabela `sem_07_painel` (5pmeWE93C18XDlhE). Subir: `python3 -I sobe_painel.py`. Nada aqui envia mensagem.

**Frescor:** API, botões e grupo na hora (webhook da Infobip e sendhook do SendFlow); a tela relê a cada 15 s. Inscrições e e-mail, até 2 min. Planilha, até 10 min.

**Telas (v2, 24/11):** Visão geral e Grupo como na v1 (aprovadas). API: Fluxo (nós do n8n: gatilho, template, botões, respostas), Disparos (A/B/C, melhor por clique sobre lidas, amostra mínima de 100 entregues), Número e templates. E-mail: fluxo vertical com as esperas reais da 654 e prévia do HTML. Agenda: calendário e Diário de disparos. Métricas: dia em 4 linhas, meta e ritmo, entrada no grupo, custo por resultado, tempo de reação, canal contra canal, saúde.

**Diário:** linha com STATUS ENVIADO e números na planilha vira cartão (até 10 min). Código `api-xx` na coluna TEMPLATE / NÚMERO puxa os números da Infobip na hora. Disparo da Infobip sem linha vira alerta. Etapas lidas: PRÉ e CPL 1 a 5.

**Desenho dos fluxos:** `monta_fluxo.py` (textos, botões, HTML dos e-mails); sai só com a chave (`fluxo=1`). Mudou copy ou fluxo: rodar `sobe_painel.py` de novo.

**Dos cursos, ainda fora:** presença ao vivo por encontro (falta fonte de dado), comparação com setembro na mesma distância do evento, atraso programado x saiu, resumo escrito por IA, botão de presença confirmada (muda copy).

## v3 (24/11): login, ações e grupos

| Fluxo | ID | O que faz |
|---|---|---|
| `PAINEL · acesso` | nfZRBGca7OTVmyK7 | entrar, primeiro acesso, trocar senha, convidar e bloquear (`acesso/decidir.js`) |
| `PAINEL · ações` | 1J5SK0sxspkMs67f | salva posição dos cartões, disparo (linha da planilha) e lista (`acoes.js`); nunca envia nem marca ENVIADO; registra na aba NOTAS |
| `PAINEL · grupos` | nZ9SbGzLbYv64Q15 | 1 consulta ao SendFlow a cada 3 min, só leitura (`grupos_fila.js`, `grupos_guarda.js`); pausa sozinho 24 h em bloqueio e 2 h em 429 |

- Tabelas `painel_acesso` (Jug3CxLxO5WnzYq2) e `painel_grupos` (wNSJCOy7yWg1JUaV). Senha em scrypt, sessão e link só como hash, 5 erros travam 15 min, link de senha vale 1 h e uma vez. Execuções de acesso e ações não são gravadas.
- E-mail de senha: AC, lista 734, campo `PAINEL_LINK` (1051), campanha 3996 (`acesso/cria_email.py`, IDs em `acesso/ids.json`).
- Sessão: no `window.name` da aba (o n8n não deixa usar armazenamento); "manter conectado" põe a sessão no endereço, por 30 dias.
- A chave antiga (`~/.config/painel/sem-07`) só lê e para de valer quando o administrador cria a senha. Papéis: admin, editor, leitura.
- ADM: o campo "admins" do SendFlow é a lista da campanha, não prova ADM. Só o diagnóstico (`check-account-compatibility`) prova, e só para número nosso conectado. O total de ADM da equipe não tem como ser lido.
- Disparo: `LISTA` (aba LISTAS) → template (Infobip) → botões. Tipos na coluna T: mensagem única com 2 botões, sem botão, com fluxo.

## v4 (24/11): projetos, chaves, mensagens e análise

- Projetos: linhas `proj:<id>` em `painel_acesso` (nome, datas, cor, logo, link, status). Só o `sem-07` tem painel ligado; os outros abrem a planilha. Logos em `marca/` (Drive: 1X85fvGkpWuQhW-TT42StzYptOBsPLoyp e 1MHb0rLul5wcNCLWrS80OdixoyfoJGL-R), embutidas ao subir.
- Chaves: `liga` em `sem_07_painel` {api, email}, lida pelo GJrngcnDNPAi10GO (nó "Chaves do painel", `pecas/fonte/n8n/chave-liga.py`); sem a linha, tudo desligado. Automações 653 e 654 pela API do AC (status 1 ou 2). Só administrador.
- Pastas: etapa = RECUPERAÇÃO, CAPTAÇÃO, FALTAM 5 a 1, CPL 1 a 5. Disparo novo cai na 1ª linha livre da pasta.
- Botões por disparo: payload `SEM07_<código>_<BOTÃO>` (ex.: SEM07_10_ENTRAR, SEM07_10_SAIR) e o código na coluna TEMPLATE / NÚMERO.
- Grupos: só a campanha do Seminário. Lista de ações a cada 10 min, detalhe de cada mensagem uma vez (programada: 30 min), métricas até 72 h. Formatos que não são texto foram lidos por inferência: conferir na 1ª foto, vídeo e enquete.
- Análise: comparação por envio; "motivo provável" é hipótese (só A/B confirma). Setembro em `setembro.json` (planilha SEM SET26, aba API, 69 disparos).

## v5 (24/11): identidade oficial

- Marca do Seminário (Drive 1yM_ho3Z9CCf3H5hDS0FB83yLf8eh13iF, brandbook): #ff7400, #612c00, #141b22, #f1f1f0, fonte Neuetra. Logos e fonte em `marca/`, embutidas ao subir. HT: "LOGO DO HT.png" (1rFXbFq4_YHD1lvUT6LUNt-X4RjESPfDf).
- Nada de pastas: fase em estações à esquerda e fluxograma à direita (`trilha`, serpentina por horário). Gosto dele: fluxo, sombra laranja, pouca leitura.
- Aba LIVES da planilha alimenta o topo. Documento da mensagem de grupo: linha da aba GRUPO com o horário mais próximo (até 25 min).
- Velocidade: o servidor do n8n responde em 1,5 a 5 s; a tela recebe o último resumo e recalcula em seguida. O gargalo é a carga do n8n, não a tela.

## v6 (24/11): aprovação, canais e materiais

- **Aprovação**: histórico só de acréscimo na tabela `sem_07_revisao` (sQ0vVFrDOqkN21bw); o estado é recalculado em `revisao_lib.js` (usado por `agrega.js` e `revisar.js`). Aprovada = 2 pessoas diferentes com papel admin, revisor ou `editor-revisor` (edita e aprova, desde 25/11). Cada voto guarda a versão da peça (nome, data, hora, copy, arte, texto, link, template ou assunto): mudou, a aprovação cai. Mudança DENTRO do documento do Drive não é percebida.
- A decisão relê a linha da planilha antes de valer, grava H, Z e AA e acrescenta na aba REVISÃO. Não cancela nada nas ferramentas: peça AGENDADA não pode ser cancelada pelo painel. Onboarding também entra (só histórico).
- Chave da peça: coluna Y (ID DA PEÇA). Linha nova à mão sem ID usa canal#linha.
- Canais: `abaCanal` e `fluxoPeca` servem E-mail, Grupos, Ligação e SMS. Grupos antigos: AC (situação) e AD (link); linha com PÚBLICO contendo "antig" é envio real aos antigos.
- Aba MATERIAIS e `modelos.json` (textos de setembro de ligação e SMS). O formulário grava em até 5 operações e responde após a principal.

## v7 (25/11): 19h30, aprovação em caminho, Conteúdo e tempo real

- **Aprovação** (`abaApro`): canal em cima, fases à esquerda e fluxograma à direita, igual a E-mail › Disparos. `apC` canal, `apP` fase, `apF` filtro (toque de novo tira), `apS` peça aberta.
- **Conteúdo** (`abaCont`): pauta, roteiros, encontros (roteiro no tempo x mensagens da planilha), oferta, público e prazos. Dados em `conteudo.py` e `../roteiros/*.md`.
- **Materiais** (`abaMat`): situação, grupos e busca; roteiros abrem dentro do painel.
- **Lidas**: o aviso de leitura da Infobip vem sem `bulkId`. Fluxo ENTREGAS em `../pecas/fonte/n8n/entregas.py` (código pelo `callbackData`, sem apagar custo). Todo disparo precisa de `callbackData` igual ao código.
- **Grupos**: link e pessoas a cada 9 min, ADM a cada 2 h, botão "Atualizar grupos agora" (chave `forca` na tabela grupos). Convite nunca mais fixo no código: vem do SendFlow (`grupos_sf`). Se o SendFlow recusar (403), o valor bom fica e a fila espera 12 min. Não consultar a mesma conta pelo MCP no mesmo minuto.
- **Lista do AC**: desde 25/11 10h16 a 653 e a 654 disparam pela **732** (lista da página), não pela 733.
- `confere_convites.py` confere o convite atual; convite trocado aparece como "novo" até conferir.

- **Documento em branco**: coluna COPY com o texto "a escrever" vira `vazio` na coleta e não conta como copy (`temMaterial`). "Mandar para revisão" regrava a coluna G como "abrir copy".

**Decisões**
- n8n em vez de artefato do claude.ai: o artefato não lê endereço externo ao vivo. Sem Supabase nem Vercel (Promovaweb: usar o que já existe).
- SendFlow: no máximo 1 consulta a cada 3 min, só leitura. Pessoas no grupo = última leitura (`grupos_sf`, 9 min) + entradas − saídas do sendhook.
- O WhatsApp recusa o servidor do n8n (429): convites conferidos do Mac com `confere_convites.py`, sob demanda.
- Template A, B, C: cada versão precisa de `bulkId` próprio (`sem-07-2026-12-api-01-a`, `-b`, `-c`), com o `notifyUrl` do fluxo ENTREGAS.

**Antes do 1º disparo grande (CPL 1):** as entregas entram uma linha por mensagem na tabela do n8n. Com 10 mil ou mais por disparo é preciso trocar por contador agregado (log da Infobip por `bulkId`), senão pesa no n8n e no consolidador.

**Próximas ondas:** mensagens do grupo (enviadas e lidas) e ligação/SMS, quando houver; entrar os outros projetos (ver [[automacao/sistema-mensageria/README]]).

## 25/11 tarde: nomes e e-mails em aprovação

- **Acontecendo agora**: inscrição, API e grupo mostram só o nome (ordem do Marcos Paulo); botão não. Chave `nomes` na tabela do painel: resumo do fim do telefone → duas palavras do nome, nunca enviada à tela inteira. O resumo passa até 40 eventos de cada tipo. Teste (1203) não conta.
- **E-mails de disparo** (`../pecas/fonte/disparos_email.py`) aparecem com prévia na Aprovação; a versão do texto entra no voto (`VC` em `revisao_lib.js`): mudou o texto, a aprovação cai.
- `../pecas/fonte/pendente_ac.json`: e-mails do onboarding com versão nova que ainda não foi para o AC. `sobe-jornada.py` grava no AC só depois das 2 aprovações.

## 25/11 15h: subjanela e aquecimento

- **Topo da Visão geral**: dia com live, vídeo, encontro ou disparo é clicável (`data-dlv`, `abreJ`); cartões dos próximos dias em `.pdv`. A subjanela mostra tema, tipo, horário, link, roteiro e disparos do dia (tocar leva à Aprovação).
- **Copies no painel** (`copias()` em `monta_fluxo.py`): `disparos_email.py`, `live1/pecas.py` e `aquecimento.py` (IDs em `aquecimento_ids.json`).
- **Grupos**: até 25/11 14h30 os eventos de #2 e #3 (suspensos) não contam e #4 virou #2 (`agrega.js`).
- **Documentos**: modelo sem ficha, tema e cuidados, com prévia. `previas.py` gera as imagens (sobem no gist como `previa_<id>.jpg`), `docs_aquecimento.py` gera os novos. SendFlow: o nome do grupo já recebe o "#n" sozinho; mandar sem o número.

- **Aquecimento separado (25/11 15h20):** etapa `AQUECIMENTO 1` a `6` na coluna A (regex `AQUECIMENTO(?: \d)?`). API sem template na Infobip mostra o texto de `copias` (`tplDe` com `rasc`), e os Disparos ganharam a Prévia ao lado da Revisão.

## v8 (25/11, 17h)

- **Grupos** abre em Mensagens (filtro por situação e por fase). "Ver o grupo" mostra como no WhatsApp: nome, foto, descrição (o administrador troca dali, ação `descricao`), mensagens com quem envia, próximas mudanças e administradores. "Números e links" lê a aba NÚMEROS e cruza com o SendFlow. Métricas: inscritos dentro e fora do grupo, por grupo, pelo hash do fim do telefone (quem usa outro número não cruza).
- **Cliques:** nó `Cliques Switchy` (a cada 10 min) grava a chave `cliques` e a coluna N da planilha. Incluem os testes.
- **Aprovação:** peça ENVIADA fica na lista, como Enviada. `LIBERADO` na tabela Revisao é ordem do administrador dada no chat (não é voto da Ana).
- **Verba:** já gastou, agendado, vai gastar; sobra na CONFIG (`SOBRA LIBERADA (R$)`); simulador com uma barra de pessoas.
- **Visão geral:** Saúde do sistema e alerta de grupo suspenso. **Pessoas:** quem tem acesso, último acesso e o que cada perfil pode. A lista de Pessoas nunca carregava (resposta inicial de erro em `decidir.js`): corrigido.
- E-mails futuros usam `visual_logo.py` (só a logo). `visual.py` fica para a live 1 de 25/11.

## 26/11: Histórico de envios na Visão geral

- Quadro `historico(G,d)` logo abaixo dos alertas: resumo de uma linha (envios por canal, mensagens, custo, não saiu, agendados, pendentes) e três colunas. Feitos = ENVIADO e NÃO ENVIADO (vermelho), mais disparos da Infobip sem linha. Agendados = AGENDADO, PROGRAMADO, TESTE OK. Pendentes = o resto com data; no Hoje entram também os atrasados.
- Filtro próprio (`hF`, `hD`, `hC`; `data-hf`, `data-hc`, campo `hdi`), separado do filtro da jornada. Onboarding e automações do AC não entram (não são linha da planilha).
- **E-mails no ar (26/11):** `monta_fluxo.no_ar()` lê no AC o assunto, a prévia e o HTML dos e-mails em `pendente_ac.json` (email-NN = mensagem 7431+NN), e a tela mostra isso no fluxo, no detalhe e em Números; a versão nova só aparece na Aprovação. Rodar `sobe_painel.py` de novo depois de gravar uma versão nova no AC.
- **E-mails por dia:** a coleta de 2 min lê a chave `ac_dia` (nó "AC antes") e grava o total de cada e-mail na 1ª leitura do dia; do dia = marco seguinte (ou total atual) − marco do dia. Campanhas ganharam `ult` (último envio, Brasília). O Histórico usa isso para a confirmação (653) e a jornada (654).

## 26/11 tarde: Visão geral mais limpa e Grupos no visual do WhatsApp

- Topo: só os dias (clicáveis, `abreJ`) e a próxima live; sem barras e sem cartões. Avisos: `avisos()` mostra uma linha; a lista abre na gaveta (`data-avs`). Histórico: só disparos da planilha e da Infobip.
- **Cada lead** (`cadaLead` em `agrega.js` e na tela): os 14 últimos inscritos com inscrição, API de confirmação (Entregas, api-00), e-mail de confirmação (nó "AC 653 últimos" na coleta de 2 min → `ac.em`, resumo do fim do número → hora) e entrada no grupo. `coleta_leads.js` passou a guardar o resumo no `ult`. Só nome e horas chegam à tela.
- Saúde do sistema: quadros com `data-sp` abrem `popSaude` (nomes e horas). Gráfico de inscrições e grupo é acumulado.
- Grupos: `zapConv`, `zapHead` e `ZBAR` desenham a conversa como no WhatsApp para computador; linha da planilha com PEÇA "AÇÃO · ..." vira aviso do sistema ("mudou o nome do grupo para ..."). Ver o grupo usa o grupo que o link abre (`saude.link.para`), sem seletor.

## 08/12: avisos com data e sem template

- Cada aviso guarda quando apareceu (`desde`, vem do resumo anterior; se some e volta, a data é nova). A tela mostra "apareceu hoje 15:10" e, na linha de cima, "desde ...". Avisos que já existiam ganharam 08/12 15h10, hora em que a contagem começou.
- Avisos de template (Marketing, pausado, qualidade) saíram, a pedido do Marcos Paulo. A situação segue em API › Templates e o alarme urgente no WhatsApp continua.
- Plano do back-end: [[automacao/sistema-mensageria/plano-melhorias#Revisão de 08/12: back-end primeiro (pedido do Marcos Paulo)]].
