---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "1. Hetzner"
tag: "#F004"
message_id: 6
tamanho_mb: 44.82
atualizado: 2026-10-19
---

# #F004 04. Configurando a Senha da VPS na Hetzner

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `1. Hetzner`
- **Tamanho do Arquivo Original:** `44.82 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:10] Pessoal, assim que você criar o seu servidor na Hetzer, ela vai enviar para você um e-mail com o IP do servidor, o nome do servidor e a senha do servidor
[00:10 - 00:20] Essa senha pessoal, é uma senha temporária, você vai utilizar essa senha para você poder fazer o primeiro acesso ao SSH da sua VPS
[00:20 - 00:26] E aí você vai ser obrigado a alterar a sua senha para uma senha definitiva
[00:26 - 00:32] Então fica muito atento pessoal, se você criou a conta no e-mail do seu cliente, por exemplo
[00:32 - 00:36] Ele que vai receber esse e-mail e você pede para ele encaminhar esse e-mail para você
[00:36 - 00:40] Aí sim você vai conseguir fazer um login no terminal, tá bom?
[00:41 - 00:43] Então eu vou fazer para vocês verem aqui, está aqui o meu e-mail
[00:43 - 00:48] Então eu vim aqui, olha, ele me mostrou, meu manager 1 foi criado
[00:48 - 00:51] Você pode acessar o seu servidor com as credenciais abaixo
[00:51 - 00:55] Está aqui o IP dele, o usuário é root e aqui a senha temporária
[00:55 - 00:59] Então você vai abrir o terminal aí do seu Mac, do seu Windows
[00:59 - 01:01] Você vai utilizar aí algum sistema, né?
[01:01 - 01:06] Aqui no curso, no próximo módulo eu vou mostrar como é que você vai utilizar o Termios
[01:06 - 01:08] Para você poder gerenciar melhor o seu SSH
[01:08 - 01:13] Mas de início aqui pessoal, a gente vai copiar aqui esse IP
[01:13 - 01:16] O meu IP aqui da minha máquina, eu vou digitar o SSH
[01:16 - 01:19] O usuário que ele passou é root, arroba o IP
[01:19 - 01:26] Ele vai falar para mim que se eu quero adicionar essa máquina na minha lista de hosts confiáveis
[01:26 - 01:27] Eu vou digitar IES aqui
[01:27 - 01:29] Vai pedir a senha
[01:29 - 01:33] Eu vou copiar aqui a senha e eu vou colar a senha no terminal
[01:33 - 01:35] Apertei ENTER
[01:35 - 01:37] Olha lá pessoal, ele vai dar para você uma mensagem
[01:37 - 01:39] Vamos ler a mensagem
[01:39 - 01:46] Você está sendo requisitado para alterar a sua senha de administrador imediatamente
[01:46 - 01:49] Olha lá, então eu vou digitar a minha senha atual
[01:49 - 01:52] Então eu vou colar de novo aqui a minha senha atual
[01:52 - 01:53] Vou apertar ENTER
[01:53 - 01:57] E eu vou vir aqui e eu vou digitar a minha senha nova
[01:57 - 02:03] Então você vai digitar duas vezes a sua senha nova
[02:03 - 02:04] Por que duas vezes?
[02:04 - 02:07] Porque é para você não errar e para ter certeza que você colocou a senha certa
[02:07 - 02:10] Então se deu certinho agora aqui a mensagem
[02:10 - 02:12] Se ele não deu nenhuma mensagem de erro
[02:12 - 02:16] Significa que você está dentro da sua máquina
[02:16 - 02:17] Root arroba manager 1
[02:17 - 02:19] Então eu estou dentro da minha máquina
[02:19 - 02:22] A próxima vez que eu for acessar a minha VPS
[02:22 - 02:23] De novo aqui
[02:23 - 02:26] Eu já vou ter que colocar a senha que eu acabei de criar
[02:26 - 02:28] Essa senha que eu recebi por e-mail
[02:28 - 02:30] Ela não vai valer mais, tá bom?
[02:30 - 02:33] Então eu vou vir aqui, eu vou digitar a minha senha
[02:33 - 02:36] E eu vou ter acesso a minha VPS
[02:36 - 02:37] Tá pessoal?
[02:37 - 02:39] Então prestar bastante atenção nisso daqui
[02:39 - 02:41] Você vai receber esse e-mail com a senha temporária
[02:41 - 02:45] No primeiro login que você faz no SSH
[02:45 - 02:47] Você vai ter que mudar a sua senha temporária
[02:47 - 02:48] Para uma senha definitiva
[02:48 - 02:49] E pelo amor de Deus pessoal
[02:49 - 02:52] Anota em algum lugar essa senha definitiva
[02:52 - 02:55] Usa aí um 1Password
[02:55 - 02:56] Que é maravilhoso
[02:56 - 02:57] Eu uso aqui o 1Password
[02:57 - 02:59] Você tem vários outros sistemas
[02:59 - 03:01] Até mesmo ali no seu Evernote
[03:01 - 03:03] Lá no nosso curso de segundo cérebro
[03:03 - 03:04] Cria uma nota lá e coloca lá
[03:04 - 03:06] Senhas dos servidores
[03:06 - 03:08] Senha do servidor e tal
[03:08 - 03:10] Para você poder armazenar isso em algum lugar
[03:10 - 03:11] É claro que no Evernote
[03:11 - 03:13] Fica muito mais inseguro
[03:13 - 03:14] De você fazer isso
[03:14 - 03:16] O ideal seria você utilizar aí
[03:16 - 03:17] O 1Password
[03:17 - 03:18] Eu acho que é um sistema que
[03:18 - 03:19] Você que é produtivo
[03:19 - 03:21] Você que tem uma empresa
[03:21 - 03:23] Tá querendo montar o seu próprio negócio
[03:23 - 03:23] Pessoal
[03:23 - 03:25] Um gerenciador de senha
[03:25 - 03:26] É um sistema
[03:26 - 03:27] É um parceiro que você vai ter aí
[03:27 - 03:28] O 1Password
[03:28 - 03:30] Tem um preço maravilhoso
[03:30 - 03:31] Roda no iOS
[03:31 - 03:32] Roda bem no Android
[03:32 - 03:32] No Mac
[03:32 - 03:33] No Windows
[03:33 - 03:35] Então é um sistema super fácil
[03:35 - 03:36] De utilizar
[03:36 - 03:38] E vai evitar você
[03:38 - 03:40] De você poder perder a sua senha
[03:40 - 03:41] Você vai ficar bem guardadinho lá
[03:41 - 03:42] A sua senha

---

## 📄 Transcrição Integral Contínua

Pessoal, assim que você criar o seu servidor na Hetzer, ela vai enviar para você um e-mail com o IP do servidor, o nome do servidor e a senha do servidor
Essa senha pessoal, é uma senha temporária, você vai utilizar essa senha para você poder fazer o primeiro acesso ao SSH da sua VPS
E aí você vai ser obrigado a alterar a sua senha para uma senha definitiva
Então fica muito atento pessoal, se você criou a conta no e-mail do seu cliente, por exemplo
Ele que vai receber esse e-mail e você pede para ele encaminhar esse e-mail para você
Aí sim você vai conseguir fazer um login no terminal, tá bom?
Então eu vou fazer para vocês verem aqui, está aqui o meu e-mail
Então eu vim aqui, olha, ele me mostrou, meu manager 1 foi criado
Você pode acessar o seu servidor com as credenciais abaixo
Está aqui o IP dele, o usuário é root e aqui a senha temporária
Então você vai abrir o terminal aí do seu Mac, do seu Windows
Você vai utilizar aí algum sistema, né?
Aqui no curso, no próximo módulo eu vou mostrar como é que você vai utilizar o Termios
Para você poder gerenciar melhor o seu SSH
Mas de início aqui pessoal, a gente vai copiar aqui esse IP
O meu IP aqui da minha máquina, eu vou digitar o SSH
O usuário que ele passou é root, arroba o IP
Ele vai falar para mim que se eu quero adicionar essa máquina na minha lista de hosts confiáveis
Eu vou digitar IES aqui
Vai pedir a senha
Eu vou copiar aqui a senha e eu vou colar a senha no terminal
Apertei ENTER
Olha lá pessoal, ele vai dar para você uma mensagem
Vamos ler a mensagem
Você está sendo requisitado para alterar a sua senha de administrador imediatamente
Olha lá, então eu vou digitar a minha senha atual
Então eu vou colar de novo aqui a minha senha atual
Vou apertar ENTER
E eu vou vir aqui e eu vou digitar a minha senha nova
Então você vai digitar duas vezes a sua senha nova
Por que duas vezes?
Porque é para você não errar e para ter certeza que você colocou a senha certa
Então se deu certinho agora aqui a mensagem
Se ele não deu nenhuma mensagem de erro
Significa que você está dentro da sua máquina
Root arroba manager 1
Então eu estou dentro da minha máquina
A próxima vez que eu for acessar a minha VPS
De novo aqui
Eu já vou ter que colocar a senha que eu acabei de criar
Essa senha que eu recebi por e-mail
Ela não vai valer mais, tá bom?
Então eu vou vir aqui, eu vou digitar a minha senha
E eu vou ter acesso a minha VPS
Tá pessoal?
Então prestar bastante atenção nisso daqui
Você vai receber esse e-mail com a senha temporária
No primeiro login que você faz no SSH
Você vai ter que mudar a sua senha temporária
Para uma senha definitiva
E pelo amor de Deus pessoal
Anota em algum lugar essa senha definitiva
Usa aí um 1Password
Que é maravilhoso
Eu uso aqui o 1Password
Você tem vários outros sistemas
Até mesmo ali no seu Evernote
Lá no nosso curso de segundo cérebro
Cria uma nota lá e coloca lá
Senhas dos servidores
Senha do servidor e tal
Para você poder armazenar isso em algum lugar
É claro que no Evernote
Fica muito mais inseguro
De você fazer isso
O ideal seria você utilizar aí
O 1Password
Eu acho que é um sistema que
Você que é produtivo
Você que tem uma empresa
Tá querendo montar o seu próprio negócio
Pessoal
Um gerenciador de senha
É um sistema
É um parceiro que você vai ter aí
O 1Password
Tem um preço maravilhoso
Roda no iOS
Roda bem no Android
No Mac
No Windows
Então é um sistema super fácil
De utilizar
E vai evitar você
De você poder perder a sua senha
Você vai ficar bem guardadinho lá
A sua senha
