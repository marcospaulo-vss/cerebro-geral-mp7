---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "12 Tratamento de Erros no N8N (Módulo Intermediário)"
tag: "#F275"
message_id: 277
tamanho_mb: 89.41
atualizado: 2026-10-19
---

# #F275 143. Estratégia de Armazenar Erros

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `12 Tratamento de Erros no N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `89.41 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:25] E a última dica que eu dou para vocês, pessoal, em relação ao tratamento de erro, aqui nesse caso, por exemplo, eu estou buscando informação aqui de um HTP, mas é muito comum que você coloque um node do MongoDB, por exemplo, e pode ver que quando você põe o node do MongoDB, você vai fazer uma cópia desse dado, você está salvando no banco de dados uma cópia da informação ali.
[00:26 - 00:55] E aí você coloca numa fila, você salva no MongoDB, coloca na fila, lá no final da fila, se deu tudo certo, você vai lá e apaga aquele dado do MongoDB, porque daí você fica, ah Luiz, toda informação que passar aqui, eu tenho uma cópia salva no banco, caso dê certo, eu removo essa cópia, ou então eu vou lá e marco num campinho lá que deu sucesso, caso na hora de executar aquele ali dê erro, eu posto no banco lá e marcar que deu erro.
[00:55 - 01:00] Fica muito mais prático para você poder trabalhar e gerenciar os seus workflows.
[01:01 - 01:08] Então é uma outra abordagem que você tem, você vai tratar as exceções, mas você vai sempre no começo do workflow salvar a cópia.
[01:09 - 01:18] Conforme você for processando as informações no seu workflow, você vai atualizando o status dessa cópia, através do ID dela, algum identificador que tem ali.
[01:18 - 01:24] Faz o curso do MongoDB que você vai ver como é que é fácil armazenar a informação lá e atualizar a informação lá.
[01:24 - 01:28] E aí você consegue ter um controle de em que parte que parou.
[01:29 - 01:35] Ah Luiz, meu workflow faz três coisas com a informação, então eu fiz a primeira, fui no Mongo lá e salvei que eu fiz a primeira com sucesso.
[01:35 - 01:41] Fiz a segunda, fui no Mongo, marquei que eu fiz a terceira e deu erro, então eu vou marcar no Mongo lá que está errado.
[01:42 - 01:48] Então você consegue até montar um painelzinho no AppSmit, ou você vai ter uma cópia dessa informação, né?
[01:48 - 01:52] Para que você tenha lá os dados que depois você pode processar de alguma maneira, né?
[01:53 - 01:55] Então pessoal, também é uma outra abordagem a se pensar.
[01:56 - 01:58] Fazer esse cache, fazer esse backup da informação.
[01:59 - 02:04] Chegou a informação no WebHawk, buscou de um algum node, salva no MongoDB.
[02:05 - 02:08] Quando você terminar o seu workflow, você vai lá e remove do MongoDB.
[02:08 - 02:10] Pelo menos você vai ter uma cópia do que deu errado.
[02:11 - 02:13] O NTN não salva isso para você, ele salva no banco interno dele.
[02:14 - 02:15] Mas você não tem acesso a isso.
[02:16 - 02:21] Para você ter acesso a isso, eu recomendo muito que você armazene ele no MongoDB.
[02:21 - 02:25] Então fica muito mais prático para você lidar aí com as exceções.
[02:26 - 02:26] Um abraço, pessoal!

---

## 📄 Transcrição Integral Contínua

E a última dica que eu dou para vocês, pessoal, em relação ao tratamento de erro, aqui nesse caso, por exemplo, eu estou buscando informação aqui de um HTP, mas é muito comum que você coloque um node do MongoDB, por exemplo, e pode ver que quando você põe o node do MongoDB, você vai fazer uma cópia desse dado, você está salvando no banco de dados uma cópia da informação ali.
E aí você coloca numa fila, você salva no MongoDB, coloca na fila, lá no final da fila, se deu tudo certo, você vai lá e apaga aquele dado do MongoDB, porque daí você fica, ah Luiz, toda informação que passar aqui, eu tenho uma cópia salva no banco, caso dê certo, eu removo essa cópia, ou então eu vou lá e marco num campinho lá que deu sucesso, caso na hora de executar aquele ali dê erro, eu posto no banco lá e marcar que deu erro.
Fica muito mais prático para você poder trabalhar e gerenciar os seus workflows.
Então é uma outra abordagem que você tem, você vai tratar as exceções, mas você vai sempre no começo do workflow salvar a cópia.
Conforme você for processando as informações no seu workflow, você vai atualizando o status dessa cópia, através do ID dela, algum identificador que tem ali.
Faz o curso do MongoDB que você vai ver como é que é fácil armazenar a informação lá e atualizar a informação lá.
E aí você consegue ter um controle de em que parte que parou.
Ah Luiz, meu workflow faz três coisas com a informação, então eu fiz a primeira, fui no Mongo lá e salvei que eu fiz a primeira com sucesso.
Fiz a segunda, fui no Mongo, marquei que eu fiz a terceira e deu erro, então eu vou marcar no Mongo lá que está errado.
Então você consegue até montar um painelzinho no AppSmit, ou você vai ter uma cópia dessa informação, né?
Para que você tenha lá os dados que depois você pode processar de alguma maneira, né?
Então pessoal, também é uma outra abordagem a se pensar.
Fazer esse cache, fazer esse backup da informação.
Chegou a informação no WebHawk, buscou de um algum node, salva no MongoDB.
Quando você terminar o seu workflow, você vai lá e remove do MongoDB.
Pelo menos você vai ter uma cópia do que deu errado.
O NTN não salva isso para você, ele salva no banco interno dele.
Mas você não tem acesso a isso.
Para você ter acesso a isso, eu recomendo muito que você armazene ele no MongoDB.
Então fica muito mais prático para você lidar aí com as exceções.
Um abraço, pessoal!
