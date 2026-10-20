---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "13 Integração do Mautic com N8N (Módulo Intermediário)"
tag: "#F288"
message_id: 290
tamanho_mb: 9.43
atualizado: 2026-10-19
---

# #F288 156. Adicionando Contatos em Campanhas do Mautic com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `13 Integração do Mautic com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `9.43 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Aqui eu tenho uma opção interessante também no NodeMount, então tem ali um Create que eu utilizei só para poder passar o e-mail e obter o ID do contato, então eu venho aqui nas opções do Research, eu tenho aqui Campanha e Contact, e aqui eu tenho a opção de adicionar ou remover o ID do contato, então como eu rodei o Create aqui anteriormente,
[00:29 - 00:59] eu já tenho aqui o ID do contato em mãos, e aqui ele vai listar para mim as campanhas onde eu posso colocar o contato em uma campanha diretamente, então de novo, ganha muito tempo, porque até processar o segmento, até processar a campanha, aqui não, aqui você já usa um atalho, então naquele exemplo da aula anterior do Webhook, mandando aqui um e-mail, você recebe o contato, cadastra o contato, e por aqui você já injeta ele na campanha, sem ter que passar por um segmento,
[00:59 - 01:16] sem, enfim, você já vai lá e injeta automaticamente na campanha, ou você pode vir aqui também e remover, então imagina uma opção, que você está utilizando aí, o carrinho abandonado do Hotmart, que foi o exemplo que eu usei aqui, né, assim que a pessoa comprou, então lá no Webhook de compra aprovada,
[01:16 - 01:34] você pode vir aqui e remover ele da campanha, da campanha de carrinho abandonado, né, sem ter que ficar marcando o campo aqui, campo ali, às vezes complica bastante esse processo, né, então você aqui, injetando na campanha, ou removendo na campanha pela API, você ganha bastante tempo, né,
[01:34 - 01:44] até porque essas operações vão acontecer externamente mesmo, né, essa de carrinho abandonado, de compra aprovada, né, então fica bem mais prático, fica bem mais organizado também o seu Maltic,
[01:44 - 01:54] elimina você ter que criar uma campanha, criar um segmento, né, e você ganha principalmente tempo, tá certo pessoal? Utiliza bastante essa opção, que é uma opção bem legal aí do Maltic.

---

## 📄 Transcrição Integral Contínua

Aqui eu tenho uma opção interessante também no NodeMount, então tem ali um Create que eu utilizei só para poder passar o e-mail e obter o ID do contato, então eu venho aqui nas opções do Research, eu tenho aqui Campanha e Contact, e aqui eu tenho a opção de adicionar ou remover o ID do contato, então como eu rodei o Create aqui anteriormente,
eu já tenho aqui o ID do contato em mãos, e aqui ele vai listar para mim as campanhas onde eu posso colocar o contato em uma campanha diretamente, então de novo, ganha muito tempo, porque até processar o segmento, até processar a campanha, aqui não, aqui você já usa um atalho, então naquele exemplo da aula anterior do Webhook, mandando aqui um e-mail, você recebe o contato, cadastra o contato, e por aqui você já injeta ele na campanha, sem ter que passar por um segmento,
sem, enfim, você já vai lá e injeta automaticamente na campanha, ou você pode vir aqui também e remover, então imagina uma opção, que você está utilizando aí, o carrinho abandonado do Hotmart, que foi o exemplo que eu usei aqui, né, assim que a pessoa comprou, então lá no Webhook de compra aprovada,
você pode vir aqui e remover ele da campanha, da campanha de carrinho abandonado, né, sem ter que ficar marcando o campo aqui, campo ali, às vezes complica bastante esse processo, né, então você aqui, injetando na campanha, ou removendo na campanha pela API, você ganha bastante tempo, né,
até porque essas operações vão acontecer externamente mesmo, né, essa de carrinho abandonado, de compra aprovada, né, então fica bem mais prático, fica bem mais organizado também o seu Maltic,
elimina você ter que criar uma campanha, criar um segmento, né, e você ganha principalmente tempo, tá certo pessoal? Utiliza bastante essa opção, que é uma opção bem legal aí do Maltic.
