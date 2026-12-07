---
tipo: porta
projeto: sem-07-2026-12
professor: elaine
status: preparação
atualizado: 2026-11-23
---

# Seminário de Estruturação Patrimonial da Família · 07, 08 e 09/12/2026 · Dra. Elaine

Voltar: [[projetos/grupo-participa/elaine/CONTEXT|Elaine]]. Notas: [[projetos/grupo-participa/elaine/sem-07-2026-12/notas]].

**Datas:** seg 07, ter 08 e qua 09/12 (Marcos Paulo, 23/11). **Horário:** 19h30, os três dias (Marcos Paulo, 25/11). **Tag:** `sem-07-2026-12` (templates `sem_07_2026_12`). **Modelo:** seminário de setembro (sem-21-2026-09) e ATM 2; nunca o Patrimônio Brasil.

## Regras da base (`marcas-e-publicos/seminario-elaine.md`, gp-operacoes)

Sem holding, empresa, blindagem, aula, professor, aluno, replay. Primeira pessoa dela.

## Grupo (SendFlow, lido em 23/11)

Campanha `seminario-2026-12`, nome "Seminário de Estruturação Patrimonial - Dra Elaine Montenegro", limite 450, folga 2, só admins falam, modo seguro. Grupos #1 (9 pessoas) e #2 (2). Link https://sndflw.com/i/seminario-2026-12 abre o #1. Foto atual: logo do Patrimônio Brasil; descrição atual: "descrii". As duas a trocar.

## Em aberto

- Plataforma: YouTube, como em setembro (confirmar).
- Formato: a tarefa 17tya50wv44 do ClickUp (17/11, datas 08 a 13/12, diferentes destas) fala em CPL 1 e 2 gravados em estreia e pitch ao vivo em 09/12. Se valer, "ao vivo" não pode ser dito de 07 e 08. As copies não dizem "ao vivo".
- Formulário: é na própria página, sem link (Marcos Paulo, 25/11). Nenhuma mensagem pede formulário.
- Temas das três noites (os de setembro não foram copiados).
- Verba da API.
- Logo do e-mail de setembro (nivelouro.com.br) está 404: o cabeçalho usa texto.

## Peças

`copy/grupo/grupo.md` · `copy/api/onboarding.md` · `copy/email/onboarding.md`. Geradores em `pecas/fonte/`.

## Onde está cada coisa (23/11)

| O quê | ID |
|---|---|
| Planilha de leads (a página grava em Leads e Pesquisa; o robô em LEADS 360, MATRIZ, RESUMO) | 1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ |
| MENSAGERIA do evento (cópia do modelo) | 1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE |
| API | remetente 1864 (foto dela; HIGH, FLAGGED), templates insc_u1 (em uso) e u2, Utilidade; u3 em análise |
| ActiveCampaign | lista 733, tag 981, automação 653 (rascunho), campanha 3979, mensagem 7431. Não abrir o e-mail no editor do AC (regrava por cima) |
| SendFlow | sendhook `[sem-07-2026-12] INGRESSOS WPP (n8n)` na campanha seminario-2026-12 |
| Infobip | assinatura `sem-07-botoes-1864`. A assinatura específica vence a geral: o que não é SEM07_ o fluxo de botões reenvia ao roteador antigo. Ao encerrar o evento, apagar a assinatura |

| Fluxo n8n | ID | Estado |
|---|---|---|
| ONBOARDING · LEADS → API + E-MAIL | GJrngcnDNPAi10GO | ativo, trava `LIGADO = false` (só o 1203) |
| ONBOARDING · BOTÕES · 1864 | JEEj861yRUM8JfKu | ativo |
| ENTREGAS · relatório da Infobip | vkYTf4PrKDdvDQ1Q | ativo |
| GRUPO · entradas e saídas | 8eyIvzHQfg3ubmWc | ativo |
| LEADS 360 · consolida (10 min) | MdaWaf83kPgDOzut | ativo |

Código em `pecas/fonte/n8n/` (`sobe.py` sobe, `testa.js` testa). Disparo em massa: usar `bulkId` = código (sem-07-2026-12-api-NN) e o `notifyUrl` do fluxo de entregas, senão a pessoa não aparece na MATRIZ. E-mail: o nome da campanha começa com `[sem-07-2026-12]` e traz `email-NN`.

## Jornada de e-mails (24/11)

Automação **654** do AC (rascunho), mesmo gatilho da 653 (lista 733), 16 e-mails em 12 dias: um por dia, dois nos dias 3, 6, 9 e 12. Linear, sem condição: recebe tudo mesmo sem abrir nem entrar no grupo. Copies em `copy/email/jornada/jornada.md`, gerador `pecas/fonte/jornada.py`, gravação no AC `pecas/fonte/sobe-jornada.py [link-do-formulario]`, IDs em `pecas/fonte/jornada_ac.json`. Faltando o link do formulário: e-mails 04 e 08. Fim: fluxo n8n bcPDZ7Usb83AqJju tira da 654, de hora em hora, de 07 a 12/12, quem ainda estiver nela. Quem se inscreve depois de 25/11 recebe menos e-mails.

## Onboarding na MENSAGERIA

Aba ONBOARDING: resumo por canal, funil e uma linha por peça (API, e-mail, grupo, SMS, ligação). O robô MdaWaf83kPgDOzut preenche envios, entregas, aberturas, cliques, falhas e custo a cada 10 min. SMS e ligação à mão. Docs de copy: pasta COPIES · ONBOARDING no Drive (1QlNU0EWmQMlpXohQOCifBCjHm5Nxa3uh). Pasta do evento (1ojnHwtS5gkNzOGJNQzfu2FsDoRP5D-dr) com leitura para o Victor Hugo desde 24/11. Próximo e-mail de disparo: email-17.

