---
name: sem-07-elaine-dezembro
description: "Seminário da Dra. Elaine 07, 08 e 09/12/2026, 19h30: tag sem-07-2026-12, planilha de leads editável por nós, API pelo 1864, e-mail branco e simples"
metadata:
  type: project
---

Seminário de Estruturação Patrimonial da Dra. Elaine em 07, 08 e 09/12/2026, às 19h30 (ordem dele em 25/11; antes era 20h). IDs no README do projeto (projetos/grupo-participa/elaine/sem-07-2026-12). Planilha de leads 1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ: ele deu acesso total e quer todo envio por pessoa nela (só as abas Leads e Pesquisa são da página). Modelar sempre pelos seminários, nunca pelo PB.

**Why:** ele quer "um controle terrível" por lead; o e-mail com muita identidade foi reprovado.
**How to apply:** e-mail dela: fundo branco, pouca identidade, botão chamativo. Envio a inscrito real só com ordem (trava LIGADO no n8n GJrngcnDNPAi10GO + automação 653 do AC). Na Infobip a assinatura de entrada específica de um número vence a geral: criar uma nova tira as mensagens do fluxo antigo, então reencaminhar o resto. Ver [[atm-elaine-numero-envio]] e [[tag-padrao-evento]].

**24/11/2026, planilha e NOTAS:** a MENSAGERIA segue o modelo do PB/HT33 (seções por CPL 1 a 5, STATUS na H, sem TESTE/MOTIVO/HORÁRIO REAL). Ele reprovou o modelo com base única DISPAROS e quer a aba NOTAS visível: toda ação registrada na hora, o pedido em nome dele e a execução em nome do Claude, com `pecas/fonte/planilha/anota.py`. **Why:** quer ver quem pediu e quem fez. **How to apply:** rodar o anota.py a cada ação, além do `notas.md`. Ver [[planilha-mensageria-padrao]] e [[bloco-de-notas-projeto]].

**Verba (24/11/2026, Arthur):** R$ 6.500 no total: API 5.440, ligação 612, SMS 357 (base de 1.700 pessoas). ~40 APIs, 3 ligações e SMS nos CPLs 1 a 3; captação só por grupo, sem API; quinta tira-dúvidas no YouTube, pelos grupos.

**Onboarding LIGADO em 24/11/2026 15h34 por ordem dele** (API e lista 733); 653 e 654 ficam ligadas mesmo com os e-mails 04 e 08 sem link, decisão dele. A antiga trava LIGADO=false não existe mais: é a chave `liga` do painel.

**24/11/2026:** tarefa 17tya50yn79 do Arthur diz CPLs às 19h30 (não 20h); aguardando o Marcos Paulo confirmar. Template insc_u1, boas-vindas e e-mails no ar dizem 20h.

**25/11/2026:** página "Aquecimento Seminário Dra. Elaine (Copy)" e os 9 roteiros (3 lives, 3 vídeos, 3 CPLs) também dizem 19h30. Antes de escrever copy, ler `aquecimento-e-oferta.md` e `roteiros/` no projeto (minutagem, oferta R$ 997, carrinho até 13/12, público do Rio, prazos dele: grupos 29/11, lembretes 04/12, régua do carrinho 08/12). "Holding" só depois do CPL 3.

**Horário decidido em 25/11/2026: 19h30.** Template insc_u4. A automação 653/654 do AC dispara pela lista 732 (a da página) desde 25/11 10h16. E-mail criado no AC por IA pode vir com preheader de outro evento: conferir sempre o preheader_text.

**E-mail do Seminário (25/11/2026):** logo oficial (casa laranja, letra preta) e capa com a Dra. Elaine no topo, imagem variando; nada do Patrimônio Brasil. Gerador `pecas/fonte/capas_email.py` + `visual.pagina(cod=...)`.
