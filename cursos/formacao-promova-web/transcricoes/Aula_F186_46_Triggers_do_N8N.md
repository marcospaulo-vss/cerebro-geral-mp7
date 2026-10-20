---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "5 Triggers e Webhook no N8N (Módulo Básico)"
tag: "#F186"
message_id: 188
tamanho_mb: 18.62
atualizado: 2026-10-19
---

# #F186 46. Triggers do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `5 Triggers e Webhook no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `18.62 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:22] Pessoal, aqui no N8N, aqui na interface dele, quando você criar um novo workflow, então por exemplo, eu vou vir aqui, eu vou criar um novo workflow, ele sempre vai mostrar para você que você tem que adicionar a primeira etapa, tá bom?
[00:22 - 00:49] Quando você clica nessa primeira etapa, ele mostra para você aqui, o que vai startar o seu workflow, o trigger é uma etapa que inicia o seu workflow, então é um gatilho que vai iniciar o seu workflow, ele tem aqui pessoal, várias maneiras, então ele vai ter um app event, que eu vou mostrar para vocês daqui a pouco um pouco mais sobre ele,
[00:49 - 01:18] ele tem o schedule, que é o seu workflow automaticamente rodado de tempos em tempos, ou quando chegar a um webhook, esse recurso aqui pessoal, ele é relativamente novo no N8N, que eles estão montando aqui uma interface para ter um formulário dentro do N8N, e através desse formulário você poder imputar informações no workflow, como é um recurso que está muito limitado ainda, eu não vou abordar o curso agora, assim que eles terminarem, porque é um recurso muito beta ainda, está disponível já, mas ainda é muito limitado,
[01:18 - 01:41] assim que melhorar, eu gravo aqui para vocês uma aula, tá bom? Mas é um recurso que vai ser muito legal, isso aqui vai ser muito, muito, muito importante, eu acho que no futuro, até mesmo para você poder rodar as suas próprias tomações internas aí, imagina por exemplo, pessoal que por algum motivo travou lá o meu hotmart, mas eu tive duas vendas de alunos, eu posso pegar o e-mail do cara, preencher um formulário no próprio N8N, que vai startar o workflow para mim,
[01:41 - 01:55] e eu vou colocar lá o cara no workflow, então é bem interessante. Tem o manual, que a gente já usou várias vezes aqui no curso, para poder iniciar o seu workflow em modo teste, para você poder desenvolver o seu workflow.
[01:55 - 02:14] Aqui também a gente vai ver mais para frente, na parte de modularização, que é você poder um workflow iniciar outro workflow, então você pode modularizar o seu N8N, então vai ter um workflow gigantão, você pode quebrar ele em duas ou três partes, ele vai virar três workflows, então tem um principal e outros secundários, tá?
[02:14 - 02:22] E tem aqui outras maneiras, tá pessoal, essas outras maneiras aqui, a gente vai ver daqui a pouquinho também como que funciona, tá?
[02:22 - 02:31] Mas é interessante entender pessoal, que a primeira etapa do seu workflow sempre vai ser um gatilho, sempre vai ser o item que vai iniciar ele, tá bom?
[02:31 - 02:33] E o N8N tem essas maneiras, né?
[02:33 - 02:44] De novo, ele vai ter os webhooks, que vocês vão ter aqui, que é esse cara aqui, ele vai ter o schedule, que seria para fazer o pooling, tá?
[02:44 - 02:54] E vai ter aqui alguns aplicativos que vão abrir um stream para você, o Redis tem stream, o Habit tem stream, tem vários outros sistemas aqui que também tem stream,
[02:54 - 03:00] que eles mantêm uma conexão o tempo inteiro aberta, para poder buscar informação lá e receber essa informação praticamente em tempo real, tá bom?
[03:00 - 03:07] Então é legal porque o N8N ao longo dos anos ele foi se adaptando e ele é realmente uma ferramenta fantástica pessoal!

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui no N8N, aqui na interface dele, quando você criar um novo workflow, então por exemplo, eu vou vir aqui, eu vou criar um novo workflow, ele sempre vai mostrar para você que você tem que adicionar a primeira etapa, tá bom?
Quando você clica nessa primeira etapa, ele mostra para você aqui, o que vai startar o seu workflow, o trigger é uma etapa que inicia o seu workflow, então é um gatilho que vai iniciar o seu workflow, ele tem aqui pessoal, várias maneiras, então ele vai ter um app event, que eu vou mostrar para vocês daqui a pouco um pouco mais sobre ele,
ele tem o schedule, que é o seu workflow automaticamente rodado de tempos em tempos, ou quando chegar a um webhook, esse recurso aqui pessoal, ele é relativamente novo no N8N, que eles estão montando aqui uma interface para ter um formulário dentro do N8N, e através desse formulário você poder imputar informações no workflow, como é um recurso que está muito limitado ainda, eu não vou abordar o curso agora, assim que eles terminarem, porque é um recurso muito beta ainda, está disponível já, mas ainda é muito limitado,
assim que melhorar, eu gravo aqui para vocês uma aula, tá bom? Mas é um recurso que vai ser muito legal, isso aqui vai ser muito, muito, muito importante, eu acho que no futuro, até mesmo para você poder rodar as suas próprias tomações internas aí, imagina por exemplo, pessoal que por algum motivo travou lá o meu hotmart, mas eu tive duas vendas de alunos, eu posso pegar o e-mail do cara, preencher um formulário no próprio N8N, que vai startar o workflow para mim,
e eu vou colocar lá o cara no workflow, então é bem interessante. Tem o manual, que a gente já usou várias vezes aqui no curso, para poder iniciar o seu workflow em modo teste, para você poder desenvolver o seu workflow.
Aqui também a gente vai ver mais para frente, na parte de modularização, que é você poder um workflow iniciar outro workflow, então você pode modularizar o seu N8N, então vai ter um workflow gigantão, você pode quebrar ele em duas ou três partes, ele vai virar três workflows, então tem um principal e outros secundários, tá?
E tem aqui outras maneiras, tá pessoal, essas outras maneiras aqui, a gente vai ver daqui a pouquinho também como que funciona, tá?
Mas é interessante entender pessoal, que a primeira etapa do seu workflow sempre vai ser um gatilho, sempre vai ser o item que vai iniciar ele, tá bom?
E o N8N tem essas maneiras, né?
De novo, ele vai ter os webhooks, que vocês vão ter aqui, que é esse cara aqui, ele vai ter o schedule, que seria para fazer o pooling, tá?
E vai ter aqui alguns aplicativos que vão abrir um stream para você, o Redis tem stream, o Habit tem stream, tem vários outros sistemas aqui que também tem stream,
que eles mantêm uma conexão o tempo inteiro aberta, para poder buscar informação lá e receber essa informação praticamente em tempo real, tá bom?
Então é legal porque o N8N ao longo dos anos ele foi se adaptando e ele é realmente uma ferramenta fantástica pessoal!
