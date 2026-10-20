---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "4. Mautic"
tag: "#F079"
message_id: 81
tamanho_mb: 26.82
atualizado: 2026-10-19
---

# #F079 40. Verificando a Instalação do Mautic

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `4. Mautic`
- **Tamanho do Arquivo Original:** `26.82 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] Pessoal, uma vez que você instalou o Mautic, você viu a tela de login, o primeiro login que você vai fazer aqui, você vai usar o usuário root que você criou, então é esse usuário que você colocou aqui no seu stack, então eu vou vir aqui, no meu caso aqui, o usuário chama Mautic, e a senha é essa senha aqui, então você vai vir aqui, vai copiar essa senha, mudar 123 admin, então é o usuário Mautic, e a senha é essa mudar 123 admin,
[00:28 - 00:58] e você vai fazer aí o primeiro login no Mautic que vai cair aqui no dashboard dele, tá gente, então cair aqui no dashboard dele, tá tranquilo, tá tudo funcionando, tá gente, e aqui no dashboard dele, pessoal, vocês vão ver algumas coisas interessantes, por exemplo, aqui no finalzinho da tela, eu vou até sair da tela pra vocês verem aqui, aqui embaixo, mostra a versão, então essa imagem do Docker tá na 4.4.9, aqui em cima no sininho você vai ver que já tem a 4.4.12,
[00:58 - 01:12] significa que esse Mautic precisa de um update, tá gente, eu segurei o update do Mautic pra poder gravar o curso, depois de eu gravar o curso eu vou lá atualizar a imagem do Docker pra vocês, tá, vai com a 4.12, pra já vir na versão mais recente, tá bom,
[01:12 - 01:28] mas é importante entender que aqui nesse sininho vai aparecer, jamais atualizem o Mautic por aqui, tá gente, no Mautic 5, esse botão não vai existir mais, mas no Mautic 4, não atualizem o Mautic por aqui, tá, evita o máximo possível fazer isso, tá bom.
[01:29 - 01:43] E aqui, pessoal, vocês vão poder acompanhar também uma talinha que é importante, que é essa daqui, ó, aqui na engrenagem, vocês vão vir aqui, ó, System Info, e vocês vão ter uma noção geral das configurações do Mautic, tá gente,
[01:43 - 01:57] aqui tem muita informação útil pra vocês, descobrirem o IP, tudo certinho, informações do PHP, configurações do Mautic, pra quem é mais curioso, é legal isso daqui, tá, mas pra quem gosta de observar mais a ferramenta, né,
[01:57 - 02:05] ainda aqui, pessoal, tem as recomendações, no caso do docker Mautic, não tem nenhuma recomendação, ele já vem prontinho pra vocês, tá,
[02:05 - 02:12] aqui também é importante vocês verificarem a permissão, no caso do docker Mautic também vem, a não ser que vocês entrem aqui e mudem,
[02:13 - 02:19] mas aqui tá mostrando que tá tudo certinho, tudo como ele espera, aqui, pessoal, tem informações do banco de dados,
[02:19 - 02:25] então ele mostra, eu tô usando o MySQL 8.0.36, né, que é o nosso caso que é um Percona, né, ó,
[02:26 - 02:34] tá mostrando que é um MySQL 8, o Mautic é totalmente compatível com o MySQL 8, e aqui, pessoal, tem o famoso log,
[02:34 - 02:43] é aqui que vocês vão olhar se tem algum erro no seu Mautic, tá, só fica atento, pessoal, porque às vezes o seu log pode estar grande,
[02:43 - 02:49] então ele vai demorar um pouquinho pra carregar aqui, tá bom, mas, Luiz, como que eu sei que tem algum erro, alguma coisinha,
[02:49 - 02:56] você vai vir aqui na engrenagem, system info, e vai clicar aqui em log, pra ele poder exibir o log pra você.
[02:56 - 03:04] Às vezes, pessoal, ele não escreve só erro, às vezes é só um alerta, então talvez for uma conexão com o banco que foi perdido,
[03:04 - 03:07] mas depois ele recuperou, ele vai lá e registra.
[03:07 - 03:13] Às vezes, pessoal, é um lead que ia rodar uma campanha, você apagou o lead, ele tava rodando a campanha naquela hora,
[03:13 - 03:20] e falou, opa, não achei aqui o registro do banco de dados, ele vai lá e registra, então nem sempre é algo que você tem que se preocupar,
[03:20 - 03:27] mas eu recomendo que você crie uma rotina de vir aqui, uma vez por semana que seja, e dá uma olhadinha no log do seu Mautic, né,
[03:27 - 03:33] dá uma olhadinha aqui no file folder permissions, porque o usuário é cheio de vir aqui e mexer aqui,
[03:33 - 03:39] e dá uma olhadinha nesse log também, mas pode ver, pessoal, que o Mautic tá prontinho e funcionando.

---

## 📄 Transcrição Integral Contínua

Pessoal, uma vez que você instalou o Mautic, você viu a tela de login, o primeiro login que você vai fazer aqui, você vai usar o usuário root que você criou, então é esse usuário que você colocou aqui no seu stack, então eu vou vir aqui, no meu caso aqui, o usuário chama Mautic, e a senha é essa senha aqui, então você vai vir aqui, vai copiar essa senha, mudar 123 admin, então é o usuário Mautic, e a senha é essa mudar 123 admin,
e você vai fazer aí o primeiro login no Mautic que vai cair aqui no dashboard dele, tá gente, então cair aqui no dashboard dele, tá tranquilo, tá tudo funcionando, tá gente, e aqui no dashboard dele, pessoal, vocês vão ver algumas coisas interessantes, por exemplo, aqui no finalzinho da tela, eu vou até sair da tela pra vocês verem aqui, aqui embaixo, mostra a versão, então essa imagem do Docker tá na 4.4.9, aqui em cima no sininho você vai ver que já tem a 4.4.12,
significa que esse Mautic precisa de um update, tá gente, eu segurei o update do Mautic pra poder gravar o curso, depois de eu gravar o curso eu vou lá atualizar a imagem do Docker pra vocês, tá, vai com a 4.12, pra já vir na versão mais recente, tá bom,
mas é importante entender que aqui nesse sininho vai aparecer, jamais atualizem o Mautic por aqui, tá gente, no Mautic 5, esse botão não vai existir mais, mas no Mautic 4, não atualizem o Mautic por aqui, tá, evita o máximo possível fazer isso, tá bom.
E aqui, pessoal, vocês vão poder acompanhar também uma talinha que é importante, que é essa daqui, ó, aqui na engrenagem, vocês vão vir aqui, ó, System Info, e vocês vão ter uma noção geral das configurações do Mautic, tá gente,
aqui tem muita informação útil pra vocês, descobrirem o IP, tudo certinho, informações do PHP, configurações do Mautic, pra quem é mais curioso, é legal isso daqui, tá, mas pra quem gosta de observar mais a ferramenta, né,
ainda aqui, pessoal, tem as recomendações, no caso do docker Mautic, não tem nenhuma recomendação, ele já vem prontinho pra vocês, tá,
aqui também é importante vocês verificarem a permissão, no caso do docker Mautic também vem, a não ser que vocês entrem aqui e mudem,
mas aqui tá mostrando que tá tudo certinho, tudo como ele espera, aqui, pessoal, tem informações do banco de dados,
então ele mostra, eu tô usando o MySQL 8.0.36, né, que é o nosso caso que é um Percona, né, ó,
tá mostrando que é um MySQL 8, o Mautic é totalmente compatível com o MySQL 8, e aqui, pessoal, tem o famoso log,
é aqui que vocês vão olhar se tem algum erro no seu Mautic, tá, só fica atento, pessoal, porque às vezes o seu log pode estar grande,
então ele vai demorar um pouquinho pra carregar aqui, tá bom, mas, Luiz, como que eu sei que tem algum erro, alguma coisinha,
você vai vir aqui na engrenagem, system info, e vai clicar aqui em log, pra ele poder exibir o log pra você.
Às vezes, pessoal, ele não escreve só erro, às vezes é só um alerta, então talvez for uma conexão com o banco que foi perdido,
mas depois ele recuperou, ele vai lá e registra.
Às vezes, pessoal, é um lead que ia rodar uma campanha, você apagou o lead, ele tava rodando a campanha naquela hora,
e falou, opa, não achei aqui o registro do banco de dados, ele vai lá e registra, então nem sempre é algo que você tem que se preocupar,
mas eu recomendo que você crie uma rotina de vir aqui, uma vez por semana que seja, e dá uma olhadinha no log do seu Mautic, né,
dá uma olhadinha aqui no file folder permissions, porque o usuário é cheio de vir aqui e mexer aqui,
e dá uma olhadinha nesse log também, mas pode ver, pessoal, que o Mautic tá prontinho e funcionando.
