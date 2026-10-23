---
tipo: projeto
cliente: grupo-participa
professor: elaine
status: ativo
atualizado: 2026-10-23
---

# ATM 2 da Dra. Elaine · out/2026

Voltar: [[projetos/grupo-participa/elaine/CONTEXT|Elaine]]. A porta do projeto: leia este arquivo e vá direto à frente que a tarefa pede (API, e-mail ou grupo).

**O que é:** o segundo de três ATMs do Seminário da Dra. Elaine Montenegro (13/10, **27/10** e 17/11), decididos na reunião de 05/10/2026 com o foco de gerar caixa. Live **ter 27/10/2026, 19h30 (hora a confirmar)**. Chave na casa: `sem-atm-2026-10`. Em 14/10 o ATM 2 tinha chave mas **ainda não tinha pasta nem concepção** no gp-operacoes.

Fonte de tudo abaixo: `empresa/` (gp-operacoes), lido em 22/10/2026 na `origin/homologacao` (a cópia local da branch `marcos-paulo` está atrás do remoto). O caminho de cada fato vai entre crases.

## 0. Padrão do evento (22/10)

- **Tag padrão:** `sem-atm-27-2026-10`, na frente de todo template, disparo de API, campanha de e-mail, lista e automação. Depois vem o nome do disparo. Processo: [[mensageria/setup-de-evento]].
- **ActiveCampaign:** lista 640 `[sem-atm-27-2026-10] LEADS`, tag 912 `[sem-atm-27-2026-10] LEAD`, automação **630** `[sem-atm-27-2026-10] ONBOARDING` (entrou na 640 → tag 912 → e-mail 3622), criada em 22/10 e inativa até ser ligada no construtor.
- **Hora: 19h30** (confirmada em 22/10). A página de captura ainda diz 19h.
- **Grupo:** `https://sndflw.com/i/sematmout2` (vem da página de obrigado do ATM 2).
- **Copies e imagens:** sempre em `copy/` (ver abaixo). Geradores em `pecas/fonte/`.
- **Números:** Unnichat (WABA do Marcio, final 7957) para o fluxo de inscrição; Infobip, remetentes dedicados finais 2976 (Elaine Montenegro) e 1864. Números completos na aba CONFIG da planilha.
- **Página:** `atm.guardioesdolegado.com.br/ak1`, "Reunião com os Guardiões do Legado", terça 27/10 pelo Zoom (a página diz 19h, corrigir para 19h30); o link sai só no grupo.
- **Peças:** sempre foto da Dra. Elaine com CTA grande no meio + copy embaixo.
- **Listas de disparo** (Victor Hugo, 21/10; pasta do Drive "Seminário ATM 2 - Outubro (27/10)" > 01.4 - DISPAROS). Números conferidos no Resumo de cada planilha depois do corte CSM de 21/10:

| Lista | Canal | Aba de disparo | Contatos | Planilha |
|---|---|---|---|---|
| L1 · Base fria | só e-mail | Contatos | 94.344 | `1x0OIXeWzD76VFYqlUoUewtYFxabs-rUtZQSueeCPCx4` |
| L2 · Base quente (by the way) | API | Telefone válido (API) | 1.469 | `1C5Foti0alZKQhxh0YivPYag6WOqpemcmowcAgAuql_U` |
| L3 · MQL (patrimônio a partir de R$ 800 mil) | API | Telefone válido (API) | 1.757 (1.751 com e-mail) | `14Y48re8zwv-GsAji-rYcgah4ydwKPavehtmegL1tY-o` |

  Já estão fora: o ATM de 13/10 (lead, grupo, pré-checkout, compra), compradores de SV, Croqui e Holding, Turma Especial, Central de Alunos, ex-THB e as bases da Black (CSM). Dado de lead nunca entra no repositório.

## 1. Os ATMs da Dra. Elaine até aqui

