---
name: regua-no-drive-para-revisao
description: "Régua de mensageria vai para revisão no Google Drive: pasta por fase e canal, um Google Doc por copy, planilha mestra com status, métricas e custo"
metadata:
  node_type: memory
  type: feedback
  originSessionId: …4201-9b39-526011526b6a
  modified: 2026-10-26T20:28:08.457Z
---

O Marcos Paulo quer que toda régua de mensageria de evento vá para revisão e aprovação no Google Drive. A estrutura é uma pasta do evento, com subpastas por fase (aquecimento, CPL 1, CPL 2, CPL 3...) e, dentro de cada fase, as pastas API, E-mail e Grupo. Cada copy fica em um documento próprio. Junto vai uma planilha, organizada por API, e-mail e grupo, com o status de revisão, o link do documento e as métricas de cada envio.

**Why:** pedido em 26/10/2026 para o Patrimônio Brasil: "cada copy em um documento, tudo separado, tudo planilhado e tudo organizado", "pra botar pra revisão, botar pra aprovação".

Cada documento precisa ter a **prévia** de como o lead recebe a mensagem e a arte do envio. São três tipos de prévia: o balão da API no WhatsApp, a mensagem no grupo e o e-mail aberto. Ele cobrou isso em 26/10, quando os documentos saíram só com texto: "eu quero que tenha prévia em cada documento".

**How to apply:**
- Gerar as prévias com `gera-previa.js`, enviar as imagens para o gist e montar o documento em HTML com `gera-doc-html.py`. O Drive embute as imagens do `<img src>` na conversão.
- No PB, a pasta fica dentro de 01.4 - DISPAROS. Os geradores estão em `projetos/grupo-participa/elaine/pb-2026-11/pecas/fonte/`: `gera-regua-cpl.py` gera as copies e `gera-planilha-regua.py` gera a planilha.
- Um Markdown enviado ao Drive com `text/markdown` vira Google Doc.
- Um CSV enviado com `text/csv` vira Google Sheets. Nas fórmulas, use só funções de um argumento, porque a planilha está em pt_BR e o separador de argumentos é `;`.
- O conector do Drive está logado como (e-mail)
- Ver [[copies-na-pasta-copy]] e [[metrificar-sempre-painel]].

**Estrutura do PB desde 05/11/2026** (pasta 15LqpXTirD28921vzrYesiUtnC1qa2oLi, nada solto na raiz): 00 Régua e planos, 01 Já enviado, 02 Contagem, 03 a 05 CPLs, 06 Replay, 07 Treplay, 08 Carrinho, 09 Fechamento, 10 Onboarding, 11 Grupos, APAGAR; dentro, uma pasta por canal. A pasta do ATM Elaine (01.4.1) é outra: não mexer. Docs de peça já enviada ficam como registro do que saiu.

**Cobrado de novo em 05/11/2026** ("colocava prévia... arte... cópia lá embaixo"): todo doc de API, grupo e e-mail tem ficha, prévia, arte e copy embaixo, nessa ordem. Arte que não existe entra como quadro "A GERAR", nunca fica sem lugar. E-mail também tem o HTML final, porque a maioria sai em HTML. Gerador: `pecas/fonte/gera-previas-regua.py` + `gera-previa.js` + `sobe-regua-drive.py`. Docs não editam no lugar: novo doc muda o id, então trocar os links na planilha.
