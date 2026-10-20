---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "13 Integração do Mautic com N8N (Módulo Intermediário)"
tag: "#F284"
message_id: 286
tamanho_mb: 15.0
atualizado: 2026-10-19
---

# #F284 152. Pontuação de Contatos do Mautic com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `13 Integração do Mautic com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `15.0 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:27] E pessoal, como eu não estou executando uma operação de atuação no contato, nada disso, eu vou sempre preferir rodar esse modo aqui, eu vou passar o e-mail no Create, só o e-mail é o suficiente, então eu tenho o e-mail que eu vou dar uma pontuação aqui, eu vou usar o Create,
[00:27 - 00:52] Como eu já tenho esse contato, o Mautic retorna para mim, se não tiver, o Mautic cria, e está aqui o ID, um node para frente, eu vou colocar outro componente do Mautic, outro node do Mautic, aqui nas minhas credenciais, eu vou usar a opção aqui de Edit Contact Points, aqui ele pede o ID do contato, que está aqui, então é só arrastar o ID do contato para cá,
[00:53 - 01:05] Então eu passei pelo primeiro node o e-mail, ele foi no banco do Mautic, criou ou buscou para mim o contato, me retornou o contato, agora eu tenho o ID dele, então agora eu posso vir aqui e trabalhar a pontuação.
[01:06 - 01:23] Uma vez pessoal, que eu tenho aqui já o ID em mãos, eu posso adicionar ou remover pontos, e aqui você vai colocar quantos pontos você quer adicionar ou remover para o contato, então eu vou rodar para você ver aqui, então esse contato aqui não tem nenhum ponto, zero pontos, então eu vou rodar o workflow,
[01:24 - 01:40] O Malt que ele retorna para você é um success igual a 1, esse 1 aqui ele corresponde a um true, significa que deu tudo certo mesmo, se eu vier aqui e agora atualizar a minha página, ele vai mostrar aqui que adicionou os pontos ali do contato,
[01:40 - 01:55] Esses 10 pontos aqui para o meu contato, então está ali informando, eu também posso vir aqui e remover, então eu adicionei 10, vou remover 5, então pela API você pode ajustar o seu lead score também,
[01:56 - 02:05] Então deu o success igual a 1 também ali, então agora meu contato tem 5 pontos, eu adicionei 10 e removi 5, isso aí fica na linha do tempo do contato aqui.
[02:05 - 02:15] Então pessoal, é uma operação bem simples, mas ajuda bastante o seu lead score, um preenchimento de um formulário, um pedido no Hotmart, uma confirmação de pagamento,
[02:16 - 02:23] Toda vez que ela confirmar o pagamento dela, você vai lá dar uma pontuação para o contato, um formulário que ele preencheu, um webinar que ele assistiu,
[02:24 - 02:34] Então assim, se você tiver no seu webhook a opção do e-mail, você pode vir aqui no Malt e trabalhar o seu lead score, adicionar ou remover uma pontuação do contato,
[02:34 - 02:44] Bem simples e bem prático, só não esquece de passar o create aqui primeiro, para poder resolver o contato, ele vai buscar o contato e te retornar aqui o ID,
[02:44 - 02:49] E aí com esse ID em mãos você consegue fazer aqui a sua pontuação do contato.

---

## 📄 Transcrição Integral Contínua

E pessoal, como eu não estou executando uma operação de atuação no contato, nada disso, eu vou sempre preferir rodar esse modo aqui, eu vou passar o e-mail no Create, só o e-mail é o suficiente, então eu tenho o e-mail que eu vou dar uma pontuação aqui, eu vou usar o Create,
Como eu já tenho esse contato, o Mautic retorna para mim, se não tiver, o Mautic cria, e está aqui o ID, um node para frente, eu vou colocar outro componente do Mautic, outro node do Mautic, aqui nas minhas credenciais, eu vou usar a opção aqui de Edit Contact Points, aqui ele pede o ID do contato, que está aqui, então é só arrastar o ID do contato para cá,
Então eu passei pelo primeiro node o e-mail, ele foi no banco do Mautic, criou ou buscou para mim o contato, me retornou o contato, agora eu tenho o ID dele, então agora eu posso vir aqui e trabalhar a pontuação.
Uma vez pessoal, que eu tenho aqui já o ID em mãos, eu posso adicionar ou remover pontos, e aqui você vai colocar quantos pontos você quer adicionar ou remover para o contato, então eu vou rodar para você ver aqui, então esse contato aqui não tem nenhum ponto, zero pontos, então eu vou rodar o workflow,
O Malt que ele retorna para você é um success igual a 1, esse 1 aqui ele corresponde a um true, significa que deu tudo certo mesmo, se eu vier aqui e agora atualizar a minha página, ele vai mostrar aqui que adicionou os pontos ali do contato,
Esses 10 pontos aqui para o meu contato, então está ali informando, eu também posso vir aqui e remover, então eu adicionei 10, vou remover 5, então pela API você pode ajustar o seu lead score também,
Então deu o success igual a 1 também ali, então agora meu contato tem 5 pontos, eu adicionei 10 e removi 5, isso aí fica na linha do tempo do contato aqui.
Então pessoal, é uma operação bem simples, mas ajuda bastante o seu lead score, um preenchimento de um formulário, um pedido no Hotmart, uma confirmação de pagamento,
Toda vez que ela confirmar o pagamento dela, você vai lá dar uma pontuação para o contato, um formulário que ele preencheu, um webinar que ele assistiu,
Então assim, se você tiver no seu webhook a opção do e-mail, você pode vir aqui no Malt e trabalhar o seu lead score, adicionar ou remover uma pontuação do contato,
Bem simples e bem prático, só não esquece de passar o create aqui primeiro, para poder resolver o contato, ele vai buscar o contato e te retornar aqui o ID,
E aí com esse ID em mãos você consegue fazer aqui a sua pontuação do contato.
