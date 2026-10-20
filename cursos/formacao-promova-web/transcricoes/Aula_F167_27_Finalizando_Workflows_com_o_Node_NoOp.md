---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "3 Fundamentos dos Core Nodes do N8N (Módulo Básico)"
tag: "#F167"
message_id: 169
tamanho_mb: 21.52
atualizado: 2026-10-19
---

# #F167 27. Finalizando Workflows com o Node NoOp

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `3 Fundamentos dos Core Nodes do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `21.52 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:22] Pessoal, uma outra situação também que eu acho que é importante que vocês façam, assim como aquele node, o stop e o horário, não é obrigatório utilizar, mas é altamente recomendado que vocês usem, esse cara aqui também é interessante, por questão de organização.
[00:22 - 00:51] O N8N, pessoal, tem esse node aqui, que é o Noop, Nooperation, Do Notting, então esse cara aqui, pessoal, esse node, esse node aqui, o Noop, ele não faz nada, ele é um placebo que vai ficar ali, eu recomendo, pessoal, que vocês coloquem ele em duas situações, quando vocês tendem a usar esse espaço para ter um node, então, Luiz, em algum momento, cara, eu vou colocar um node aqui, eu vou colocar um outro node aqui,
[00:51 - 01:20] Eu faço isso, pessoal, às vezes eu não tenho a integração de alguma coisa, mas eu já deixo ali o espacinho dele reservado, e eu também uso ele no meu dia a dia como último node, porque eu tenho uma regra que é a seguinte, pessoal, eu não terminei um workflow, eu não coloco ele no final, os workflows que tem esse cara no final, eu sei que eu concluí de produzir ele, então assim, se o meu workflow tem o Noop no final dele, significa que eu não tenho mais que mexer nele, então, está inacabado,
[01:20 - 01:31] Não tenho Noop, está pronto, tenho Noop, é uma regrinha interna que eu uso, os clientes gostam também de saber isso aí, porque é uma comunicação, ó cara, o que você, ele sabe, que se tiver esse cara aqui no final, acabou, entendeu?
[01:32 - 01:37] O Luiz já mexeu, se eu não tiver esse cara no final aqui, eu estou mexendo naquele workflow ainda, tá?
[01:38 - 01:46] E ele não faz nada pessoal, ele é um node muito louco assim, porque a ideia dele era realmente você marcar espaço no seu workflow, tá?
[01:47 - 02:00] E às vezes você quer criar, você quer definir também que o seu workflow chegou no final, eu acho que deveria ter um node end, sabe, um node final, acabou, acabou, acabou limpo, vamos dizer assim.
[02:00 - 02:05] Porque pessoal, o node end, ele é feito por programadores, pra programadores, né?
[02:06 - 02:13] O core dele foi esse, ao longo do tempo ele foi mudando, ele foi indo mais pro universo low code, mas o início dele não foi esse, né?
[02:13 - 02:24] Então assim, pro cara, pro cara mais roots, mais raiz, quem aqui já trabalha com Linux sabe que tudo que você roda tem que ter um retorno, né?
[02:24 - 02:30] Então assim, nesse caso aqui pessoal, o workflow, ele vai acabar com sucesso ou ele vai acabar com falha, tá?
[02:31 - 02:37] Então vocês viram lá um node que termina o workflow com falha, e esse daqui é um node que termina o workflow com sucesso, tá?
[02:37 - 02:46] Então, é totalmente opcional, eu deixei ele no final do curso pra vocês aqui, mas eu acho que é legal pessoal, fica interessante, né?
[02:46 - 02:49] Você colocar aqui, né? Você vem aqui e coloca, né? No caso do nome dele, né?
[02:49 - 02:50] Vem aqui e fala assim, ó.
[02:53 - 02:53] Terminou.
[02:56 - 02:57] Basicamente é esse daqui mesmo, assim ó.
[02:57 - 02:58] Beleza, terminou.
[02:58 - 03:04] Então o último node já terminou, não faz nada, ele não placebão, ele não consome memória, não faz nada mesmo, literalmente não faz nada.
[03:04 - 03:13] Ele não tem nem código dentro desse node aqui, mas pelo menos ficou assim, visualmente, ficou interessante saber que esse node aqui terminou, tá gente?
[03:13 - 03:18] Então eu acho que é legal a gente ter essa conversa aqui e vocês terem essa noção, né?
[03:18 - 03:21] Que existe isso no NHN, tá?
[03:21 - 03:23] Esse node aqui que não faz nada.
[03:24 - 03:25] Inclusive eu acho legal o nome dele, né?
[03:25 - 03:26] Que é o Do Notting.
[03:29 - 03:31] No Operation Do Notting, né?
[03:31 - 03:34] É um nome bem interessante, assim, pro node, né?
[03:34 - 03:44] Mas se vocês puderem organizar melhor os seus workflows, você no futuro vai ficar feliz e quem mais olhar o seu workflow também vai ficar mais entendido.
[03:45 - 03:49] Que ó, beleza, terminou, chegou no fim aqui e beleza, acabou o workflow, tá pessoal?
[03:50 - 03:54] Então é mais uma dica de documentação, é mais uma dica ali de padronização pra vocês, tá?
[03:54 - 03:58] Não é obrigado a utilizar ele, mas se puder utilizar, eu acho que fica bem legal.
[03:59 - 04:00] Tá?

