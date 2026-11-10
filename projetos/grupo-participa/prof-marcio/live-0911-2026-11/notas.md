---
tipo: notas
atualizado: 2026-11-07
---

# Live de Encerramento do Método Perfeito, 09/11/2026, 19h

Tag: `mp-live-0911`. Regra 0: nunca citar o tema interno da campanha para o público. Dado de lead fica fora daqui.

| Quando | Canal | O que foi feito | Status |
|---|---|---|---|
| 07/11 | Infobip 7946 | Templates `mp_live_0911_on_u1`, `_u2`, `_u3` enviados à Meta como Utilidade, com botões Entrar no grupo e Sair. Os três voltaram aprovados como MARKETING | PENDENTE (decisão: Marketing custa cerca de R$ 0,49) |
| 07/11 | Infobip 7946 | Teste de `mp_live_0911_on_u1` no final 1203, pedido pelo Marcos Paulo. messageId `mp0911-teste-a79bb95b2cad` | ENVIADO |
| 07/11 | Infobip 7946 | Nova tentativa como Utilidade, a pedido do Marcos Paulo: `mp_live_0911_on_u4` e `_u5` (só para inscritos, citam a inscrição) e `_u6` (sem citar inscrição), nos moldes de templates já aprovados como Utilidade. Resultado: `_u4` e `_u5` aprovados como UTILIDADE; `_u6` aprovado como MARKETING. Fluxo de entrada trocado para `_u4` | FEITO (só para inscritos; `_u4` ainda sem teste no 1203) |
| 07/11 | n8n | `[mp-live-0911] ONBOARDING · INSCRITO → TEMPLATE · Infobip 7946` (8Suf3Chc5Wjk6YjN) e `· BOTÕES ·` (pfswtq6pJuH8f0Nn) criados e desligados | PENDENTE (teste) |
| 07/11 | n8n | Tabelas `mp_live_0911_onboarding_enviados`, `mp_live_0911_onboarding_cliques` e `mp_live_0911_saida` | FEITO |
| 07/11 | Switchy | `o.dominiodometodo.com.br/on-0911-grupo` aponta para a campanha "Ultima Live - Método Perfeito" do SendFlow | FEITO |
| 07/11 | Arte | `mp_live_0911_on_aviso` e `mp_live_0911_on_grupo`, provisórias, com foto de peça anterior; gist secreto a40ab2e911c81b85947e8f3d81164196 | PENDENTE (arte final) |

| 07/11 | Infobip People | Listas 1 a 6 da planilha do Victor subindo em tags separadas `[mp-live-0911] L1` a `L6`. Contato novo entra por lote; contato existente recebe a tag por PATCH, que soma sem apagar as outras tags. A lista 7 ficou de fora: no plano é só e-mail | EM ANDAMENTO |

| 07/11 | Infobip 7946 | `mp_live_0911_ex_u1` (botão abre a janela) e `_ex_u2` (botão abre o grupo), texto "Comunicado aos alunos", aprovados como UTILIDADE | FEITO |

| 07/11 | Base da API | Marcos Paulo definiu as listas 1 a 6 (CSVs em Downloads): 22.793 telefones únicos. Link do grupo confirmado por ele: campanha "Ultima Live - Método Perfeito" do SendFlow | FEITO |
| 07/11 | Infobip 7946 | Teste de `mp_live_0911_ex_u2` no final 1203, messageId `mp0911-teste-c5d869767043`. `mp_live_0911_lead_u1` e `_u2` ("cadastrados", para as listas que não são de alunos) enviados à Meta | PENDENTE (Meta) |

| 07/11 | Infobip 7946 | Pedido do Marcos Paulo: API leva para o áudio. Templates `mp_live_0911_ex_audio_u1` e `_u2` enviados à Meta, com a arte `mp_live_0911_ex_audio` e botão Receber o áudio | PENDENTE (Meta) |
| 07/11 | n8n | Fluxo dos botões (pfswtq6pJuH8f0Nn) refeito: botão `MP0911_AUDIO` envia o áudio ex-compradores, espera 8 s e manda a mensagem com o link do grupo. Segue desligado; não testado | PENDENTE (teste e rota do clique) |

| 07/11 | n8n + Switchy | Decisão do Marcos Paulo: a mensagem depois do áudio leva para a inscrição, não para o grupo, e o "Responda EU VOU" sai. Fluxo dos botões ajustado; link `o.dominiodometodo.com.br/on-0911-insc` criado para nivelouro.com.br | FEITO (sem teste) |

