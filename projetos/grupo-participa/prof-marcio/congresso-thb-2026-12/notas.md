---
tipo: diario
projeto: congresso-thb-2026-12
atualizado: 2026-11-27
---

# Notas · Congresso Online do THB

## 27/11/2026

- Levantamento completo no Slack (#congresso-online-thb, DMs do Arthur e do Victor) e no gp-operacoes (`origin/arthur-galvao`, `projetos/2026-12-congresso-thb/`). Resumo no [[README]].
- SendFlow: campanha "Congresso" renomeada para `congresso-thb-2026-12`; nome padrão do grupo trocado para "Congresso Online de Estruturação Patrimonial e de Negócios" e ação de troca do nome do grupo #1 criada (era "Congresso #1"). Grupo com 2 participantes; descrição ainda "congresso".
- Concepção v0 da mensageria em [[concepcao-mensageria]], para a proposta ao Arthur até 01/12, 12h.

## 28/11/2026 (registrado em 30/11, a partir da conversa colada pelo Marcos Paulo)

Feito em outra sessão do Claude Code, que não deixou registro.

- **Página do Congresso:** timeholdingbrasil.com.br/congresso/ · `utm_campaign=congresso-thb-2026-12`, com sck e link rastreado no Switchy.
- **API · convite 1 · ENVIADO 28/11 ~21h** · template `congresso_thb_2026_12_convite_u1` (imagem + botões "Confirmar presença" e "Sair"), pelo número 5521987717946. Pedido como Utilidade, **a Meta reclassificou para Marketing**. 708 enviados (todos os aptos da lista do Victor): Aurum 468, Implementação Assistida 231, Platina 9; 7 nomes de escritório começam com "Olá, colega!". 708 aceitos pela Infobip; entrega e leitura só no painel da Infobip. Custo estimado: 708 × R$ 0,47 (Marketing) ≈ **R$ 333** (conferir no log em até 48 h). Teste no 1203 antes.
- **E-mail · convite 1 · ENVIADO 28/11 ~21h** (AC) · assunto "[Nome], a sua isenção no 1º Congresso do Time Holding Brasil", remetente Prof. Marcio Carvalho de Sá. 691 ativos dos 757 importados (66 descadastrados ou inválidos). Em 29/11: 688 entregues, 3 devolvidos, 95 aberturas (13,7%), 17 cliques (2,5%), 0 descadastros.
- **Liberação:** o Marcos Paulo deu o "sim" e assumiu a liberação (o Victor tinha pedido que a lista passasse pelo Arthur antes). Avisar o Arthur.
- **Confirmações:** a lista de pré-inscrição do AC foi de 5 (testes) para 30 em 29/11, ou seja, 25 confirmações.
- **Imagem da API** no Drive da Isabela: "congresso-thb-2026-12-convite-api.jpg". Não apagar nem mover.
- **Perfil do grupo:** foto com o símbolo em fundo escuro; nome "Congresso Online 11 a 13/12 · Time Holding Brasil"; descrição pronta (grade e Diamantes saem aqui primeiro, horário e sala, avisos).

### Pendências deixadas em 28 e 29/11
1. Criar o grupo no SendFlow e passar o link ao Luis para a página de obrigado (o botão "Entrar no grupo" está sem link). Depois, mensagem para quem já confirmou entrar no grupo e fixar a G1.
2. Grupo fechado ou aberto: a página de obrigado diz "avise no grupo".
3. Tirar dos próximos envios quem tocou em "Sair".
4. Gerar uma chave nova da Infobip e revogar a atual (foi colada no chat).
5. Apagar no Make o cenário "[congresso-thb-2026-12] INFOBIP · teste da API (temporário, Claude)", que está desligado.
6. Próximo toque: e-mail dos quatro temas na terça, 01/12, às 9h, só para quem não confirmou. Os lembretes de 07 e 10/12 pela API também vão cair em Marketing.
7. Registrar na planilha de mensageria do evento, que ainda não foi identificada.

## 30/11/2026

- **Planilha de MENSAGERIA criada:** `[congresso-thb-2026-12] CONGRESSO · MENSAGERIA` (12B0UXU9Opfq96tKMzzk2sg_CAbh8e23AGiQzIgImYLc), em Drive › CONGRESSO › 01.4 DISPAROS › 01.4.2 - MENSAGERIA (1oJhXctMlICn77T0NZ8NhY5XPcXsvqvd0). É uma cópia da do HT34 com o conteúdo do HT34 apagado. CONFIG preenchida; API e E-MAIL linha 7 = convite 1 (ENVIADO); linha 8 = convite 2 de hoje (PENDENTE); NOTAS com 3 registros. A aba DISPAROS não aceitou gravação, só o título ficou do HT34.
- **Drive:** pasta CONGRESSO (1H8IViLQ2x-SPK5tbUSmz-fYfhTNPwdF4), concepção v2 de 27/11 no Doc "Concepção" (1MKZdi0OjK-Jg_plSvbMn0WBHbTF6lnNrY9PAY0zQIDM). Temas dos painéis: Sessão de Viabilidade, IA, Fiscalização, Imunidade do ITBI. Sala do Zoom com limite: "quem se inscreve sem ir toma a vaga de outro".
- **AC:** lista 739 CONVITE (690 ativos), lista 738 Pré-inscrição (**45** em 30/11), lista 740 TESTE.
- **Make:** cenário temporário da Infobip (5073222) apagado, com ordem dele.
- **Decisões dele:** grupo do SendFlow já criado e fechado; a chave da Infobip não será revogada.
- **Grupo do SendFlow** (campanha `congresso-thb-2026-12`, ordem dele: o link desta campanha é o dos disparos): 1 grupo, "Congresso Online 11 a 13/12 · Time Holding Brasil #1", **41 participantes** (8 admins) em 30/11 11h; fechado; convite https://chat.whatsapp.com/I1vm9PvsiSTFAMFf5hCT1Z.
- **Peças de 30/11 preparadas** (`pecas/cria_pecas_30_11.py`, `gera_emails_30_11.py`, `sobe_email_ac.py`):
  - Switchy: `o.timeholdingbrasil.com.br/confirme-sua-isencao-ap` e `-e` (página com UTM e sck `…|convite-2|nao-confirmados`); `grupo-do-congresso-ap` e `-e` (grupo #1).
  - Infobip 7946: `congresso_thb_2026_12_convite_u2` (MARKETING, **aprovado**) e `congresso_thb_2026_12_grupo_u1` (UTILIDADE, aguardando a Meta).
  - AC: campanha 4021 E2 (convite 2, não confirmados) e 4022 E3 (confirmados → grupo, lista 738), rascunhos. Lista nova "[congresso-thb-2026-12] CONVITE 2 · não confirmados (30/11)" com os 654 (690 da 739 menos os 36 que já confirmaram).
  - Listas da API (fora do git): convite 2 = 671 números (Aurum 441, Implementação 221, Platina 9; 20 nomes de empresa → "colega"); grupo = 43 dos 45 confirmados (2 sem celular).
  - Teste do convite 2 no 1203 enviado às 11h20 (aceito pela Infobip).
- **11h30 · AGENDADO para 12h** (ordem dele: "agende para 12h"): e-mail E2 (4021, lista 741, 654) e E3 (4022, lista 738, 45) no AC, sdate conferido às 12h de Brasília; API convite_u2 (671, cerca de R$ 315) às 12h pelo Mac desta sessão, com as listas refeitas às 11h58. Teste do grupo_u1 no 1203 chegou **sem arte** (ele cobrou): criado `congresso_thb_2026_12_grupo_u2` com a imagem do convite (Utilidade, id 1019517543876363); o envio do grupo (43) sai com o u2 quando a Meta aprovar. O u1 sem arte não será usado.
- **12h · ENVIADO.** E-mail E2: 654/654 entregues. E-mail E3: 46/46 entregues. API convite_u2: 670 aceitos pela Infobip (lista refeita às 11h58), cerca de R$ 315. API grupo_u2 com arte: 44 aceitos, **cerca de R$ 21 em Marketing**.
- **Erro meu:** o grupo_u2 saiu antes da decisão dele (u2 em Marketing ou u1 sem arte em Utilidade). O agendador checava o texto "APPROVED UTILITY" na saída inteira, e a linha do u1 (aprovado em Utilidade) passou como se fosse do u2. Diferença de custo: cerca de R$ 17. Lição: conferir o status pelo nome exato do template, nunca pela saída combinada.
- CSV de quem recebeu: ~/Documents/congresso-thb-2026-12-recebidos/ (fora do git).

### 30/11 15h55 · Métricas reais (log da Infobip, AC, Switchy, SendFlow)

- **API convite 2 (convite_u2): NÃO entregue, 0 de 670.**
  - 638 foram recusados pela Meta com "parâmetros do template não batem" (EC_INVALID_TEMPLATE_ARGS). Os outros 32 estavam bloqueados por terem tocado em Sair.
  - Custo R$ 0.
  - O teste no 1203 às 11h14 e às 11h29 já tinha dado esse erro. Só conferi se a Infobip aceitou o envio, não se entregou.
  - Lição: depois do teste, ler o log de entrega antes de liberar a base.
- **API convite 1 de 28/11 (convite_u1): 49 entregues de 708.**
  - 601 foram barrados pelo limite de frequência de marketing da Meta.
  - 35 estavam bloqueados, 18 deram erro no aparelho e 3 na operadora.
  - Custo real R$ 24,44, não os ~R$ 333 estimados.
- **API grupo (grupo_u2): 10 entregues de 44.**
  - 24 foram barrados pelo limite de frequência. 29 cliques no link.
  - Custo real R$ 5,17.
- **E-mail:**
  - E1: 132 aberturas únicas e 34 cliques.
  - E2: 71 aberturas e 24 cliques.
  - E3: 10 aberturas e 4 cliques.
- **Pré-inscritos (lista 738):** 71, eram 46 às 12h.
- **Grupo #1:** 62 participantes, 54 sem os 8 ADMs.
- **Planilha:** API linhas 7 a 9, E-MAIL linhas 7 a 9 e NOTAS linha 9.

### 30/11 16h06 · Regra: Marketing aprovado vira Utilidade

- Ordem dele, para todos os projetos: template aprovado em Marketing é refeito na hora em Utilidade. A regra está na memória e no CLAUDE.md global.
- Aplicada no convite: `congresso_thb_2026_12_convite_u3` (só texto, tom de aviso, botão Confirmar isenção) submetido como UTILITY, em análise na Meta. Script em `pecas/cria_convite_u3.py`.
- O grupo já tem a versão em Utilidade, `grupo_u1`.
- Planilha: aba API linha 10 (PROGRAMADO) e NOTAS linha 10.

### 01/12 14h40 · Convite da API com a arte e os 4 temas (pedido dele)

- `convite_u4`: arte do Congresso, os 4 temas dos painéis (texto do E1) e botão Confirmar isenção. A Meta aprovou como **MARKETING** (R$ 0,47). O teste no 1203 foi entregue.
- `convite_u5`: o mesmo texto sem a arte, submetido como UTILITY pela regra. Em análise.
- Reserva: `convite_u3`, curto, aprovado como UTILITY e com teste entregue.
- Envio só com a escolha e a ordem dele. Na planilha: aba API linha 10 e NOTAS linha 11.

### 01/12 15h15 · 4 peças AGENDADAS para 18h (ordem dele: "pode enviar para a base")

- **API (Mac desta sessão):**
  - `convite_u5`, Utilidade: 606 não confirmados, ≈ R$ 48.
  - `grupo_u1`, Utilidade: 62 confirmados, ≈ R$ 5.
  - Listas refeitas às 17h58, sem confirmados e sem os 37 que tocaram em Sair. Log de entrega às 18h15.
- **E-mail (AC, 18h de Brasília, conferido):**
  - E4 "Você vem?", com a arte e os 4 temas: campanha 4023, lista 741 (623). Link `voce-vem-ao-congresso-e`.
  - E3b para os confirmados novos: campanha 4024, lista 743 (33).
  - As listas 741 e 743 são refeitas de novo às 17h55.
- Planilha: API linhas 10 e 11, E-MAIL linhas 10 e 11, NOTAS linha 12.

## 01/12 18h15 · 4 peças ENVIADAS às 18h

- API convite_u5 (Utilidade, 7946): 606 aceitos, 528 entregues em 15 min (87%), 62 pendentes, 16 erro no aparelho. Nenhum barrado por limite de frequência (no Marketing de 28/11 foram 601 de 708). Custo real R$ 47,20.
- API grupo_u1 (Utilidade): 62 aceitos, 52 entregues, 4 pendentes, 5 erro no aparelho, 1 bloqueado. R$ 4,48.
- E-mail E4 (4023, lista 741): 623 de 623 entregues. E3b (4024, lista 743): 33 de 33.
- Planilha: API e E-MAIL linhas 10 e 11 em ENVIADO; NOTAS linha 13.

## 02/12 10h30 · resultado das peças de 01/12 18h

- Pré-inscritos (lista 738): **218**, eram 79 antes do envio; 141 entraram desde as 18h de 01/12 (128 até a meia-noite).
- API convite_u5: 542 de 606 entregues (89%), 176 cliques em `confirme-sua-isencao-ap` (32% dos entregues), R$ 47,20. Utilidade sem nenhum bloqueio de frequência.
- API grupo_u1: 55 de 62 entregues, 30 cliques em `grupo-do-congresso-ap`, R$ 4,48.
- E-mail E4: 84 aberturas (13,5%), 9 cliques. E3b: 10 aberturas, 2 cliques.
- E1 a E3 atualizados na planilha: E1 140 aberturas e 37 cliques, E2 117 e 33, E3 17 e 4.
- Lição: o mesmo público, em Utilidade e só texto, confirmou mais em uma noite do que em três dias de Marketing.

## 02/12 16h10 · 4 peças AGENDADAS para 18h (ordem dele: "pode agendar sem problema")

- Copy nova para não repetir a de ontem:
  - API: convite_u3 (Utilidade, já aprovado em 30/11, nunca enviado), aviso curto da isenção com prazo 10/12. Teste no 1203 entregue às 16h00, R$ 0,08. ~465 não confirmados, ~R$ 37. Botão no mesmo link `confirme-sua-isencao-ap`; cliques medidos pela diferença entre 17h59 e 18h15.
  - E-mail E5 "Já passamos de 200 confirmados" (campanha 4053, lista 741, 510): carta curta, sem a arte e sem o bloco do E1; ângulo dos colegas que confirmaram (79 → 225 no AC). Link `ja-passamos-de-200-e` (UTM convite-5). Gerado por `pecas/gera_e5_02_12.py`.
- Grupo: grupo_u1 para os ~145 confirmados que ainda não receberam o link (~R$ 12) e e-mail E3c (4054, mesmo do E3b) para a lista 745 (148).
- Listas: 741 perdeu 112 que confirmaram. Refeitas de novo às 17h55 e 17h58.
- Planilha: API e E-MAIL linhas 12 e 13, NOTAS linha 15.

## 02/12 18h15 · 4 peças ENVIADAS

- Pré-inscritos às 17h55: 227. Listas refeitas na hora: 741 ficou com 508 e 745 com 150.
- API convite_u3: 463 enviados, 389 entregues e 57 pendentes no log das 18h15, 17 erro no aparelho. 16 cliques novos em `confirme-sua-isencao-ap` (190 → 206). R$ 35,68 até agora.
- API grupo_u1: 147 enviados, 142 entregues e 5 pendentes. 18 cliques em `grupo-do-congresso-ap` (60 → 78). R$ 11,76.
- E-mail E5 (4053): 508 de 508 entregues. E3c (4054): 147 de 147.
- Amanhã cedo: aberturas, cliques do E5, log final da API e quantos confirmaram.
- Planilha: API e E-MAIL linhas 12 e 13 como ENVIADO, NOTAS linha 16.

## 04/12 · Convite "falta uma semana": 6 templates em UTILIDADE (ordem dele: "utilidade")

- Fonte: doc do Arthur "Convites do Congresso · WhatsApp, e-mail e grupos do THB" (03/12). O doc pedia Marketing; ele mandou Utilidade.
- Texto virou aviso (molde da convite_u3/u5): cadastro da lista, data, horário, isenção do valor da inscrição de R$ 997, prazo 10/12, botão "Fazer minha inscrição". Script `pecas/cria_convite_semana.py`.
- Templates (7946): `congresso_thb_2026_12_semana_<lista>_u1` para membro_thb, aurum, diamantes ({{2}} = nível), acelera_holding e metodo_perfeito, em análise como UTILITY. `ex_aluno_u1` saiu MARKETING; refeito como `ex_aluno_u2` (UTILITY, em análise).
- Links no Switchy: `o.timeholdingbrasil.com.br/falta-uma-semana-<lista>-ap`, com a UTM exata do doc.
- Falta: listas do Victor (sem os pré-inscritos), e-mail e grupos do Time, ordem de envio.
- Planilha: API linha 14 (PROGRAMADO), NOTAS linha 21.

## 04/12 10h15 · os 7 "falta uma semana" voltaram MARKETING; versão Utilidade submetida

- `semana_membro_thb_u1`, `ex_aluno_u1/u2`, `aurum_u1`, `diamantes_u1`, `acelera_holding_u1`, `metodo_perfeito_u1`: todos APPROVED como MARKETING (R$ 0,47). Não saíram.
- Regra Marketing → Utilidade: submetida `congresso_thb_2026_12_semana_isencao_u1` (UTILITY, em análise), com o texto exato da `convite_u3`, que já passou como Utilidade. {{1}} = nome, {{2}} = programa ou nível (Time Holding Brasil, Aurum, Diamante, Platina, Diamante Vermelho, Acelera Holding, Método Perfeito). Botão "Confirmar isenção" com URL dinâmica `o.timeholdingbrasil.com.br/{{1}}` = o link `falta-uma-semana-<lista>-ap` de cada lista (UTM do doc mantida). Script `pecas/cria_semana_isencao.py`.
- Base: planilha do Victor `15bA1RQVRf_4gUzFDs_GKSComqlKrwiz4-YF_VaB1kJY` (9.116 pessoas, 8.973 com e-mail, 8.754 com WhatsApp; Diamante Vermelho 27, Diamante 47, Platina 35, Aurum 185, THB Implementação 282, THB 777, ex-alunos 7.415, MP 38, Acelera 310). Tirar os pré-inscritos no minuto do envio.
- Planilha: API linha 14 NÃO ENVIADO, linha 15 PROGRAMADO; NOTAS linha 22.

## 04/12 · Plano e verba da base THB (8 mil) na planilha (pedido dele)

- Planilha de MENSAGERIA do Congresso completada com o que falta enviar: API linhas 15 a 22 e E-MAIL linhas 14 a 20, todas PROGRAMADO (falta uma semana, lembrete 07/12, último dia 10/12, link do grupo, ao vivo 11 a 13/12). Datas e horários são proposta.
- Aba VERBA refeita (estava com o título do seminário): já gasto R$ 128,73; versões enxuta ~R$ 1.650, recomendada ~R$ 2.530, completa ~R$ 2.890 (Utilidade, teto). Aguarda o Arthur.
- **Ajuste (ordem dele):** na planilha fica só o que o Arthur pediu. API 15–17 e E-MAIL 14–16: convite "falta uma semana" (doc de 03/12), lembrete 07/12 e último dia 10/12 (plano dele de 27/11, a reescrever). Saíram ao vivo, link do grupo e 2º toque. VERBA: R$ 1.960 a gastar, R$ 2.088,73 no evento (teto).

## 04/12 10h5x · "Falta uma semana" com imagem, texto do Arthur, Marketing (ordem dele)

- Ele pediu imagem ("manda com a foto, marketing mesmo"). Arte nova 1200×628 "Falta uma semana · 2027 começa no Congresso", "Membros, alunos e ex-alunos têm isenção do valor da inscrição de R$ 997. Inscreva-se até 10/12", botão "Fazer minha inscrição", 11, 12 e 13/12 ao vivo pelo Zoom. Feita sobre a arte do convite_u4 (logo do Congresso + Prof. Marcio), fonte em `pecas/arte/falta-uma-semana.html`. Hospedada no storage do SendFlow (link na planilha).
- 6 templates `congresso_thb_2026_12_semana_<lista>_img1` (MARKETING, cabeçalho com a arte, texto exato do doc do Arthur, rodapé SAIR, botão com o link -ap da lista). Diamantes: {{2}} e {{3}} = nível (a Meta não aceita a mesma variável duas vezes). Script `pecas/cria_semana_img.py`.
- Reserva: `semana_isencao_u1` (Utilidade, só texto) para quem a Meta barrar por limite de frequência.
- Planilha: API linha 15, NOTAS linha 26.
