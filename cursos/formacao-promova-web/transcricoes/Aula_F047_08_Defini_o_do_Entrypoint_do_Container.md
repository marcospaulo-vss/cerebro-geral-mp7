---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "1 Estrutura do Stack do Swarm"
tag: "#F047"
message_id: 49
tamanho_mb: 47.31
atualizado: 2026-10-19
---

# #F047 08. Definição do Entrypoint do Container

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `1 Estrutura do Stack do Swarm`
- **Tamanho do Arquivo Original:** `47.31 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Pessoal, um componente que é, ele ao mesmo tempo ele é importante e ele é opcional, são esses dois aqui ó, Entry Point e Command
[00:09 - 00:20] Então basicamente é o seguinte pessoal, uma imagem do Docker, ela representa uma aplicação, então você vai ter lá a imagem do N8N
[00:20 - 00:25] Lá dentro tem o executável do N8N, tem a aplicação N8N
[00:25 - 00:32] E para você iniciar uma aplicação, geralmente você inicia uma aplicação rodando um comando
[00:32 - 00:37] E aí depende pessoal, de como que a imagem foi feita
[00:37 - 00:45] Cada vez mais está se padronizando para que você não precise especificar nem o Entry Point, nem o Host Name
[00:45 - 00:47] Nem o Entry Point, nem o Command
[00:47 - 00:49] Então é importante entender isso
[00:49 - 00:53] Porque eu falei, eles são ao mesmo tempo importantes e opcionais
[00:53 - 00:56] Por que pessoal? Porque quem montou a imagem
[00:56 - 00:59] Pode já ter fixado ali o Command
[00:59 - 01:01] Então eu não preciso colocar nada
[01:01 - 01:04] Geralmente eu coloco um Command ou um Entry Point
[01:04 - 01:07] Quando eu quero alterar alguma coisa
[01:07 - 01:11] Ou eu quero passar um parâmetro que não é o parâmetro padrão
[01:11 - 01:13] Que já vem na imagem, tá bom?
[01:13 - 01:16] A gente vai ver isso pessoal, quando for instalar o banco de dados
[01:16 - 01:17] O N8N é assim
[01:17 - 01:20] O Chatwood também tem algumas opções ali em relação a isso
[01:20 - 01:22] Então é comum ter
[01:22 - 01:27] Então o Entry Point pessoal, ele vai ser qual que é o executável
[01:27 - 01:30] Qual vai ser o comando que vai ser executado na minha aplicação
[01:30 - 01:36] E o Command são parâmetros que você passa para esse executável, tá bom?
[01:37 - 01:41] Então por exemplo, no N8N a gente não especifica um Entry Point
[01:41 - 01:43] A gente só especifica um Command
[01:43 - 01:46] Algumas aplicações eu poderia não especificar nada
[01:46 - 01:48] Porque já tem padrão na imagem
[01:48 - 01:50] Então conforme a gente for avançando no curso
[01:50 - 01:53] Eu for explicando cada uma das aplicações
[01:53 - 01:55] Vocês vão ver se precisa ou não colocar o Entry Point
[01:55 - 02:00] E quais são as opções que vocês colocam tanto no Entry Point quanto no Command
[02:00 - 02:03] Mas basicamente o Entry Point ele é o executável
[02:03 - 02:06] Ele é a aplicação e o comando são parâmetros
[02:06 - 02:11] Geralmente parâmetros de configuração que você passa para essa aplicação
[02:11 - 02:15] Então vocês vão notar que tem stack que tem, tem stack que não tem
[02:15 - 02:17] Mas é importante entender para que que funciona
[02:17 - 02:19] É através dele, desses dois componentes
[02:19 - 02:22] Que a sua aplicação ela é executada

---

## 📄 Transcrição Integral Contínua

Pessoal, um componente que é, ele ao mesmo tempo ele é importante e ele é opcional, são esses dois aqui ó, Entry Point e Command
Então basicamente é o seguinte pessoal, uma imagem do Docker, ela representa uma aplicação, então você vai ter lá a imagem do N8N
Lá dentro tem o executável do N8N, tem a aplicação N8N
E para você iniciar uma aplicação, geralmente você inicia uma aplicação rodando um comando
E aí depende pessoal, de como que a imagem foi feita
Cada vez mais está se padronizando para que você não precise especificar nem o Entry Point, nem o Host Name
Nem o Entry Point, nem o Command
Então é importante entender isso
Porque eu falei, eles são ao mesmo tempo importantes e opcionais
Por que pessoal? Porque quem montou a imagem
Pode já ter fixado ali o Command
Então eu não preciso colocar nada
Geralmente eu coloco um Command ou um Entry Point
Quando eu quero alterar alguma coisa
Ou eu quero passar um parâmetro que não é o parâmetro padrão
Que já vem na imagem, tá bom?
A gente vai ver isso pessoal, quando for instalar o banco de dados
O N8N é assim
O Chatwood também tem algumas opções ali em relação a isso
Então é comum ter
Então o Entry Point pessoal, ele vai ser qual que é o executável
Qual vai ser o comando que vai ser executado na minha aplicação
E o Command são parâmetros que você passa para esse executável, tá bom?
Então por exemplo, no N8N a gente não especifica um Entry Point
A gente só especifica um Command
Algumas aplicações eu poderia não especificar nada
Porque já tem padrão na imagem
Então conforme a gente for avançando no curso
Eu for explicando cada uma das aplicações
Vocês vão ver se precisa ou não colocar o Entry Point
E quais são as opções que vocês colocam tanto no Entry Point quanto no Command
Mas basicamente o Entry Point ele é o executável
Ele é a aplicação e o comando são parâmetros
Geralmente parâmetros de configuração que você passa para essa aplicação
Então vocês vão notar que tem stack que tem, tem stack que não tem
Mas é importante entender para que que funciona
É através dele, desses dois componentes
Que a sua aplicação ela é executada
