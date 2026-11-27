---
tipo: projeto
projeto: holding-total-2026-12 (HT34)
atualizado: 2026-11-27
---

# Holding Total 34 · mensageria

Imersão online do Prof. Marcio, de 18 a 20/12/2026, das 10h às 18h, no Zoom. Tag do evento: `holding-total-2026-12` (confirmada pelo Marcos Paulo em 26/11). Concepção (Arthur, v0.3): https://docs.google.com/document/d/1JQi4wvCtn2h8DQO40n6dqayxoZzOeGH7vIQ2gpUbb1w/edit

- **Objetivo da mensageria:** vender ingresso (três Meteóricos só em grupo, sem API: 03, 10 e 15/12; isca, indicação, recuperação do checkout) e ativar o comprador (pós-compra aprovado em 26/11: entra no grupo e faz o check-in no Óbvio), mais as ações durante o evento.
- **Canais:** API (Infobip), e-mail (ActiveCampaign), grupo (SendFlow), SMS e ligação.
- **Drive:** `08) HT34 (T43 - DEZ) › 01 - PRÉ-EVENTO › 01.4 - DISPAROS › 01.4.2 - MENSAGERIA` (1VgiadllU4qmr-6LTCFTOs9HRRoHo56p4).
- **Sistema:** o HT34 abre na tela de projetos do sistema de mensageria ([[automacao/sistema-mensageria/README]]); código em `painel/`.
- **Diário:** [[notas]]. O que aconteceu do HT34 antes de 26/11 está no `notas.md` do HT33 (`holding-total-2026-11`, na branch `marcospaulo-vss/repasse-mensageria-black-metodo`).

## Passo 0 · planilhas, IDs e links (de [[automacao/sistema-mensageria/novo-projeto]], conferido em 27/11)

| Item | Situação |
|---|---|
| Tag | `holding-total-2026-12` |
| Planilha de MENSAGERIA | ✅ `[holding-total-2026-12] HT34 · MENSAGERIA` (1jtElVFHOIDKNQd61W5gfWPo4u71CXdzlLI0F_pJfwho), em 01.4.2. GRUPO (43 peças) e E-MAIL (O1 a O7) no modelo; API, LIGAÇÃO e SMS vazias; LISTAS, VERBA, LIVES, MATERIAIS, NÚMEROS e REVISÃO só com o título; **falta a aba METAS** |
| Coleta da planilha no painel | ✅ `[holding-total-2026-12] PAINEL · coleta` (uNRWzony8ml051jM), a cada 10 min; etapas OFERTA, VALOR, METEÓRICO e COMPRADORES. Aba vazia não apaga o que veio do `painel/plano.py` |
| Planilha de leads / inscritos | ⏳ compradores: planilha de vendas do Victor (1vjkQGRzd2o4sbI2uvaS973Y6-wc495IrGpBOeQVvjc0, só leitura); leads da isca: 1I_np2ZQy6MTb1TVh3khDu-kX2irAMCXHqGQN26ewhHM. Falta a da página nova do HT34 (aba e colunas nome, telefone, e-mail, hora, UTM) |
| Hotmart | ⏳ roteador `[holding-total-2026-12] ROTEADOR · Hotmart` (cKQ39C5tn0mEVQCW), URL `https://n8n.grupoparticipa.app.br/webhook/ht34-hotmart`, tabela `ht34_leads` (gOc0b6SIDAhJ0tRX). Falta cadastrar na Hotmart, o hottok e o id do produto |
| Infobip | ⏳ número 7946; template de confirmação `ht34_on_u1` em análise; sem códigos `api-NN` ainda |
| ActiveCampaign | ⏳ falta: lista do evento, automações (confirmação 650 a desligar na tela), prefixo das campanhas |
| SendFlow | ✅ grupo dos compradores: campanha holding-total-2026-12 (slug ht-34), link de entrada https://sndflw.com/i/ht-34; grupos antigos pelo `o.holdingtotal.com.br/ga` |
| Switchy | ⏳ domínio `o.holdingtotal.com.br`; um link por peça (`ht34-o1-ht`, `-lead`, `-misto`, `-mp` sugeridos pelo Arthur); Marcos Paulo e Victor Hugo criam no padrão |
| Drive | ✅ 08) HT34 › 01.4.2 - MENSAGERIA (1VgiadllU4qmr-6LTCFTOs9HRRoHo56p4) |
| Marca | ✅ logo do HT no painel; cores do Seminário (pedido dele, 27/11) |
| Pessoas do painel e as 2 da aprovação | ⏳ falta ele dizer |
