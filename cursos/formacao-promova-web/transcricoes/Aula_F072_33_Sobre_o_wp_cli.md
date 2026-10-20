---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "3. Wordpress"
tag: "#F072"
message_id: 74
tamanho_mb: 119.5
atualizado: 2026-10-19
---

# #F072 33. Sobre o wp-cli

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `3. Wordpress`
- **Tamanho do Arquivo Original:** `119.5 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:11] Pessoal, um outro componente que tem aqui nesse WordPress e que também não faz parte do stack padrão do WordPress, nem da imagem do Docker padrão também, é o WPCLI, esse cara aqui ó
[00:11 - 00:19] Então é assim pessoal, o WordPress ele tem vários mistérios que a gente tem que desvendar dele, vamos dizer assim
[00:19 - 00:24] Um desses pessoal é o seguinte, a mesma regra que eu falei pra vocês do Portainer
[00:24 - 00:31] Nem sempre eu vou ter em situações adversas a possibilidade de usar a interface gráfica de um sistema
[00:31 - 00:39] Então você não pode salvar o seu stack só no Portainer, porque pode ser que o Portainer não esteja disponível pra você
[00:39 - 00:41] E aí você perdeu o seu stack, né
[00:41 - 00:47] Então eu sempre tenho que ter uma cópia comigo ou a possibilidade de acessar as coisas por linha de comando
[00:47 - 00:51] E a interface gráfica ela sempre fica por último, vamos dizer assim
[00:51 - 00:55] O WordPress seguiu muito a risca essa regra aí
[00:55 - 01:04] Então tudo que você faz na interface do WordPress, instalar um plugin, atualizar um plugin, instalar um tema, criar um usuário, rodar um comando de manutenção
[01:04 - 01:08] Com o WPCLI você faz pela linha de comando
[01:08 - 01:12] Isso aí existe pessoal, pra você poder automatizar as coisas
[01:13 - 01:19] Inclusive essa imagem do Docker aqui, se você for olhar o entry point dela, futuramente eu gravo um vídeo falando dela pra vocês
[01:19 - 01:22] O entry point dela uso muito o da WPCLI
[01:22 - 01:26] Com o da WPCLI, nessa imagem do WordPress pessoal, só pra vocês terem uma ideia
[01:26 - 01:30] Eu faço download do WordPress por esse comando
[01:30 - 01:40] Eu instalo o WordPress por esse comando, eu instalo plugins por esse comando, eu instalo o tema por esse comando, atualizo o plugin, removo aquele dolezinho que vem junto
[01:40 - 01:42] Crio o usuário de mim pra vocês
[01:42 - 01:44] Tudo pelo da WPCLI
[01:44 - 01:51] Então é uma maneira que você tem de, pelo portainer por exemplo, acessar o console do seu WordPress e fazer o que você quiser ali
[01:51 - 01:56] Então ele abre a possibilidade de você criar automações no seu WordPress
[01:56 - 02:03] E também abre a possibilidade de você fazer algum tipo de manutenção sem acessar a interface do WordPress
[02:03 - 02:07] Seja porque você quer fazer por linha de comando e é mais rápido fazer por ali
[02:07 - 02:12] Vamos pensar assim, eu tiro do meu servidor web e executar uma operação pesada
[02:12 - 02:15] Ou seja porque você não consegue acessar mais a interface
[02:15 - 02:20] Foi pro Beleleu ali o seu WordPress, você não consegue abrir a interface dele
[02:20 - 02:23] Então eu vou ter que correr ali pra linha de comando
[02:23 - 02:27] Então aqui pessoal, você pode acessar o seu portainer
[02:27 - 02:30] Abrir aqui o container do seu WordPress
[02:30 - 02:33] Clique em console e põe aqui, ó, connect
[02:33 - 02:37] Você vai cair aqui no console do WordPress
[02:37 - 02:41] Se você digitar por exemplo, ó, wp-help
[02:41 - 02:47] Ele vai listar pra você todos os comandos disponíveis aqui no seu dap-clique
[02:47 - 02:50] Futuramente a gente vai ter um curso falando sobre ele, tá?
[02:51 - 02:51] Só sobre ele
[02:51 - 02:55] Mas por aqui pessoal, você pode fazer literalmente tudo
[02:55 - 02:56] Tudo
[02:56 - 02:59] Instalar plugin, tema, adicionar o usuário, remover o usuário
[02:59 - 03:01] Modificar a configuração
[03:01 - 03:03] Pode fazer o que você quiser por aqui
[03:03 - 03:05] Mexer no editor de blocos dele
[03:05 - 03:08] Importar post, exportar itens
[03:08 - 03:10] Ele é completo, ele é feito pessoal
[03:10 - 03:12] Pela própria equipe do WordPress, tá?
[03:12 - 03:14] Então não é um componente da comunidade
[03:14 - 03:18] Ele é parte integrante do WordPress, tá?
[03:18 - 03:19] Assim como o Action Scheduler
[03:19 - 03:24] É bem desconhecido, mas ele também é da Automatik
[03:24 - 03:26] Esse cara aqui também, tá?
[03:26 - 03:28] Então aqui pessoal, pra você ter uma noção, ó
[03:28 - 03:32] Aqui no site wp, no developerwordpress.org
[03:32 - 03:34] Se você for em barra cli, pra você ver, né?
[03:34 - 03:37] Ele faz parte mesmo do WordPress
[03:37 - 03:40] Você vai ter aqui uma lista de todos os comandos disponíveis
[03:40 - 03:44] Pra você poder configurar o seu WordPress, tá?
[03:44 - 03:45] Tudo aqui pessoal
[03:45 - 03:47] Vamos pegar um exemplo aqui do plugin, por exemplo
[03:47 - 03:48] Deixa eu pegar aqui um wp-plugin
[03:48 - 03:50] Ah, cadê ele aqui?
[03:51 - 03:51] Wp
[03:51 - 03:54] Ué, cadê aqui, ó
[03:54 - 03:54] Plugin
[03:54 - 03:57] Aqui você vai ter, ó
[03:57 - 04:00] wp-plugin-activate-hello
[04:00 - 04:02] O que vai fazer?
[04:02 - 04:03] Ele vai baixar esse plugin
[04:03 - 04:05] E vai ativar ele
[04:05 - 04:07] Quer dizer, no caso do activate, você vai ativar
[04:07 - 04:09] Se eu não tiver o plugin, ó
[04:09 - 04:10] Então eu posso vir aqui, por exemplo
[04:10 - 04:13] Wp-plugin-install-bbpress
[04:13 - 04:16] Então ele vai baixar esse plugin no meu WordPress
[04:16 - 04:19] E já vai, se eu passar aqui o traço-traço-activate
[04:19 - 04:21] Ele já baixa e instala
[04:21 - 04:22] O plugin no meu WordPress
[04:22 - 04:24] Então assim pessoal
[04:24 - 04:26] Você consegue criar automações
[04:26 - 04:27] Pra simplificar o trabalho de vocês
[04:27 - 04:31] Então pelo dap-clive você já instala o WordPress
[04:31 - 04:33] Já instala no plugin também
[04:33 - 04:36] Então é uma facilidade enorme que vocês têm
[04:36 - 04:37] De fazer uma manipulação dele
[04:37 - 04:39] Então às vezes pessoal
[04:39 - 04:41] Eu não vou ter como vir aqui no painel
[04:41 - 04:41] Aqui, ó
[04:41 - 04:42] Clicar em plugins
[04:42 - 04:44] E desativar um componente específico
[04:44 - 04:46] Tá travado, tá fora do ar
[04:46 - 04:47] Mas eu vou vir no console dele
[04:47 - 04:49] Eu vou vir aqui
[04:49 - 04:50] E eu vou digitar um comandinho aqui
[04:50 - 04:53] Wp-plugin-deactivate
[04:53 - 04:54] Ele vai lá e
[04:54 - 04:56] Deactivate
[04:56 - 04:57] Ele vai aqui e desativa um plugin
[04:57 - 04:58] Problemático pra mim
[04:58 - 05:00] Ou eu venho aqui, ó
[05:00 - 05:03] Wp-plugin-auto-updates
[05:03 - 05:05] Todos os plugins que você marcou lá
[05:05 - 05:07] Que você quer atualizar
[05:07 - 05:08] Ele atualiza todos ali pra você
[05:08 - 05:09] Plugin-delete
[05:09 - 05:10] Plugin-get
[05:10 - 05:11] Plugin-install
[05:11 - 05:13] Verificar se um plugin tá ativo
[05:13 - 05:15] Verificar se um plugin tá instalado
[05:15 - 05:15] Tudo isso pessoal
[05:15 - 05:16] Por linha de comando
[05:16 - 05:19] Então você tem muito mais possibilidades
[05:19 - 05:21] De poder gerenciar
[05:21 - 05:22] E administrar o seu WordPress
[05:22 - 05:25] Então também está incluso aqui
[05:25 - 05:27] Nessa imagem do Docker
[05:27 - 05:28] Então ele não é um componente
[05:28 - 05:29] Que fica no seu WordPress
[05:29 - 05:29] Ele é um componente
[05:29 - 05:31] Que fica lá no sistema operacional, né
[05:31 - 05:31] Lá no Linux
[05:31 - 05:33] Então no caso do container
[05:33 - 05:33] Aqui, ó
[05:33 - 05:34] Ele tá instaladinho
[05:34 - 05:35] Bonitinho pra você
[05:35 - 05:36] Com permissão
[05:36 - 05:37] Com tudo
[05:37 - 05:38] Dentro do seu
[05:38 - 05:39] Dockerpress aqui, tá
[05:39 - 05:40] Então vai ficar muito mais fácil
[05:40 - 05:42] Pra você poder vir aqui
[05:42 - 05:43] E gerenciar as suas instalações
[05:43 - 05:46] Espero que você não precise utilizar ele
[05:46 - 05:47] Mas caso precise utilizar ele
[05:47 - 05:49] Ele tá disponível aqui pra vocês

---

## 📄 Transcrição Integral Contínua

Pessoal, um outro componente que tem aqui nesse WordPress e que também não faz parte do stack padrão do WordPress, nem da imagem do Docker padrão também, é o WPCLI, esse cara aqui ó
Então é assim pessoal, o WordPress ele tem vários mistérios que a gente tem que desvendar dele, vamos dizer assim
Um desses pessoal é o seguinte, a mesma regra que eu falei pra vocês do Portainer
Nem sempre eu vou ter em situações adversas a possibilidade de usar a interface gráfica de um sistema
Então você não pode salvar o seu stack só no Portainer, porque pode ser que o Portainer não esteja disponível pra você
E aí você perdeu o seu stack, né
Então eu sempre tenho que ter uma cópia comigo ou a possibilidade de acessar as coisas por linha de comando
E a interface gráfica ela sempre fica por último, vamos dizer assim
O WordPress seguiu muito a risca essa regra aí
Então tudo que você faz na interface do WordPress, instalar um plugin, atualizar um plugin, instalar um tema, criar um usuário, rodar um comando de manutenção
Com o WPCLI você faz pela linha de comando
Isso aí existe pessoal, pra você poder automatizar as coisas
Inclusive essa imagem do Docker aqui, se você for olhar o entry point dela, futuramente eu gravo um vídeo falando dela pra vocês
O entry point dela uso muito o da WPCLI
Com o da WPCLI, nessa imagem do WordPress pessoal, só pra vocês terem uma ideia
Eu faço download do WordPress por esse comando
Eu instalo o WordPress por esse comando, eu instalo plugins por esse comando, eu instalo o tema por esse comando, atualizo o plugin, removo aquele dolezinho que vem junto
Crio o usuário de mim pra vocês
Tudo pelo da WPCLI
Então é uma maneira que você tem de, pelo portainer por exemplo, acessar o console do seu WordPress e fazer o que você quiser ali
Então ele abre a possibilidade de você criar automações no seu WordPress
E também abre a possibilidade de você fazer algum tipo de manutenção sem acessar a interface do WordPress
Seja porque você quer fazer por linha de comando e é mais rápido fazer por ali
Vamos pensar assim, eu tiro do meu servidor web e executar uma operação pesada
Ou seja porque você não consegue acessar mais a interface
Foi pro Beleleu ali o seu WordPress, você não consegue abrir a interface dele
Então eu vou ter que correr ali pra linha de comando
Então aqui pessoal, você pode acessar o seu portainer
Abrir aqui o container do seu WordPress
Clique em console e põe aqui, ó, connect
Você vai cair aqui no console do WordPress
Se você digitar por exemplo, ó, wp-help
Ele vai listar pra você todos os comandos disponíveis aqui no seu dap-clique
Futuramente a gente vai ter um curso falando sobre ele, tá?
Só sobre ele
Mas por aqui pessoal, você pode fazer literalmente tudo
Tudo
Instalar plugin, tema, adicionar o usuário, remover o usuário
Modificar a configuração
Pode fazer o que você quiser por aqui
Mexer no editor de blocos dele
Importar post, exportar itens
Ele é completo, ele é feito pessoal
Pela própria equipe do WordPress, tá?
Então não é um componente da comunidade
Ele é parte integrante do WordPress, tá?
Assim como o Action Scheduler
É bem desconhecido, mas ele também é da Automatik
Esse cara aqui também, tá?
Então aqui pessoal, pra você ter uma noção, ó
Aqui no site wp, no developerwordpress.org
Se você for em barra cli, pra você ver, né?
Ele faz parte mesmo do WordPress
Você vai ter aqui uma lista de todos os comandos disponíveis
Pra você poder configurar o seu WordPress, tá?
Tudo aqui pessoal
Vamos pegar um exemplo aqui do plugin, por exemplo
Deixa eu pegar aqui um wp-plugin
Ah, cadê ele aqui?
Wp
Ué, cadê aqui, ó
Plugin
Aqui você vai ter, ó
wp-plugin-activate-hello
O que vai fazer?
Ele vai baixar esse plugin
E vai ativar ele
Quer dizer, no caso do activate, você vai ativar
Se eu não tiver o plugin, ó
Então eu posso vir aqui, por exemplo
Wp-plugin-install-bbpress
Então ele vai baixar esse plugin no meu WordPress
E já vai, se eu passar aqui o traço-traço-activate
Ele já baixa e instala
O plugin no meu WordPress
Então assim pessoal
Você consegue criar automações
Pra simplificar o trabalho de vocês
Então pelo dap-clive você já instala o WordPress
Já instala no plugin também
Então é uma facilidade enorme que vocês têm
De fazer uma manipulação dele
Então às vezes pessoal
Eu não vou ter como vir aqui no painel
Aqui, ó
Clicar em plugins
E desativar um componente específico
Tá travado, tá fora do ar
Mas eu vou vir no console dele
Eu vou vir aqui
E eu vou digitar um comandinho aqui
Wp-plugin-deactivate
Ele vai lá e
Deactivate
Ele vai aqui e desativa um plugin
Problemático pra mim
Ou eu venho aqui, ó
Wp-plugin-auto-updates
Todos os plugins que você marcou lá
Que você quer atualizar
Ele atualiza todos ali pra você
Plugin-delete
Plugin-get
Plugin-install
Verificar se um plugin tá ativo
Verificar se um plugin tá instalado
Tudo isso pessoal
Por linha de comando
Então você tem muito mais possibilidades
De poder gerenciar
E administrar o seu WordPress
Então também está incluso aqui
Nessa imagem do Docker
Então ele não é um componente
Que fica no seu WordPress
Ele é um componente
Que fica lá no sistema operacional, né
Lá no Linux
Então no caso do container
Aqui, ó
Ele tá instaladinho
Bonitinho pra você
Com permissão
Com tudo
Dentro do seu
Dockerpress aqui, tá
Então vai ficar muito mais fácil
Pra você poder vir aqui
E gerenciar as suas instalações
Espero que você não precise utilizar ele
Mas caso precise utilizar ele
Ele tá disponível aqui pra vocês