| 07/11 | Infobip 7946 | `mp_live_0911_ex_audio_u1` e `mp_live_0911_lead_u2` aprovados como UTILIDADE; `_ex_audio_u2` e `_lead_u1`, como MARKETING. Teste do `_ex_audio_u1` enviado ao final 1203 e ao Arthur Galvão | ENVIADO |

| 07/11 11h19 | Infobip 7946 | Disparo L2 com `mp_live_0911_ex_audio_u1`, ok do Marcos Paulo. bulkId `mp-live-0911-l2-audio-20261107`. Primeiros 500 aceitos, R$ 37,92 pelo saldo (R$ 0,0758 por envio); cliques passando pelo roteador. Restante liberado às 11h24 e concluído às 11h26: 15.663 aceitos, 2 recusados, 7 fora por saída; cerca de R$ 1.145 pelo saldo | FEITO (entrega ainda não medida) |

| 07/11 | Drive | Planilha `[mp-live-0911] MENSAGERIA · Live de segunda 09/11` (1-CbvF1jza0_9Gm6WEijX0PCvL_FhDMSnXrKqSh2N-T8), na pasta LIVE FINAL, no modelo da do PB: DASHBOARD, API, E-MAIL, LIGAÇÃO, GRUPO, AGENDA, LISTAS, TEMPLATES, NOTAS, CONFIG | FEITO |

| 07/11 12h45 | n8n + Switchy | Erro corrigido em parte: a mensagem depois do áudio apontava para a página de captura e o certo, segundo o Marcos Paulo, é o link do Júnior `nivelouro.com.br/?v1=programa`. Novo link `on-0911-prog` no fluxo publicado. `on-0911-insc` não pôde ser alterado por API: falta trocar o destino no painel do Switchy | EM ANDAMENTO |

| 07/11 | Arte | `mp_live_0911_audio_preto`, fundo preto: "Te mandei um áudio. Clique no botão para escutar." Teste só no final 1203; testes não vão mais ao Arthur (decisão do Marcos Paulo) | ENVIADO (teste) |

| 07/11 13h05 | Infobip 7946 | Meta pausou `mp_live_0911_ex_audio_u1` (SECOND_PAUSED, qualidade LOW). Teste da arte falhou com "Template error". Entrega real da L2 lida em `/messages-api/1/logs`: 11.739 entregues, 2.460 aguardando, 734 sem entrega, 730 blocklist, 2 recusados | PENDENTE (decisão) |

| 07/11 | Arte | `mp_live_0911_audio_preto` refeita sem a foto do Prof. Marcio, a pedido do Marcos Paulo: áudio em destaque no meio e CTA embaixo. Prévia enviada ao final 1203 | PENDENTE (aprovação) |

| 07/11 13h10 | Infobip 7946 + n8n | `mp_live_0911_lead_audio_u1` e `_lead_det_u1` aprovados como UTILIDADE. Fluxo com o botão `MP0911_AUDIO_FLUX` (áudio do fluxograma e link `on-0911-flux`, para a página de captura). Teste no final 1203 entregue às 13h10; segundo teste, agendado para 13h15, cancelado às 13h13 a pedido do Marcos Paulo. Na leitura de 13h13, `on-0911-insc` já aponta para o programa; `on-0911-flux` segue na página de captura | ENVIADO (teste) |

| 07/11 13h20 | n8n + Switchy | Decisão do Marcos Paulo: disparos levam só à página de inscrição (`nivelouro.com.br`), não ao sistema do programa. Novo link `on-0911-l2` no fluxo publicado. `on-0911-insc` e `on-0911-prog` ainda apontam para o programa e só mudam no painel do Switchy | EM ANDAMENTO |

| 07/11 13h20 | Infobip 7946 | Disparo L4 com `mp_live_0911_lead_audio_u1` e arte preta, ok do Marcos Paulo. bulkId `mp-live-0911-l4-audio-20261107`. Primeiros 500 aceitos, cerca de R$ 30; restante em lotes de 500 | EM ANDAMENTO |