| Edição | Live | Público | Resultado | Fonte |
|---|---|---|---|---|
| ATM jul/26 | 16/07, 19h; replay 17/07 | 40 mil na base; API do 3³ só para ~2.000 do pré-checkout | 324 no grupo, 74 ao vivo, 6 vendas no dia 1 e 7 no ciclo, tráfego zero | `projetos/2026-10-estudo-dos-eventos/seminarios.md` §3.2 |
| Seminário ATM set/26 | 09/09, 19h; replay 10/09, treplay 11/09 | leads dos Seminários do Marcio e da Elaine, sem quem reagiu ao último ATM | 599 leads, 490 no grupo (81,8%), pico 127, 8 vendas no dia 1. Base oficial do ciclo: 904 | `projetos/2026-09-seminario-atm/debriefing.md` |
| ATM 1 out/26 | 13/10, 19h30; replay 14/10, treplay 15/10 às 19h30 | o mesmo do de setembro | 1 venda aprovada até 15/10 na planilha (o resto eram testes). Debriefing com o Victor Hugo, prazo 19/10 | `projetos/2026-10-atm-elaine-1/concepcao.md`; estudo dos eventos §3.2 |
| **ATM 2 out/26** | **27/10, 19h30 (a confirmar)** | a definir (modelo: o mesmo) | | `projetos/calendario.md`, linha 6b |
| ATM 3 nov/26 | 17/11, 19h30 (a confirmar) | | cai dentro do Downsell e do Encontro 4 do Acelera | `projetos/calendario.md`, linha 10c |

## 2. O modelo do ATM (como o ATM 1 rodou)

Evento rápido, de uma live só, para reativar e converter quem já está na casa. **Sem captação paga.** Oferta: a de 3.000, a mesma do Seminário (Sessão de Viabilidade; preço e mecanismo em `produtos-e-ofertas/servicos-do-escritorio/sessao-de-viabilidade.md`). Roteiro do fechamento da Elaine: `projetos/2026-09-seminario-atm/oferta-do-fechamento.md`.

| Etapa | ATM 1 (live 13/10) | ATM 2 por analogia (live 27/10) | O que é |
|---|---|---|---|
| 1. Reativação | 07 a 10/10 | 21 a 24/10 | 4 mensagens nos grupos antigos + 4 e-mails, um por dia. Conteúdo, **sem oferta**, CTA sutil no fim |
| 2. By the way | 07/10 | ~21/10 | Vídeo de estudo de caso (caso Rafael) por **API** para a lista de pré-checkout + tráfego de distribuição; depois o comercial liga e leva para o grupo |
| 3. Meteórico | 12, 13 e 14/10 | 26, 27 e 28/10 | Grupo novo, convite e **3 ao cubo**: três dias, três turnos, três mídias (API, ligação e e-mail) |
| 4. Live | 13/10 19h30, replay 14, treplay 15 | 27/10 19h30, replay e treplay sem hora | Oferta, régua de links nos cinco canais |

A coluna do ATM 2 é **dedução pela distância em dias**, não decisão. Hoje (22/10) a janela de reativação já começou e ninguém registrou nada no gp-operacoes.

**Público:** lista do ATM = leads dos Seminários do Marcio e da Elaine, **removendo quem reagiu ao último ATM**. Lista do by the way = quem chegou ao checkout da Hotmart nos seminários e não comprou a Sessão de Viabilidade. Cruzamento por e-mail **ou** os últimos 8 dígitos do telefone. (`projetos/2026-10-atm-elaine-1/concepcao.md` §3)

**Aprendizados do ATM de julho** (debriefing do Marcio em 20/07, `seminarios.md` §3.2): reativação sem CTA (só conteúdo); nunca disparar sexta nem fim de semana; live na terça; clique direto para o grupo, não para formulário; API para a lista toda de MQL, não só pré-checkout; no grupo, os dias 1 a 3 do seminário, não vídeos antigos; "ou compra ou bloqueia"; ligação pós-carrinho passando o telefone para a Elaine fez 33% das vendas. No ATM de setembro a ligação converteu 59% contra 53% da API (`mensageria/playbook.md` §9).

## 3. Regras da base da Dra. Elaine (valem para as três frentes)

Fonte: `marcas-e-publicos/seminario-elaine.md`. Base própria, regras **opostas** às da base do Marcio.

- **Nunca:** holding, holding familiar, abrir empresa, "empresa da família"; blindagem, blindar (usar proteger, estruturar, organizar); aula, professor, aluno (usar encontro, live, especialista, participante, inscrito, guardião).
- **Nunca mencionar replay ou treplay para a base.** No Seminário de junho o comparecimento caiu de 9,64% no CPL 1 para 2,39% no CPL 4 quando a base soube.
- Nunca prometer faturamento, retorno ou número de clientes. Nenhum número de patrimônio protegido ou famílias atendidas (não validado).
- Sem travessão. "Marcio" sem acento. Toda peça de convite com dia, hora e onde.
- Vocativo: "guardião / guardiã do legado". Encerramento dela: "Um beijo no coração de cada um de vocês. Fiquem com Deus."
- Autoridade confirmada: vice-presidente da Comissão de Estruturação de Ativos e Negócios da OAB Barra; ~20 anos; sócia do Carvalho de Sá & Montenegro.
- Ordem que funciona: a briga da família desperta, o imposto (reforma, ITCMD até 21%) marca a hora.

