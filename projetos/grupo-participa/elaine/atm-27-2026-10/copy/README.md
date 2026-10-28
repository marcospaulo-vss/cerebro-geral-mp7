---
tipo: indice
projeto: sem-atm-27-2026-10
atualizado: 2026-10-28
---

# Copies do ATM 2 da Dra. Elaine · índice

Mesmo modelo da planilha de mensageria (abas API, E-MAIL e GRUPO): **canal → etapa → um arquivo por peça**, com o nome `data_hora_código_nome.md`. O código da peça (M1, H1-I, GA6, E-RM1…) é o mesmo da coluna PEÇA da planilha.

```
copy/
  api/     1-reativacao · 2-meteorico · 3-live-27-10-cancelada · 4-remarcacao · 5-live-28-10 · 6-recuperacao · 7-automatico
  email/   (mesmas etapas) + html/ (o HTML que vai para o AC)
  grupo/   (mesmas etapas) + imagens/
  onboarding/  confirmação de inscrição (API, e-mail e grupo) com as variações A/B/C
  <canal>/_antigos/  os arquivos consolidados de antes (só consulta)
```

Cada arquivo traz: canal, etapa, data e hora, público (🟠 não inscrito · 🟢 inscrito), status, template ou assunto, link, arte, link do Google Docs e a linha da planilha. API: texto exato do template aprovado na Infobip. E-mail: texto do HTML enviado. Grupo: a mensagem como vai no SendFlow.

## API · WhatsApp (Infobip)

Índice do canal: [api/README.md](api/README.md)

