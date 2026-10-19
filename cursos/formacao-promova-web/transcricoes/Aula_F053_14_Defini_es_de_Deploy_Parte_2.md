---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "1 Estrutura do Stack do Swarm"
tag: "#F053"
message_id: 55
tamanho_mb: 83.93
atualizado: 2026-10-19
---

# #F053 14. Definições de Deploy - Parte 2

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `1 Estrutura do Stack do Swarm`
- **Tamanho do Arquivo Original:** `83.93 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] E aqui pessoal, é o seguinte então, a gente tem aqui esse deploy, olha que legal pessoal, ele começa aqui com um modo, então esse modo pessoal, é como que eu vou rodar a minha aplicação, ele pode ser replicado, e aí esse réplicas aqui faz sentido, então eu estou informando que eu quero rodar uma réplica da minha aplicação, a Evolution por exemplo pessoal, ela é um sistema que você roda ela em uma réplica, você não pode replicar,
[00:29 - 00:58] você não pode ter mais itens na Evolution no seu Swarm, praticamente todos os outros sistemas você pode ter réplica, mas a Evolution especificamente não, uma outra maneira que eu tenho pessoal, e vocês vão ver isso no Portainer, é o global, ou seja, eu quero rodar uma instância desse container em cada máquina do meu Swarm, então se eu colocar 10 máquinas no meu Swarm, vai ter um rodando em cada uma dessas 10, tá, aqui pessoal eu tenho, e esse aqui é importante, a gente vai usar bastante daqui,
[00:59 - 01:17] aonde eu quero colocar esse meu serviço, então a gente criou né, duas máquinas no Swarm, você vai criar aí de acordo com a sua necessidade, através do placement, você vai informar em qual servidor que você quer que rode essa aplicação, então no nosso caso pessoal,
[01:17 - 01:25] as nossas aplicações vão rodar no Manager, já os bancos de dados vão rodar em uma máquina chamada banco de dados, então eu consigo assim pessoal,
[01:25 - 01:33] informar do Docker, olha, roda esse serviço, mas é nessa máquina aqui, roda esse serviço nessa outra máquina aqui, para você poder diluir
[01:33 - 01:39] esses serviços ao longo das suas VPS do seu Swarm, tá bom?
[01:39 - 01:40] Então aqui pessoal,
[01:41 - 01:43] a gente vai usar, ou a gente vai especificar
[01:43 - 01:45] um Role, para colocar
[01:45 - 01:47] aqui o Manager, tá, ou então
[01:47 - 01:49] ah Luiz, as aplicações vai ser
[01:49 - 01:51] assim ó, vou rodar nesse modo aqui, eu vou explicar
[01:51 - 01:52] para vocês isso mais para frente,
[01:53 - 01:55] mas nossos bancos de dados pessoal, eu vou falar assim ó,
[01:55 - 01:57] é para rodar ele numa máquina, que o nome
[01:57 - 01:59] da máquina, é o Worker1
[01:59 - 02:01] então ele vai pegar lá qual que é o
[02:01 - 02:03] serviço, qual que é o nome da máquina, o nome do meu servidor
[02:03 - 02:05] a minha máquina tem que chamar o Worker1
[02:05 - 02:07] para que ele possa rodar, no nosso caso aqui do curso
[02:07 - 02:09] é Banco de Dados
[02:09 - 02:10] 1, né, 01
[02:10 - 02:13] então eu estou informando que eu quero
[02:13 - 02:15] que esse serviço específico rode só nessa
[02:15 - 02:17] máquina, ah Luiz, eu quero que rode no meu
[02:17 - 02:19] Manager, então não é por hostname
[02:19 - 02:21] é por Role, tá, então vai rodar
[02:21 - 02:23] no Manager, então pessoal, ao longo do
[02:23 - 02:25] curso vocês vão aprendendo com mais
[02:25 - 02:27] detalhes, tá, essa diferenciação aqui
[02:27 - 02:29] tá bom, e também pessoal, a gente tem aqui
[02:29 - 02:31] ó, essa questão de recursos
[02:31 - 02:33] que a gente vai usar bastante também
[02:33 - 02:35] no nosso curso, cada aplicação eu vou dar
[02:35 - 02:37] uma dica para vocês, que é assim
[02:37 - 02:38] pessoal, por padrão
[02:38 - 02:41] no Docker e também fora
[02:41 - 02:43] do mundo Docker, cada
[02:43 - 02:45] aplicação do seu servidor, ela poderia
[02:45 - 02:47] usar 100% de memória, 100% de CPU
[02:47 - 02:49] ela poderia usar tudo
[02:49 - 02:51] e reiniciar o servidor
[02:51 - 02:53] porque nenhuma outra aplicação
[02:53 - 02:55] consegue usar mais nada, no
[02:55 - 02:57] universo Docker eu posso colocar um
[02:57 - 02:59] limite, tá, isso aqui pessoal
[02:59 - 03:01] eu vou explorar com vocês muito
[03:01 - 03:03] mais no nosso curso, mais
[03:03 - 03:05] para frente, não nesse módulo nível 1
[03:05 - 03:06] aqui, tá, esse módulo nível 1 de novo
[03:06 - 03:08] tá pessoal, é o Beabá, que é o
[03:08 - 03:09] feijão com arroz, para que vocês
[03:09 - 03:11] consigam rodar bem as suas
[03:11 - 03:13] aplicações, mas a gente vai falar
[03:13 - 03:15] um pouco sobre ele, para que vocês
[03:15 - 03:16] definam um limite para a sua
[03:16 - 03:18] aplicação, esse limite pessoal, ele
[03:18 - 03:20] tem que ser o seguinte, ele nunca
[03:20 - 03:24] deve usar mais de 80% da sua máquina
[03:24 - 03:26] tá pessoal, por quê? Porque se o
[03:26 - 03:30] container chegar a 100%, 100% do
[03:30 - 03:33] container equivale a 80% da
[03:33 - 03:34] máquina, eu não vou travar a minha
[03:34 - 03:37] máquina. Agora, se eu não defino
[03:37 - 03:40] isso, então esse container, ele pode
[03:40 - 03:42] chegar a 100% de tudo mesmo e
[03:42 - 03:45] reiniciar tudo, travar tudo, atrapalhar
[03:45 - 03:46] bastante vocês aí, até mesmo
[03:46 - 03:49] corromper aí o banco de dados, tá
[03:49 - 03:51] então, é importante em cada
[03:51 - 03:53] aplicação, eu vou explicar para
[03:53 - 03:54] vocês, eu vou sugerir para vocês
[03:54 - 03:56] um valor para colocar aqui no
[03:56 - 03:57] limite. Então olha que legal
[03:57 - 03:59] pessoal, eu posso colocar como eu
[03:59 - 04:01] quero rodar a aplicação, em
[04:01 - 04:03] relação a réplicas, em qual
[04:03 - 04:04] máquina eu quero rodar a minha
[04:04 - 04:07] aplicação e quanto de memória e
[04:07 - 04:08] quanto de CPU a minha
[04:08 - 04:09] aplicação vai ter. Isso aqui é
[04:09 - 04:10] maravilhoso pessoal, o Docker
[04:10 - 04:11] para vocês, isso aqui é
[04:11 - 04:13] fantástico para você poder fazer a
[04:13 - 04:15] gestão das aplicações.

---

## 📄 Transcrição Integral Contínua

E aqui pessoal, é o seguinte então, a gente tem aqui esse deploy, olha que legal pessoal, ele começa aqui com um modo, então esse modo pessoal, é como que eu vou rodar a minha aplicação, ele pode ser replicado, e aí esse réplicas aqui faz sentido, então eu estou informando que eu quero rodar uma réplica da minha aplicação, a Evolution por exemplo pessoal, ela é um sistema que você roda ela em uma réplica, você não pode replicar,
você não pode ter mais itens na Evolution no seu Swarm, praticamente todos os outros sistemas você pode ter réplica, mas a Evolution especificamente não, uma outra maneira que eu tenho pessoal, e vocês vão ver isso no Portainer, é o global, ou seja, eu quero rodar uma instância desse container em cada máquina do meu Swarm, então se eu colocar 10 máquinas no meu Swarm, vai ter um rodando em cada uma dessas 10, tá, aqui pessoal eu tenho, e esse aqui é importante, a gente vai usar bastante daqui,
aonde eu quero colocar esse meu serviço, então a gente criou né, duas máquinas no Swarm, você vai criar aí de acordo com a sua necessidade, através do placement, você vai informar em qual servidor que você quer que rode essa aplicação, então no nosso caso pessoal,
as nossas aplicações vão rodar no Manager, já os bancos de dados vão rodar em uma máquina chamada banco de dados, então eu consigo assim pessoal,
informar do Docker, olha, roda esse serviço, mas é nessa máquina aqui, roda esse serviço nessa outra máquina aqui, para você poder diluir
esses serviços ao longo das suas VPS do seu Swarm, tá bom?
Então aqui pessoal,
a gente vai usar, ou a gente vai especificar
um Role, para colocar
aqui o Manager, tá, ou então
ah Luiz, as aplicações vai ser
assim ó, vou rodar nesse modo aqui, eu vou explicar
para vocês isso mais para frente,
mas nossos bancos de dados pessoal, eu vou falar assim ó,
é para rodar ele numa máquina, que o nome
da máquina, é o Worker1
então ele vai pegar lá qual que é o
serviço, qual que é o nome da máquina, o nome do meu servidor
a minha máquina tem que chamar o Worker1
para que ele possa rodar, no nosso caso aqui do curso
é Banco de Dados
1, né, 01
então eu estou informando que eu quero
que esse serviço específico rode só nessa
máquina, ah Luiz, eu quero que rode no meu
Manager, então não é por hostname
é por Role, tá, então vai rodar
no Manager, então pessoal, ao longo do
curso vocês vão aprendendo com mais
detalhes, tá, essa diferenciação aqui
tá bom, e também pessoal, a gente tem aqui
ó, essa questão de recursos
que a gente vai usar bastante também
no nosso curso, cada aplicação eu vou dar
uma dica para vocês, que é assim
pessoal, por padrão
no Docker e também fora
do mundo Docker, cada
aplicação do seu servidor, ela poderia
usar 100% de memória, 100% de CPU
ela poderia usar tudo
e reiniciar o servidor
porque nenhuma outra aplicação
consegue usar mais nada, no
universo Docker eu posso colocar um
limite, tá, isso aqui pessoal
eu vou explorar com vocês muito
mais no nosso curso, mais
para frente, não nesse módulo nível 1
aqui, tá, esse módulo nível 1 de novo
tá pessoal, é o Beabá, que é o
feijão com arroz, para que vocês
consigam rodar bem as suas
aplicações, mas a gente vai falar
um pouco sobre ele, para que vocês
definam um limite para a sua
aplicação, esse limite pessoal, ele
tem que ser o seguinte, ele nunca
deve usar mais de 80% da sua máquina
tá pessoal, por quê? Porque se o
container chegar a 100%, 100% do
container equivale a 80% da
máquina, eu não vou travar a minha
máquina. Agora, se eu não defino
isso, então esse container, ele pode
chegar a 100% de tudo mesmo e
reiniciar tudo, travar tudo, atrapalhar
bastante vocês aí, até mesmo
corromper aí o banco de dados, tá
então, é importante em cada
aplicação, eu vou explicar para
vocês, eu vou sugerir para vocês
um valor para colocar aqui no
limite. Então olha que legal
pessoal, eu posso colocar como eu
quero rodar a aplicação, em
relação a réplicas, em qual
máquina eu quero rodar a minha
aplicação e quanto de memória e
quanto de CPU a minha
aplicação vai ter. Isso aqui é
maravilhoso pessoal, o Docker
para vocês, isso aqui é
fantástico para você poder fazer a
gestão das aplicações.
