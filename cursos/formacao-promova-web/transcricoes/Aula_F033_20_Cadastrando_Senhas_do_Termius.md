---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "4. Acesso Via SSH da VPS com Termius"
tag: "#F033"
message_id: 35
tamanho_mb: 45.92
atualizado: 2026-10-19
---

# #F033 20. Cadastrando Senhas do Termius

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `4. Acesso Via SSH da VPS com Termius`
- **Tamanho do Arquivo Original:** `45.92 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Pessoal, nesse momento do curso, eu vou fazer com vocês aqui, para a gente poder desconectar ao SSH dos servidores, usando aqui o Termius, através da senha da VPS, porque a gente está aqui no nosso nível 1 do DevOps, no nível 2, eu vou mostrar pareamento de chave, toda uma gestão de chave que o Termius faz na versão avançada, mas nesse caso aqui, como eu estou local, como eu estou na versão gratuita, faz todo sentido eu utilizar a senha mesmo, tá?
[00:30 - 00:58] E aqui no Termius, pessoal, você vai vir aqui nessa engrenagem, aqui na barra lateral, você vai ter aqui, ó, Keychain, então aqui no Keychain, você vai conseguir cadastrar as suas chaves, no nosso caso aqui, pessoal, nesse momento do curso, eu vou criar uma chave normal, uma identidade, tá? Então você vai vir aqui em cima, ó, tem lá o menuzinho Key, você vai clicar aqui, vai colocar aqui, ó, Nova Identidade, então aqui, pessoal, eu vou dar um nome para essa minha identidade,
[00:58 - 01:06] Então, por exemplo, ó, eu vou chamar de senha Manager Hetzner
[01:06 - 01:18] Eu vou vir aqui, eu vou colocar root, que é o nome do meu usuário, eu vou clicar nesse mais, pessoal, e eu vou escolher a opção password
[01:18 - 01:22] E eu vou vir aqui, e eu vou digitar a minha senha
[01:22 - 01:30] Lá do meu servidor, do meu manager da Hetzner
[01:30 - 01:35] Vou fazer a mesma coisa aqui, pessoal, para qualquer outro sistema, qualquer outra senha que você tenha
[01:35 - 01:40] Aqui para fins didáticos no curso, eu usei a mesma senha em todos, tá?
[01:41 - 01:45] Então eu vou usar a mesma senha aqui, mas aconselho que você crie uma senha
[01:45 - 01:49] Diferente para cada servidor, até para a sua segurança mesmo, tá?
[01:49 - 01:53] Então, só para fazer esse exemplo aqui, eu vou usar dessa maneira
[01:53 - 01:58] Então você pode vir aqui, ou você pode nomear como, por exemplo, senha Hetzner
[01:58 - 02:02] Então todos os servidores que você criar na Hetzner, você vai utilizar a mesma senha
[02:02 - 02:03] Não recomendo que você faça isso, é claro, né?
[02:03 - 02:05] Mas só para dar um exemplo
[02:05 - 02:11] Então, você vai vir aqui em Identities e você vai cadastrar todas as suas senhas dos seus servidores
[02:11 - 02:12] Tá bom, pessoal?
[02:12 - 02:14] Então, isso aqui, pessoal, é muito importante fazer
[02:14 - 02:18] Luiz, eu já sei lidar com SSH
[02:18 - 02:23] Você pode vir aqui e cadastrar também as suas chaves, caso você saiba lidar com isso
[02:23 - 02:26] Mas por enquanto, pessoal, é fora do escopo do nosso curso aqui
[02:26 - 02:31] Aqui no nível 1, a ideia é facilitar para que rapidamente você consiga colocar o seu servidor no ar
[02:31 - 02:34] Nosso objetivo aqui, pessoal, é documentar a sua senha
[02:34 - 02:42] Então, agora, aqui no seu Termios, você já vai ter a sua senha salva aqui no Termios
[02:42 - 02:43] Tá no seu queixinho
[02:43 - 02:47] Pessoal, de novo, eu recomendo muito que vocês assinem o Termios
[02:47 - 02:49] Para que ele possa fazer essa sincronia com a nuvem
[02:49 - 02:52] Então você vai ter esse backup das suas senhas
[02:52 - 02:58] Você vai ter essa facilidade de acessar as suas senhas dos servidores que você gerencia
[02:58 - 03:00] Então, isso aqui, pessoal, é muito importante
[03:00 - 03:03] É muito prático utilizar assim
[03:03 - 03:06] E vai ficar muito mais fácil para você poder gerenciar isso daí
[03:06 - 03:11] Então, eu particularmente recomendo muito que vocês façam a assinatura do Termios, tá?
[03:11 - 03:14] Porque aí eu tenho a certeza que essa senha que eu adastrei aqui
[03:14 - 03:15] Ela não está só aqui na minha máquina
[03:15 - 03:17] Ela está sincronizada na minha conta
[03:17 - 03:19] Se eu for matar a minha máquina
[03:19 - 03:21] Se eu perder meu celular
[03:21 - 03:22] Se queimar meu Mac
[03:22 - 03:23] Eu consigo vir aqui, pessoal
[03:23 - 03:24] Eu vou colocar a minha senha
[03:24 - 03:26] Ele vai voltar esse backup para mim
[03:26 - 03:27] Ele vai sincronizar de novo
[03:27 - 03:28] E está todinho ali
[03:28 - 03:30] Os meus servidores, as minhas senhas
[03:30 - 03:31] Eu não vou perder nada
[03:31 - 03:32] Eu não posso perder nada
[03:32 - 03:35] Eu não posso ficar de fora disso daqui, tá, pessoal?
[03:35 - 03:36] Então, é um recurso interessante
[03:36 - 03:38] É só você acessar aqui, Keychain
[03:38 - 03:39] Você vai vir aqui, ó
[03:39 - 03:40] Vai criar uma identidade
[03:40 - 03:43] E vai cadastrar todas as suas senhas
[03:43 - 03:45] Tchau, tchau.

---

## 📄 Transcrição Integral Contínua

Pessoal, nesse momento do curso, eu vou fazer com vocês aqui, para a gente poder desconectar ao SSH dos servidores, usando aqui o Termius, através da senha da VPS, porque a gente está aqui no nosso nível 1 do DevOps, no nível 2, eu vou mostrar pareamento de chave, toda uma gestão de chave que o Termius faz na versão avançada, mas nesse caso aqui, como eu estou local, como eu estou na versão gratuita, faz todo sentido eu utilizar a senha mesmo, tá?
E aqui no Termius, pessoal, você vai vir aqui nessa engrenagem, aqui na barra lateral, você vai ter aqui, ó, Keychain, então aqui no Keychain, você vai conseguir cadastrar as suas chaves, no nosso caso aqui, pessoal, nesse momento do curso, eu vou criar uma chave normal, uma identidade, tá? Então você vai vir aqui em cima, ó, tem lá o menuzinho Key, você vai clicar aqui, vai colocar aqui, ó, Nova Identidade, então aqui, pessoal, eu vou dar um nome para essa minha identidade,
Então, por exemplo, ó, eu vou chamar de senha Manager Hetzner
Eu vou vir aqui, eu vou colocar root, que é o nome do meu usuário, eu vou clicar nesse mais, pessoal, e eu vou escolher a opção password
E eu vou vir aqui, e eu vou digitar a minha senha
Lá do meu servidor, do meu manager da Hetzner
Vou fazer a mesma coisa aqui, pessoal, para qualquer outro sistema, qualquer outra senha que você tenha
Aqui para fins didáticos no curso, eu usei a mesma senha em todos, tá?
Então eu vou usar a mesma senha aqui, mas aconselho que você crie uma senha
Diferente para cada servidor, até para a sua segurança mesmo, tá?
Então, só para fazer esse exemplo aqui, eu vou usar dessa maneira
Então você pode vir aqui, ou você pode nomear como, por exemplo, senha Hetzner
Então todos os servidores que você criar na Hetzner, você vai utilizar a mesma senha
Não recomendo que você faça isso, é claro, né?
Mas só para dar um exemplo
Então, você vai vir aqui em Identities e você vai cadastrar todas as suas senhas dos seus servidores
Tá bom, pessoal?
Então, isso aqui, pessoal, é muito importante fazer
Luiz, eu já sei lidar com SSH
Você pode vir aqui e cadastrar também as suas chaves, caso você saiba lidar com isso
Mas por enquanto, pessoal, é fora do escopo do nosso curso aqui
Aqui no nível 1, a ideia é facilitar para que rapidamente você consiga colocar o seu servidor no ar
Nosso objetivo aqui, pessoal, é documentar a sua senha
Então, agora, aqui no seu Termios, você já vai ter a sua senha salva aqui no Termios
Tá no seu queixinho
Pessoal, de novo, eu recomendo muito que vocês assinem o Termios
Para que ele possa fazer essa sincronia com a nuvem
Então você vai ter esse backup das suas senhas
Você vai ter essa facilidade de acessar as suas senhas dos servidores que você gerencia
Então, isso aqui, pessoal, é muito importante
É muito prático utilizar assim
E vai ficar muito mais fácil para você poder gerenciar isso daí
Então, eu particularmente recomendo muito que vocês façam a assinatura do Termios, tá?
Porque aí eu tenho a certeza que essa senha que eu adastrei aqui
Ela não está só aqui na minha máquina
Ela está sincronizada na minha conta
Se eu for matar a minha máquina
Se eu perder meu celular
Se queimar meu Mac
Eu consigo vir aqui, pessoal
Eu vou colocar a minha senha
Ele vai voltar esse backup para mim
Ele vai sincronizar de novo
E está todinho ali
Os meus servidores, as minhas senhas
Eu não vou perder nada
Eu não posso perder nada
Eu não posso ficar de fora disso daqui, tá, pessoal?
Então, é um recurso interessante
É só você acessar aqui, Keychain
Você vai vir aqui, ó
Vai criar uma identidade
E vai cadastrar todas as suas senhas
Tchau, tchau.
