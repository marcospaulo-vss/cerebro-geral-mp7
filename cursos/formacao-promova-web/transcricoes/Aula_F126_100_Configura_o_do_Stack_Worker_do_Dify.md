---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "8. Dify"
tag: "#F126"
message_id: 128
tamanho_mb: 22.56
atualizado: 2026-10-19
---

# #F126 100. Configuração do Stack Worker do Dify

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `8. Dify`
- **Tamanho do Arquivo Original:** `22.56 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] E aqui pessoal, por fim, eu vou ter o stack do Worker, que vai seguir a mesma regra, então eu vou abrir aqui o meu web e eu vou abrir aqui o meu Worker agora
[00:09 - 00:24] Pessoal, a imagem do Worker aqui, ele está usando a mesma imagem do API, tá? Então esse meu Worker está usando a imagem do API, eu acredito que com o tempo eles devam lançar uma imagem para o Worker também, tá?
[00:24 - 00:33] Mas aquela regra, nome do serviço, Defy Worker, a versão do meu Worker tem que ser a mesma versão do web, a mesma versão do API
[00:33 - 00:40] Lembrando que a imagem do web é o web, a imagem da API e do Worker é a API, tá gente?
[00:40 - 00:43] A rede, né? Verificar sempre a sua rede
[00:43 - 00:48] E pode ver pessoal, que nesse Worker, o mod, ele é sempre o Worker
[00:48 - 00:54] Olha lá, ele é sempre o Worker, então no stack do Worker, o mod é o Worker
[00:54 - 00:58] O que eu vou fazer pessoal? O trabalho dificílimo de vir aqui e copiar
[00:58 - 01:01] Então, ó, copiei embaixo do mod, tá gente?
[01:02 - 01:03] Copiei tudo aqui
[01:03 - 01:05] Ctrl C
[01:05 - 01:10] Vou vir aqui e vou dar um Ctrl V
[01:10 - 01:13] Pronto, tá pronto o meu stack
[01:13 - 01:17] Verifiquei se está alinhado certinho, tá? Tudo certinho
[01:17 - 01:23] Pode ver que nesse caso aqui, ó, não tem o Labels, não tem que configurar nada aqui do Traffic nele, tá?
[01:23 - 01:28] O deploy, pessoal, mesma coisa, não precisa de réplica, ele é replicado com uma réplica
[01:28 - 01:32] E você vai escolher aonde que você vai querer rodar esse seu Worker aqui
[01:32 - 01:34] Então, ele é mais fácil de configurar todos, tá?
[01:35 - 01:39] Só fica atento com o nome do serviço, a versão da imagem e o modo
[01:39 - 01:41] O resto é tudinho igual, tá gente?
[01:41 - 01:45] Então, o Worker aqui, ele foi até mais fácil a gente configurar do que os outros
[01:45 - 01:46] Legenda por Sônia Ruberti

---

## 📄 Transcrição Integral Contínua

E aqui pessoal, por fim, eu vou ter o stack do Worker, que vai seguir a mesma regra, então eu vou abrir aqui o meu web e eu vou abrir aqui o meu Worker agora
Pessoal, a imagem do Worker aqui, ele está usando a mesma imagem do API, tá? Então esse meu Worker está usando a imagem do API, eu acredito que com o tempo eles devam lançar uma imagem para o Worker também, tá?
Mas aquela regra, nome do serviço, Defy Worker, a versão do meu Worker tem que ser a mesma versão do web, a mesma versão do API
Lembrando que a imagem do web é o web, a imagem da API e do Worker é a API, tá gente?
A rede, né? Verificar sempre a sua rede
E pode ver pessoal, que nesse Worker, o mod, ele é sempre o Worker
Olha lá, ele é sempre o Worker, então no stack do Worker, o mod é o Worker
O que eu vou fazer pessoal? O trabalho dificílimo de vir aqui e copiar
Então, ó, copiei embaixo do mod, tá gente?
Copiei tudo aqui
Ctrl C
Vou vir aqui e vou dar um Ctrl V
Pronto, tá pronto o meu stack
Verifiquei se está alinhado certinho, tá? Tudo certinho
Pode ver que nesse caso aqui, ó, não tem o Labels, não tem que configurar nada aqui do Traffic nele, tá?
O deploy, pessoal, mesma coisa, não precisa de réplica, ele é replicado com uma réplica
E você vai escolher aonde que você vai querer rodar esse seu Worker aqui
Então, ele é mais fácil de configurar todos, tá?
Só fica atento com o nome do serviço, a versão da imagem e o modo
O resto é tudinho igual, tá gente?
Então, o Worker aqui, ele foi até mais fácil a gente configurar do que os outros
Legenda por Sônia Ruberti
