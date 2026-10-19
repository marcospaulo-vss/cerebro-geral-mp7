---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "1 Estrutura do Stack do Swarm"
tag: "#F054"
message_id: 56
tamanho_mb: 72.85
atualizado: 2026-10-19
---

# #F054 15. Definição dos Labels de Serviço

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `1 Estrutura do Stack do Swarm`
- **Tamanho do Arquivo Original:** `72.85 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:22] E aqui pessoal, no finalzinho do seu stack, a gente vai ter aqui esses labels. E assim pessoal, no curso, nessa parte do curso, a gente vai utilizar o proxy reverso que é o Traefik. O Traefik, ele faz o roteamento das aplicações através de informações que estão nas aplicações e não nele.
[00:23 - 00:44] Isso aí pessoal, é muito diferente da maioria dos sistemas que vocês veem por aí hoje. Se você usar, por exemplo, o Nginx, o Nginx Proxy, que é mais comum, lá você vai ter um banco de dados, você vai ter um servidor que vai ter um arquivo de configuração e é nesse arquivo de configuração que ele recebe requisição e ele encaminha para a aplicação.
[00:44 - 00:59] O Docker pessoal, ele é descentralizado. É uma característica dele ser descentralizado. Então, eu nunca vou mexer no meu Traefik, eu nunca vou ter que reiniciar, recarregar, eu nunca vou colocar mais a mão no meu Traefik.
[00:59 - 01:10] Mas toda vez que eu subir a aplicação, o Traefik vai ver que existe uma atualização na aplicação, ele vai lá, ele vai ler as informações e ele vai carregar com ele.
[01:10 - 01:18] Ele vai falar, opa, então eu sei que essa aplicação aqui tem tal regra. Assim que chegar uma requisição aqui, eu vou encaminhar para ela caso a regra bata.
[01:19 - 01:25] Então pessoal, é mais moderno trabalhar assim, é um conceito mais novo, de você descentralizar a configuração.
[01:26 - 01:33] E no nosso caso pessoal, do Traefik e do Docker Swarm, essa configuração é feita a nível de serviço dentro de labels.
[01:34 - 01:42] Então aqui nesses labels, eu vou informar para o Traefik e aqui pessoal, em todos os stacks, eu vou deixar prontinho para vocês esses labels aqui.
[01:43 - 01:51] Eu estou informando que eu quero que esse label aqui, por exemplo, informe para o Traefik que esse container tem um serviço do Traefik para ele poder ler.
[01:51 - 01:59] Aqui eu informo, quando chegar uma requisição nesse endereço aqui, significa que é esse serviço que vai responder essa requisição.
[01:59 - 02:06] Ah Luiz, então eu tenho cinco serviços. Então cada um vai corresponder a um endereço, é assim que funciona pessoal.
[02:06 - 02:14] Aqui eu especifico qual que é a porta desse serviço. Aqui eu especifico que eu vou usar o Let's Encrypt para gerar um SSL.
[02:15 - 02:22] Então, através desses labels pessoal, e geralmente o que vocês vão mudar no curso é só esse endereço aqui.
[02:22 - 02:28] Esse resto aqui pessoal, é padrão para toda aplicação, é totalmente padrão isso daqui nas aplicações.
[02:28 - 02:33] Então, é assim que faz. Externamente ao meu proxy reverso, eu faço a configuração.
[02:34 - 02:41] Se eu apagar pessoal, esse serviço aqui do meu Docker, ele também é removido do meu Traefik, sem eu ter que mexer em nada.
[02:41 - 02:43] Então, agora o Traefik sabe que não existe mais essa aplicação.
[02:44 - 02:47] É fantástico pessoal, por isso que a gente não usa, por exemplo, o Nginx.
[02:48 - 02:51] A gente não usa geralmente outros tipos de proxies com o Docker.
[02:51 - 02:55] Não porque é bom ou é ruim, longe disso o Nginx é fantástico pessoal.
[02:55 - 02:59] Ele sim funciona até que legal com o Docker, mas é que esse cara aqui já é nativo.
[03:00 - 03:09] Ele já está dentro da ideia do Docker, de que eu vou subir um serviço, automaticamente o meu proxy já sabe o que fazer com esse serviço.
[03:09 - 03:13] Eu não preciso ir lá no meu proxy e toda vez informar isso aí para ele.
[03:14 - 03:17] Nem sempre dá para fazer isso pessoal, e fica muito complicado fazer.
[03:18 - 03:20] Então, nesse caso aqui é descentralizado.
[03:20 - 03:22] Eu subi a aplicação, a regra vale.
[03:23 - 03:24] Eu matei a aplicação, a regra morre.
[03:25 - 03:26] Sem eu ter que pôr a mão no meu proxy.
[03:26 - 03:36] Então, todos os cursos que tem ali um acesso a HTTP, eu vou mostrar para vocês como que vocês vão utilizar aqui o Traefik.

---

## 📄 Transcrição Integral Contínua

E aqui pessoal, no finalzinho do seu stack, a gente vai ter aqui esses labels. E assim pessoal, no curso, nessa parte do curso, a gente vai utilizar o proxy reverso que é o Traefik. O Traefik, ele faz o roteamento das aplicações através de informações que estão nas aplicações e não nele.
Isso aí pessoal, é muito diferente da maioria dos sistemas que vocês veem por aí hoje. Se você usar, por exemplo, o Nginx, o Nginx Proxy, que é mais comum, lá você vai ter um banco de dados, você vai ter um servidor que vai ter um arquivo de configuração e é nesse arquivo de configuração que ele recebe requisição e ele encaminha para a aplicação.
O Docker pessoal, ele é descentralizado. É uma característica dele ser descentralizado. Então, eu nunca vou mexer no meu Traefik, eu nunca vou ter que reiniciar, recarregar, eu nunca vou colocar mais a mão no meu Traefik.
Mas toda vez que eu subir a aplicação, o Traefik vai ver que existe uma atualização na aplicação, ele vai lá, ele vai ler as informações e ele vai carregar com ele.
Ele vai falar, opa, então eu sei que essa aplicação aqui tem tal regra. Assim que chegar uma requisição aqui, eu vou encaminhar para ela caso a regra bata.
Então pessoal, é mais moderno trabalhar assim, é um conceito mais novo, de você descentralizar a configuração.
E no nosso caso pessoal, do Traefik e do Docker Swarm, essa configuração é feita a nível de serviço dentro de labels.
Então aqui nesses labels, eu vou informar para o Traefik e aqui pessoal, em todos os stacks, eu vou deixar prontinho para vocês esses labels aqui.
Eu estou informando que eu quero que esse label aqui, por exemplo, informe para o Traefik que esse container tem um serviço do Traefik para ele poder ler.
Aqui eu informo, quando chegar uma requisição nesse endereço aqui, significa que é esse serviço que vai responder essa requisição.
Ah Luiz, então eu tenho cinco serviços. Então cada um vai corresponder a um endereço, é assim que funciona pessoal.
Aqui eu especifico qual que é a porta desse serviço. Aqui eu especifico que eu vou usar o Let's Encrypt para gerar um SSL.
Então, através desses labels pessoal, e geralmente o que vocês vão mudar no curso é só esse endereço aqui.
Esse resto aqui pessoal, é padrão para toda aplicação, é totalmente padrão isso daqui nas aplicações.
Então, é assim que faz. Externamente ao meu proxy reverso, eu faço a configuração.
Se eu apagar pessoal, esse serviço aqui do meu Docker, ele também é removido do meu Traefik, sem eu ter que mexer em nada.
Então, agora o Traefik sabe que não existe mais essa aplicação.
É fantástico pessoal, por isso que a gente não usa, por exemplo, o Nginx.
A gente não usa geralmente outros tipos de proxies com o Docker.
Não porque é bom ou é ruim, longe disso o Nginx é fantástico pessoal.
Ele sim funciona até que legal com o Docker, mas é que esse cara aqui já é nativo.
Ele já está dentro da ideia do Docker, de que eu vou subir um serviço, automaticamente o meu proxy já sabe o que fazer com esse serviço.
Eu não preciso ir lá no meu proxy e toda vez informar isso aí para ele.
Nem sempre dá para fazer isso pessoal, e fica muito complicado fazer.
Então, nesse caso aqui é descentralizado.
Eu subi a aplicação, a regra vale.
Eu matei a aplicação, a regra morre.
Sem eu ter que pôr a mão no meu proxy.
Então, todos os cursos que tem ali um acesso a HTTP, eu vou mostrar para vocês como que vocês vão utilizar aqui o Traefik.
