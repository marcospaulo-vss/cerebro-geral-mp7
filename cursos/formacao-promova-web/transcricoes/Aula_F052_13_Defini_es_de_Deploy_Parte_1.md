---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "1 Estrutura do Stack do Swarm"
tag: "#F052"
message_id: 54
tamanho_mb: 18.25
atualizado: 2026-10-19
---

# #F052 13. Definições de Deploy - Parte 1

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `1 Estrutura do Stack do Swarm`
- **Tamanho do Arquivo Original:** `18.25 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Pessoal, e até aqui no nosso curso, a gente viu então imagem, hostname, entrypoint, command, volume, environment, network, ports
[00:09 - 00:15] Tudo isso, pessoal, é relacionado ao container, a aplicação em si
[00:15 - 00:19] Mas tem um ponto aqui no nosso sistema que é o deploy
[00:19 - 00:24] Aqui, pessoal, são informações do serviço, não tem a ver com o container
[00:24 - 00:28] Então, já expliquei para vocês que a hierarquia é o seguinte
[00:28 - 00:32] O stack manda no serviço e o serviço manda no container
[00:32 - 00:34] Então, é uma hierarquia bem simples do Docker
[00:34 - 00:36] Stack, serviço e container
[00:36 - 00:39] Um container responde a um serviço
[00:39 - 00:41] Um serviço, ele responde a um stack
[00:41 - 00:46] Então, daqui para cima tem a ver com a aplicação
[00:46 - 00:47] Com o sistema, com o container
[00:47 - 00:50] Daqui para baixo tem a ver com o serviço
[00:50 - 00:52] Como que você quer rodar essa aplicação
[00:52 - 00:56] Em qual máquina, quantas réplicas, enfim
[00:56 - 00:58] Toda uma questão de escalabilidade
[00:58 - 00:59] Que eu vou explicar aqui para vocês
[00:59 - 01:02] Mas ao longo do curso, pessoal, no nível 2, por exemplo
[01:02 - 01:04] A gente vai entrar mais a fundo
[01:04 - 01:08] Em cada aplicação que é possível de escalar
[01:08 - 01:09] Para que vocês entendam isso daqui
[01:09 - 01:12] Pessoal, o Docker existe por uma série de fatores
[01:12 - 01:15] O Docker é maravilhoso em relação à porta
[01:15 - 01:16] Maravilhoso em relação à rede
[01:16 - 01:19] Maravilhoso em relação ao variável de ambiente
[01:19 - 01:19] Volume
[01:19 - 01:20] Tudo isso, pessoal
[01:20 - 01:22] Tudo isso aqui são recursos fantásticos do Docker
[01:22 - 01:24] Mas esse cara aqui
[01:24 - 01:26] Ele faz toda a diferença
[01:26 - 01:26] Isso aqui, pessoal
[01:26 - 01:31] Se eu tivesse que elencar uma única vantagem do Docker
[01:31 - 01:34] Eu falaria só sobre essa parte de deploy aqui
[01:34 - 01:36] Então, faz essa parte, pessoal
[01:36 - 01:37] Com bastante atenção
[01:37 - 01:39] Eu vou explicar de maneira bem simples para vocês
[01:39 - 01:40] Porque é um curso básico
[01:40 - 01:44] Nós não vamos utilizar nada de escalabilidade
[01:44 - 01:45] Nesse momento no curso
[01:45 - 01:47] Então, isso aqui vai ficar para o nível 2
[01:47 - 01:48] No nível 1
[01:48 - 01:50] A gente vai instalar a aplicação
[01:50 - 01:51] Do modo padrão
[01:51 - 01:54] Para que vocês não compliquem muito a vida de vocês
[01:54 - 01:56] Porque se eu explicar para vocês isso aqui agora
[01:56 - 01:58] É muita informação
[01:58 - 01:59] É muita coisa, pessoal
[01:59 - 02:01] E atrapalha até o desenvolvimento de vocês
[02:01 - 02:03] De vocês dominarem isso daqui
[02:03 - 02:05] Então, em outra palavra, pessoal
[02:05 - 02:07] Vamos fazer o feijão com arroz
[02:07 - 02:09] Vamos fazer ele muito bem feito
[02:09 - 02:13] Para daí eu começar a fazer alguns pratos diferentes
[02:13 - 02:13] Tá, pessoal
[02:13 - 02:15] Então, se eu não tenho essa base
[02:15 - 02:17] Não tem como eu ir para o avançado
[02:17 - 02:18] Se eu não domino a base
[02:18 - 02:21] Porque você vai chegar aqui
[02:21 - 02:22] Sem dominar a base
[02:22 - 02:23] E sem dominar o avançado
[02:23 - 02:24] Então, é uma trajetória, pessoal
[02:24 - 02:25] É uma trilha
[02:25 - 02:27] É uma jornada
[02:27 - 02:28] Tem que passar por isso
[02:28 - 02:30] Por isso que eu vou explicar para vocês aqui
[02:30 - 02:32] Mas no curso em si
[02:32 - 02:34] A gente não vai usar agora
[02:34 - 02:35] Esses conceitos aqui
[02:35 - 02:36] Só um ou outro aqui
[02:36 - 02:38] Mas cada aplicação, pessoal
[02:38 - 02:40] Tem as suas particularidades também
[02:40 - 02:41] Em relação a isso daqui
[02:41 - 02:43] Então, vai ficar para um outro momento no curso
[02:43 - 02:46] Mais a fundo essa parte de deploy
[02:46 - 02:46] Obrigado.

---

## 📄 Transcrição Integral Contínua

Pessoal, e até aqui no nosso curso, a gente viu então imagem, hostname, entrypoint, command, volume, environment, network, ports
Tudo isso, pessoal, é relacionado ao container, a aplicação em si
Mas tem um ponto aqui no nosso sistema que é o deploy
Aqui, pessoal, são informações do serviço, não tem a ver com o container
Então, já expliquei para vocês que a hierarquia é o seguinte
O stack manda no serviço e o serviço manda no container
Então, é uma hierarquia bem simples do Docker
Stack, serviço e container
Um container responde a um serviço
Um serviço, ele responde a um stack
Então, daqui para cima tem a ver com a aplicação
Com o sistema, com o container
Daqui para baixo tem a ver com o serviço
Como que você quer rodar essa aplicação
Em qual máquina, quantas réplicas, enfim
Toda uma questão de escalabilidade
Que eu vou explicar aqui para vocês
Mas ao longo do curso, pessoal, no nível 2, por exemplo
A gente vai entrar mais a fundo
Em cada aplicação que é possível de escalar
Para que vocês entendam isso daqui
Pessoal, o Docker existe por uma série de fatores
O Docker é maravilhoso em relação à porta
Maravilhoso em relação à rede
Maravilhoso em relação ao variável de ambiente
Volume
Tudo isso, pessoal
Tudo isso aqui são recursos fantásticos do Docker
Mas esse cara aqui
Ele faz toda a diferença
Isso aqui, pessoal
Se eu tivesse que elencar uma única vantagem do Docker
Eu falaria só sobre essa parte de deploy aqui
Então, faz essa parte, pessoal
Com bastante atenção
Eu vou explicar de maneira bem simples para vocês
Porque é um curso básico
Nós não vamos utilizar nada de escalabilidade
Nesse momento no curso
Então, isso aqui vai ficar para o nível 2
No nível 1
A gente vai instalar a aplicação
Do modo padrão
Para que vocês não compliquem muito a vida de vocês
Porque se eu explicar para vocês isso aqui agora
É muita informação
É muita coisa, pessoal
E atrapalha até o desenvolvimento de vocês
De vocês dominarem isso daqui
Então, em outra palavra, pessoal
Vamos fazer o feijão com arroz
Vamos fazer ele muito bem feito
Para daí eu começar a fazer alguns pratos diferentes
Tá, pessoal
Então, se eu não tenho essa base
Não tem como eu ir para o avançado
Se eu não domino a base
Porque você vai chegar aqui
Sem dominar a base
E sem dominar o avançado
Então, é uma trajetória, pessoal
É uma trilha
É uma jornada
Tem que passar por isso
Por isso que eu vou explicar para vocês aqui
Mas no curso em si
A gente não vai usar agora
Esses conceitos aqui
Só um ou outro aqui
Mas cada aplicação, pessoal
Tem as suas particularidades também
Em relação a isso daqui
Então, vai ficar para um outro momento no curso
Mais a fundo essa parte de deploy
Obrigado.
