---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "1. Hetzner"
tag: "#F008"
message_id: 10
tamanho_mb: 46.01
atualizado: 2026-10-19
---

# #F008 08. Restaurando um Backup na Hetzner

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `1. Hetzner`
- **Tamanho do Arquivo Original:** `46.01 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:17] Pessoal, uma vez que eu tenho aqui um backup criado, você vai ter algumas opções a se fazer com esse backup, aqui nesses três pontinhos, eu vou sair aqui da tela para vocês verem, então eu posso vir aqui e adicionar um label no backup, o que é esse label pessoal?
[00:17 - 00:29] Você vir aqui, um valor de par, então você pode vir aqui e aplicar uma marcação, uma espécie de tag no seu backup, não vejo motivo para você utilizar isso daqui, tá bom?
[00:30 - 00:39] Deixa eu pôr minha câmera para cá, aqui pessoal, eu posso apertar aqui a opção Rebuild, esse Rebuild pessoal, ele vai fazer o que?
[00:39 - 01:04] Ele vai pegar essa minha VPS, essa minha VPS atual que é o meu Manager 1 e vai restaurar o backup nela, então quando você apertar aqui ele vai perguntar, tudo que tiver nessa VPS vai ser perdido para que eu possa restaurar para você aqui, você vai receber um e-mail da Hetzner com a senha, uma nova senha para a sua VPS, tá?
[01:04 - 01:12] Então quando você cria uma máquina na Hetzner, automaticamente você recebe uma senha da sua máquina, tá?
[01:12 - 01:15] A gente já viu aqui essa questão da senha da máquina, tá?
[01:15 - 01:17] Então é importante ter isso aí em mente, tá pessoal?
[01:17 - 01:23] Você vai restaurar um backup, ele vai criar uma nova senha e você vai receber essa senha.
[01:23 - 01:32] Ou você pode criar um novo servidor, então eu posso pegar esse meu backup e criar uma máquina nova, totalmente nova,
[01:32 - 01:34] para rodar esse meu backup.
[01:34 - 01:40] Isso aqui é útil pessoal, de você criar um novo servidor, quando você quer realmente fazer algum tipo de teste.
[01:41 - 01:44] Então tem cenário, tem aplicabilidade para isso, tá?
[01:44 - 01:45] Você criar um novo servidor.
[01:46 - 01:50] Mas na grande maioria das vezes pessoal, você vai restaurar na mesma máquina, tá bom?
[01:51 - 01:54] E por fim aqui pessoal, você pode criar um snapshot, né?
[01:54 - 01:58] Que é o nosso próximo tema aqui, então não vou explicar o snapshot para vocês agora,
[01:58 - 02:01] mas você pode converter um backup para snapshot.
[02:02 - 02:06] Então pessoal, é um processo muito simples para você negligenciar ele.
[02:06 - 02:08] Tá? Então deixa aqui o backup.
[02:08 - 02:10] Luiz, deu pau na minha máquina, tudo.
[02:10 - 02:13] Vem aqui ó, e aperta o botão rebuild.
[02:13 - 02:17] Ele vai pegar esse backup que você escolheu e vai restaurar ele na sua máquina.
[02:18 - 02:21] Vai gerar uma nova senha para você, você vai receber uma nova senha da sua máquina
[02:21 - 02:25] e você vai ter a sua aplicação rodando igualzinho estava na hora que fez o backup.
[02:26 - 02:29] Pessoal, isso aqui é o BAB, isso aqui é o básico, é o fundamental.
[02:29 - 02:31] Isso aqui é o nível zero de gerenciamento de VPS.
[02:32 - 02:33] Tem que ter backup.
[02:34 - 02:36] Você não tem noção da dor que é...
[02:36 - 02:40] Não falo nem pessoal para vocês, é para o cliente de vocês.
[02:40 - 02:43] O cliente de vocês confiou em vocês para configurar a máquina para ele.
[02:43 - 02:48] Vocês não habilitaram o backup para fazer uma economia ali de centavos.
[02:49 - 02:50] E aí perdeu tudo.
[02:51 - 02:52] Perdeu tudo pessoal.
[02:52 - 02:59] Imagina você perder o NETN, seus workflows, seus dados, o chat útil, as conversas, os bots do Typebot, os leads do Maltz.
[02:59 - 03:05] Imagina você perder tudo isso pessoal, porque você não quis gastar ali um euro e pouquinho para poder habilitar o backup.
[03:05 - 03:06] Então não tem desculpa pessoal.
[03:06 - 03:09] Vocês viram aqui que é super fácil habilitar esse recurso.
[03:10 - 03:12] Super fácil criar um backup manual.
[03:12 - 03:17] Lembrando sempre que eles vão rodar automaticamente para você esse backup.
[03:17 - 03:18] Você não precisa fazer nada com o backup.
[03:18 - 03:24] E se você quiser restaurar, um clique de botão que você dá, você restaura esse backup aqui.
[03:24 - 03:26] Então não tem desculpa para não utilizar.

---

## 📄 Transcrição Integral Contínua

Pessoal, uma vez que eu tenho aqui um backup criado, você vai ter algumas opções a se fazer com esse backup, aqui nesses três pontinhos, eu vou sair aqui da tela para vocês verem, então eu posso vir aqui e adicionar um label no backup, o que é esse label pessoal?
Você vir aqui, um valor de par, então você pode vir aqui e aplicar uma marcação, uma espécie de tag no seu backup, não vejo motivo para você utilizar isso daqui, tá bom?
Deixa eu pôr minha câmera para cá, aqui pessoal, eu posso apertar aqui a opção Rebuild, esse Rebuild pessoal, ele vai fazer o que?
Ele vai pegar essa minha VPS, essa minha VPS atual que é o meu Manager 1 e vai restaurar o backup nela, então quando você apertar aqui ele vai perguntar, tudo que tiver nessa VPS vai ser perdido para que eu possa restaurar para você aqui, você vai receber um e-mail da Hetzner com a senha, uma nova senha para a sua VPS, tá?
Então quando você cria uma máquina na Hetzner, automaticamente você recebe uma senha da sua máquina, tá?
A gente já viu aqui essa questão da senha da máquina, tá?
Então é importante ter isso aí em mente, tá pessoal?
Você vai restaurar um backup, ele vai criar uma nova senha e você vai receber essa senha.
Ou você pode criar um novo servidor, então eu posso pegar esse meu backup e criar uma máquina nova, totalmente nova,
para rodar esse meu backup.
Isso aqui é útil pessoal, de você criar um novo servidor, quando você quer realmente fazer algum tipo de teste.
Então tem cenário, tem aplicabilidade para isso, tá?
Você criar um novo servidor.
Mas na grande maioria das vezes pessoal, você vai restaurar na mesma máquina, tá bom?
E por fim aqui pessoal, você pode criar um snapshot, né?
Que é o nosso próximo tema aqui, então não vou explicar o snapshot para vocês agora,
mas você pode converter um backup para snapshot.
Então pessoal, é um processo muito simples para você negligenciar ele.
Tá? Então deixa aqui o backup.
Luiz, deu pau na minha máquina, tudo.
Vem aqui ó, e aperta o botão rebuild.
Ele vai pegar esse backup que você escolheu e vai restaurar ele na sua máquina.
Vai gerar uma nova senha para você, você vai receber uma nova senha da sua máquina
e você vai ter a sua aplicação rodando igualzinho estava na hora que fez o backup.
Pessoal, isso aqui é o BAB, isso aqui é o básico, é o fundamental.
Isso aqui é o nível zero de gerenciamento de VPS.
Tem que ter backup.
Você não tem noção da dor que é...
Não falo nem pessoal para vocês, é para o cliente de vocês.
O cliente de vocês confiou em vocês para configurar a máquina para ele.
Vocês não habilitaram o backup para fazer uma economia ali de centavos.
E aí perdeu tudo.
Perdeu tudo pessoal.
Imagina você perder o NETN, seus workflows, seus dados, o chat útil, as conversas, os bots do Typebot, os leads do Maltz.
Imagina você perder tudo isso pessoal, porque você não quis gastar ali um euro e pouquinho para poder habilitar o backup.
Então não tem desculpa pessoal.
Vocês viram aqui que é super fácil habilitar esse recurso.
Super fácil criar um backup manual.
Lembrando sempre que eles vão rodar automaticamente para você esse backup.
Você não precisa fazer nada com o backup.
E se você quiser restaurar, um clique de botão que você dá, você restaura esse backup aqui.
Então não tem desculpa para não utilizar.