| 07/11 13h3x | Infobip 7946 + n8n | Pedido do Marcos Paulo: enviar a todos que faltam. L1, L5 e L6 com `mp_live_0911_lead_det_u1` (botão `MP0911_DET`, arte `mp_live_0911_det_preto`, link `on-0911-det`, texto do segmento 4 sem "Responda EU VOU"); L3 com `mp_live_0911_lead_audio_u1`. Lotes de 500. bulkIds `mp-live-0911-l1-20261107`, `-l3-`, `-l5-`, `-l6-`. Concluído às 13h41: 22.775 aceitos nas 6 listas; 16.302 entregues, 3.861 aguardando e 2.616 sem entrega às 13h42; custo total cerca de R$ 1.623 pelo saldo | FEITO |

| 07/11 | Regra | Decisão do Marcos Paulo: nada sai como Marketing nesta live. Template que a Meta classificar como Marketing não é enviado | FEITO |

| 07/11 | ActiveCampaign | Pedido do Marcos Paulo: subir as listas de e-mail. Listas 694 a 699, `[mp-live-0911] L1` a `L6`, e tags iguais, importação sem automações. 21.939 ativos de 25.207 importados; motivo dos 3.268 restantes a conferir. A L7 ficou de fora. Nenhum e-mail enviado | FEITO |

| 07/11 | ActiveCampaign | 26 rascunhos (3787 a 3812): sábado 6, domingo 1, segunda 19, com links `ind-*-email` indicados pelo Marcos Paulo. Nenhum enviado. Todos os links `ind-*` abrem `nivelouro.com.br/?v1=programa` | PENDENTE (confirmar destino) |

| 07/11 | Builderall | Decisão do Marcos Paulo: o e-mail sai pela Builderall. Listas `[mp-live-0911] L1` a `L6` criadas por ele, com single opt-in. A subida pela API parou em cerca de 201 contatos, com o erro "There are many registers from the same IP address". Arquivos dos ativos do ActiveCampaign (sem os 3.268 não ativos e sem a L7) gerados em ~/Downloads/mp-live-0911-builderall, para importação pelo painel. A API não cria campanha | PENDENTE (importação) |

| 07/11 | Infobip 7946 | Templates de domingo e segunda (`mp_live_0911_dom_ex_u1`, `_dom_lead_u1`, `_seg_ex_u1`, `_seg_lead_u1`, `_seg18_u1`, `_seg19_u1`) enviados à Meta. Domingo às 18h depende do vídeo A2, ainda não gravado: sem vídeo, não sai (Marcos Paulo). Próximos envios usam os links `ind-*-api` por lista | PENDENTE (vídeo e agendamento) |

| 07/11 | ActiveCampaign | Teste de cota: campanha 3813, lista 700, só para o e-mail do Marcos Paulo, parou com 0 envios. Chamado 11639179 aberto no suporte para liberar o envio e informar o custo | PENDENTE (suporte) |

| 08/11 | LigueLead | Ligação de 07/11 saiu para 5.000 leads e custou R$ 736 (R$ 0,1472 por ligação, informado pelo Marcos Paulo). Precisa de recarga para o restante. CONFIG da planilha atualizada | PENDENTE (recarga) |

| 08/11 | Infobip 7946 | Pedido do Marcos Paulo: API para as listas 1 a 6, sem áudio, com link direto no botão (links `ind-*-api` do Victor). Botão de URL com variável foi recusado na hora pela Meta (4 tentativas); as versões com o texto do dia 2 (sócio) saíram MARKETING. Aprovado como UTILIDADE: `mp_live_0911_dom_url_t8` e `mp_live_0911_dom_l{1..6}_u8` (aviso curto + arte "Traga o seu sócio" + botão Ver detalhes com o link da lista + Sair). Testes no 1203 entregues: t8 (`mp0911-teste-158213597503`) e l4_u8 (`mp0911-teste-461540dd524a`) | PENDENTE (ok do disparo) |

| 08/11 15h00 | Infobip 7946 | Disparo das listas 1 a 6 com a V1 (arte nova com foto, texto com o conteúdo do áudio, botão Ver detalhes com o link `ind-*-api` da lista), ok do Marcos Paulo. Templates `mp_live_0911_dom_l2_v1`, `_l4_v1`, `_l5_v1`, `_l6_v1`, `_l1_v1c`, `_l3_v1b`, todos UTILIDADE. Fora: 1.605 bloqueados de 07/11 e quem saiu. 500 primeiros a R$ 0,076; concluído às 15h03: 21.026 aceitos, 3 recusados; R$ 1.623 pelo saldo. bulkIds `mp-live-0911-lX-dom-20261108` | FEITO (entrega a medir) |

