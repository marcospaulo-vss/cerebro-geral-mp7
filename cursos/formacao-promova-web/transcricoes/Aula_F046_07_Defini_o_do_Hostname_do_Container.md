---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "1 Estrutura do Stack do Swarm"
tag: "#F046"
message_id: 48
tamanho_mb: 50.38
atualizado: 2026-10-19
---

# #F046 07. Definição do Hostname do Container

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `1 Estrutura do Stack do Swarm`
- **Tamanho do Arquivo Original:** `50.38 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:15] Pessoal, aqui também tem um item, que é o hostname. Esse hostname é o seguinte, dentro da sua rede do Docker, os containers, eles vão se comunicar através do nome do serviço.
[00:16 - 00:27] Então vocês vão ver que, num ambiente fora do Docker, pra vocês conectar num banco de dados, você tem que colocar lá o IP do banco de dados, do servidor, e a porta que ele funciona.
[00:27 - 00:33] Dentro do universo Docker, a gente não usa o IP, a gente usa o nome do serviço.
[00:33 - 00:37] E aí eu vou ter o nome do serviço, e eu vou ter o hostname.
[00:37 - 00:42] O nome do serviço é o nome do serviço que vocês configuraram no seu stack, no nosso caso, que é o RUMMI.
[00:43 - 00:51] Então, caso eu tenha que me referenciar ele, eu vou falar, em vez de ser uma URL, em vez de ser um IP, vai ser RUMMI, dentro da minha rede do Docker.
[00:52 - 00:56] E eu vou ter o hostname, que é o nome interno mesmo da máquina.
[00:56 - 01:04] Então, isso é importante, pessoal, porque vocês debuguem melhor a aplicação, vocês manterem esse hostname.
[01:04 - 01:08] E algumas aplicações ainda fazem cache de hostname.
[01:09 - 01:13] Então, nesse curso, pessoal, a gente não tinha esse item aqui no nosso curso de Docker.
[01:14 - 01:17] Então, eu incluí esse item novo no nosso curso de Docker.
[01:17 - 01:19] Inclusive, vem com esse snippet aqui.
[01:20 - 01:22] Então, esse snippet aqui vai ficar assim, ó.
[01:22 - 01:26] Service.name, então vai ficar RUMMI.1.
[01:27 - 01:28] Por que eu fiz isso, pessoal?
[01:28 - 01:32] Porque vai ficar muito mais fácil para vocês gerenciarem ali os seus sistemas.
[01:33 - 01:37] Então, vocês vão ver mais para frente no curso, no nível 2, como que eu escalo as aplicações.
[01:38 - 01:44] Vocês vão entender melhor por que eu tenho esse hostname, o nome do serviço .1, o nome do serviço .2, tá?
[01:45 - 01:48] Então, é um item para o futuro, mas que já está aqui no stack.
[01:48 - 01:54] E eu já gostaria que todos os stacks que vocês lançassem, vocês usassem esse snippet aqui.
[01:54 - 02:01] Para que a gente possa ter um nome também, assim, o nome da minha máquina, o hostname da minha máquina ser compatível com o nome do serviço, tá?
[02:01 - 02:05] Então, assim fica muito mais organizado a sua VPS.
[02:05 - 02:09] Então, é um itemzinho simples, não tem customização ali, tá?
[02:09 - 02:10] Esse item aqui, ele é dinâmico.
[02:11 - 02:14] Então, dinamicamente, ele vai gerar o nome do hostname para vocês.
[02:14 - 02:16] E eu queria que vocês não removessem essa linha.
[02:16 - 02:19] Vamos deixar essa linha aqui em todas as aplicações agora.
[02:20 - 02:22] A gente vai utilizar essa linha, tá?

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui também tem um item, que é o hostname. Esse hostname é o seguinte, dentro da sua rede do Docker, os containers, eles vão se comunicar através do nome do serviço.
Então vocês vão ver que, num ambiente fora do Docker, pra vocês conectar num banco de dados, você tem que colocar lá o IP do banco de dados, do servidor, e a porta que ele funciona.
Dentro do universo Docker, a gente não usa o IP, a gente usa o nome do serviço.
E aí eu vou ter o nome do serviço, e eu vou ter o hostname.
O nome do serviço é o nome do serviço que vocês configuraram no seu stack, no nosso caso, que é o RUMMI.
Então, caso eu tenha que me referenciar ele, eu vou falar, em vez de ser uma URL, em vez de ser um IP, vai ser RUMMI, dentro da minha rede do Docker.
E eu vou ter o hostname, que é o nome interno mesmo da máquina.
Então, isso é importante, pessoal, porque vocês debuguem melhor a aplicação, vocês manterem esse hostname.
E algumas aplicações ainda fazem cache de hostname.
Então, nesse curso, pessoal, a gente não tinha esse item aqui no nosso curso de Docker.
Então, eu incluí esse item novo no nosso curso de Docker.
Inclusive, vem com esse snippet aqui.
Então, esse snippet aqui vai ficar assim, ó.
Service.name, então vai ficar RUMMI.1.
Por que eu fiz isso, pessoal?
Porque vai ficar muito mais fácil para vocês gerenciarem ali os seus sistemas.
Então, vocês vão ver mais para frente no curso, no nível 2, como que eu escalo as aplicações.
Vocês vão entender melhor por que eu tenho esse hostname, o nome do serviço .1, o nome do serviço .2, tá?
Então, é um item para o futuro, mas que já está aqui no stack.
E eu já gostaria que todos os stacks que vocês lançassem, vocês usassem esse snippet aqui.
Para que a gente possa ter um nome também, assim, o nome da minha máquina, o hostname da minha máquina ser compatível com o nome do serviço, tá?
Então, assim fica muito mais organizado a sua VPS.
Então, é um itemzinho simples, não tem customização ali, tá?
Esse item aqui, ele é dinâmico.
Então, dinamicamente, ele vai gerar o nome do hostname para vocês.
E eu queria que vocês não removessem essa linha.
Vamos deixar essa linha aqui em todas as aplicações agora.
A gente vai utilizar essa linha, tá?
