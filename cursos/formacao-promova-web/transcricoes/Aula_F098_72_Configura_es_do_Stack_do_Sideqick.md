---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "6. Chatwoot"
tag: "#F098"
message_id: 100
tamanho_mb: 60.03
atualizado: 2026-10-19
---

# #F098 72. Configurações do Stack do Sideqick

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `6. Chatwoot`
- **Tamanho do Arquivo Original:** `60.03 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Uma vez que eu configurei então o stack do admin, é hora de eu configurar o stack do sidekick, que é o que vai fazer o trabalho em segundo plano aqui do Chatwooch.
[00:10 - 00:23] Então eu vou criar esse serviço chamado Chatwooch Sidekick, eu vou usar a mesma imagem, e aqui pessoal, a mesma regrinha de todos os sistemas, a mesma imagem que você fixou aqui, você vai ter que fixar aqui também.
[00:23 - 00:30] Então eu não posso rodar uma parte do Chatwooch numa versão, outra parte, outra versão, sempre a mesma versão, tá?
[00:30 - 00:35] Então o que você colocou aqui no admin, você vai colocar também aqui no sidekick, tá?
[00:35 - 00:44] Pode ver pessoal, que o command dele é um pouco diferente, ó, aqui eu inicio o Rails, né, inicio o Puma, o servidor web do Rails, aqui não, aqui eu inicio o sidekick,
[00:44 - 00:53] e no caso aqui eu não tenho o entry point no sidekick, tá? Então essa, basicamente é só essa diferença que vai ter de um para o outro aí, tá?
[00:53 - 00:59] Então eu defini aqui o volume, né, o mesmo volume que eu defini no admin, defini a rede também, tá?
[01:00 - 01:05] Aqui embaixo pessoal, daqui a pouquinho eu vou copiar as variáveis de ambiente, que são iguais as variáveis de ambiente dos dois.
[01:05 - 01:15] Aqui pessoal, no deploy, eu vou rodar ele no modo replicado, eu poderia ter mais réplicas, até pus aqui ó, geralmente é só uma réplica mesmo,
[01:16 - 01:19] e você vai ficar liberando recurso pra ele, CPU e memória, tá?
[01:19 - 01:27] Você pode pôr ele pra rodar aí em algum outro worker, e eu recomendo que você deixe ele, né, na mesma máquina aí que você vai rodar o admin,
[01:27 - 01:32] até pra ficar mais organizado ali, mas você pode distribuir normal o admin numa máquina, o worker na outra.
[01:32 - 01:37] Por que que eu posso fazer isso pessoal? Porque eu tô usando o Minion, eu não estou usando o volume.
[01:37 - 01:50] Se eu não usasse o Minion, eu teria que, como obrigatoriedade, rodar tanto o admin quanto o sidekick no mesmo lugar ali, né, então fica atento a esse detalhezinho aí, tá?
[01:50 - 01:57] Aqui pessoal, eu coloquei um limite de uma CPU e um giga de memória, você vai ter que definir isso daí, tá bom?
[01:57 - 02:05] Então, com o passar do tempo, vai ter que acompanhar ele, é um bom início pra começar, mas conforme você for criando caixa de entrada, colocando a tendente,
[02:05 - 02:09] a tendência é você vir aqui também e aumentar esses limites, tá bom?
[02:09 - 02:18] E aqui pessoal, com bastante atenção, com toda a calma do mundo, eu vou copiar todas as variáveis de ambiente que eu já configurei aqui no meu admin,
[02:18 - 02:29] então vocês vão copiar só as variáveis, né, ó, então olha só, até o storage força local pad style, e aqui ó, embaixo do environment ali, ó,
[02:29 - 02:40] eu vou copiar aqui, e eu vou colar aqui no meu sidekick, e tá prontinho, tá configurado aqui o nosso chatroot sidekick, né,
[02:40 - 02:44] que é o serviço que faz todo o trabalho em segundo plano dele.
[02:44 - 02:51] Super simples, super fácil, só faz com bastante atenção, pra não errar nenhuma linhazinha ali, tá?

---

## 📄 Transcrição Integral Contínua

Uma vez que eu configurei então o stack do admin, é hora de eu configurar o stack do sidekick, que é o que vai fazer o trabalho em segundo plano aqui do Chatwooch.
Então eu vou criar esse serviço chamado Chatwooch Sidekick, eu vou usar a mesma imagem, e aqui pessoal, a mesma regrinha de todos os sistemas, a mesma imagem que você fixou aqui, você vai ter que fixar aqui também.
Então eu não posso rodar uma parte do Chatwooch numa versão, outra parte, outra versão, sempre a mesma versão, tá?
Então o que você colocou aqui no admin, você vai colocar também aqui no sidekick, tá?
Pode ver pessoal, que o command dele é um pouco diferente, ó, aqui eu inicio o Rails, né, inicio o Puma, o servidor web do Rails, aqui não, aqui eu inicio o sidekick,
e no caso aqui eu não tenho o entry point no sidekick, tá? Então essa, basicamente é só essa diferença que vai ter de um para o outro aí, tá?
Então eu defini aqui o volume, né, o mesmo volume que eu defini no admin, defini a rede também, tá?
Aqui embaixo pessoal, daqui a pouquinho eu vou copiar as variáveis de ambiente, que são iguais as variáveis de ambiente dos dois.
Aqui pessoal, no deploy, eu vou rodar ele no modo replicado, eu poderia ter mais réplicas, até pus aqui ó, geralmente é só uma réplica mesmo,
e você vai ficar liberando recurso pra ele, CPU e memória, tá?
Você pode pôr ele pra rodar aí em algum outro worker, e eu recomendo que você deixe ele, né, na mesma máquina aí que você vai rodar o admin,
até pra ficar mais organizado ali, mas você pode distribuir normal o admin numa máquina, o worker na outra.
Por que que eu posso fazer isso pessoal? Porque eu tô usando o Minion, eu não estou usando o volume.
Se eu não usasse o Minion, eu teria que, como obrigatoriedade, rodar tanto o admin quanto o sidekick no mesmo lugar ali, né, então fica atento a esse detalhezinho aí, tá?
Aqui pessoal, eu coloquei um limite de uma CPU e um giga de memória, você vai ter que definir isso daí, tá bom?
Então, com o passar do tempo, vai ter que acompanhar ele, é um bom início pra começar, mas conforme você for criando caixa de entrada, colocando a tendente,
a tendência é você vir aqui também e aumentar esses limites, tá bom?
E aqui pessoal, com bastante atenção, com toda a calma do mundo, eu vou copiar todas as variáveis de ambiente que eu já configurei aqui no meu admin,
então vocês vão copiar só as variáveis, né, ó, então olha só, até o storage força local pad style, e aqui ó, embaixo do environment ali, ó,
eu vou copiar aqui, e eu vou colar aqui no meu sidekick, e tá prontinho, tá configurado aqui o nosso chatroot sidekick, né,
que é o serviço que faz todo o trabalho em segundo plano dele.
Super simples, super fácil, só faz com bastante atenção, pra não errar nenhuma linhazinha ali, tá?