## Ligado desde 24/11 15h34

Onboarding da API e entrada na lista 733 ligados por ordem do Marcos Paulo. Liga e desliga no painel (chave `liga`), não mais no código.

## Para ligar (histórico)

1. Trocar `LIGADO` para true no nó "Quem é novo" (GJrngcnDNPAi10GO). 2. Ativar as automações 653 e 654 no AC **antes**, senão quem entrar na lista não recebe o e-mail. 3. Pôr o link do formulário em SEM07_ENTREI (JEEj861yRUM8JfKu), se houver.

## MENSAGERIA no modelo do PB (24/11)

Abas PAINEL, API, E-MAIL, GRUPO, LIGAÇÃO, SMS, ONBOARDING e CONFIG. Colunas iguais de A a S, STATUS na **H** (menu em `CONFIG!H5:H14`), uma seção por CPL: 07, 08, 09, 10 e 11/12, sempre 20h (CPL 4 e 5 pelas datas dos seminários de julho e setembro, a confirmar). Horários: régua do PB meia hora depois; SMS 16h e ligação 18h10/19h dos seminários. Montada por `pecas/fonte/planilha/monta-mensageria.py` (regrava do zero: não rodar depois de preencher). O motivo de um NÃO ENVIADO vai no `notas.md`. Fórmula TEXT nesta planilha usa padrão em inglês ("0.0%", "#,##0.00").

## Visual dos e-mails (24/11)

`pecas/fonte/visual.py`: fundo branco, logo do Seminário e 6 botões (relevo, pílula com seta, cartão com data, moldura, ingresso 07 DEZ e formulário). `jornada.py` + `sobe-jornada.py` (jornada) e `confirmacao.py --subir` (confirmação v3). A lista 733 foi criada pelo Claude em 23/11.


## Aba NOTAS (24/11)

Visível de novo, a pedido do Marcos Paulo. **Toda ação** entra com `pecas/fonte/planilha/anota.py` (o pedido dele em nome dele, o que foi feito em nome do Claude), além do `notas.md`. Edição manual da planilha não entra sozinha.

## Horário: 19h30 (25/11, ordem do Marcos Paulo)

Trocado em: template `sem_07_2026_12_insc_u4` (Utilidade, no onboarding desde 25/11 11h03), boas-vindas do n8n, 17 e-mails do AC (653 e 654), régua da planilha, LIVES e CONFIG. Docs de copy do onboarding corrigidos em 25/11. Falta: descrição dos grupos e página. Prévias (preheader) dos 17 e-mails limpas: traziam texto de outro evento.

## Aquecimento, roteiros e oferta (25/11)

Pauta, minutagem dos CPLs, oferta, público, prazos e divergências em `aquecimento-e-oferta.md`; textos completos em `roteiros/`. Ler antes de escrever qualquer copy do evento.

## Documentos das copies (25/11)

Pasta COPIES · DISPAROS (1HDpKMI9WEOXMGc1hZqDFRkB85E7ATP1P) e ROTEIROS (1SJ5-RaorRiWRKtuVy4_VkJNJr19217Q4). Um documento por peça, gerado por `pecas/fonte/docs_copies.py`; IDs em `pecas/fonte/docs_ids.json` (código da peça → documento). Editar sempre no mesmo documento, pelo conector Google Docs (`read_doc`, `update_doc`), lendo antes. Coluna COPY "a escrever" = em branco; "abrir copy" = escrita. CPL 4 e 5 ficaram de fora. Donos dos arquivos: conta da Isabela; Marcos Paulo edita; Victor Hugo só lê.

## Live 1 (25/11) e CSV de quem recebeu

3 APIs (api-15 a 17, linhas A015 a A017) e 3 e-mails (email-17 a 19, E002, E031, E032), só inscritos. Copy: `copy/live-1/copies.md`, gerador `pecas/fonte/live1/pecas.py --hora --link`, artes `gera-artes.js`. Estreia gravada: dizer "começou", nunca "ao vivo". CSV por disparo: `pecas/fonte/recebidos.py <código> "<tema>" [--planilha]` (só lê; CSV em ~/Downloads/sem-07-recebidos, fora do git; cadastrar código → ID da peça no dicionário `ID`). E-mail: antes do envio, congelar a lista em `foto-<código>.csv` (o AC não diz quem recebeu, só quem abriu, clicou ou voltou). Código seguinte: api-18 e email-20.

## Pasta no Drive (25/11)

Tudo fica em **DISPAROS MP** (1qd0J2RznIANZvlDabBnyQYGiRM105RX5), dentro de 01.4 - DISPAROS do evento (Victor Hugo). Toda a empresa edita o que está ali, menos LISTAS, que tem herança desligada (só Marcos Paulo e a conta da Isabela): CSV de lead só vai dentro de LISTAS. A pasta antiga 1ojnHwtS5gkNzOGJNQzfu2FsDoRP5D-dr guarda só APAGAR.

## Noites (temas e links, Marcos Paulo 07/12)

| Noite | Tema | YouTube |
|---|---|---|
| 07/12 · CPL 1 | Será que a sua família precisa de estruturação patrimonial? | https://youtube.com/live/wVPf6s_j1vM |
| 08/12 · CPL 2 | Como evitar o inventário e proteger o patrimônio? | https://youtube.com/live/8Ovc6KrWNfw |
| 09/12 · CPL 3 | A ferramenta que protege o seu patrimônio de vez | https://youtube.com/live/DKX6fyDgTdk |

Links rastreados da 1ª noite (Switchy → YouTube): `sua-familia-precisa-g` (grupo), `-ap` (API), `-e` (e-mail).