## 4. Jornada e onboarding (padrão da casa para lançamento gratuito)

Fonte: `departamentos/marketing/areas/mensageria/playbook.md` §5.1 e §5.3.

| Momento | O que acontece |
|---|---|
| Inscrição | Página de confirmação + **API de confirmação** + **e-mail de confirmação**, no mesmo minuto, como automação (regra do Arthur, 14/10). Diz o que é, data, hora com fuso, onde, quanto dura, e fecha com o link do grupo |
| Logo depois | Entrada no grupo. Maior vazamento do funil, tem régua própria de recuperação |
| Véspera | Lembrete por e-mail, API e grupo. Sem mencionar gravação |
| No dia | Confirmação de presença e ligação automática |
| Ao vivo | "Estamos ao vivo", chat e moderação, alguém da área presente |
| Carrinho | Abertura simultânea em cinco canais, nesta ordem: chat, API individual, grupo, QR na tela, e-mail |
| Fechamento | Última chamada e recuperação, **sempre** com corte de quem já comprou |

Mensageria do ATM 1 (concepcao §5, tarefa 22): lembretes de véspera, do dia, de uma hora antes e "estamos ao vivo". Replay e treplay com a mesma régua de links nos cinco canais (tarefa 24).

## 5. Frente API (terminal "API")

- **Cascata V1 a V5** buscando a categoria utilidade da Meta (marketing custa ~5x). Sobe a V1; se reprovar ou cair em marketing, sobe a V2, até a V5. Registrar versão aprovada e categoria. Na V5: tom de aviso, data, hora, um link, sem "oferta, condição, desconto, exclusivo, garanta, última chance, vagas", sem emoji. (`playbook.md` §5.3; skill local `whatsapp-template-utility`)
- **Teto de 30 a 50 conversas novas por dia por número.** Nada de disparo em massa por WhatsApp fora dos grupos; não contornar com número novo. (`disparar-por-api.md`; `2026-09-seminario-atm/concepcao.md` §6)
- **Quem faz o quê** (`playbook.md` §5.8): o Marcos Paulo dispara com template já aprovado, com ficha aprovada pelo Jonathan; template novo ele escreve e propõe, a Jéssica aprova. Todo disparo entra no log central com hora e volume.
- Disparos do modelo: API de confirmação de inscrição; by the way (vídeo do caso Rafael para o pré-checkout); 3 ao cubo (API é uma das três mídias); lembretes; abertura de carrinho (2º canal); replay e treplay.
- Do nosso lado: imagens e copies do dia mandadas no chat para aprovação antes de subir na Infobip; teste no número final 1203 de 15 a 10 min antes de todo disparo agendado; depois do disparo, registrar com a skill `registro-disparo-api`.

## 6. Frente e-mail (terminal "E-mail")

- **Três assuntos A, B e C** em todo e-mail (direto com data e hora; nome ou curiosidade; benefício ou dor), mais pré-cabeçalho, corpo e texto do botão. A planilha registra a abertura de cada assunto e o vencedor. (`playbook.md` §5.3)
- E-mail de confirmação de inscrição como automação, com os três assuntos.
- Reativação: 4 e-mails, um por dia, só conteúdo. No ATM de julho a reativação de quinta a domingo abriu 4%.
- **Não contar com e-mail para encher o grupo:** os e-mails do 3³ de setembro abriram 4 a 5% com 0,05% de clique e até 3.000 falhas por envio (`seminarios.md` §3.2); no CNHF, 16.517 envios a 5,4% deram ~165 cliques (`abrir-grupos.md`).
- E-mail é o 5º canal da abertura de carrinho. Ferramenta: ActiveCampaign (skill `email-activecampaign`).

## 7. Frente grupo (terminal "Grupo")

Fonte: `departamentos/marketing/areas/mensageria/processos/abrir-grupos.md` e `playbook.md` §5.3.