| 08/11 | n8n | Fluxo dos botões (pfswtq6pJuH8f0Nn): botão `MP0911_AUDIO_<lista>` envia o áudio dos ex-compradores e a mensagem com o link `ind-<lista>-api`, sem a frase de aluno; `MP0911_AUDIO` de ontem segue igual. Backup do fluxo antes da troca no scratchpad. Teste das 18h (`mp_live_0911_lead_audio_u1`, arte com foto) enviado ao 1203 | PENDENTE (ok do teste) |

## Rota do 7946 (como desfazer)

Estado original, antes da troca: assinatura `thb-ativos-botoes-7946`, sem número fixo (`resources` vazio, pega tudo que não tem assinatura própria), perfil `thb-ativos-botoes-n8n`, que aponta para `https://n8n.grupoparticipa.app.br/webhook/infobip-porteiro-7946`. Para desfazer: voltar a assinatura para esse perfil. O perfil antigo não foi alterado.

Em 07/11, com ok do Marcos Paulo, a assinatura passou para o perfil `mp-live-0911-roteador`, que aponta para o fluxo `[mp-live-0911] ROTEADOR` (UqwFBJ6egNldPnZy). Botão `MP0911_` do 7946 vai para o fluxo dos botões; todo o resto segue para o porteiro. Depois da live, desfazer.

## Em aberto

