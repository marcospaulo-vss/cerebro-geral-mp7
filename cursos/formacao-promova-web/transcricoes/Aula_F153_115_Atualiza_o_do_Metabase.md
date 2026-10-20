---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "11. Metabase"
tag: "#F153"
message_id: 155
tamanho_mb: 32.35
atualizado: 2026-10-19
---

# #F153 115. Atualização do Metabase

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `11. Metabase`
- **Tamanho do Arquivo Original:** `32.35 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:11] Pessoal, em algum momento vocês vão querer atualizar o seu Metabase. Então aqui no caso, se eu olhar aqui nos releases dele, já vai ter até uma versãozinha nova pra mim ali, né?
[00:11 - 00:26] Você viu, eu montei o curso ontem, de ontem pra hoje já saiu a versão dele. Então tem a 21.3, eu estou na 21.2, ótimo. Vou abrir aqui, vou alterar, então no seu stack da sua máquina você faz essa alteração, eu vou copiar.
[00:26 - 00:37] De novo, pessoal, nem sempre vocês vão mudar a versão. Você pode mudar alguma configuração do banco de dados, você pode mudar CPU e memória, você pode mudar o endereço, independente do que você for mudar.
[00:37 - 00:51] Você vai mudar na sua máquina, vai copiar esse stack. Vamos abrir aqui o nosso painel aqui, pra poder editar o stack. Eu vou vir aqui em stacks, eu vou procurar aqui o meu Metabase.
[00:52 - 01:00] Pessoal, fique esperto na hora de escolher o stack, porque o pessoal esses dias colocou o stack de um sistema dentro do outro, deu a maior bagunça aqui, tá?
[01:00 - 01:03] Eu vou apagar isso que está aqui e eu vou pôr isso no lugar.
[01:04 - 01:07] Então tá lá com a versão 21.3.
[01:07 - 01:13] Eu vou marcar a opção Prune Services, eu vou dar um Update Stack e eu vou apertar o botão Update.
[01:14 - 01:22] Vai acontecer o quê? Ele vai baixar aquela imagem, tá lá, preparem, vai baixar essa imagem nova e vai iniciar o container.
[01:23 - 01:29] E nessa fase de iniciar o container, ele vai fazer as atualizações, se necessário, no banco de dados.
[01:30 - 01:36] Então pode ser, pessoal, que um Update demore um pouquinho mais do que o normal, por causa dos Updates no banco, tá?
[01:36 - 01:39] É normal, aplicações são assim, tá bom?
[01:41 - 01:45] Então já derrubou a versão antiga, já rodou a versão nova, vamos olhar o log.
[01:47 - 01:50] Em algum momento que ele deve começar a falar de migration pra gente.
[01:51 - 01:54] Olha lá, começou a achar o banco, olha lá, rodou uma migration.
[01:56 - 01:58] Então teve uma migrationzinha pra rodar, deve ter sido rapidinho ali.
[01:59 - 02:04] Enquanto ele faz tudo isso aqui, pessoal, é só você aguardar ele terminar de fazer a atualização,
[02:04 - 02:09] já vai subir a aplicação e você já vai poder acessar a nova versão do Metabase.
[02:10 - 02:13] Só fica aquela dica, pessoal, de não ficar atualizando sempre não, tá?
[02:13 - 02:15] Uma vez por mês você pode vir aqui atualizar.
[02:15 - 02:18] A não ser que eles lancem realmente aquele recurso matador que você fala
[02:18 - 02:21] Luiz, se eu ficar sem isso aqui, cara, não vai rolar.
[02:22 - 02:25] Aí eu dou um desconto pra vocês, pessoal, mas geralmente não é assim.
[02:25 - 02:28] Então segura a onda pra não evitar problema ali.
[02:28 - 02:31] Pode ver aqui, ó, demorou 32 segundos pra subir.
[02:32 - 02:32] Zerado, hein?
[02:33 - 02:36] Imagina lá que você vai colocar informação que demora às vezes até um minuto pra poder subir o banco.
[02:36 - 02:39] Mas é assim, pessoal, ele é um sistema que ele é assim, não é defeito.
[02:40 - 02:43] É a maneira como ele funciona, é a maneira como ele foi projetado.
[02:44 - 02:46] Aqui eu posso vir aqui e apagar o lixinho, né?
[02:46 - 02:49] Já posso apagar a versão anterior, não vou mais utilizar ela.
[02:49 - 02:54] E tá tudo prontinho aqui, rodando e atualizado o meu Metabase.

---

## 📄 Transcrição Integral Contínua

Pessoal, em algum momento vocês vão querer atualizar o seu Metabase. Então aqui no caso, se eu olhar aqui nos releases dele, já vai ter até uma versãozinha nova pra mim ali, né?
Você viu, eu montei o curso ontem, de ontem pra hoje já saiu a versão dele. Então tem a 21.3, eu estou na 21.2, ótimo. Vou abrir aqui, vou alterar, então no seu stack da sua máquina você faz essa alteração, eu vou copiar.
De novo, pessoal, nem sempre vocês vão mudar a versão. Você pode mudar alguma configuração do banco de dados, você pode mudar CPU e memória, você pode mudar o endereço, independente do que você for mudar.
Você vai mudar na sua máquina, vai copiar esse stack. Vamos abrir aqui o nosso painel aqui, pra poder editar o stack. Eu vou vir aqui em stacks, eu vou procurar aqui o meu Metabase.
Pessoal, fique esperto na hora de escolher o stack, porque o pessoal esses dias colocou o stack de um sistema dentro do outro, deu a maior bagunça aqui, tá?
Eu vou apagar isso que está aqui e eu vou pôr isso no lugar.
Então tá lá com a versão 21.3.
Eu vou marcar a opção Prune Services, eu vou dar um Update Stack e eu vou apertar o botão Update.
Vai acontecer o quê? Ele vai baixar aquela imagem, tá lá, preparem, vai baixar essa imagem nova e vai iniciar o container.
E nessa fase de iniciar o container, ele vai fazer as atualizações, se necessário, no banco de dados.
Então pode ser, pessoal, que um Update demore um pouquinho mais do que o normal, por causa dos Updates no banco, tá?
É normal, aplicações são assim, tá bom?
Então já derrubou a versão antiga, já rodou a versão nova, vamos olhar o log.
Em algum momento que ele deve começar a falar de migration pra gente.
Olha lá, começou a achar o banco, olha lá, rodou uma migration.
Então teve uma migrationzinha pra rodar, deve ter sido rapidinho ali.
Enquanto ele faz tudo isso aqui, pessoal, é só você aguardar ele terminar de fazer a atualização,
já vai subir a aplicação e você já vai poder acessar a nova versão do Metabase.
Só fica aquela dica, pessoal, de não ficar atualizando sempre não, tá?
Uma vez por mês você pode vir aqui atualizar.
A não ser que eles lancem realmente aquele recurso matador que você fala
Luiz, se eu ficar sem isso aqui, cara, não vai rolar.
Aí eu dou um desconto pra vocês, pessoal, mas geralmente não é assim.
Então segura a onda pra não evitar problema ali.
Pode ver aqui, ó, demorou 32 segundos pra subir.
Zerado, hein?
Imagina lá que você vai colocar informação que demora às vezes até um minuto pra poder subir o banco.
Mas é assim, pessoal, ele é um sistema que ele é assim, não é defeito.
É a maneira como ele funciona, é a maneira como ele foi projetado.
Aqui eu posso vir aqui e apagar o lixinho, né?
Já posso apagar a versão anterior, não vou mais utilizar ela.
E tá tudo prontinho aqui, rodando e atualizado o meu Metabase.
