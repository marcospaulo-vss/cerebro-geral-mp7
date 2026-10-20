---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "5. Typebot"
tag: "#F088"
message_id: 90
tamanho_mb: 95.0
atualizado: 2026-10-19
---

# #F088 61. Configurando o Stack do Typebot Viewer

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `5. Typebot`
- **Tamanho do Arquivo Original:** `95.0 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] Pessoal, então configurou aqui o editor, o builder, eu vou abrir agora o viewer, o viewer pessoal vai seguir a mesma regrinha do editor, basicamente o que vai mudar aqui é a imagem, então eu vou usar uma imagem chamada Typebot Viewer, então eu vou até abrir para vocês verem aqui, então aqui eu vou ter o Typebot Viewer, pessoal ele segue a mesma numeração de versão do builder,
[00:28 - 00:35] eu não posso ter um Typebot Builder numa versão e o viewer em outra, sempre tem que andar igual, tá bom?
[00:36 - 00:46] Então aqui vocês vão poder acompanhar, né, mesmo esquema, eu vou ter o Next, eu vou ter a versão 2 e eu vou ter o Latest, não recomendo vocês usarem o Latest, tá?
[00:47 - 00:57] Vamos usar aqui a versão específica, todo o meu caso aqui ó, como eu coloquei no meu builder a versão 2.26, eu vou vir aqui ó, e vou colocar a 2.26 também.
[00:58 - 01:05] Então aí fica tudo certo, tudo ajustadinho aqui em termos de versão, os dois stacks tem que ter a mesma versão.
[01:06 - 01:10] Eu vou configurar a mesma rede que eu configurei aqui no builder, tá pessoal?
[01:10 - 01:17] E aqui é o seguinte ó, eu vou pular aqui a parte variável de ambiente, que a gente vai copiar e colar do builder, daqui a pouquinho eu faço isso com vocês, tá?
[01:18 - 01:25] Pessoal, na parte de replicação, no viewer, você pode vir aqui ó, e replicar o Typebot, sem problemas, tá bom?
[01:26 - 01:33] É claro que dificilmente você vai precisar, porque ele é muito, ele é muito prático, muito rápido, ele é muito escalável naturalmente.
[01:34 - 01:41] Então caso você perceba que tá lento, caso realmente, nossa Luiz, eu tenho um bot aqui ó, que tem mil pessoas por minuto que acessa ele.
[01:41 - 01:44] Talvez seja interessante você vir aqui e criar mais uma réplica.
[01:44 - 01:49] Mas vai por mim pessoal, vocês vão rodar muito tempo o Typebot com uma réplica só, tá?
[01:50 - 01:55] Vocês vão poder rodar ele em qualquer node, aí do seu, em qualquer worker aí do seu swarmy, né?
[01:55 - 01:57] No meu caso que eu vou pôr no manager também.
[01:58 - 02:01] E também pessoal, limitar CPU e memória, tá bom?
[02:01 - 02:11] Então, de novo, é só você acompanhando o gráfico ali do portainer, bater o 100% CPU ou 100% de memória, é hora de vir aqui e dar um upgrade nele, tá?
[02:11 - 02:15] E aqui pessoal, vocês vão configurar na parte do traffic, aquele endereço, né?
[02:15 - 02:26] No meu caso do viewer, é o atendimento.agencia.com.br
[02:26 - 02:33] Então aqui nesse endereço, pessoal, eu vou ter o meu portainer, eu vou ter o meu viewer rodando.
[02:34 - 02:39] Então o meu builder, ele fica em meu bot editor, né?
[02:39 - 02:41] E aqui no, o atendimento vai ficar aqui.
[02:41 - 02:44] Eu até acho que eu coloquei aqui, ó, como bot editor, né?
[02:44 - 02:45] Não é como o meu.
[02:45 - 02:46] Deixa eu dar nadinha aqui, ó.
[02:46 - 02:49] É, só bot editor, não é meu bot editor.
[02:49 - 02:53] Deixa eu ajustar aqui no meu, no meu viewer, no meu builder.
[02:53 - 02:54] Tirar o meu aqui, ó.
[02:55 - 02:56] É só bot editor.
[02:58 - 03:04] Fica bem atento, pessoal, na hora que vocês forem colocar aqui, como são dois endereços, confunde bastante, tá?
[03:04 - 03:07] Então, verifica aí antes de vocês lançarem.
[03:07 - 03:10] E aqui, pessoal, no viewer, é exatamente isso, né?
[03:10 - 03:14] Ó, eu vou ter o meu viewer, vindo aqui, apontando para o atendimento.
[03:15 - 03:21] Qualquer requisição que chegar em atendimento, agência 5, ele vai caminhar para esse serviço, na porta 3000, né?
[03:21 - 03:28] Caso chegue como HTTP, ele dá um redirect para HTPS e eu vou usar o Let's Encrypt para gerar um SSL para ele.
[03:29 - 03:31] Super simples, super fácil.
[03:31 - 03:39] Agora, pessoal, vocês vão vir com muita atenção aqui, ó, com bastante atenção e vão selecionar todinha as variáveis de ambiente.
[03:39 - 03:45] Embaixo do environment, ali, ó, e vão vir até depois aqui, ó, até antes do deploy.
[03:46 - 03:53] Eu vou copiar aqui, eu vou vir aqui no viewer e eu vou colar aqui no viewer essas variáveis de ambiente.
[03:53 - 03:56] Copiar e colar, pessoal, mas tem que copiar com muita atenção.
[03:56 - 03:58] Não pode ficar nenhuma variável para trás, tá, gente?
[03:59 - 04:01] Feito isso, pessoal, está pronto.
[04:01 - 04:07] Tanto o seu stack do editor, quanto o seu stack do viewer estão prontinho.
[04:07 - 04:10] Eles têm que ter as mesmas variáveis de ambiente igualzinho.
[04:10 - 04:12] Luiz, fiz a mudança aqui em uma variável de ambiente.
[04:13 - 04:15] Tem que vir aqui e mudar também, tá, gente?
[04:15 - 04:18] Tem que ter igualzinho as variáveis de ambiente nos dois stacks.
[04:18 - 04:21] Feito isso, é só fazer o deploy dele no servidor.

---

## 📄 Transcrição Integral Contínua

Pessoal, então configurou aqui o editor, o builder, eu vou abrir agora o viewer, o viewer pessoal vai seguir a mesma regrinha do editor, basicamente o que vai mudar aqui é a imagem, então eu vou usar uma imagem chamada Typebot Viewer, então eu vou até abrir para vocês verem aqui, então aqui eu vou ter o Typebot Viewer, pessoal ele segue a mesma numeração de versão do builder,
eu não posso ter um Typebot Builder numa versão e o viewer em outra, sempre tem que andar igual, tá bom?
Então aqui vocês vão poder acompanhar, né, mesmo esquema, eu vou ter o Next, eu vou ter a versão 2 e eu vou ter o Latest, não recomendo vocês usarem o Latest, tá?
Vamos usar aqui a versão específica, todo o meu caso aqui ó, como eu coloquei no meu builder a versão 2.26, eu vou vir aqui ó, e vou colocar a 2.26 também.
Então aí fica tudo certo, tudo ajustadinho aqui em termos de versão, os dois stacks tem que ter a mesma versão.
Eu vou configurar a mesma rede que eu configurei aqui no builder, tá pessoal?
E aqui é o seguinte ó, eu vou pular aqui a parte variável de ambiente, que a gente vai copiar e colar do builder, daqui a pouquinho eu faço isso com vocês, tá?
Pessoal, na parte de replicação, no viewer, você pode vir aqui ó, e replicar o Typebot, sem problemas, tá bom?
É claro que dificilmente você vai precisar, porque ele é muito, ele é muito prático, muito rápido, ele é muito escalável naturalmente.
Então caso você perceba que tá lento, caso realmente, nossa Luiz, eu tenho um bot aqui ó, que tem mil pessoas por minuto que acessa ele.
Talvez seja interessante você vir aqui e criar mais uma réplica.
Mas vai por mim pessoal, vocês vão rodar muito tempo o Typebot com uma réplica só, tá?
Vocês vão poder rodar ele em qualquer node, aí do seu, em qualquer worker aí do seu swarmy, né?
No meu caso que eu vou pôr no manager também.
E também pessoal, limitar CPU e memória, tá bom?
Então, de novo, é só você acompanhando o gráfico ali do portainer, bater o 100% CPU ou 100% de memória, é hora de vir aqui e dar um upgrade nele, tá?
E aqui pessoal, vocês vão configurar na parte do traffic, aquele endereço, né?
No meu caso do viewer, é o atendimento.agencia.com.br
Então aqui nesse endereço, pessoal, eu vou ter o meu portainer, eu vou ter o meu viewer rodando.
Então o meu builder, ele fica em meu bot editor, né?
E aqui no, o atendimento vai ficar aqui.
Eu até acho que eu coloquei aqui, ó, como bot editor, né?
Não é como o meu.
Deixa eu dar nadinha aqui, ó.
É, só bot editor, não é meu bot editor.
Deixa eu ajustar aqui no meu, no meu viewer, no meu builder.
Tirar o meu aqui, ó.
É só bot editor.
Fica bem atento, pessoal, na hora que vocês forem colocar aqui, como são dois endereços, confunde bastante, tá?
Então, verifica aí antes de vocês lançarem.
E aqui, pessoal, no viewer, é exatamente isso, né?
Ó, eu vou ter o meu viewer, vindo aqui, apontando para o atendimento.
Qualquer requisição que chegar em atendimento, agência 5, ele vai caminhar para esse serviço, na porta 3000, né?
Caso chegue como HTTP, ele dá um redirect para HTPS e eu vou usar o Let's Encrypt para gerar um SSL para ele.
Super simples, super fácil.
Agora, pessoal, vocês vão vir com muita atenção aqui, ó, com bastante atenção e vão selecionar todinha as variáveis de ambiente.
Embaixo do environment, ali, ó, e vão vir até depois aqui, ó, até antes do deploy.
Eu vou copiar aqui, eu vou vir aqui no viewer e eu vou colar aqui no viewer essas variáveis de ambiente.
Copiar e colar, pessoal, mas tem que copiar com muita atenção.
Não pode ficar nenhuma variável para trás, tá, gente?
Feito isso, pessoal, está pronto.
Tanto o seu stack do editor, quanto o seu stack do viewer estão prontinho.
Eles têm que ter as mesmas variáveis de ambiente igualzinho.
Luiz, fiz a mudança aqui em uma variável de ambiente.
Tem que vir aqui e mudar também, tá, gente?
Tem que ter igualzinho as variáveis de ambiente nos dois stacks.
Feito isso, é só fazer o deploy dele no servidor.