- O clique no 7946 hoje vai para `infobip-porteiro-7946`, fluxo fora da conta do Marcos Paulo no n8n. Sem encaminhar os botões `MP0911_`, o clique não chega ao fluxo novo.
- Endereço de entrada (POST): `https://n8n.grupoparticipa.app.br/webhook/mp-live-0911-on-8c3fa17e94d2`. Endereço do clique: `https://n8n.grupoparticipa.app.br/webhook/mp-live-0911-on-botoes-5e1d7b3a60c4`.
- O link do SendFlow redirecionou para um código de convite que não está entre os 3 grupos listados na campanha: conferir abrindo o link.
- Os fluxos não têm a exclusão de THB ativo.
| 09/11 | Planilha de mensageria | Lançados os disparos que faltavam: API de 08/11 às 15h (6 listas, 21.029 enviados, 16.439 entregues, R$ 1.585,06, 299 cliques), envio das 18h e M6 marcados como NÃO SAIU, entregas de 07/11 atualizadas; ligação B1 de 07/11 (5.000, R$ 736); grupos de 07 e 08/11 (Black, antigos e gincana; cliques ind-fdg-grupo 107 e ind-la-grupo 164) | FEITO |
| 09/11 | Infobip 7946 + n8n | Mensageria de hoje montada: artes mp_live_0911_seg_{manha,18h,19h} e áudios do Marcio (Drive) hospedados; fluxo de botões (pfswtq6pJuH8f0Nn, versão 734b7fd0) responde MP0911_SEGM/SEG18/SEG19_<lista> com o áudio do horário + texto do lembretes v02 + botão ind-<lista>-api; backup wf_botoes_backup_0911.json. Testes dos 4 templates enviados ao 1203 às 09:4x. Grupos (Black e antigos) com textos do lembretes v02 e links ind-fdg-grupo / ind-la-grupo. Saldo Infobip R$ 6.268,62 | AGUARDANDO OK |
| 09/11 | Infobip 7946 | 3 ao cubo M8 (API) para L2: mp_live_0911_seg_3c_v2 (Utilidade; v1 virou Marketing, v3 Utilidade de reserva), arte mp_live_0911_seg_3c, botão ind-comp-api. Teste no 1203 às 10:04; envio 10:06 a 10:09, 14.744 aceitos, 2 recusados; custo pela queda do saldo R$ 1.138,97; saldo R$ 5.129,66. Ok do Marcos Paulo | ENVIADO |
| 09/11 | ActiveCampaign | 3 ao cubo M7 por e-mail (copy do doc v04, mensagem 7): cota de 100 mil liberada. Cinco campanhas, uma por lista, 3814 a 3818 (L1 a L5, links `ind-*-email`). L6 fora por decisão do Marcos Paulo (base fria). 20.747 previstos, sem repetidos entre as listas. Teste L1 e L2 no e-mail dele às 12h45; envio às 12h46 | FEITO: 20.747 enviados (L1 102, L2 15.113, L3 938, L4 2.117, L5 2.477), de 12h46 a 12h51 |
| 09/11 | Infobip 7946 | Lembrete da manhã (lembretes v02 do Arthur: template seg_lead_u1 + áudio da manhã + texto com botão Entrar na live) às 15h04, com arte nova focada no clique em Receber o áudio (mp_live_0911_seg_manha_v2). Teste no 1203 às 14h59. L1 97, L3 907, L4 1.740, L5 2.267 = 5.011 aceitos, 1 rejeitado; ≈ R$ 378. L2 fora (3 ao cubo de manhã) e L6 fora (base fria) | FEITO |
| 09/11 | Decisão | Marcos Paulo: até o fim, toda comunicação vai para os 22 mil (L1 a L6). O lembrete das 15h04 saiu sem L2 e L6 por erro meu; L6 (1.185) e L2 enviadas a partir de 15h21. Linhas das 18h e 19h na planilha já com L1 a L6 | FEITO |
| 09/11 | Infobip 7946 | Lembrete fechado: 20.888 pessoas (L1 97, L2 14.692, L3 907, L4 1.740, L5 2.267, L6 1.185), 15h04 a 15h37. Erro 500 da Infobip em lotes da L2. Bug: o script gravava o número devolvido pela Infobip, não o enviado; um número normalizado diferente não era marcado e 1 contato da L2 recebeu 28 vezes nas retomadas. Corrigido em dispara_segm.py e dispara_3c.py (grava o número de entrada e também os recusados) | FEITO |
| 09/11 16h25 | SendFlow | Pedido do Marcos Paulo: lembretes v02 nos grupos em que 1410 ou 2536 é admin (diagnóstico de 09/11). Teste às 14h45 em BF26 Outros #1; envio às 16h25 do "é hoje" em 130 grupos (Black 18 com ind-fdg-grupo; antigos 112 com ind-la-grupo, os dois para nivelouro.com.br/?v1=programa). Agendados: 18h só Black (18), 19h "começou" Black + antigos (130). Sem envio: grupos em que nenhum dos dois é admin (Holding Total, Webinário, Time Holding, Encerrados, ETHB, 176 dos Grupos Antigos Leads, BF Outros #8, Contadores #5). 9725 não usado | ENVIADO (16h25) · AGENDADO (18h e 19h) |
| 09/11 16h36 | SendFlow + Switchy | Pedido do Marcos Paulo: 18h e 19h com motivo para entrar e com o link da live (YouTube 9ndN_ER5f0k), rastreado. Links `live-0911-gb` (Black) e `live-0911-ga` (antigos) criados. Os 18 agendamentos antigos (link do programa) cancelados e refeitos com o texto novo e o link da live; 18h só Black (18 grupos), 19h Black + antigos (130) | AGENDADO |
| 09/11 16h45 | Switchy + n8n | Pedido do Marcos Paulo: 18h e 19h com o link da live. Links `live-0911-{pc,comp,fdg,ffg,ln,la}-api` e `-email` criados (YouTube 9ndN_ER5f0k, UTM por lista e canal). Fluxo dos botões: SEG18 e SEG19 abrem `live-0911-<lista>-api`; SEGM segue no `ind-*`. Backup wf_botoes_backup_1650.json | FEITO |
| 09/11 16h47 | Infobip 7946 | API 18h (`seg18_u1`) e 19h (`seg19_u1`) para os 22 mil (L1 a L6), arte das 18h e 19h, agendadas por script local (agenda_1819.sh): teste no 1203 às 17h50 e 18h50, envio às 18h00 e 19h00. Testes já enviados às 16h47. Script novo grava o número de entrada e não repete lote | AGENDADO |
| 09/11 16h52 | ActiveCampaign | E-mails 18h ("Em uma hora, ao vivo", 3821 a 3826) e 19h ("Estamos ao vivo", só esse às 19h, 3827 a 3832), L1 a L6, link `live-0911-*-email` e botão "Entrar na live". Teste da L1 no e-mail dele | AGENDADO |
| 09/11 16h52 | SendFlow | Conferido: 18h, 3 envios (Black, link live-0911-gb); 19h, 15 envios (Black e antigos, link live-0911-ga e gb). Antigos não recebem às 18h, decisão anterior | CONFERIDO |
| 09/11 16h52 | Métricas | E-mail M7: 20.747 enviados, 20.577 entregues, 784 aberturas (3,8%), 24 cliques. Lembrete API: 152 tocaram no botão. Planilha atualizada | FEITO |
| 09/11 | Lição | Contato repetido 28 vezes no lembrete: nunca retomar disparo sem marcar o número enviado; se a Infobip der erro, não reenviar o lote no laço. Marcos Paulo: "nunca mais pode fazer isso" | REGISTRADO |
| 09/11 17h22 | ActiveCampaign | Pedido do Marcos Paulo: e-mail das 18h cancelado (3821 a 3826 de volta a rascunho). Fica só o "Estamos ao vivo" às 19h (3827 a 3832). API 18h e 19h e grupos seguem o plano | CANCELADO (18h) · AGENDADO (19h) |
| 09/11 17h25 | Orçamento | Marcos Paulo: teto de R$ 16 mil no gasto total da live. Gasto real até agora ≈ R$ 6.660 (API 07/11 1.622,85; 08/11 1.585,06; 09/11 3 ao cubo 1.138,97 e lembrete ≈ 1.577; ligação 07/11 736). Com API 18h e 19h (≈ 3.150) e ligação de hoje (≈ 3.300): ≈ R$ 13.110 | TETO R$ 16 MIL |
| 09/11 17h52 | Planilha | Pedido do Marcos Paulo: atualização automática. atualiza_planilha.py (scratchpad, ponte local) roda a cada 2 min até 21h: API 18h/19h (status, enviados, custo ≈ R$ 0,0754 por envio, toques no botão, cliques em live-0911-*-api), e-mail 19h (3827 a 3832: enviados, entregues, aberturas, cliques) e toques do lembrete. Teste do 1203 das 17h50 saiu | ATIVO |
| 09/11 18h25 | SendFlow | Pedido do Marcos Paulo: campanha "Ultima Live - Método Perfeito" (3 grupos Método 11, ≈ 130 pessoas) não tinha envio das 18h. Enviado agora pelo Marcio 2 o "daqui a pouco ao vivo" com o link da live (live-0911-ga). O "começou" das 19h já estava agendado nessa campanha | ENVIANDO (18h25) · AGENDADO (19h) |
| 09/11 18h3x | LigueLead | Ligação B3 (voz de IA, "hoje às 19h") enviada pelo Marcos Paulo para os 22.432 (lista MP-LIVE-0911-LEADS-liguelead-ligacao.csv). Custo previsto ≈ R$ 3.300; métricas ele manda depois | ENVIADO |
| 09/11 18h45 | Infobip 7946 | Correção pedida pelo Marcos Paulo: às 19h, uma mensagem só, template direto para a live (sem áudio nem 2ª mensagem). `seg19_u1` (botão de áudio) cancelado antes de sair. Novos `mp_live_0911_aovivo_url_u1` e `_u2` (Utilidade, arte das 19h, botão URL "Entrar na live" → live-0911-api, YouTube) enviados à Meta. agenda_aovivo.sh: espera aprovação como Utilidade, teste no 1203 às 18h55, envio às 19h00 para os 22 mil; sem aprovação até 19h20, nada sai | AGUARDANDO META |
| 09/11 18h5x | SendFlow | Pedido do Marcos Paulo: "daqui a pouco ao vivo" agora nos grupos antigos (9 campanhas, Marcio 1 e 2, link live-0911-ga). O "começou" das 19h segue agendado | ENVIANDO |
| 09/11 18h5x | SendFlow | Correção do Marcos Paulo: nos grupos antigos era o "estamos ao vivo", não o "daqui a pouco". As 9 mensagens "daqui a pouco" foram apagadas, os 11 agendamentos das 19h dos antigos cancelados (para não repetir) e o "estamos ao vivo" (link live-0911-ga) enviado agora nas 9 campanhas. Black e Última Live seguem com o "começou" às 19h | ENVIADO |
| 09/11 18h56 | API + Grupo + E-mail | Pedido do Marcos Paulo: "estamos ao vivo" tudo agora. API: template mp_live_0911_aovivo_url_u1 (Utilidade, aprovado 18h50, botão direto para live-0911-api), teste no 1203 às 18h56 e envio aos 22 mil a partir de 18h56. Grupos: agendamentos das 19h (Black e Última Live) cancelados e "estamos ao vivo" enviado às 18h57 (live-0911-gb e -ga). E-mail 3827 a 3832: não foi possível antecipar pela API, sai no horário marcado, 19h00 | ENVIANDO |
| 09/11 19h00 | API + E-mail | Ao vivo concluído na API: 20.765 (L1 96, L2 14.588, L3 905, L4 1.732, L5 2.261, L6 1.183; 3 recusas), ≈ R$ 1.566. E-mail "Estamos ao vivo" saindo às 19h02 (L1, L3, L6 já enviados; L2, L4, L5 enviando) | FEITO (API) · ENVIANDO (e-mail) |
| 09/11 19h1x | SendFlow + Arte | Pedido do Marcos Paulo: durante a live, grupos Black de 10 em 10 min (pelo número final 0272, conta "bf") e antigos de 20 em 20 min (Marcio 1 e 2), focando no sorteio. 4 artes novas mp_live_0911_aovivo_{a,b,c,d} (AO VIVO AGORA, faixa laranja "toque no link"), no gist. Agendados: Black 19h15, 19h25, 19h35, 19h45, 19h55, 20h05, 20h15, 20h25 (link live-0911-gb); antigos 19h20 e 19h40 (live-0911-ga). Completo também: Black 20h35 e 20h45, antigos 20h00, 20h20 e 20h40 | AGENDADO |
| 09/11 19h19 | Infobip 7946 + Arte | Pedido do Marcos Paulo: "ainda dá tempo" por API com o print da live borrado e um ATENÇÃO vermelho no meio (mp_live_0911_adt). Template mp_live_0911_aovivo_url_u1 (Utilidade, botão Entrar na live → live-0911-api). Teste no 1203 às 19h19 e envio aos 22 mil em seguida (bulk seg-adt). Custo ≈ R$ 1.570; total do dia ≈ R$ 14.670, dentro do teto de R$ 16 mil | ENVIANDO |
| 09/11 19h23 | SendFlow | Pedido do Marcos Paulo: nos grupos Black fica só a 1ª mensagem (19h15, 0272). As 27 agendadas de 19h25 a 20h45 nos Black foram canceladas. Antigos seguem de 20 em 20 min. Próximo: ele manda imagens do YouTube para eu enviar nos grupos | CANCELADO (Black) |
| 09/11 19h23 | Infobip 7946 | "Ainda dá tempo" (arte ATENÇÃO) concluído: 20.728 (L1 96, L2 14.560, L3 902, L4 1.730, L5 2.258, L6 1.182; 3 recusas), 19h19 a 19h23, ≈ R$ 1.563. Total do dia ≈ R$ 14.670 de R$ 16 mil | FEITO |
| 09/11 19h2x | SendFlow + Arte | Pedido do Marcos Paulo: só nos grupos Black, pelo 0272, print da live (sistema na tela) borrado com CTA "Agora: estou revelando o sistema que uso para montar Holdings" (mp_live_0911_sistema), link live-0911-gb | ENVIADO |
| 09/11 19h59 | SendFlow + Arte | Black (0272): print da live borrado com "ESTOU AO VIVO, toque no link" (mp_live_0911_aovivo3), velocidade rápida. Relatório Black: 3 campanhas, 20 grupos, 4.607 participantes; cliques live-0911-gb 203 (19h59), ind-fdg-grupo 165; antigos live-0911-ga 555; API live-0911-api 536 | ENVIADO |
| 09/11 20h0x | SendFlow + Arte | Black (0272): print do cadastro do caso Silva borrado com "AGORA: estou cadastrando o caso da família Silva no sistema" (mp_live_0911_caso), velocidade rápida, link live-0911-gb | ENVIADO |
| 09/11 20h10 | SendFlow | Pitch nos grupos Black (0272): print do calendário Método Perfeito 2027 sem edição e no tamanho original, texto "Abriu agora, ao vivo… condição exclusiva de quem está na live", link de vendas o.nivelouro.com.br/grupo | ENVIADO |
| 09/11 20h17 | SendFlow | Pitch nos grupos Black (0272): print "Restam 30 vagas" (bônus revisão do primeiro caso, 8 quintas de 14/01 a 11/03/2027), sem edição, link o.nivelouro.com.br/grupo | ENVIADO |
| 09/11 20h2x | SendFlow | Correção do Marcos Paulo: calendário 2027 e 30 vagas reenviados nos grupos Black (0272) com o link da live (live-0911-gb) no lugar do link de vendas. Lição: durante a live, grupo vai sempre com o link da live | ENVIADO |
| 09/11 20h25 | Regra | Marcos Paulo: link de vendas só quando ele mandar; até lá, tudo com o link da live | REGISTRADO |
| 09/11 20h3x | SendFlow + Arte | Black (0272): print do Marcio com convidado, borrado, CTA "AGORA: convidado especial ao vivo comigo nesta live" (mp_live_0911_convidado), link da live live-0911-gb | ENVIADO |
| 09/11 20h3x | Pitch (ordem do Marcos Paulo) | E-mail "As inscrições abriram, ao vivo" (campanhas 3834 a 3839, L1 a L6, link o.nivelouro.com.br/email): 21.845 enviados às 20h32. Grupo: print 30 vagas + texto de pitch com o.nivelouro.com.br/grupo em Black (0272), Última Live e antigos (Marcio 1 e 2). API: mensagem livre com botão "Garantir minha vaga" (o.nivelouro.com.br/api-i) só para quem está na janela de 24h (tocou em botão hoje), sem template e quase sem custo, por causa do teto | ENVIADO / API EM ANDAMENTO |
| 09/11 20h37 | Infobip 7946 | Pitch API concluído: 347 pessoas na janela de 24h + teste 1203, mensagem livre com botão o.nivelouro.com.br/api-i, 0 erros | FEITO |
| 09/11 20h4x | SendFlow | Pedido do Marcos Paulo: print "8 vagas restantes" (sem edição) em todos os grupos do Método Perfeito (Black pelo 0272, Última Live e antigos pelo Marcio 1 e 2), texto "Faltam só 8 vagas", link de vendas o.nivelouro.com.br/grupo (ordem dele) | ENVIADO |

