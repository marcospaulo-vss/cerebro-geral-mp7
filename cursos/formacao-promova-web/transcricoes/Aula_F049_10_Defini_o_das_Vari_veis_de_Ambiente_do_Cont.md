---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "1 Estrutura do Stack do Swarm"
tag: "#F049"
message_id: 51
tamanho_mb: 77.16
atualizado: 2026-10-19
---

# #F049 10. Definição das Variáveis de Ambiente do Container

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `1 Estrutura do Stack do Swarm`
- **Tamanho do Arquivo Original:** `77.16 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:07] Pessoal, também vocês vão ter aqui que trabalhar e a gente vai ver bastante isso no curso, que são as variáveis de ambiente.
[00:08 - 00:19] Pessoal, com o passar do tempo, todas as aplicações que foram se adaptando ao universo Docker, o Docker pessoal não é hype, o Docker já existe há 10 anos, mais de 10 anos, 2013 que ele surgiu.
[00:19 - 00:43] E desde então pessoal, as aplicações todas sempre rodaram em Docker, talvez uma ou outra desavisada tenha chegado um pouco depois na fila do pão aqui, mas o Docker já é um padrão da indústria há mais de uma década, pelo menos há mais de uma década, então não é novidade para ninguém, não é porque um ou outro descobriu hoje o Docker que ele surgiu hoje, ele já está aqui há um bom tempo.
[00:43 - 00:50] Então, ao longo do tempo, as aplicações foram se adaptando, elas foram entrando nesse universo.
[00:50 - 00:58] E um ponto importante do Docker pessoal, são as configurações, que são feitas na grande maioria através de variáveis de ambiente.
[00:58 - 01:06] Antigamente pessoal, e até mesmo no universo do Docker, em alguns momentos, a gente manipulava, a gente configurava uma aplicação através de um arquivo.
[01:07 - 01:12] Hoje não, hoje é totalmente aí, aplicações mais modernas, totalmente através de variável de ambiente.
[01:12 - 01:24] Uma variável de ambiente pessoal, uma informação que eu coloco ali dentro do container, por exemplo, o endereço de banco de dados, a senha de banco de dados, que a minha aplicação vai ler esse valor, para ela poder funcionar.
[01:24 - 01:30] Então, tudo que você especifica numa variável de ambiente, vai ser utilizado pela sua aplicação, como configuração.
[01:31 - 01:33] Isso aí pessoal, é muito flexível.
[01:33 - 01:35] Vocês vão ver na prática, como é que é importante isso daí.
[01:36 - 01:42] Quando vocês configuram um stack, a parte mais importante do stack, são as variáveis de ambiente.
[01:42 - 01:44] É ali que está toda a configuração.
[01:44 - 01:52] Por isso que é importante salvar o stack versional, o stack ter um backup dele, não editar ele direto no servidor nem no portainer, ter aqui a sua cópia dele.
[01:53 - 01:55] Só por causa desses carinhos aqui, tá pessoal?
[01:55 - 02:00] Então, a variável de ambiente pessoal, ela é uma lista, então eu poderia ter várias variáveis de ambiente aqui.
[02:02 - 02:06] Não precisaria ter essa variável de ambiente aqui, uma só, né?
[02:06 - 02:11] Então, eu poderia vir aqui, pôr o tracinho, colocar teste igual a SDF.
[02:12 - 02:15] Luiz, eu preciso que essa variável exista lá no sistema?
[02:16 - 02:19] Pessoal, se eu criar uma variável que não existe, o sistema não vai usar ela.
[02:19 - 02:20] Não vai dar erro também, tá?
[02:21 - 02:22] Então, é importante entender.
[02:22 - 02:28] Vocês vão ver pessoal, que cada sistema, a única parte que é diferente aqui entre sistemas, são as variáveis de ambiente.
[02:28 - 02:31] Porque cada sistema tem as suas próprias variáveis de ambiente.
[02:31 - 02:36] Todo o restante do stack é igual para qualquer sistema que você for utilizar.
[02:37 - 02:39] O que muda mesmo entre eles aqui, é claro, né?
[02:39 - 02:43] O entry point aqui muda às vezes, mas assim, as variáveis de ambiente.
[02:43 - 02:46] Então, quando for ver o NHN, vai ter as variáveis de ambiente dele.
[02:46 - 02:49] O chat root tem as dele, a evolution tem as dela.
[02:49 - 02:52] Algumas variáveis são obrigatórias, algumas são opcionais,
[02:52 - 02:56] algumas possuem ali um valor padrão que você começa utilizando ele,
[02:56 - 03:03] mas é importante entender que toda configuração do sistema é feita através de variáveis de ambiente.
[03:03 - 03:07] e você pode ter quantas for necessárias aqui no seu stack.

---

## 📄 Transcrição Integral Contínua

Pessoal, também vocês vão ter aqui que trabalhar e a gente vai ver bastante isso no curso, que são as variáveis de ambiente.
Pessoal, com o passar do tempo, todas as aplicações que foram se adaptando ao universo Docker, o Docker pessoal não é hype, o Docker já existe há 10 anos, mais de 10 anos, 2013 que ele surgiu.
E desde então pessoal, as aplicações todas sempre rodaram em Docker, talvez uma ou outra desavisada tenha chegado um pouco depois na fila do pão aqui, mas o Docker já é um padrão da indústria há mais de uma década, pelo menos há mais de uma década, então não é novidade para ninguém, não é porque um ou outro descobriu hoje o Docker que ele surgiu hoje, ele já está aqui há um bom tempo.
Então, ao longo do tempo, as aplicações foram se adaptando, elas foram entrando nesse universo.
E um ponto importante do Docker pessoal, são as configurações, que são feitas na grande maioria através de variáveis de ambiente.
Antigamente pessoal, e até mesmo no universo do Docker, em alguns momentos, a gente manipulava, a gente configurava uma aplicação através de um arquivo.
Hoje não, hoje é totalmente aí, aplicações mais modernas, totalmente através de variável de ambiente.
Uma variável de ambiente pessoal, uma informação que eu coloco ali dentro do container, por exemplo, o endereço de banco de dados, a senha de banco de dados, que a minha aplicação vai ler esse valor, para ela poder funcionar.
Então, tudo que você especifica numa variável de ambiente, vai ser utilizado pela sua aplicação, como configuração.
Isso aí pessoal, é muito flexível.
Vocês vão ver na prática, como é que é importante isso daí.
Quando vocês configuram um stack, a parte mais importante do stack, são as variáveis de ambiente.
É ali que está toda a configuração.
Por isso que é importante salvar o stack versional, o stack ter um backup dele, não editar ele direto no servidor nem no portainer, ter aqui a sua cópia dele.
Só por causa desses carinhos aqui, tá pessoal?
Então, a variável de ambiente pessoal, ela é uma lista, então eu poderia ter várias variáveis de ambiente aqui.
Não precisaria ter essa variável de ambiente aqui, uma só, né?
Então, eu poderia vir aqui, pôr o tracinho, colocar teste igual a SDF.
Luiz, eu preciso que essa variável exista lá no sistema?
Pessoal, se eu criar uma variável que não existe, o sistema não vai usar ela.
Não vai dar erro também, tá?
Então, é importante entender.
Vocês vão ver pessoal, que cada sistema, a única parte que é diferente aqui entre sistemas, são as variáveis de ambiente.
Porque cada sistema tem as suas próprias variáveis de ambiente.
Todo o restante do stack é igual para qualquer sistema que você for utilizar.
O que muda mesmo entre eles aqui, é claro, né?
O entry point aqui muda às vezes, mas assim, as variáveis de ambiente.
Então, quando for ver o NHN, vai ter as variáveis de ambiente dele.
O chat root tem as dele, a evolution tem as dela.
Algumas variáveis são obrigatórias, algumas são opcionais,
algumas possuem ali um valor padrão que você começa utilizando ele,
mas é importante entender que toda configuração do sistema é feita através de variáveis de ambiente.
e você pode ter quantas for necessárias aqui no seu stack.
