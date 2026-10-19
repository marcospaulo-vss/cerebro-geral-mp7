---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "4. Acesso Via SSH da VPS com Termius"
tag: "#F034"
message_id: 36
tamanho_mb: 38.88
atualizado: 2026-10-19
---

# #F034 21. Configurando Acesso SSH de uma VPS

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `4. Acesso Via SSH da VPS com Termius`
- **Tamanho do Arquivo Original:** `38.88 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Agora que você já cadastrou suas senhas aqui dos seus servidores, a gente vai vir aqui na tela inicial do Terms e clicar aqui no botão New Host
[00:09 - 00:20] Eu vou clicar aqui em New Host, ele pede pessoal o IP ou o Hostname, então você vai vir aqui na Retner ou no DigitalOcean ou no seu provedor que você está utilizando por aí
[00:20 - 00:27] Você vai copiar esse IP e você vai colar esse IP aqui, então colei aqui o IP lá do meu servidor
[00:27 - 00:33] Ele tem aqui pessoal a opção de Label, então esse meu servidor aqui é o meu Manager 1
[00:33 - 00:37] Então eu vou chamar ele de Manager 01
[00:37 - 00:40] Retner
[00:40 - 00:46] Eu posso vir aqui pessoal e aplicar tags também
[00:46 - 00:51] Então eu posso criar uma tag chamada Retner para facilitar a minha documentação
[00:51 - 00:54] Ou eu posso colocar no Managers
[00:54 - 01:00] Então essas tags aqui vão ajudar bastante depois você a vir aqui e filtrar os seus servidores
[01:00 - 01:04] Então você pode vir aqui e chamar o Manager Curso Docker
[01:04 - 01:07] Por exemplo, eu posso criar uma tag também, Curso Docker
[01:07 - 01:11] A ideia da tag é você poder agrupar os seus servidores, tá bom?
[01:12 - 01:17] Aí pessoal, eu vou vir aqui embaixo e vai mostrar aqui a opção SSH on
[01:17 - 01:20] Então a porta que eu vou utilizar é a 22
[01:20 - 01:27] O meu computador aqui, esse meu Mac e o Windows que eu tenho aqui, eles já estão liberados no FIRO
[01:27 - 01:31] E aqui embaixo ele vai perguntar credenciais da onde?
[01:31 - 01:34] Eu vou clicar aqui pessoal, opa
[01:34 - 01:37] Eu vou clicar aqui em credenciais e eu vou escolher aquela que eu cadastrei, ó
[01:37 - 01:39] Senha Retner
[01:39 - 01:40] Eu só vou clicar nela
[01:40 - 01:44] Então eu vou utilizar essa senha agora
[01:44 - 01:47] Então em todos os servidores que eu usar o mesmo conjunto de usuários e senha
[01:47 - 01:49] Ele vai facilitar
[01:49 - 01:51] Eu não preciso cadastrar a senha toda hora aqui
[01:51 - 01:56] Eu cadastro a senha lá no KitN e eu uso essas senhas cadastradas do KitN aqui
[01:56 - 02:00] Feito isso pessoal, esse meu servidor está cadastrado
[02:00 - 02:03] Dois cliques nele e ele já vai abrir para mim lá na Retner
[02:03 - 02:07] Pode ver pessoal que ele vai pedir para mim o fingerprint igual aparece lá no terminal
[02:07 - 02:09] Eu vou pôr sim, adicionar e continuar
[02:09 - 02:17] E ele vai fazer para mim o acesso aqui do terminal do servidor
[02:17 - 02:18] Pessoal, muito legal
[02:18 - 02:23] Aqui em cima tem um botãozinho que você pode trocar aqui a cor do terminal se você quiser, tudo
[02:23 - 02:26] Você tem acesso aqui a snippets
[02:26 - 02:29] Então vai ficar bem mais prático para você poder trabalhar
[02:29 - 02:36] Esse aqui pessoal, é um dos melhores terminais que vocês podem utilizar aí no seu Mac ou no seu Windows
[02:36 - 02:39] Então aqui vai ficar disponível
[02:39 - 02:43] Até pegou lá que é um Debian, só dois cliques
[02:43 - 02:48] Eu estou conectado no meu SSH para facilitar muito a minha vida
[02:48 - 02:51] Pessoal, não é pouco não, para facilitar muito a minha vida
[02:51 - 02:54] Então, de novo pessoal, cadastre suas senhas
[02:54 - 02:55] Cadastre seus servidores
[02:55 - 02:58] Se possível, assina o Termios
[02:58 - 03:01] Porque é um serviço que vale muito a pena para o seu dia a dia
[03:01 - 03:03] Gerenciar suas máquinas
[03:03 - 03:05] Ele vai quebrar muito galho, tá pessoal?
[03:05 - 03:07] Então, super simples, super fácil
[03:07 - 03:10] De você poder vir aqui e gerenciar isso daí

---

## 📄 Transcrição Integral Contínua

Agora que você já cadastrou suas senhas aqui dos seus servidores, a gente vai vir aqui na tela inicial do Terms e clicar aqui no botão New Host
Eu vou clicar aqui em New Host, ele pede pessoal o IP ou o Hostname, então você vai vir aqui na Retner ou no DigitalOcean ou no seu provedor que você está utilizando por aí
Você vai copiar esse IP e você vai colar esse IP aqui, então colei aqui o IP lá do meu servidor
Ele tem aqui pessoal a opção de Label, então esse meu servidor aqui é o meu Manager 1
Então eu vou chamar ele de Manager 01
Retner
Eu posso vir aqui pessoal e aplicar tags também
Então eu posso criar uma tag chamada Retner para facilitar a minha documentação
Ou eu posso colocar no Managers
Então essas tags aqui vão ajudar bastante depois você a vir aqui e filtrar os seus servidores
Então você pode vir aqui e chamar o Manager Curso Docker
Por exemplo, eu posso criar uma tag também, Curso Docker
A ideia da tag é você poder agrupar os seus servidores, tá bom?
Aí pessoal, eu vou vir aqui embaixo e vai mostrar aqui a opção SSH on
Então a porta que eu vou utilizar é a 22
O meu computador aqui, esse meu Mac e o Windows que eu tenho aqui, eles já estão liberados no FIRO
E aqui embaixo ele vai perguntar credenciais da onde?
Eu vou clicar aqui pessoal, opa
Eu vou clicar aqui em credenciais e eu vou escolher aquela que eu cadastrei, ó
Senha Retner
Eu só vou clicar nela
Então eu vou utilizar essa senha agora
Então em todos os servidores que eu usar o mesmo conjunto de usuários e senha
Ele vai facilitar
Eu não preciso cadastrar a senha toda hora aqui
Eu cadastro a senha lá no KitN e eu uso essas senhas cadastradas do KitN aqui
Feito isso pessoal, esse meu servidor está cadastrado
Dois cliques nele e ele já vai abrir para mim lá na Retner
Pode ver pessoal que ele vai pedir para mim o fingerprint igual aparece lá no terminal
Eu vou pôr sim, adicionar e continuar
E ele vai fazer para mim o acesso aqui do terminal do servidor
Pessoal, muito legal
Aqui em cima tem um botãozinho que você pode trocar aqui a cor do terminal se você quiser, tudo
Você tem acesso aqui a snippets
Então vai ficar bem mais prático para você poder trabalhar
Esse aqui pessoal, é um dos melhores terminais que vocês podem utilizar aí no seu Mac ou no seu Windows
Então aqui vai ficar disponível
Até pegou lá que é um Debian, só dois cliques
Eu estou conectado no meu SSH para facilitar muito a minha vida
Pessoal, não é pouco não, para facilitar muito a minha vida
Então, de novo pessoal, cadastre suas senhas
Cadastre seus servidores
Se possível, assina o Termios
Porque é um serviço que vale muito a pena para o seu dia a dia
Gerenciar suas máquinas
Ele vai quebrar muito galho, tá pessoal?
Então, super simples, super fácil
De você poder vir aqui e gerenciar isso daí