- 22h27: template `mp_live_0911_boleto_m1` (Marketing, pedido dele) aprovado na Infobip (7946). Variáveis: {{1}} nome, {{2}} link do boleto; fecha 23h59. Teste no 1203. Aguardando a lista dos 10 boletos para envio individual.
- 22h32: a lista de boletos (planilha de vendas, 8 pessoas) não traz o link do boleto. Template `mp_live_0911_boleto_m2` (Marketing) aprovado às 22h31: "o boleto foi enviado para o seu e-mail de cadastro" + link de inscrição o.nivelouro.com.br/api-i para Pix ou cartão; fecha 23h59. Enviado para os 8 + 1203, 0 erros, ≈ R$ 4 (≈ R$ 0,49 cada). Cópia local da lista apagada.

## Fechamento (10/11)

Planilha de mensageria fechada: números finais lidos na Infobip, no ActiveCampaign e no Switchy em 10/11, novas linhas de "durante a live", pitch e boleto (API, E-MAIL e GRUPO), envios que não saíram marcados como NÃO SAIU, e duas abas novas. COPIES traz o texto exato de cada peça enviada. RESUMO traz o investimento, a origem dos cliques, o que foi e o que não foi feito, o que levou ao pico de 620 e o que fazer para chegar a mais pessoas.