---

## 📄 Transcrição Integral Contínua

Pessoal, uma outra situação também que eu acho que é importante que vocês façam, assim como aquele node, o stop e o horário, não é obrigatório utilizar, mas é altamente recomendado que vocês usem, esse cara aqui também é interessante, por questão de organização.
O N8N, pessoal, tem esse node aqui, que é o Noop, Nooperation, Do Notting, então esse cara aqui, pessoal, esse node, esse node aqui, o Noop, ele não faz nada, ele é um placebo que vai ficar ali, eu recomendo, pessoal, que vocês coloquem ele em duas situações, quando vocês tendem a usar esse espaço para ter um node, então, Luiz, em algum momento, cara, eu vou colocar um node aqui, eu vou colocar um outro node aqui,
Eu faço isso, pessoal, às vezes eu não tenho a integração de alguma coisa, mas eu já deixo ali o espacinho dele reservado, e eu também uso ele no meu dia a dia como último node, porque eu tenho uma regra que é a seguinte, pessoal, eu não terminei um workflow, eu não coloco ele no final, os workflows que tem esse cara no final, eu sei que eu concluí de produzir ele, então assim, se o meu workflow tem o Noop no final dele, significa que eu não tenho mais que mexer nele, então, está inacabado,
Não tenho Noop, está pronto, tenho Noop, é uma regrinha interna que eu uso, os clientes gostam também de saber isso aí, porque é uma comunicação, ó cara, o que você, ele sabe, que se tiver esse cara aqui no final, acabou, entendeu?
O Luiz já mexeu, se eu não tiver esse cara no final aqui, eu estou mexendo naquele workflow ainda, tá?
E ele não faz nada pessoal, ele é um node muito louco assim, porque a ideia dele era realmente você marcar espaço no seu workflow, tá?
E às vezes você quer criar, você quer definir também que o seu workflow chegou no final, eu acho que deveria ter um node end, sabe, um node final, acabou, acabou, acabou limpo, vamos dizer assim.
Porque pessoal, o node end, ele é feito por programadores, pra programadores, né?
O core dele foi esse, ao longo do tempo ele foi mudando, ele foi indo mais pro universo low code, mas o início dele não foi esse, né?
Então assim, pro cara, pro cara mais roots, mais raiz, quem aqui já trabalha com Linux sabe que tudo que você roda tem que ter um retorno, né?
Então assim, nesse caso aqui pessoal, o workflow, ele vai acabar com sucesso ou ele vai acabar com falha, tá?
Então vocês viram lá um node que termina o workflow com falha, e esse daqui é um node que termina o workflow com sucesso, tá?
Então, é totalmente opcional, eu deixei ele no final do curso pra vocês aqui, mas eu acho que é legal pessoal, fica interessante, né?
Você colocar aqui, né? Você vem aqui e coloca, né? No caso do nome dele, né?
Vem aqui e fala assim, ó.
Terminou.
Basicamente é esse daqui mesmo, assim ó.
Beleza, terminou.
Então o último node já terminou, não faz nada, ele não placebão, ele não consome memória, não faz nada mesmo, literalmente não faz nada.
Ele não tem nem código dentro desse node aqui, mas pelo menos ficou assim, visualmente, ficou interessante saber que esse node aqui terminou, tá gente?
Então eu acho que é legal a gente ter essa conversa aqui e vocês terem essa noção, né?
Que existe isso no NHN, tá?
Esse node aqui que não faz nada.
Inclusive eu acho legal o nome dele, né?
Que é o Do Notting.
No Operation Do Notting, né?
É um nome bem interessante, assim, pro node, né?
Mas se vocês puderem organizar melhor os seus workflows, você no futuro vai ficar feliz e quem mais olhar o seu workflow também vai ficar mais entendido.
Que ó, beleza, terminou, chegou no fim aqui e beleza, acabou o workflow, tá pessoal?
Então é mais uma dica de documentação, é mais uma dica ali de padronização pra vocês, tá?
Não é obrigado a utilizar ele, mas se puder utilizar, eu acho que fica bem legal.
Tá?
