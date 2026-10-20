---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "13 Integração do Mautic com N8N (Módulo Intermediário)"
tag: "#F287"
message_id: 289
tamanho_mb: 10.74
atualizado: 2026-10-19
---

# #F287 155. Enviando Emails para Contatos do Mautic com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `13 Integração do Mautic com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `10.74 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:22] Ainda aqui no contato, eu tenho uma opção que é enviar e-mail, isso aqui é muito legal, eu tenho que ter o contact ID, então eu passaria ali o contact ID, deixa eu escolher aqui o meu teste Hotmart para pegar o ID dele,
[00:25 - 00:28] esse postback é o 10.600
[00:28 - 00:43] e aqui o Mautic vai listar para vocês todos os e-mails do tipo campanha, para você poder enviar para o contato, aqui pessoal, uma vez que você utilizaria aqui o NodeCreate, passando ali o e-mail para poder obter o ID,
[00:43 - 00:51] tendo o ID do contato você consegue mandar esse e-mail para ele, você elimina uma campanha, você elimina um segmento, então muita gente fala assim,
[00:51 - 01:00] Ah Luiz, eu preenchi aqui um formulário e demorou para poder chegar no Maltic, o Maltic mandar o e-mail lá do meu e-book, por exemplo, você pode utilizar por aqui,
[01:01 - 01:08] então o seu formulário faz um post por Unutwine, o Unutwine vai lá, cadastra a pessoa no seu Maltic, do mesmo modo que o formulário do Maltic faria,
[01:08 - 01:15] com a vantagem de você poder enviar o e-mail por aqui, aqui não tem fila, não tem nada, ele simplesmente sai o e-mail, dispara o e-mail para você em tempo real,
[01:15 - 01:24] então é uma maneira que você tem de otimizar até o seu Maltic, você vai eliminar ali algumas campanhas, eliminar alguns segmentos, fazendo esse tipo de envio aqui de e-mail por API,
[01:25 - 01:31] então bem legal essa opção do Maltic, eu uso bastante, recomendo que vocês usem também, você vai ganhar muito tempo com isso daqui,
[01:32 - 01:40] porque até o contato entrar no segmento, até entrar na campanha, até rodar a campanha, até disparar o e-mail para ele, você vai perder ali uns 2, 3 minutos,
[01:40 - 01:49] aqui não, aqui é em tempo real, então você chamou aqui essa API aqui, ele vai pegar e vai enviar o e-mail automaticamente aqui para esse contato,
[01:50 - 01:59] usa o Node Create antes para poder identificar ali o contato, pegar o ID dele, com o ID em mãos você pode mandar qualquer e-mail que esteja publicado,
[01:59 - 02:05] e que seja do tipo campanha, ele vai ser listado aqui pelo NTN para você poder fazer o envio,
[02:05 - 02:09] bem legal, você vai estar automatizando esse processo aí e ganhando bastante tempo.

---

## 📄 Transcrição Integral Contínua

Ainda aqui no contato, eu tenho uma opção que é enviar e-mail, isso aqui é muito legal, eu tenho que ter o contact ID, então eu passaria ali o contact ID, deixa eu escolher aqui o meu teste Hotmart para pegar o ID dele,
esse postback é o 10.600
e aqui o Mautic vai listar para vocês todos os e-mails do tipo campanha, para você poder enviar para o contato, aqui pessoal, uma vez que você utilizaria aqui o NodeCreate, passando ali o e-mail para poder obter o ID,
tendo o ID do contato você consegue mandar esse e-mail para ele, você elimina uma campanha, você elimina um segmento, então muita gente fala assim,
Ah Luiz, eu preenchi aqui um formulário e demorou para poder chegar no Maltic, o Maltic mandar o e-mail lá do meu e-book, por exemplo, você pode utilizar por aqui,
então o seu formulário faz um post por Unutwine, o Unutwine vai lá, cadastra a pessoa no seu Maltic, do mesmo modo que o formulário do Maltic faria,
com a vantagem de você poder enviar o e-mail por aqui, aqui não tem fila, não tem nada, ele simplesmente sai o e-mail, dispara o e-mail para você em tempo real,
então é uma maneira que você tem de otimizar até o seu Maltic, você vai eliminar ali algumas campanhas, eliminar alguns segmentos, fazendo esse tipo de envio aqui de e-mail por API,
então bem legal essa opção do Maltic, eu uso bastante, recomendo que vocês usem também, você vai ganhar muito tempo com isso daqui,
porque até o contato entrar no segmento, até entrar na campanha, até rodar a campanha, até disparar o e-mail para ele, você vai perder ali uns 2, 3 minutos,
aqui não, aqui é em tempo real, então você chamou aqui essa API aqui, ele vai pegar e vai enviar o e-mail automaticamente aqui para esse contato,
usa o Node Create antes para poder identificar ali o contato, pegar o ID dele, com o ID em mãos você pode mandar qualquer e-mail que esteja publicado,
e que seja do tipo campanha, ele vai ser listado aqui pelo NTN para você poder fazer o envio,
bem legal, você vai estar automatizando esse processo aí e ganhando bastante tempo.
