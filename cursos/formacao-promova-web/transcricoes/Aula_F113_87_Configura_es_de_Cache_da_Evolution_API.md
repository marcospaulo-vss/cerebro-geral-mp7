---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "7. Setup Evolution API 2"
tag: "#F113"
message_id: 115
tamanho_mb: 38.45
atualizado: 2026-10-19
---

# #F113 87. Configurações de Cache da Evolution API

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `7. Setup Evolution API 2`
- **Tamanho do Arquivo Original:** `38.45 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:27] Pessoal, avancei um pouquinho o stack, só para poder pegar essa pegada que ainda é das variáveis de ambiente de configuração, não de integração, que é o seguinte, eu tenho aqui o Redis, pode ver pessoal, que o meu Redis está configurado como True, eu recomendo demais que vocês usem o Redis, eu não sei dizer pessoal, se eu consigo usar Evolution sem o Redis, eu acredito que ele é obrigatório,
[00:27 - 00:55] eu acredito que ele é obrigatório, mas em todo caso, mesmo que ele não fosse obrigatório, vamos utilizar o Redis, e aqui pessoal é assim, eu vou colocar no meu Redis Enable como True, o meu Redis URI vai ser Redis 2.0, o nome do serviço, então aqui no meu servidor, aqui no meu servidor, no meu stack, eu vou ter aqui o Redis, olha o nome dele aqui, o nome dele é Redis também, então eu vou vir aqui, vou colocar,
[00:55 - 01:08] Redis, dois pontos, a porta, barra, o banco de dados, é um índice de 0 a 9, tá, você pode ter mais, mas vamos considerar 0 a 9 que está dentro da faixa aceitável, quer dizer o que?
[01:08 - 01:27] Luiz, nesse servidor, eu tenho mais de uma instalação da Evolution, então pessoal, uma instalação fica no banco 1, a outra instalação fica no banco 2, tá, os bancos são numerados, não tem nome, no Redis é um índice de 0 a 9, tá, então, Luiz, tenho 5 instalações da Evolution, 5,
[01:27 - 01:41] no servidorzão grande que eu tenho aqui, beleza, cada instalação então, eles podem até utilizar o mesmo Redis, mas cada uma no seu banco, para não conflitar ali as chaves, para que ele não conflite instâncias, para que não vire bagunça,
[01:42 - 01:51] então você aí que vai usar uma Evolution só no servidor, não precisa se preocupar com isso daqui, mas você que vai usar mais de um, tem que ficar atento com esse número do banco aqui, tá,
[01:51 - 02:00] mesma coisa pessoal, o prefixo, nesse caso, eu vou dar para vocês, caso vocês forem utilizar o mesmo banco, que eu não recomendo, mas caso vocês queiram fazer isso,
[02:00 - 02:09] você vai poder vir aqui e configurar o prefixo, mas cada instalação sua, vai ter que ter o próprio prefixo, eu ainda prefiro utilizar banco separado,
[02:09 - 02:17] mas existe a possibilidade de usar um banco só, separando logicamente ali as aplicações por prefixo, tá,
[02:18 - 02:25] aqui pessoal, você também pode utilizar o Redis, para salvar informações das instâncias, tá, eu vou dizer para vocês que não precisa,
[02:25 - 02:30] isso aqui é um ponto que eu quero deixar claro para vocês, tá, sendo transparente com vocês aqui, que é para análise,
[02:31 - 02:39] vamos começar assim, vamos colocar esse falso nos dois, no cache local, e vamos colocar o falso no Redis instâncias,
[02:39 - 02:44] porque pessoal, a Evolution é nova, a gente não tem essa informação ainda em produção, da galera usando no dia a dia,
[02:45 - 02:52] se a gente ver que está sobrecarregando o banco, a gente pode vir aqui como True, mas é um teste que vai ter que ser com o tempo,
[02:52 - 02:57] a gente vai ter que rodar a Evolution, fazer uma, duas, três, dez, vinte instalações de Evolution,
[02:58 - 03:02] aprender esse comportamento dela, como é que ela funciona agora, do mundo real mesmo,
[03:02 - 03:07] agora que ela saiu aqui do laboratório e foi de vez para a rua, né, a gente poderia ver,
[03:07 - 03:14] mas de início, pessoal, vamos começar como falso aqui, tá, depois com o tempo, se precisar, a gente põe como True
[03:14 - 03:19] e vê como é que as coisas vão funcionar, tá bom, então de novo, pessoal, tem que ter um Redis funcionando no seu servidor,
[03:20 - 03:26] se você criou um outro Redis, nomeou o seu Redis, sempre tem que vir aqui e pegar o nome que você deu para o seu Redis
[03:26 - 03:31] e colocar aqui, ó, nesse lugarzinho aqui, ó, não é aqui nesse daqui, tá, é nesse daqui, ó,
[03:31 - 03:35] perto dos dois pontos e a porta aqui, tá bom, no meu caso ele chama Redis mesmo, tá,
[03:36 - 03:39] aconselho demais vocês usarem aqui o Redis.

---

## 📄 Transcrição Integral Contínua

Pessoal, avancei um pouquinho o stack, só para poder pegar essa pegada que ainda é das variáveis de ambiente de configuração, não de integração, que é o seguinte, eu tenho aqui o Redis, pode ver pessoal, que o meu Redis está configurado como True, eu recomendo demais que vocês usem o Redis, eu não sei dizer pessoal, se eu consigo usar Evolution sem o Redis, eu acredito que ele é obrigatório,
eu acredito que ele é obrigatório, mas em todo caso, mesmo que ele não fosse obrigatório, vamos utilizar o Redis, e aqui pessoal é assim, eu vou colocar no meu Redis Enable como True, o meu Redis URI vai ser Redis 2.0, o nome do serviço, então aqui no meu servidor, aqui no meu servidor, no meu stack, eu vou ter aqui o Redis, olha o nome dele aqui, o nome dele é Redis também, então eu vou vir aqui, vou colocar,
Redis, dois pontos, a porta, barra, o banco de dados, é um índice de 0 a 9, tá, você pode ter mais, mas vamos considerar 0 a 9 que está dentro da faixa aceitável, quer dizer o que?
Luiz, nesse servidor, eu tenho mais de uma instalação da Evolution, então pessoal, uma instalação fica no banco 1, a outra instalação fica no banco 2, tá, os bancos são numerados, não tem nome, no Redis é um índice de 0 a 9, tá, então, Luiz, tenho 5 instalações da Evolution, 5,
no servidorzão grande que eu tenho aqui, beleza, cada instalação então, eles podem até utilizar o mesmo Redis, mas cada uma no seu banco, para não conflitar ali as chaves, para que ele não conflite instâncias, para que não vire bagunça,
então você aí que vai usar uma Evolution só no servidor, não precisa se preocupar com isso daqui, mas você que vai usar mais de um, tem que ficar atento com esse número do banco aqui, tá,
mesma coisa pessoal, o prefixo, nesse caso, eu vou dar para vocês, caso vocês forem utilizar o mesmo banco, que eu não recomendo, mas caso vocês queiram fazer isso,
você vai poder vir aqui e configurar o prefixo, mas cada instalação sua, vai ter que ter o próprio prefixo, eu ainda prefiro utilizar banco separado,
mas existe a possibilidade de usar um banco só, separando logicamente ali as aplicações por prefixo, tá,
aqui pessoal, você também pode utilizar o Redis, para salvar informações das instâncias, tá, eu vou dizer para vocês que não precisa,
isso aqui é um ponto que eu quero deixar claro para vocês, tá, sendo transparente com vocês aqui, que é para análise,
vamos começar assim, vamos colocar esse falso nos dois, no cache local, e vamos colocar o falso no Redis instâncias,
porque pessoal, a Evolution é nova, a gente não tem essa informação ainda em produção, da galera usando no dia a dia,
se a gente ver que está sobrecarregando o banco, a gente pode vir aqui como True, mas é um teste que vai ter que ser com o tempo,
a gente vai ter que rodar a Evolution, fazer uma, duas, três, dez, vinte instalações de Evolution,
aprender esse comportamento dela, como é que ela funciona agora, do mundo real mesmo,
agora que ela saiu aqui do laboratório e foi de vez para a rua, né, a gente poderia ver,
mas de início, pessoal, vamos começar como falso aqui, tá, depois com o tempo, se precisar, a gente põe como True
e vê como é que as coisas vão funcionar, tá bom, então de novo, pessoal, tem que ter um Redis funcionando no seu servidor,
se você criou um outro Redis, nomeou o seu Redis, sempre tem que vir aqui e pegar o nome que você deu para o seu Redis
e colocar aqui, ó, nesse lugarzinho aqui, ó, não é aqui nesse daqui, tá, é nesse daqui, ó,
perto dos dois pontos e a porta aqui, tá bom, no meu caso ele chama Redis mesmo, tá,
aconselho demais vocês usarem aqui o Redis.
