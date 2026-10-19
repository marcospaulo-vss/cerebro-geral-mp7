---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "2. Digital Ocean"
tag: "#F017"
message_id: 19
tamanho_mb: 53.16
atualizado: 2026-10-19
---

# #F017 04. Configurando uma VPS de Banco de Dados

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `2. Digital Ocean`
- **Tamanho do Arquivo Original:** `53.16 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Pessoal, nesse módulo aqui do DevOps nível 1, eu vou trabalhar com vocês, mesmo sendo um curso básico, com um Swarm com duas máquinas
[00:09 - 00:14] Então lá na Hetzner, eu criei duas máquinas, um manager e um servidor para o banco de dados
[00:14 - 00:19] E eu vou fazer a mesma coisa que no DigitalOcean, só para fim didático, para você ver
[00:19 - 00:25] Sempre bom reforçar, pessoal, o seu Swarm tem que ter no mínimo duas máquinas
[00:25 - 00:28] Então vamos separar pelo menos o banco de dados
[00:28 - 00:32] Vamos dar um espaço de respiro para o banco de dados, uma máquina só para ele
[00:32 - 00:36] É o item mais importante, o coração do seu sistema é o banco de dados
[00:36 - 00:41] Então ele tem que ser muito bem tratado e tem que ter os recursos disponíveis para ele
[00:41 - 00:48] Então aqui no DigitalOcean, pessoal, para a máquina de banco de dados eu não preciso ir lá e criar um IP reservado para ela
[00:48 - 00:52] Eu vou vir aqui e eu vou criar um droplet normal para essa minha máquina de banco de dados
[00:52 - 00:58] Eu vou escolher a mesma região, então tem que estar no mesmo lugar, no mesmo data center, Nova York 3
[00:58 - 01:06] Eu vou escolher um Debian, Debian 12, uma CPU compartilhada, uma CPU regular
[01:06 - 01:12] Pessoal, olha só, vamos colocar que para a máquina de banco de dados, talvez seria legal você colocar o NVMe
[01:12 - 01:16] Porque o banco de dados é o que vai ficar fazendo toda hora acesso ali no disco
[01:16 - 01:22] Para poder ler e escrever informações, então talvez você tenha um ganho legal de desempenho nas suas aplicações
[01:22 - 01:29] Se essa máquina do banco de dados for uma máquina com um Intel aqui, NVMe, tá?
[01:30 - 01:36] Então fica a seu critério se você vai querer fazer esse investimento, eu acho que seria legal para você ter um ganho de desempenho aí, tá bom?
[01:37 - 01:41] Habilitar o backup, essa máquina principalmente backup diário, tá pessoal?
[01:42 - 01:48] Eu vou vir aqui, ó, configurar a janelinha de horário, né, que vai ficar melhor para você poder configurar aí os seus backups, tá bom?
[01:48 - 01:53] E criar a senha da sua VPS, né?
[01:53 - 01:57] Então você vai vir aqui e vai colocar a senha da sua máquina
[01:57 - 02:01] Feito isso, pessoal, vamos adicionar aqui as métricas, né?
[02:01 - 02:05] E eu vou digitar o nome, então, que é banco de dados 01
[02:05 - 02:13] E eu vou efetivamente vir aqui, então, e eu vou criar esse droplet, né?
[02:13 - 02:17] Então ele está na mesma rede interna do Manager 1
[02:17 - 02:18] Por quê, pessoal?
[02:18 - 02:21] Porque ele está na mesma rede interna?
[02:21 - 02:22] Porque ele está na mesma região
[02:22 - 02:24] Então o DigitalOcean faz assim
[02:24 - 02:27] Estando na mesma região, eles estão dentro da mesma rede interna, tá?
[02:28 - 02:31] Lá na Hashtag, pessoal, mesmo estando na mesma região
[02:31 - 02:33] Eu tenho que explicitamente criar a minha rede interna
[02:33 - 02:37] Então são diferenças sutis, mas são diferenças de um provedor para outro
[02:37 - 02:40] Que é importante que vocês aprendam
[02:40 - 02:42] Então está aqui criado a minha máquina
[02:42 - 02:45] O DigitalOcean, pessoal, não vai mandar um e-mail com senha para vocês
[02:45 - 02:49] Porque vocês já definiram a senha aqui na VPS, tá?
[02:49 - 02:51] Então ele não vai mandar um e-mail com uma senha
[02:51 - 02:54] Olha, pessoal, há 10, 15 anos atrás o DigitalOcean fazia isso
[02:54 - 02:56] Você recebia um e-mail lá com a senha da VPS
[02:56 - 02:59] Hoje ele não faz mais, hoje eu vou lá e insiro a senha ali
[02:59 - 03:03] E pronto, é aquela senha que eu vou utilizar agora, tá?
[03:03 - 03:06] Então está aqui pronto a minha máquina de banco de dados

---

## 📄 Transcrição Integral Contínua

Pessoal, nesse módulo aqui do DevOps nível 1, eu vou trabalhar com vocês, mesmo sendo um curso básico, com um Swarm com duas máquinas
Então lá na Hetzner, eu criei duas máquinas, um manager e um servidor para o banco de dados
E eu vou fazer a mesma coisa que no DigitalOcean, só para fim didático, para você ver
Sempre bom reforçar, pessoal, o seu Swarm tem que ter no mínimo duas máquinas
Então vamos separar pelo menos o banco de dados
Vamos dar um espaço de respiro para o banco de dados, uma máquina só para ele
É o item mais importante, o coração do seu sistema é o banco de dados
Então ele tem que ser muito bem tratado e tem que ter os recursos disponíveis para ele
Então aqui no DigitalOcean, pessoal, para a máquina de banco de dados eu não preciso ir lá e criar um IP reservado para ela
Eu vou vir aqui e eu vou criar um droplet normal para essa minha máquina de banco de dados
Eu vou escolher a mesma região, então tem que estar no mesmo lugar, no mesmo data center, Nova York 3
Eu vou escolher um Debian, Debian 12, uma CPU compartilhada, uma CPU regular
Pessoal, olha só, vamos colocar que para a máquina de banco de dados, talvez seria legal você colocar o NVMe
Porque o banco de dados é o que vai ficar fazendo toda hora acesso ali no disco
Para poder ler e escrever informações, então talvez você tenha um ganho legal de desempenho nas suas aplicações
Se essa máquina do banco de dados for uma máquina com um Intel aqui, NVMe, tá?
Então fica a seu critério se você vai querer fazer esse investimento, eu acho que seria legal para você ter um ganho de desempenho aí, tá bom?
Habilitar o backup, essa máquina principalmente backup diário, tá pessoal?
Eu vou vir aqui, ó, configurar a janelinha de horário, né, que vai ficar melhor para você poder configurar aí os seus backups, tá bom?
E criar a senha da sua VPS, né?
Então você vai vir aqui e vai colocar a senha da sua máquina
Feito isso, pessoal, vamos adicionar aqui as métricas, né?
E eu vou digitar o nome, então, que é banco de dados 01
E eu vou efetivamente vir aqui, então, e eu vou criar esse droplet, né?
Então ele está na mesma rede interna do Manager 1
Por quê, pessoal?
Porque ele está na mesma rede interna?
Porque ele está na mesma região
Então o DigitalOcean faz assim
Estando na mesma região, eles estão dentro da mesma rede interna, tá?
Lá na Hashtag, pessoal, mesmo estando na mesma região
Eu tenho que explicitamente criar a minha rede interna
Então são diferenças sutis, mas são diferenças de um provedor para outro
Que é importante que vocês aprendam
Então está aqui criado a minha máquina
O DigitalOcean, pessoal, não vai mandar um e-mail com senha para vocês
Porque vocês já definiram a senha aqui na VPS, tá?
Então ele não vai mandar um e-mail com uma senha
Olha, pessoal, há 10, 15 anos atrás o DigitalOcean fazia isso
Você recebia um e-mail lá com a senha da VPS
Hoje ele não faz mais, hoje eu vou lá e insiro a senha ali
E pronto, é aquela senha que eu vou utilizar agora, tá?
Então está aqui pronto a minha máquina de banco de dados