- Grupo novo do ATM. **Dois grupos de folga abertos, sempre**, e conferir no Sendflow se o "cheio" está cheio de verdade (em 31/08 a porta ficou fechada dois dias por isso). Teto de 150 a 200 por grupo.
- **Antifraude ligada antes do primeiro convite** (`proteger-grupo-contra-fraude.md`). Moderador por grupo, mensagem de regras na abertura, entrada fecha na data combinada e o fechamento é comunicado.
- Aquecimento: uma mensagem por dia, de preferência áudio; evasão acima de 10% quer dizer mensagem errada. Sem `@all`. Áudio: no máximo 5 encaminhamentos por vez.
- Ingresso: meta de 85%; alarme no mesmo dia se o ingresso do dia ficar abaixo de 81%. Separar a taxa do dia da acumulada.
- Escassez que só o grupo recebe: no ATM, a **playlist dos CPLs** só para quem se inscreve.
- Reativação nos **grupos antigos** (4 mensagens, uma por dia) é desta frente também.
- Na recuperação, separar quem tentou entrar e não conseguiu (fluxo) de quem nunca clicou (objeção "não quero grupo", resolve na página).

## 8. Em aberto (perguntar ao Arthur / à Jéssica antes de executar)

- Concepção, cronograma e tarefas do ATM 2: não existem no gp-operacoes. O ClickUp (etiqueta `sem-atm-2026-10`) ainda não foi conferido.
- Hora da live (19h30 a confirmar), dias e horas do replay e do treplay.
- Listas do ATM 2 (Victor Hugo) e exclusão de quem reagiu ao ATM 1.
- Remetente e números da API para a base da Elaine; quem revisa a copy na voz dela (a regra de 14/10 só define a voz do Marcio).
- Colisão: 27/10 também tem a consultoria ao vivo da Black, com a mesma equipe (bases separadas).
- O que o debriefing do ATM 1 concluiu (prazo era 19/10; não está no repositório).

## Onde está cada coisa

| Preciso de | Abra |
|---|---|
| **Planilha de mensageria** (CONFIG com números, tags e listas; NOTAS; API; E-MAIL; GRUPO) | https://docs.google.com/spreadsheets/d/1-Hiw6t2EFk1b8lU8_dtQGztFcTlTTgse3VWAqYtda9U |
| **Estratégia de 23 a 27/10 (vale sobre as de API e e-mail)** (molde do ATM do Marcio, custo em 3 versões) | [[projetos/grupo-participa/elaine/atm-27-2026-10/planos/estrategia-23-a-27]] |
| **Estratégia de API** (Infobip, L2 e L3, 22 a 27/10, teste de formato, custo) | [[projetos/grupo-participa/elaine/atm-27-2026-10/planos/api]] |
| **Estratégia de e-mail** (ActiveCampaign, L1, 22 a 27/10) | [[projetos/grupo-participa/elaine/atm-27-2026-10/planos/email]] |
| **Copies de onboarding** (API Unnichat, e-mail com HTML A/B/C, boas-vindas fixada do grupo), com as imagens | [[projetos/grupo-participa/elaine/atm-27-2026-10/copy/onboarding/README]] (`copy/onboarding/`) |
| **Copies de reativação por API** (13 peças, cada uma com a arte) | [[projetos/grupo-participa/elaine/atm-27-2026-10/copy/api/reativacao]] (`copy/api/`) |
| **Copies de reativação por e-mail** (7 e-mails) | [[projetos/grupo-participa/elaine/atm-27-2026-10/copy/email/reativacao]] (`copy/email/`) |
| Fotos e identidade da Dra. Elaine | [[projetos/grupo-participa/elaine/referencias/README]] |
| O que foi feito e o que está pendente | [[projetos/grupo-participa/elaine/atm-27-2026-10/notas\|Bloco de notas]] |
| Concepção do ATM 1 (o modelo) | `empresa/projetos/2026-10-atm-elaine-1/concepcao.md` |
| Regras da marca | `empresa/marcas-e-publicos/seminario-elaine.md` |
| Processos de mensageria | `empresa/departamentos/marketing/areas/mensageria/` |
| Drive do ATM 1 (para reaproveitar) | https://drive.google.com/drive/folders/1SAbapDpb8Ll6XxguMNKV3OSlRQcMU1Wb |
| Drive do ATM de setembro (`3 AO CUBO MENSAGERIA.docx`, plano de disparos) | https://drive.google.com/drive/folders/1jk--a-CKw9WXsSNZ9HGMd40P_5TcFlY9 |
| Slack | `#seminário-atm` |