- **Investimento:** ≈ R$ 14.670 de R$ 16 mil, sendo API R$ 10.632 e ligação R$ 4.038. A API de 09/11 está estimada a R$ 0,0754 por envio e a ligação B3 a R$ 0,1472; os valores reais vêm da fatura e do painel. Dá ≈ R$ 23,66 por pessoa no pico.
- **Cliques no link da live:** 1.232 dos grupos (59%), 792 da API e 56 do e-mail. Como não são únicos, os ≈ 2.080 cliques correspondem a um pico de 620.
- **Formato dos lembretes:** o botão direto para a live (19h) levou 704 cliques; o botão de áudio (18h), 88.
- **Alcance perdido:** a L7 (168 mil e-mails) não recebeu, cerca de 190 grupos ficaram sem admin, o onboarding de inscritos ficou desligado e a cota do e-mail travou até 09/11.
- **Ligações (relatórios da LigueLead, 10/11):**
  - **B1, 07/11, 17h30:** 4.976 discadas, 3.473 atendidas (69,8%) e 2.745 ouviram o áudio inteiro. Custo R$ 736,30.
  - **B3, 09/11, 18h35 a 19h12:** 22.372 discadas, 14.466 atendidas (64,7%) e 11.314 ouviram o áudio inteiro (78%). Custo R$ 1.733,88, contra os R$ 3.300 estimados.
  - **URA:** nenhuma das duas tinha URA, então nenhum dígito foi captado. O "digite 1" da B3 não funcionou.
  - **Total da live:** ≈ R$ 13.102 de R$ 16 mil.
