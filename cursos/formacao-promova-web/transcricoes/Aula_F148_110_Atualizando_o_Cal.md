---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "10. Setup Cal"
tag: "#F148"
message_id: 150
tamanho_mb: 41.19
atualizado: 2026-10-19
---

# #F148 110. Atualizando o Cal

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `10. Setup Cal`
- **Tamanho do Arquivo Original:** `41.19 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] E por fim pessoal, a gente vai atualizar o sistema, eu preciso atualizar o caldo de tempos em tempos, de novo tá pessoal, aquela recomendação de sempre, pra que vocês não fiquem tão chateados comigo né, só um pouquinho, eu sei que vocês fiquem só um pouquinho, não precisa correr atrás de update, não é porque saiu que eu vou usar, deixa sair, deixa a galera testar, alguém vai testar, alguém vai travar, alguém vai ter algum tipo de inconsistência, alguém vai ter algum problema ali de
[00:29 - 00:59] ah, um recurso novo que não funcionou, uma coisa que eles mexeram, que não sejam vocês e que dá pra um novo web, deixa a galera usar pessoal, alguém tem que fazer esse teste, tá, então, aquela história né, a gente aprende muito mais vendo os outros errando né, então aqui pessoal, Luiz, saiu uma versão nova, eu quero aumentar recurso, eu quero vir aqui pôr mais memória, eu quero vir aqui ó, mudar a versão, eu quero mudar uma configuração, eu quero mudar o endereço, você pode muito bem mudar o endereço, enfim, qualquer mudança que
[00:59 - 01:28] mudança que você fizer no seu stack pessoal, vocês vão fazer na sua máquina, nesse arquivo seu do stack, vocês vão copiar ele, vocês vão abrir aqui no stacks, vocês vão achar o call, editor, seleciona tudo, apaga, cola o novo stack no lugar, aqui embaixo tem a opçãozinha prune service, ele até fala né, ele apaga os serviços que não estão sendo mais referenciados, dá o prune, dá um update,
[01:28 - 01:31] update, aguarda
[01:31 - 01:33] caso você mudou a versão, aguarda
[01:33 - 01:34] ele baixar a nova imagem
[01:34 - 01:36] caso você mudou a configuração
[01:36 - 01:38] e não mudou a versão
[01:38 - 01:41] ele vai rodar rapidinho, porque ele já baixou
[01:41 - 01:42] ali, já tem a imagem ali mesmo
[01:42 - 01:45] ele literalmente só vai poder mexer
[01:45 - 01:46] olha que legal, pessoal, como eu não mudei nada
[01:46 - 01:49] no meu, ele não fez nada, por mais que eu vou lá
[01:49 - 01:50] apago o stack, aperto e atualizar
[01:50 - 01:53] como eu não modifiquei nada, ele mantém o sistema funcionando
[01:53 - 01:54] mas no seu aí vai dar
[01:54 - 01:56] ele vai remover a versão anterior
[01:56 - 01:58] e vai pôr a versão nova
[01:58 - 02:00] você vai vir aqui no container
[02:00 - 02:03] vai olhar em logs e vai olhar tudo
[02:03 - 02:04] o que aconteceu aqui
[02:04 - 02:07] pra ver se tem algum erro, pra ver se tem alguma
[02:07 - 02:09] incompatibilidade, pra ver se alguma
[02:09 - 02:11] coisa deu errado ali, tá? Então
[02:11 - 02:13] vai lá, atualiza, abre o console
[02:13 - 02:15] olha o console, pra ver
[02:15 - 02:17] se tá tudo bem, tudo funcionando
[02:17 - 02:19] e é isso, pessoal, o call tá funcionando
[02:19 - 02:20] pra quem quiser utilizar ele
[02:20 - 02:22] na versão self-hosted

---

## 📄 Transcrição Integral Contínua

E por fim pessoal, a gente vai atualizar o sistema, eu preciso atualizar o caldo de tempos em tempos, de novo tá pessoal, aquela recomendação de sempre, pra que vocês não fiquem tão chateados comigo né, só um pouquinho, eu sei que vocês fiquem só um pouquinho, não precisa correr atrás de update, não é porque saiu que eu vou usar, deixa sair, deixa a galera testar, alguém vai testar, alguém vai travar, alguém vai ter algum tipo de inconsistência, alguém vai ter algum problema ali de
ah, um recurso novo que não funcionou, uma coisa que eles mexeram, que não sejam vocês e que dá pra um novo web, deixa a galera usar pessoal, alguém tem que fazer esse teste, tá, então, aquela história né, a gente aprende muito mais vendo os outros errando né, então aqui pessoal, Luiz, saiu uma versão nova, eu quero aumentar recurso, eu quero vir aqui pôr mais memória, eu quero vir aqui ó, mudar a versão, eu quero mudar uma configuração, eu quero mudar o endereço, você pode muito bem mudar o endereço, enfim, qualquer mudança que
mudança que você fizer no seu stack pessoal, vocês vão fazer na sua máquina, nesse arquivo seu do stack, vocês vão copiar ele, vocês vão abrir aqui no stacks, vocês vão achar o call, editor, seleciona tudo, apaga, cola o novo stack no lugar, aqui embaixo tem a opçãozinha prune service, ele até fala né, ele apaga os serviços que não estão sendo mais referenciados, dá o prune, dá um update,
update, aguarda
caso você mudou a versão, aguarda
ele baixar a nova imagem
caso você mudou a configuração
e não mudou a versão
ele vai rodar rapidinho, porque ele já baixou
ali, já tem a imagem ali mesmo
ele literalmente só vai poder mexer
olha que legal, pessoal, como eu não mudei nada
no meu, ele não fez nada, por mais que eu vou lá
apago o stack, aperto e atualizar
como eu não modifiquei nada, ele mantém o sistema funcionando
mas no seu aí vai dar
ele vai remover a versão anterior
e vai pôr a versão nova
você vai vir aqui no container
vai olhar em logs e vai olhar tudo
o que aconteceu aqui
pra ver se tem algum erro, pra ver se tem alguma
incompatibilidade, pra ver se alguma
coisa deu errado ali, tá? Então
vai lá, atualiza, abre o console
olha o console, pra ver
se tá tudo bem, tudo funcionando
e é isso, pessoal, o call tá funcionando
pra quem quiser utilizar ele
na versão self-hosted