| Etapa | Data e hora | Peça | Público | Status | Copy (GitHub) | Google Docs |
|---|---|---|---|---|---|---|
| 1 | 22/10/2026 · 13:00 | M1 · Aviso da reunião · arte quadrada | 🟠 | ✅ ENVIADA | [2026-10-22_1300_m1_aviso-da-reuniao-arte-quadrada.md](api/1-reativacao/2026-10-22_1300_m1_aviso-da-reuniao-arte-quadrada.md) | [abrir](https://docs.google.com/document/d/19pjQeL-kl4VHzvcwZu-FKlu2SHaJWoir0HQl4WHhhW0) |
| 1 | 22/10/2026 · 20:00 | N1 · O caso do Rafael · arte r1 | 🟠 | ✅ ENVIADA | [2026-10-22_2000_n1_o-caso-do-rafael-arte-r1.md](api/1-reativacao/2026-10-22_2000_n1_o-caso-do-rafael-arte-r1.md) | [abrir](https://docs.google.com/document/d/1XA8D2vKISdnEgqho8CD3ew2rigjI98RGrMyewJewux0) |
| 1 | 23/10/2026 · 12:13 | R2 · Um assunto que eu nunca abri no Seminário | 🟠 | ✅ ENVIADA | [2026-10-23_1213_r2_um-assunto-que-eu-nunca-abri-no-seminari.md](api/1-reativacao/2026-10-23_1213_r2_um-assunto-que-eu-nunca-abri-no-seminari.md) | [abrir](https://docs.google.com/document/d/1nuHyaDC-Vd-W3E6DixvGKPLqb_X0HRRuziifjR7F1bw) |
| 1 | 24/10/2026 · 10:00 | R3 · O inventário do Rafael (quase metade) | 🟠 | ✅ ENVIADA | [2026-10-24_1000_r3_o-inventario-do-rafael-quase-metade.md](api/1-reativacao/2026-10-24_1000_r3_o-inventario-do-rafael-quase-metade.md) | [abrir](https://docs.google.com/document/d/1ZnZFlluNIPsHpa20Ledc1-O48AgEDZbScuPZ3KxKgIg) |
| 1 | 25/10/2026 · 20:00 | R4 · Esperar ficou mais caro (ITCMD) | 🟠 | ✅ ENVIADA | [2026-10-25_2000_r4_esperar-ficou-mais-caro-itcmd.md](api/1-reativacao/2026-10-25_2000_r4_esperar-ficou-mais-caro-itcmd.md) | [abrir](https://docs.google.com/document/d/1-4gIHJuopubX_ar0N29OshsOaqPC5nsprGZ8Mp8kcpY) |
| 2 | 26/10/2026 · 17:00 | A1 · É amanhã | 🟠 | ✅ ENVIADA | [2026-10-26_1700_a1_e-amanha.md](api/2-meteorico/2026-10-26_1700_a1_e-amanha.md) | [abrir](https://docs.google.com/document/d/1kq2px5-LKPox7X46mUHkrd6jbP_CrqtyvZknaK4N2kQ) |
| 2 | 26/10/2026 · 19:30 | V1 · Véspera (botão Ver detalhes → grupo) | 🟢 | ✅ ENVIADA | [2026-10-26_1930_v1_vespera-botao-ver-detalhes-grupo.md](api/2-meteorico/2026-10-26_1930_v1_vespera-botao-ver-detalhes-grupo.md) | [abrir](https://docs.google.com/document/d/1G9uPwwB8IeVkj3NloeHli9U3CLALVt66Xqs-ZQN3t4g) |
| 2 | 27/10/2026 · 08:00 | H1-I · É hoje (inscritos) → link do grupo | 🟢 | ✅ ENVIADA | [2026-10-27_0800_h1-i_e-hoje-inscritos-link-do-grupo.md](api/2-meteorico/2026-10-27_0800_h1-i_e-hoje-inscritos-link-do-grupo.md) | [abrir](https://docs.google.com/document/d/1LNHUUyljBIE__H9TWzvLBMNZsU9DBATVKsAZvRVAM_Y) |
| 2 | 27/10/2026 · 08:00 | H1 v2 · É hoje · pauta: testamento, doação e seguro não evitam o inventário | 🟠 | ✅ ENVIADA | [2026-10-27_0800_h1_e-hoje-pauta-testamento-doacao-e-seguro.md](api/2-meteorico/2026-10-27_0800_h1_e-hoje-pauta-testamento-doacao-e-seguro.md) | [abrir](https://docs.google.com/document/d/14aBj8bI5XhvceTvlFnXImvB5npdj0v9bQrKo6_VfXMU) |
| 3 | 27/10/2026 · 14:00 | H2 v3 · Hoje às 19h30 · arte: 20% a 40% do patrimônio (ajuste Ana: hora uma vez só) | 🟠 | ⚫ CANCELADA | [2026-10-27_1400_h2_hoje-as-19h30-arte-20-a-40-do-patrimonio.md](api/3-live-27-10-cancelada/2026-10-27_1400_h2_hoje-as-19h30-arte-20-a-40-do-patrimonio.md) | [abrir](https://docs.google.com/document/d/1hnHQGfH7f-_41xj9nuYml11DnHpXa5Y2lTSYQEWJ2hc) |
| 3 | 27/10/2026 · 14:00 | REC2 · Recuperação do grupo (só quem estiver fora) | 🟢 | ⚫ CANCELADA | [2026-10-27_1400_rec2_recuperacao-do-grupo-so-quem-estiver-for.md](api/3-live-27-10-cancelada/2026-10-27_1400_rec2_recuperacao-do-grupo-so-quem-estiver-for.md) | [abrir](https://docs.google.com/document/d/1yRzxppwfwNlHTPurb8I6EdVWqwk3PNT_o63r30u8E5E) |
| 3 | 27/10/2026 · 18:30 | F1-I v3 · Falta 1 hora · arte: Conheça o caso do Rafael, do começo ao fim (ajuste Ana) → grupo | 🟢 | ⚫ CANCELADA | [2026-10-27_1830_f1-i_falta-1-hora-arte-conheca-o-caso-do-rafa.md](api/3-live-27-10-cancelada/2026-10-27_1830_f1-i_falta-1-hora-arte-conheca-o-caso-do-rafa.md) | [abrir](https://docs.google.com/document/d/1JH7uEQghoHfcZIYPAThrPs6ttWXAwKc2vyWpJD_kLio) |
| 3 | 27/10/2026 · 18:30 | F1 v3 · Falta 1 hora · arte: Quase metade do patrimônio, o Rafael perdeu no inventário (ajuste Ana) | 🟠 | ⚫ CANCELADA | [2026-10-27_1830_f1_falta-1-hora-arte-quase-metade-do-patrim.md](api/3-live-27-10-cancelada/2026-10-27_1830_f1_falta-1-hora-arte-quase-metade-do-patrim.md) | [abrir](https://docs.google.com/document/d/16rvGd8403Lo5wg4XMPI8ZBlTVzgDmWFuylubREMu8Zo) |
| 3 | 27/10/2026 · 19:30 | L1-I v3 · Já começou · template l1i_u3 "acontecendo agora" (se não aprovar Utility, h1i_u1) → grupo | 🟢 | ⚫ CANCELADA | [2026-10-27_1930_l1-i_ja-comecou-template-l1i-u3-acontecendo-a.md](api/3-live-27-10-cancelada/2026-10-27_1930_l1-i_ja-comecou-template-l1i-u3-acontecendo-a.md) | [abrir](https://docs.google.com/document/d/1EKx24TIpmxeaM6ggSX5uqbd0a-3eWcgnT22wZfn0VIw) |
| 3 | 27/10/2026 · 19:50 | L2-I v3 · Já começou, ainda dá tempo · template l2i_u3 (fallback l1i_u3/h1i_u1) → grupo | 🟢 | ⚫ CANCELADA | [2026-10-27_1950_l2-i_ja-comecou-ainda-da-tempo-template-l2i-u.md](api/3-live-27-10-cancelada/2026-10-27_1950_l2-i_ja-comecou-ainda-da-tempo-template-l2i-u.md) | [abrir](https://docs.google.com/document/d/1EKx24TIpmxeaM6ggSX5uqbd0a-3eWcgnT22wZfn0VIw) |
| 4 | 27/10/2026 · 17:12 | RM1-I · Nova data (inscritos) · "Atualização para você" | 🟢 | ✅ ENVIADA | [2026-10-27_1712_rm1-i_nova-data-inscritos-atualizacao-para-voc.md](api/4-remarcacao/2026-10-27_1712_rm1-i_nova-data-inscritos-atualizacao-para-voc.md) | [abrir](https://docs.google.com/document/d/1pnsr5xLlNXr36MneOYa7ZGAYop5ad0CRU0B5A_SaagA/edit) |
| 4 | 27/10/2026 · 17:22 | RM1 · Nova data (não inscritos) · "Pauta: por que…" | 🟠 | ✅ ENVIADA | [2026-10-27_1722_rm1_nova-data-nao-inscritos-pauta-por-que.md](api/4-remarcacao/2026-10-27_1722_rm1_nova-data-nao-inscritos-pauta-por-que.md) | [abrir](https://docs.google.com/document/d/1pnsr5xLlNXr36MneOYa7ZGAYop5ad0CRU0B5A_SaagA/edit) |
| 5 | 28/10/2026 · 09:00 | H1-I · É hoje (inscritos) | 🟢 | ⏳ PENDENTE | [2026-10-28_0900_h1-i_e-hoje-inscritos.md](api/5-live-28-10/2026-10-28_0900_h1-i_e-hoje-inscritos.md) | — |
| 5 | 28/10/2026 · 09:00 | H1 · É hoje | 🟠 | ⏳ PENDENTE | [2026-10-28_0900_h1_e-hoje.md](api/5-live-28-10/2026-10-28_0900_h1_e-hoje.md) | — |
| 5 | 28/10/2026 · 14:00 | H2 · Atualização de agenda: hoje às 19h30 | 🟠 | ⏳ PENDENTE | [2026-10-28_1400_h2_atualizacao-de-agenda-hoje-as-19h30.md](api/5-live-28-10/2026-10-28_1400_h2_atualizacao-de-agenda-hoje-as-19h30.md) | — |
| 5 | 28/10/2026 · 18:30 | F1-I · Falta 1 hora (inscritos) | 🟢 | ⏳ PENDENTE | [2026-10-28_1830_f1-i_falta-1-hora-inscritos.md](api/5-live-28-10/2026-10-28_1830_f1-i_falta-1-hora-inscritos.md) | — |
| 5 | 28/10/2026 · 18:30 | F1 · Falta 1 hora | 🟠 | ⏳ PENDENTE | [2026-10-28_1830_f1_falta-1-hora.md](api/5-live-28-10/2026-10-28_1830_f1_falta-1-hora.md) | — |
| 5 | 28/10/2026 · 19:30 | L1-I · Já começou (inscritos) | 🟢 | ⏳ PENDENTE | [2026-10-28_1930_l1-i_ja-comecou-inscritos.md](api/5-live-28-10/2026-10-28_1930_l1-i_ja-comecou-inscritos.md) | — |
| 5 | 28/10/2026 · 19:50 | L2-I · Ainda dá tempo (inscritos) | 🟢 | ⏳ PENDENTE | [2026-10-28_1950_l2-i_ainda-da-tempo-inscritos.md](api/5-live-28-10/2026-10-28_1950_l2-i_ainda-da-tempo-inscritos.md) | — |
| 5 | 28/10/2026 · no pitch | O1 · Oferta no pitch (inscritos, durante a live) | 🟢 | ⏳ PENDENTE | [2026-10-28_no-pitch_o1_oferta-no-pitch-inscritos-durante-a-live.md](api/5-live-28-10/2026-10-28_no-pitch_o1_oferta-no-pitch-inscritos-durante-a-live.md) | — |
| 6 | 26/10/2026 · 14:48 | REC1 · Recuperação do grupo (botão Entrar no grupo) | 🟢 | ✅ ENVIADA | [2026-10-26_1448_rec1_recuperacao-do-grupo-botao-entrar-no-gru.md](api/6-recuperacao/2026-10-26_1448_rec1_recuperacao-do-grupo-botao-entrar-no-gru.md) | [abrir](https://docs.google.com/document/d/171cXtrjP5qamUuq7q2eMpS4_YFb3A3mF893tgQ2fAN4) |
| 6 | 26/10/2026 · 15:30 | GRP1 · Link do grupo para quem está fora (link errado) | 🟢 | ✅ ENVIADA | [2026-10-26_1530_grp1_link-do-grupo-para-quem-esta-fora-link-e.md](api/6-recuperacao/2026-10-26_1530_grp1_link-do-grupo-para-quem-esta-fora-link-e.md) | [abrir](https://docs.google.com/document/d/1R3ohUgoqyHNSVwF2jmLXF8f2L1Z3BNLtmSVNzhOxZdA) |
| 6 | 26/10/2026 · 15:35 | GRP1b · Reenvio com o link do grupo corrigido | 🟢 | ✅ ENVIADA | [2026-10-26_1535_grp1b_reenvio-com-o-link-do-grupo-corrigido.md](api/6-recuperacao/2026-10-26_1535_grp1b_reenvio-com-o-link-do-grupo-corrigido.md) | [abrir](https://docs.google.com/document/d/1R3ohUgoqyHNSVwF2jmLXF8f2L1Z3BNLtmSVNzhOxZdA) |
| 7 | 22/10/2026 em diante · automático | Confirmação de inscrição + mensagens do grupo (n8n) | 🟢 | ✅ ENVIADA | [2026-10-22_automatico_confirmacao_confirmacao-de-inscricao-mensagens-do-gr.md](api/7-automatico/2026-10-22_automatico_confirmacao_confirmacao-de-inscricao-mensagens-do-gr.md) | [abrir](https://docs.google.com/document/d/1PckHbw6Qv2mrnaLeooddpiV0aE0h3RbwmV1T16iBTPk) |

## E-mail (ActiveCampaign)

Índice do canal: [email/README.md](email/README.md)

| Etapa | Data e hora | Peça | Público | Status | Copy (GitHub) | Google Docs |
|---|---|---|---|---|---|---|
| 1 | 23/10/2026 · 18:00 | E1 · Lembra do Rafael? · AC 3646 (L2+L3) + rodízio L1 | 🟠 | ✅ ENVIADA | [2026-10-23_1800_e1_lembra-do-rafael-ac-3646-l2-l3-rodizio-l.md](email/1-reativacao/2026-10-23_1800_e1_lembra-do-rafael-ac-3646-l2-l3-rodizio-l.md) | [abrir](https://docs.google.com/document/d/1_nF21Dx6nvNR3s52SWd1Cc4ly2dUCnIHlEIIVd6w6A0) |
| 1 | 24/10/2026 · 09:00 | E2 · O que eu não contei no Seminário · AC 3647 | 🟠 | ✅ ENVIADA | [2026-10-24_0900_e2_o-que-eu-nao-contei-no-seminario-ac-3647.md](email/1-reativacao/2026-10-24_0900_e2_o-que-eu-nao-contei-no-seminario-ac-3647.md) | [abrir](https://docs.google.com/document/d/1qHFztgCKfiIKgBy2-7ZO2ouCXN5ATqMcXipeb8lhjWY) |
| 1 | 25/10/2026 · 17:00 | E3 · O relógio · AC 3648 | 🟠 | ✅ ENVIADA | [2026-10-25_1700_e3_o-relogio-ac-3648.md](email/1-reativacao/2026-10-25_1700_e3_o-relogio-ac-3648.md) | [abrir](https://docs.google.com/document/d/1LDd3DunMI-vE1h5ECrZAkDnq5RGOVToqGZL9v-PBqys) |
| 2 | 26/10/2026 · 08:00 | E4 · Amanhã, às 19h30 · AC 3649 | 🟠 | ✅ ENVIADA | [2026-10-26_0800_e4_amanha-as-19h30-ac-3649.md](email/2-meteorico/2026-10-26_0800_e4_amanha-as-19h30-ac-3649.md) | [abrir](https://docs.google.com/document/d/1nGvVpL4IuRd6C0Aqo4tapXQcTqE6QPEudOHOI_a3_d8) |
| 2 | 27/10/2026 · 10:51 | E5 v2 · Se você faltasse amanhã, seus filhos saberiam o que fazer? | 🟠 | ✅ ENVIADA | [2026-10-27_1051_e5_se-voce-faltasse-amanha-seus-filhos-sabe.md](email/2-meteorico/2026-10-27_1051_e5_se-voce-faltasse-amanha-seus-filhos-sabe.md) | [abrir](https://docs.google.com/document/d/1oCTZQZ3ewxYsj6wsmT0oymMPpLIrL-e9kN8bIygs6vM) |
| 2 | 27/10/2026 · 11:07 | E5-I · Sua vaga de hoje está garantida (inscritos) → link do grupo | 🟢 | ✅ ENVIADA | [2026-10-27_1107_e5-i_sua-vaga-de-hoje-esta-garantida-inscrito.md](email/2-meteorico/2026-10-27_1107_e5-i_sua-vaga-de-hoje-esta-garantida-inscrito.md) | [abrir](https://docs.google.com/document/d/19-oIO_aPwHxu346cINNDtYrxXPObEWiWg51kDnTkXBM) |
| 3 | 27/10/2026 · 14:00 | E6 v2 · O problema já existe (o 'depois eu vejo') | 🟠 | ⚫ CANCELADA | [2026-10-27_1400_e6_o-problema-ja-existe-o-depois-eu-vejo.md](email/3-live-27-10-cancelada/2026-10-27_1400_e6_o-problema-ja-existe-o-depois-eu-vejo.md) | [abrir](https://docs.google.com/document/d/1eqh-avXwx2piOPyD_qmtrjzXQpsRvutpQoQfIsWXkmk) |
| 3 | 27/10/2026 · 18:30 | E7-I v2 · Em 1 hora eu abro a sala para você (inscritos) → link do grupo | 🟢 | ⚫ CANCELADA | [2026-10-27_1830_e7-i_em-1-hora-eu-abro-a-sala-para-voce-inscr.md](email/3-live-27-10-cancelada/2026-10-27_1830_e7-i_em-1-hora-eu-abro-a-sala-para-voce-inscr.md) | [abrir](https://docs.google.com/document/d/1ZlbQYQ6IA0GN32toiRBGyO8WHajQHsuuDzjiiTcxkK4) |
| 3 | 27/10/2026 · 18:30 | E7-N v2 · Em 1 hora eu abro a sala (não inscritos) | 🟠 | ⚫ CANCELADA | [2026-10-27_1830_e7-n_em-1-hora-eu-abro-a-sala-nao-inscritos.md](email/3-live-27-10-cancelada/2026-10-27_1830_e7-n_em-1-hora-eu-abro-a-sala-nao-inscritos.md) | [abrir](https://docs.google.com/document/d/1832W8or-3FYpqWxz7jVSg88FjRlV_1Lnbxp28xbAVo0) |
| 3 | 27/10/2026 · 19:30 | E8 v2 · Comecei, entre agora (inscritos, durante a live) → link do grupo | 🟢 | ⚫ CANCELADA | [2026-10-27_1930_e8_comecei-entre-agora-inscritos-durante-a.md](email/3-live-27-10-cancelada/2026-10-27_1930_e8_comecei-entre-agora-inscritos-durante-a.md) | [abrir](https://docs.google.com/document/d/1V59cSdVNJ68PaRARtFLW3b3sphMz7PDEbHaLUmwC9Po) |
| 4 | 27/10/2026 · 16:41 | E-RM1 · Mudei a data: amanhã, às 19h30 (A/B/C) | 🟠 | ✅ ENVIADA | [2026-10-27_1641_e-rm1_mudei-a-data-amanha-as-19h30-a-b-c.md](email/4-remarcacao/2026-10-27_1641_e-rm1_mudei-a-data-amanha-as-19h30-a-b-c.md) | [abrir](https://docs.google.com/document/d/1pnsr5xLlNXr36MneOYa7ZGAYop5ad0CRU0B5A_SaagA/edit) |
| 4 | 27/10/2026 · 16:42 | E-RM1-I · Mudança de data: a sua vaga continua garantida · AC 3723 | 🟢 | ✅ ENVIADA | [2026-10-27_1642_e-rm1-i_mudanca-de-data-a-sua-vaga-continua-gara.md](email/4-remarcacao/2026-10-27_1642_e-rm1-i_mudanca-de-data-a-sua-vaga-continua-gara.md) | [abrir](https://docs.google.com/document/d/1pnsr5xLlNXr36MneOYa7ZGAYop5ad0CRU0B5A_SaagA/edit) |
| 5 | 28/10/2026 · 08:00 | E10 · É hoje (não inscritos) | 🟠 | ⏳ PENDENTE | [2026-10-28_0800_e10_e-hoje-nao-inscritos.md](email/5-live-28-10/2026-10-28_0800_e10_e-hoje-nao-inscritos.md) | — |
| 5 | 28/10/2026 · 08:30 | E10-I · É hoje (inscritos) | 🟢 | ⏳ PENDENTE | [2026-10-28_0830_e10-i_e-hoje-inscritos.md](email/5-live-28-10/2026-10-28_0830_e10-i_e-hoje-inscritos.md) | — |
| 5 | 28/10/2026 · 14:00 | E11 · A decisão (não inscritos) | 🟠 | ⏳ PENDENTE | [2026-10-28_1400_e11_a-decisao-nao-inscritos.md](email/5-live-28-10/2026-10-28_1400_e11_a-decisao-nao-inscritos.md) | — |
| 5 | 28/10/2026 · 18:30 | E12-I · Em 1 hora eu abro a sala (inscritos) | 🟢 | ⏳ PENDENTE | [2026-10-28_1830_e12-i_em-1-hora-eu-abro-a-sala-inscritos.md](email/5-live-28-10/2026-10-28_1830_e12-i_em-1-hora-eu-abro-a-sala-inscritos.md) | — |
| 5 | 28/10/2026 · 18:30 | E12-N · Em 1 hora eu abro a sala (não inscritos) | 🟠 | ⏳ PENDENTE | [2026-10-28_1830_e12-n_em-1-hora-eu-abro-a-sala-nao-inscritos.md](email/5-live-28-10/2026-10-28_1830_e12-n_em-1-hora-eu-abro-a-sala-nao-inscritos.md) | — |
| 5 | 28/10/2026 · 19:30 | E13 · Comecei, entre agora (inscritos) | 🟢 | ⏳ PENDENTE | [2026-10-28_1930_e13_comecei-entre-agora-inscritos.md](email/5-live-28-10/2026-10-28_1930_e13_comecei-entre-agora-inscritos.md) | — |
| 5 | 28/10/2026 · no pitch | E9 · Oferta (inscritos) | 🟢 | ⏳ PENDENTE | [2026-10-28_no-pitch_e9_oferta-inscritos.md](email/5-live-28-10/2026-10-28_no-pitch_e9_oferta-inscritos.md) | [abrir](https://docs.google.com/document/d/1jfLDaQmGC-2084RZ9YSQWEet0A3WivdrK9tdKm3r72g) |
| 7 | automático · na inscrição | Confirmação de inscrição · teste A/B/C do botão · automação 630 INATIVA (a ativar) | 🟢 | ✅ ENVIADA | [2026-10-22_na-inscricao_confirmacao_teste-a-b-c-do-botao-automacao-630-inati.md](email/7-automatico/2026-10-22_na-inscricao_confirmacao_teste-a-b-c-do-botao-automacao-630-inati.md) | [abrir](https://docs.google.com/document/d/1AQ9DzAUGRZh9Q6BF_gkgPSa1PU76BfCbkZNUG533tmo) |

## Grupos de WhatsApp (SendFlow)

Índice do canal: [grupo/README.md](grupo/README.md)

| Etapa | Data e hora | Peça | Público | Status | Copy (GitHub) | Google Docs |
|---|---|---|---|---|---|---|
| 1 | 23/10 · 19:30 | GA1 · Voltei + convite | 🟠 | ✅ ENVIADA | [2026-10-23_1930_ga1_voltei-convite.md](grupo/1-reativacao/2026-10-23_1930_ga1_voltei-convite.md) | [abrir](https://docs.google.com/document/d/1LIwKTZvyLGYENxppYZzACvYKnOCuBKmKj1UGr5Km_IY) |
| 1 | 25/10 · 12:10 | GA2 · O caso do Rafael | 🟠 | ✅ ENVIADA | [2026-10-25_1210_ga2_o-caso-do-rafael.md](grupo/1-reativacao/2026-10-25_1210_ga2_o-caso-do-rafael.md) | [abrir](https://docs.google.com/document/d/12LYOGE1qHNVgOSZ1fjPOYmcOlgOrYxuZMgG_ttUGkwE) |
| 1 | 25/10 · 17:00 | GA3 · Enquete | 🟠 | ✅ ENVIADA | [2026-10-25_1700_ga3_enquete.md](grupo/1-reativacao/2026-10-25_1700_ga3_enquete.md) | [abrir](https://docs.google.com/document/d/12LYOGE1qHNVgOSZ1fjPOYmcOlgOrYxuZMgG_ttUGkwE) |
| 1 | 25/10 · 20:00 | GA4 · O relógio (ITCMD) | 🟠 | ✅ ENVIADA | [2026-10-25_2000_ga4_o-relogio-itcmd.md](grupo/1-reativacao/2026-10-25_2000_ga4_o-relogio-itcmd.md) | [abrir](https://docs.google.com/document/d/12LYOGE1qHNVgOSZ1fjPOYmcOlgOrYxuZMgG_ttUGkwE) |
| 2 | 26/10 · 17:00 | GA5 · É amanhã | 🟠 | ✅ ENVIADA | [2026-10-26_1700_ga5_e-amanha.md](grupo/2-meteorico/2026-10-26_1700_ga5_e-amanha.md) | [abrir](https://docs.google.com/document/d/1WOlkkl6h8bjJ5aa2AOaNjw6lDZA2mAIamr45XvMj824) |
| 2 | 27/10 · 08:00 | GA6 · É hoje | 🟠 | ✅ ENVIADA | [2026-10-27_0800_ga6_e-hoje.md](grupo/2-meteorico/2026-10-27_0800_ga6_e-hoje.md) | [abrir](https://docs.google.com/document/d/1sgjDy0ZjN3EApnEqiyivKuePs4SbE7_cybbJil4zmQE) |
| 2 | 27/10 · 08:00 | GI1 · É hoje | 🟢 | ✅ ENVIADA | [2026-10-27_0800_gi1_e-hoje.md](grupo/2-meteorico/2026-10-27_0800_gi1_e-hoje.md) | [abrir](https://docs.google.com/document/d/1MYIHONeA8vUcvuWHpWceijIQJ5OfCNoiP-Kfk8CCkQE) |
| 3 | 27/10 · 08:00 | Ação · Configuração | 🟢 | ⚫ CANCELADA | [2026-10-27_0800_acao_configuracao.md](grupo/3-live-27-10-cancelada/2026-10-27_0800_acao_configuracao.md) | [abrir](https://docs.google.com/document/d/1cPhMSF0c6RiH-gVU0trJ0yfMWtgEnk14SjFf8NnMve0) |
| 3 | 27/10 · 08:00 | Ação · Descrição | 🟢 | ⚫ CANCELADA | [2026-10-27_0800_acao_descricao.md](grupo/3-live-27-10-cancelada/2026-10-27_0800_acao_descricao.md) | [abrir](https://docs.google.com/document/d/1cPhMSF0c6RiH-gVU0trJ0yfMWtgEnk14SjFf8NnMve0) |
| 3 | 27/10 · 08:00 | Ação · Foto do grupo | 🟢 | ⚫ CANCELADA | [2026-10-27_0800_acao_foto-do-grupo.md](grupo/3-live-27-10-cancelada/2026-10-27_0800_acao_foto-do-grupo.md) | [abrir](https://docs.google.com/document/d/1cPhMSF0c6RiH-gVU0trJ0yfMWtgEnk14SjFf8NnMve0) |
| 3 | 27/10 · 08:00 | Ação · Nome do grupo | 🟢 | ⚫ CANCELADA | [2026-10-27_0800_acao_nome-do-grupo.md](grupo/3-live-27-10-cancelada/2026-10-27_0800_acao_nome-do-grupo.md) | [abrir](https://docs.google.com/document/d/1cPhMSF0c6RiH-gVU0trJ0yfMWtgEnk14SjFf8NnMve0) |
| 3 | 27/10 · 12:00 | GI2 · O que você leva hoje | 🟢 | ⚫ CANCELADA | [2026-10-27_1200_gi2_o-que-voce-leva-hoje.md](grupo/3-live-27-10-cancelada/2026-10-27_1200_gi2_o-que-voce-leva-hoje.md) | [abrir](https://docs.google.com/document/d/1MYIHONeA8vUcvuWHpWceijIQJ5OfCNoiP-Kfk8CCkQE) |
| 3 | 27/10 · 14:00 | GA7 · Os três mitos | 🟠 | ⚫ CANCELADA | [2026-10-27_1400_ga7_os-tres-mitos.md](grupo/3-live-27-10-cancelada/2026-10-27_1400_ga7_os-tres-mitos.md) | [abrir](https://docs.google.com/document/d/16o8H944-QlK6XJqTGRQJLR5TJlnDouONW2B6cZ3dmPo) |
| 3 | 27/10 · 14:00 | GI3 · Enquete | 🟢 | ⚫ CANCELADA | [2026-10-27_1400_gi3_enquete.md](grupo/3-live-27-10-cancelada/2026-10-27_1400_gi3_enquete.md) | [abrir](https://docs.google.com/document/d/1MYIHONeA8vUcvuWHpWceijIQJ5OfCNoiP-Kfk8CCkQE) |
| 3 | 27/10 · 16:00 | GI4 · Isso é coisa de rico? | 🟢 | ⚫ CANCELADA | [2026-10-27_1600_gi4_isso-e-coisa-de-rico.md](grupo/3-live-27-10-cancelada/2026-10-27_1600_gi4_isso-e-coisa-de-rico.md) | [abrir](https://docs.google.com/document/d/1MYIHONeA8vUcvuWHpWceijIQJ5OfCNoiP-Kfk8CCkQE) |
| 3 | 27/10 · 18:30 | Ação · Nome do grupo | 🟢 | ⚫ CANCELADA | [2026-10-27_1830_acao_nome-do-grupo.md](grupo/3-live-27-10-cancelada/2026-10-27_1830_acao_nome-do-grupo.md) | [abrir](https://docs.google.com/document/d/1cPhMSF0c6RiH-gVU0trJ0yfMWtgEnk14SjFf8NnMve0) |
| 3 | 27/10 · 18:30 | GA8 · Falta 1 hora | 🟠 | ⚫ CANCELADA | [2026-10-27_1830_ga8_falta-1-hora.md](grupo/3-live-27-10-cancelada/2026-10-27_1830_ga8_falta-1-hora.md) | [abrir](https://docs.google.com/document/d/1x5rXKLFsvZejlMAf_pDvmtsxDQ9_Myc_mb1n0miaG6Y) |
| 3 | 27/10 · 18:30 | GI5 · Falta 1 hora | 🟢 | ⚫ CANCELADA | [2026-10-27_1830_gi5_falta-1-hora.md](grupo/3-live-27-10-cancelada/2026-10-27_1830_gi5_falta-1-hora.md) | [abrir](https://docs.google.com/document/d/1MYIHONeA8vUcvuWHpWceijIQJ5OfCNoiP-Kfk8CCkQE) |
| 3 | 27/10 · 19:00 | GI6 · Faltam 30 minutos | 🟢 | ⚫ CANCELADA | [2026-10-27_1900_gi6_faltam-30-minutos.md](grupo/3-live-27-10-cancelada/2026-10-27_1900_gi6_faltam-30-minutos.md) | [abrir](https://docs.google.com/document/d/1MYIHONeA8vUcvuWHpWceijIQJ5OfCNoiP-Kfk8CCkQE) |
| 3 | 27/10 · 19:20 | Ação · Descrição | 🟢 | ⚫ CANCELADA | [2026-10-27_1920_acao_descricao.md](grupo/3-live-27-10-cancelada/2026-10-27_1920_acao_descricao.md) | [abrir](https://docs.google.com/document/d/1cPhMSF0c6RiH-gVU0trJ0yfMWtgEnk14SjFf8NnMve0) |
| 3 | 27/10 · 19:20 | Ação · Fixar mensagem | 🟢 | ⚫ CANCELADA | [2026-10-27_1920_acao_fixar-mensagem.md](grupo/3-live-27-10-cancelada/2026-10-27_1920_acao_fixar-mensagem.md) | [abrir](https://docs.google.com/document/d/1cPhMSF0c6RiH-gVU0trJ0yfMWtgEnk14SjFf8NnMve0) |
| 3 | 27/10 · 19:20 | Ação · Nome do grupo | 🟢 | ⚫ CANCELADA | [2026-10-27_1920_acao_nome-do-grupo.md](grupo/3-live-27-10-cancelada/2026-10-27_1920_acao_nome-do-grupo.md) | [abrir](https://docs.google.com/document/d/1cPhMSF0c6RiH-gVU0trJ0yfMWtgEnk14SjFf8NnMve0) |
| 3 | 27/10 · 19:20 | GI7 · A sala está aberta | 🟢 | ⚫ CANCELADA | [2026-10-27_1920_gi7_a-sala-esta-aberta.md](grupo/3-live-27-10-cancelada/2026-10-27_1920_gi7_a-sala-esta-aberta.md) | [abrir](https://docs.google.com/document/d/1MYIHONeA8vUcvuWHpWceijIQJ5OfCNoiP-Kfk8CCkQE) |
| 3 | 27/10 · 19:30 | Ação · Foto do grupo | 🟢 | ⚫ CANCELADA | [2026-10-27_1930_acao_foto-do-grupo.md](grupo/3-live-27-10-cancelada/2026-10-27_1930_acao_foto-do-grupo.md) | [abrir](https://docs.google.com/document/d/1cPhMSF0c6RiH-gVU0trJ0yfMWtgEnk14SjFf8NnMve0) |
| 3 | 27/10 · 19:30 | Ação · Nome do grupo | 🟢 | ⚫ CANCELADA | [2026-10-27_1930_acao_nome-do-grupo.md](grupo/3-live-27-10-cancelada/2026-10-27_1930_acao_nome-do-grupo.md) | [abrir](https://docs.google.com/document/d/1cPhMSF0c6RiH-gVU0trJ0yfMWtgEnk14SjFf8NnMve0) |
| 3 | 27/10 · 19:30 | GA9 · Comecei | 🟠 | ⚫ CANCELADA | [2026-10-27_1930_ga9_comecei.md](grupo/3-live-27-10-cancelada/2026-10-27_1930_ga9_comecei.md) | [abrir](https://docs.google.com/document/d/19chnzV3GyNC6rDHXP_0GrMo6kwxD1xqhXEwoZKkWPnQ) |
| 3 | 27/10 · 19:30 | GI8 · Comecei | 🟢 | ⚫ CANCELADA | [2026-10-27_1930_gi8_comecei.md](grupo/3-live-27-10-cancelada/2026-10-27_1930_gi8_comecei.md) | [abrir](https://docs.google.com/document/d/1MYIHONeA8vUcvuWHpWceijIQJ5OfCNoiP-Kfk8CCkQE) |
| 3 | 27/10 · 19:50 | GI9 · Ainda dá tempo | 🟢 | ⚫ CANCELADA | [2026-10-27_1950_gi9_ainda-da-tempo.md](grupo/3-live-27-10-cancelada/2026-10-27_1950_gi9_ainda-da-tempo.md) | [abrir](https://docs.google.com/document/d/1MYIHONeA8vUcvuWHpWceijIQJ5OfCNoiP-Kfk8CCkQE) |
| 4 | 27/10 · 16:25 | Ações · nome, foto e descrição (inscritos) | 🟢 | ✅ ENVIADA | [2026-10-27_1625_acao_nome-foto-e-descricao-inscritos.md](grupo/4-remarcacao/2026-10-27_1625_acao_nome-foto-e-descricao-inscritos.md) | — |
| 4 | 27/10 · 16:48 | GI-RM1 · Nova data (inscritos) | 🟢 | ✅ ENVIADA | [2026-10-27_1648_gi-rm1_nova-data-inscritos.md](grupo/4-remarcacao/2026-10-27_1648_gi-rm1_nova-data-inscritos.md) | — |
| 4 | 27/10 · 17:00 | GI-RM2 · Enquete das dúvidas | 🟢 | ✅ ENVIADA | [2026-10-27_1700_gi-rm2_enquete-das-duvidas.md](grupo/4-remarcacao/2026-10-27_1700_gi-rm2_enquete-das-duvidas.md) | — |
| 4 | 27/10 · 17:51 | GA-RM1 · Nova data (grupos antigos) | 🟠 | ✅ ENVIADA | [2026-10-27_1751_ga-rm1_nova-data-grupos-antigos.md](grupo/4-remarcacao/2026-10-27_1751_ga-rm1_nova-data-grupos-antigos.md) | — |
| 5 | 28/10 · 09:00 | Ações · nome ⏰ É HOJE, foto e descrição | 🟢 | ⏳ PENDENTE | [2026-10-28_0900_acao_nome-e-hoje-foto-e-descricao.md](grupo/5-live-28-10/2026-10-28_0900_acao_nome-e-hoje-foto-e-descricao.md) | — |
| 5 | 28/10 · 09:00 | GA10 · É hoje | 🟠 | ⏳ PENDENTE | [2026-10-28_0900_ga10_e-hoje.md](grupo/5-live-28-10/2026-10-28_0900_ga10_e-hoje.md) | — |
| 5 | 28/10 · 09:05 | GI10 · É hoje | 🟢 | ⏳ PENDENTE | [2026-10-28_0905_gi10_e-hoje.md](grupo/5-live-28-10/2026-10-28_0905_gi10_e-hoje.md) | — |
| 5 | 28/10 · 12:00 | GI11 · O que você leva hoje | 🟢 | ⏳ PENDENTE | [2026-10-28_1200_gi11_o-que-voce-leva-hoje.md](grupo/5-live-28-10/2026-10-28_1200_gi11_o-que-voce-leva-hoje.md) | — |
| 5 | 28/10 · 14:00 | GA11 · Os três mitos | 🟠 | ⏳ PENDENTE | [2026-10-28_1400_ga11_os-tres-mitos.md](grupo/5-live-28-10/2026-10-28_1400_ga11_os-tres-mitos.md) | — |
| 5 | 28/10 · 16:00 | GI12 · Isso é coisa de rico? | 🟢 | ⏳ PENDENTE | [2026-10-28_1600_gi12_isso-e-coisa-de-rico.md](grupo/5-live-28-10/2026-10-28_1600_gi12_isso-e-coisa-de-rico.md) | — |
| 5 | 28/10 · 18:30 | GA12 · Falta 1 hora | 🟠 | ⏳ PENDENTE | [2026-10-28_1830_ga12_falta-1-hora.md](grupo/5-live-28-10/2026-10-28_1830_ga12_falta-1-hora.md) | — |
| 5 | 28/10 · 18:30 | GI13 · Falta 1 hora + nome ⏰ FALTA 1 HORA | 🟢 | ⏳ PENDENTE | [2026-10-28_1830_gi13_falta-1-hora-nome-falta-1-hora.md](grupo/5-live-28-10/2026-10-28_1830_gi13_falta-1-hora-nome-falta-1-hora.md) | — |
| 5 | 28/10 · 19:00 | GI14 · Faltam 30 minutos | 🟢 | ⏳ PENDENTE | [2026-10-28_1900_gi14_faltam-30-minutos.md](grupo/5-live-28-10/2026-10-28_1900_gi14_faltam-30-minutos.md) | — |
| 5 | 28/10 · 19:20 | GI15 · A sala está aberta + nome, descrição e fixar | 🟢 | ⏳ PENDENTE | [2026-10-28_1920_gi15_a-sala-esta-aberta-nome-descricao-e-fixa.md](grupo/5-live-28-10/2026-10-28_1920_gi15_a-sala-esta-aberta-nome-descricao-e-fixa.md) | — |
| 5 | 28/10 · 19:30 | GA13 · Comecei | 🟠 | ⏳ PENDENTE | [2026-10-28_1930_ga13_comecei.md](grupo/5-live-28-10/2026-10-28_1930_ga13_comecei.md) | — |
| 5 | 28/10 · 19:30 | GI16 · Comecei + nome 🔴 AO VIVO | 🟢 | ⏳ PENDENTE | [2026-10-28_1930_gi16_comecei-nome-ao-vivo.md](grupo/5-live-28-10/2026-10-28_1930_gi16_comecei-nome-ao-vivo.md) | — |
| 5 | 28/10 · 19:50 | GI17 · Ainda dá tempo | 🟢 | ⏳ PENDENTE | [2026-10-28_1950_gi17_ainda-da-tempo.md](grupo/5-live-28-10/2026-10-28_1950_gi17_ainda-da-tempo.md) | — |
| 5 | 28/10 · 21:00 | Ação · Nome do grupo | 🟢 | ⏳ PENDENTE | [2026-10-28_2100_acao_nome-do-grupo.md](grupo/5-live-28-10/2026-10-28_2100_acao_nome-do-grupo.md) | [abrir](https://docs.google.com/document/d/1cPhMSF0c6RiH-gVU0trJ0yfMWtgEnk14SjFf8NnMve0) |
| 5 | 28/10 · no pitch | Ação · Descrição + fixar | 🟢 | ⏳ PENDENTE | [2026-10-28_no-pitch_acao_descricao-fixar.md](grupo/5-live-28-10/2026-10-28_no-pitch_acao_descricao-fixar.md) | [abrir](https://docs.google.com/document/d/1cPhMSF0c6RiH-gVU0trJ0yfMWtgEnk14SjFf8NnMve0) |
| 5 | 28/10 · no pitch | GI18 · Oferta | 🟢 | ⏳ PENDENTE | [2026-10-28_no-pitch_gi18_oferta.md](grupo/5-live-28-10/2026-10-28_no-pitch_gi18_oferta.md) | — |
| 7 | desde 22/10 · — | Boas-vindas | 🟢 | ✅ ENVIADA | [2026-10-22_automatico_boas-vindas_boas-vindas.md](grupo/7-automatico/2026-10-22_automatico_boas-vindas_boas-vindas.md) | [abrir](https://docs.google.com/document/d/16XGBqV2Fh5-6AbU2QVn8CUqIgbBctg_jkxk0e7ftR2Q) |
