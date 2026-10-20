---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "11. Metabase"
tag: "#F149"
message_id: 151
tamanho_mb: 104.65
atualizado: 2026-10-19
---

# #F149 111. Metabase - Visão Geral do Metabase

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `11. Metabase`
- **Tamanho do Arquivo Original:** `104.65 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:05] Pessoal, nesse módulo aqui eu vou passar com vocês pela instalação do Metabase
[00:05 - 00:11] O Metabase, pessoal, ele se encaixa ali num tipo de software de análise de dados
[00:11 - 00:15] Você vai utilizar ele para fazer relatórios, para fazer gráficos, estatística
[00:15 - 00:22] Ele também tem, muito simples, tá gente? Vamos deixar essa ressalva, bem ressalva mesmo assim
[00:22 - 00:25] Muito simples, ele tem um crude dentro dele
[00:25 - 00:29] Ou seja, ele permite que você crie alguns formulários para poder alterar informações
[00:29 - 00:30] Criar informações, tá?
[00:31 - 00:34] Mas ele é muito usado, pessoal, no universo open source
[00:34 - 00:36] O Metabase é um dos sistemas mais antigos
[00:36 - 00:38] Eu lembro quando eu comecei a mexer com Docker
[00:38 - 00:39] Já tinha o Metabase
[00:39 - 00:41] Ele é feito em Java, né?
[00:41 - 00:44] Então é daqueles difíceis de lidar
[00:44 - 00:47] Mas roda muito bem, é muito bem feito
[00:47 - 00:49] E vai ser de bom uso
[00:49 - 00:51] Aqui no curso a gente vai usar ele para poder buscar informações
[00:51 - 00:54] Do banco da Evolution, do banco do Typebot
[00:54 - 00:56] Do banco do Chatwood
[00:56 - 00:57] Até mesmo do NHN
[00:57 - 01:03] Tem como a gente montar um dashboardzinho legal ali para vocês acompanharem os seus workflows
[01:03 - 01:06] Então ele vai ser muito útil ao longo do curso, tá?
[01:06 - 01:11] Ele geralmente, pessoal, vocês vão vender ele como um extra para o cliente
[01:11 - 01:14] Então aquele cliente que gosta de ver dados, gosta de ver gráficos
[01:14 - 01:16] Todo mundo tem aquele cliente que gosta de acompanhar essas informações
[01:16 - 01:19] É legal que você conecta ali e monta um dashboard para ele
[01:19 - 01:22] Tem muita agência que faz isso como se fosse um SaaS
[01:22 - 01:24] Então você faz uma instalação do Metabase
[01:24 - 01:26] E vai pôr os clientes ali dentro
[01:26 - 01:29] E o mais importante, pessoal, é que no Metabase
[01:29 - 01:32] Ele só acessa os dados
[01:32 - 01:34] Ele não grava os dados
[01:34 - 01:38] Então até para quem pensa em utilizar ele no modelo mais SaaS
[01:38 - 01:39] Vamos no SaaS tradicional
[01:39 - 01:43] Da pessoa entrar e usar sem ter que configurar nada
[01:43 - 01:45] Dá para usar perfeitamente bem ele
[01:45 - 01:49] Então, em teoria, você pode ter um Superbase da sua agência
[01:49 - 01:51] Um Metabase, desculpa pessoal
[01:51 - 01:52] Um Metabase da sua agência
[01:52 - 01:56] E colocar vários dos clientes seus ali dentro
[01:56 - 02:00] E cada um só vai acessar o que você der a permissão para ele poder acessar
[02:00 - 02:02] Na Promoveb tem um curso do Metabase
[02:02 - 02:04] Para vocês aprenderem a configurar ele, fazer tudo
[02:04 - 02:07] No caso, a gente usou o Banco do Mount como exemplo
[02:07 - 02:08] Para mostrar a interface
[02:08 - 02:09] Como é que monta consulta
[02:09 - 02:10] Como é que põe parâmetro
[02:10 - 02:12] Como é que monta dashboard
[02:12 - 02:14] Mas é uma ferramentinha legal para vocês
[02:14 - 02:17] Gastarem o tempo de vocês aí fuçando
[02:17 - 02:19] Então, eu recomendo que vocês
[02:19 - 02:21] Façam o curso com atenção
[02:21 - 02:22] Ele é super simples
[02:22 - 02:25] Ele é um dos mais simples de configurar
[02:25 - 02:27] Ele é muito bem feito
[02:27 - 02:29] Ele tem muito pouca opção de parâmetro
[02:29 - 02:31] Mas é bom fazer com atenção
[02:31 - 02:32] Para que vocês não errem
[02:32 - 02:34] Mesmo simples, é bom a gente não errar
[02:34 - 02:34] Tá?

---

## 📄 Transcrição Integral Contínua

Pessoal, nesse módulo aqui eu vou passar com vocês pela instalação do Metabase
O Metabase, pessoal, ele se encaixa ali num tipo de software de análise de dados
Você vai utilizar ele para fazer relatórios, para fazer gráficos, estatística
Ele também tem, muito simples, tá gente? Vamos deixar essa ressalva, bem ressalva mesmo assim
Muito simples, ele tem um crude dentro dele
Ou seja, ele permite que você crie alguns formulários para poder alterar informações
Criar informações, tá?
Mas ele é muito usado, pessoal, no universo open source
O Metabase é um dos sistemas mais antigos
Eu lembro quando eu comecei a mexer com Docker
Já tinha o Metabase
Ele é feito em Java, né?
Então é daqueles difíceis de lidar
Mas roda muito bem, é muito bem feito
E vai ser de bom uso
Aqui no curso a gente vai usar ele para poder buscar informações
Do banco da Evolution, do banco do Typebot
Do banco do Chatwood
Até mesmo do NHN
Tem como a gente montar um dashboardzinho legal ali para vocês acompanharem os seus workflows
Então ele vai ser muito útil ao longo do curso, tá?
Ele geralmente, pessoal, vocês vão vender ele como um extra para o cliente
Então aquele cliente que gosta de ver dados, gosta de ver gráficos
Todo mundo tem aquele cliente que gosta de acompanhar essas informações
É legal que você conecta ali e monta um dashboard para ele
Tem muita agência que faz isso como se fosse um SaaS
Então você faz uma instalação do Metabase
E vai pôr os clientes ali dentro
E o mais importante, pessoal, é que no Metabase
Ele só acessa os dados
Ele não grava os dados
Então até para quem pensa em utilizar ele no modelo mais SaaS
Vamos no SaaS tradicional
Da pessoa entrar e usar sem ter que configurar nada
Dá para usar perfeitamente bem ele
Então, em teoria, você pode ter um Superbase da sua agência
Um Metabase, desculpa pessoal
Um Metabase da sua agência
E colocar vários dos clientes seus ali dentro
E cada um só vai acessar o que você der a permissão para ele poder acessar
Na Promoveb tem um curso do Metabase
Para vocês aprenderem a configurar ele, fazer tudo
No caso, a gente usou o Banco do Mount como exemplo
Para mostrar a interface
Como é que monta consulta
Como é que põe parâmetro
Como é que monta dashboard
Mas é uma ferramentinha legal para vocês
Gastarem o tempo de vocês aí fuçando
Então, eu recomendo que vocês
Façam o curso com atenção
Ele é super simples
Ele é um dos mais simples de configurar
Ele é muito bem feito
Ele tem muito pouca opção de parâmetro
Mas é bom fazer com atenção
Para que vocês não errem
Mesmo simples, é bom a gente não errar
Tá?
