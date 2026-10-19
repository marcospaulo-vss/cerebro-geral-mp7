---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "2. Digital Ocean"
tag: "#F016"
message_id: 18
tamanho_mb: 101.54
atualizado: 2026-10-19
---

# #F016 03. Configurando uma VPS na Digital Ocean

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `2. Digital Ocean`
- **Tamanho do Arquivo Original:** `101.54 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:13] Pessoal, então eu vou criar aqui uma VPS no DigitalOcean para que vocês possam ver, vou fazer igualzinho eu fiz lá na Hetzer, eu vou criar um manager e depois eu vou criar uma máquina para o banco de dados, tá bom?
[00:13 - 00:24] Então eu vou vir aqui em Droplets, então o DigitalOcean chama de Droplet, a Hetzer chama de Server e o termo popular é VPS, tá? Mas é a mesma coisa, tá pessoal?
[00:24 - 00:31] Então eu vou clicar aqui em Create Droplet e eu vou ter as opções aqui do DigitalOcean.
[00:31 - 00:39] Como eu aloquei um IP em Nova York 3, eu vou ter que utilizar a minha VPS no mesmo lugar que eu aloquei o meu IP.
[00:39 - 00:44] Então aqui ó, Data Center Nova York 3, tá vendo? New York 3.
[00:45 - 00:50] Então independente de onde você escolher aqui, você vai ter que alocar o seu IP primário, o seu float IP no caso, né?
[00:50 - 00:54] Para a mesma região, caso você tenha alocado um IP, tá bom?
[00:54 - 00:56] Lembrando que não é obrigatório.
[00:57 - 01:03] Aqui na imagem, né? Eu vou vir aqui e eu vou escolher Debian, então eu vou utilizar o Debian na versão 12, tá pessoal?
[01:04 - 01:09] 11 ou 12, pega o 12 porque o 12 já é a versão mais recente.
[01:10 - 01:11] E aqui eu vou poder escolher.
[01:12 - 01:20] O DigitalOcean, pessoal, ele oferece para você também, assim como a Hetzer, a opção de uma VPS, de uma CPU compartilhada e uma CPU dedicada.
[01:20 - 01:26] Uma CPU compartilhada, você está disputando na máquina o consumo de CPU com outros clientes do DigitalOcean.
[01:27 - 01:30] Uma CPU dedicada, você vai ter um núcleo de CPU inteiramente seu.
[01:31 - 01:34] Você usando ou não, aquele recurso está alocado para você.
[01:34 - 01:38] Por isso que tem um desempenho melhor do que uma compartilhada, tá?
[01:38 - 01:42] Então eu vim aqui, pessoal, você vai ter duas classes de máquina.
[01:42 - 01:44] A compartilhada e a dedicada.
[01:45 - 01:54] Dentro da compartilhada, então eu vou escolher aqui compartilhada, você vai ter regular, premium Intel e premium AMD.
[01:54 - 01:59] Aqui, pessoal, na regular, você vai ter a opção de SSD.
[02:00 - 02:10] Já no premium Intel e no premium AMD, você vai ter a opção de NVMe, que é um tipo de disco muito rápido, muito mais rápido do que um SSD clássico.
[02:11 - 02:13] Lá na Hetzer, pessoal, eu só tenho o SSD.
[02:14 - 02:20] Aqui eu já tenho a opção de usar o NVMe e com certeza é um pouco mais caro, tá?
[02:20 - 02:23] Então vamos vir aqui, por exemplo, a máquina mais simples.
[02:24 - 02:25] Vamos pegar aqui, a máquina mais simples, ó.
[02:26 - 02:27] Regular, ela custa 6.
[02:28 - 02:32] A máquina mais simples com NVMe custa 8, que é 1 e 1.
[02:32 - 02:34] 1 giga é uma CPU, tá?
[02:34 - 02:37] Então, 2 dólares de diferença uma máquina dessa.
[02:37 - 02:43] Eu recomendo, pessoal, que vocês comecem uma máquina regular de pelo menos 2 gigas e uma CPU.
[02:44 - 02:45] Que é aqui a máquina de 12.
[02:45 - 02:49] Caso você queira uma máquina com NVMe, tá?
[02:49 - 02:51] Então, você iria aqui a máquina de 16 dólares, né?
[02:51 - 02:54] Que tem 2 gigas e uma CPU, tá?
[02:54 - 02:55] Por quê, pessoal?
[02:55 - 02:57] Porque você já vai começar com uma máquina minimamente boa.
[02:58 - 02:59] 1 giga é muito pouco para uma máquina.
[03:00 - 03:03] O seu celular aí deve ter no mínimo 6 gigas de memória, para mais.
[03:04 - 03:07] Então, a VPS, pessoal, ela tem que ter memória, tá bom?
[03:07 - 03:08] Para ela poder funcionar corretamente.
[03:09 - 03:12] Então, no mínimo, 2 gigas e uma CPU, tá?
[03:12 - 03:14] Luiz, preciso pegar essa Premium?
[03:15 - 03:16] Precisa pegar ali?
[03:16 - 03:19] Pessoal, olha, as máquinas já são bem rápidas, tá?
[03:20 - 03:23] Ah, se você é uma pessoa crítica para desempenho,
[03:23 - 03:25] nossa, tem que ser ali nos milésimos de segundo.
[03:25 - 03:28] Então, vai, gasta um pouquinho a mais e pega aqui uma máquina Premium.
[03:28 - 03:31] Mas se não é o seu caso, eu acho que não precisa, tá, gente?
[03:32 - 03:34] Aqui, backup, né?
[03:34 - 03:35] Não precisa falar, né?
[03:35 - 03:36] A gente já conversou sobre isso.
[03:37 - 03:38] Então, olha só, pessoal.
[03:38 - 03:42] No DigitalOcean, eu vou ter duas modalidades de backup.
[03:42 - 03:45] Eu vou ter a opção semanal e a opção diária.
[03:46 - 03:49] Olha, pessoal, semanal é perigoso, hein?
[03:49 - 03:50] Porque é o seguinte, né?
[03:50 - 03:53] Você vai habilitar um backup semanal,
[03:53 - 03:56] então, ele fez no domingo o backup, por exemplo.
[03:56 - 03:59] Se a sua máquina deu pau na sexta-feira,
[03:59 - 04:01] você perdeu a semana inteira de informação.
[04:02 - 04:05] Então, eu recomendo que vocês habilitem aqui o backup diário, tá?
[04:05 - 04:10] Então, ele vai custar 30% do custo do droplet.
[04:10 - 04:13] Lá na Headster, o backup diário é 20% do custo.
[04:13 - 04:16] No DigitalOcean, é 30% do custo, tá?
[04:16 - 04:18] E uma coisa interessante que lá na Headster eu não tenho,
[04:18 - 04:19] e aqui eu tenho,
[04:20 - 04:23] é a flexibilidade de configurar a janela de horário.
[04:24 - 04:26] Então, da meia-noite às quatro no UTC, tá?
[04:26 - 04:29] Então, são quatro horas de janela no UTC.
[04:29 - 04:31] Então, é legal que você pode saber mais ou menos ali
[04:31 - 04:36] quando é que vai funcionar esse seu backup, né?
[04:36 - 04:37] No nosso caso aqui, pessoal,
[04:38 - 04:42] ele vai acontecer das nove da noite até a uma da manhã, tá?
[04:42 - 04:46] Que vai acontecer essa janela de backup aqui.
[04:46 - 04:48] Ah, Luiz, eu queria que fosse madrugada.
[04:48 - 04:49] Então, você pega das quatro às oito.
[04:50 - 04:52] Então, vai ser da uma às cinco da manhã
[04:52 - 04:55] para o nosso horário aqui do Brasil, tá?
[04:55 - 04:58] Aqui, pessoal, você vai poder digitar a sua senha, tá?
[04:59 - 05:00] Diferente da Headster,
[05:00 - 05:02] que ela vai mandar para você por e-mail a sua senha
[05:02 - 05:06] para que, posteriormente, você crie uma senha definitiva,
[05:06 - 05:08] o DigitalOcean, pelo painel aqui,
[05:08 - 05:13] você já pode criar a sua VPS com uma senha definitiva, tá?
[05:13 - 05:15] Então, recomendo que vocês venham aqui
[05:15 - 05:17] e coloquem uma senha forte
[05:17 - 05:21] que vai ser a sua senha definitiva, tá, pessoal?
[05:21 - 05:22] Então, de novo, tá?
[05:22 - 05:25] Ficar bem atento aqui na hora de digitar a senha
[05:25 - 05:27] para não digitar a senha errada.
[05:27 - 05:31] Pessoal, guarda essa senha 2024.
[05:31 - 05:32] Olha o ano que nós estamos.
[05:32 - 05:35] 2024, pessoal, não é para esquecer senha, tá bom?
[05:35 - 05:38] Então, usa aí o One Password, usa o Evernote,
[05:39 - 05:40] salve em algum lugar.
[05:40 - 05:42] Por mais inseguro que seja,
[05:42 - 05:43] salva essa senha em algum lugar, pessoal.
[05:43 - 05:44] Mas não perde, pelo amor de Deus,
[05:44 - 05:47] não perde a senha da sua VPS.
[05:47 - 05:48] Aqui no DigitalOcean,
[05:49 - 05:51] você tem, sem a adição de custos,
[05:52 - 05:54] uma opção interessante de monitoramento
[05:54 - 05:57] na própria estrutura do DigitalOcean.
[05:57 - 05:59] Então, ele vai enviar para você alerta de uso de disco,
[06:00 - 06:00] uso de CPU.
[06:01 - 06:03] Aqui no nosso curso, eu vou mostrar uma solução para vocês
[06:03 - 06:05] com o Rectix Tools,
[06:05 - 06:10] que vai ajudar bastante vocês a monitorarem o servidor de qualquer provedor.
[06:10 - 06:11] Mas, para quem usa o DigitalOcean,
[06:12 - 06:14] ele oferece já embutido no seu plano aí,
[06:14 - 06:15] essa opção, tá?
[06:16 - 06:18] E aqui, pessoal, você vai ter a opção, então,
[06:18 - 06:20] de vir aqui e criar o nome,
[06:21 - 06:22] seguindo aquele mesmo padrão,
[06:23 - 06:24] Manager01,
[06:24 - 06:26] para a primeira máquina que você for criar,
[06:26 - 06:27] para os seus managers, tá?
[06:27 - 06:28] Então, sempre seguir esse padrão.
[06:29 - 06:30] E eu vou vir aqui, então,
[06:30 - 06:32] eu vou colocar dentro do projeto
[06:32 - 06:33] e aqui, pessoal,
[06:33 - 06:34] eu vou trocar aqui a minha posição,
[06:35 - 06:36] você vai ter aqui, então,
[06:37 - 06:38] a opção Create Droplet,
[06:39 - 06:41] que ele vai efetivamente, então,
[06:41 - 06:43] criar essa VPS lá em Nova York,
[06:43 - 06:44] para mim, tudo.
[06:45 - 06:49] Ele vai associar um IP primário
[06:49 - 06:50] para esse meu droplet.
[06:51 - 06:51] Pode ver, pessoal,
[06:51 - 06:53] que aqui mesmo dentro do projeto,
[06:53 - 06:55] eu estou na home do projeto.
[06:55 - 06:57] Então, eu tenho aqui um IP reservado
[06:57 - 07:01] e eu tenho agora o meu Manager01, tá?
[07:01 - 07:02] Então, é dessa maneira
[07:02 - 07:04] que você vai criar.
[07:04 - 07:05] Assim que eu terminar de criar
[07:05 - 07:07] aqui o meu Manager, pessoal,
[07:07 - 07:09] pode ver que ele associou um IP primário
[07:09 - 07:10] para mim aqui.
[07:10 - 07:11] O que eu vou fazer, pessoal?
[07:11 - 07:12] Eu vou vir aqui, ó,
[07:12 - 07:13] nesse meu Manager01,
[07:14 - 07:14] eu vou abrir ele,
[07:15 - 07:16] eu vou vir aqui em Networking,
[07:18 - 07:18] tá?
[07:18 - 07:20] Aqui em Networking,
[07:20 - 07:21] cadê aqui a opção?
[07:23 - 07:24] IP reservado,
[07:25 - 07:26] habilitar agora,
[07:27 - 07:28] e aí, pessoal,
[07:28 - 07:29] ele vai me levar ali
[07:29 - 07:31] para aquela aba Networking, né?
[07:31 - 07:32] Então, eu vou poder vir aqui, ó,
[07:32 - 07:33] e escolher.
[07:34 - 07:34] Olha lá,
[07:34 - 07:35] eu tenho aqui o Manager01,
[07:36 - 07:37] eu vou poder escolher,
[07:37 - 07:39] eu vou poder associar aqui, ó,
[07:39 - 07:40] esse IP reservado
[07:40 - 07:41] que eu estou com ele aqui, ó,
[07:41 - 07:42] ele está associando agora,
[07:42 - 07:43] então, agora,
[07:43 - 07:44] eu já tenho,
[07:44 - 07:46] eu tenho esse IP reservado
[07:46 - 07:48] associado ao meu Manager,
[07:48 - 07:50] caso você queira fazer isso.
[07:50 - 07:51] Lembrando que você não é obrigado
[07:51 - 07:53] a fazer isso daqui, tá?
[07:53 - 07:54] Então, agora eu tenho um float IP
[07:54 - 07:55] no meu Droplet.
[07:55 - 07:57] Então, se eu voltar aqui em Droplets,
[07:57 - 07:59] eu vou ter aqui um float IP
[07:59 - 08:01] no meu Manager01, tá?
[08:01 - 08:02] Então, ele vai ter o IP4,
[08:02 - 08:04] o IP primário dele,
[08:05 - 08:06] o IP local,
[08:06 - 08:07] e esse IP reservado
[08:07 - 08:08] que eu tenho aqui,
[08:08 - 08:09] esse meu float IP
[08:09 - 08:11] que eu tenho na minha VPS.
[08:11 - 08:12] Então, está prontinho aqui
[08:12 - 08:13] a minha máquina.

---

## 📄 Transcrição Integral Contínua

Pessoal, então eu vou criar aqui uma VPS no DigitalOcean para que vocês possam ver, vou fazer igualzinho eu fiz lá na Hetzer, eu vou criar um manager e depois eu vou criar uma máquina para o banco de dados, tá bom?
Então eu vou vir aqui em Droplets, então o DigitalOcean chama de Droplet, a Hetzer chama de Server e o termo popular é VPS, tá? Mas é a mesma coisa, tá pessoal?
Então eu vou clicar aqui em Create Droplet e eu vou ter as opções aqui do DigitalOcean.
Como eu aloquei um IP em Nova York 3, eu vou ter que utilizar a minha VPS no mesmo lugar que eu aloquei o meu IP.
Então aqui ó, Data Center Nova York 3, tá vendo? New York 3.
Então independente de onde você escolher aqui, você vai ter que alocar o seu IP primário, o seu float IP no caso, né?
Para a mesma região, caso você tenha alocado um IP, tá bom?
Lembrando que não é obrigatório.
Aqui na imagem, né? Eu vou vir aqui e eu vou escolher Debian, então eu vou utilizar o Debian na versão 12, tá pessoal?
11 ou 12, pega o 12 porque o 12 já é a versão mais recente.
E aqui eu vou poder escolher.
O DigitalOcean, pessoal, ele oferece para você também, assim como a Hetzer, a opção de uma VPS, de uma CPU compartilhada e uma CPU dedicada.
Uma CPU compartilhada, você está disputando na máquina o consumo de CPU com outros clientes do DigitalOcean.
Uma CPU dedicada, você vai ter um núcleo de CPU inteiramente seu.
Você usando ou não, aquele recurso está alocado para você.
Por isso que tem um desempenho melhor do que uma compartilhada, tá?
Então eu vim aqui, pessoal, você vai ter duas classes de máquina.
A compartilhada e a dedicada.
Dentro da compartilhada, então eu vou escolher aqui compartilhada, você vai ter regular, premium Intel e premium AMD.
Aqui, pessoal, na regular, você vai ter a opção de SSD.
Já no premium Intel e no premium AMD, você vai ter a opção de NVMe, que é um tipo de disco muito rápido, muito mais rápido do que um SSD clássico.
Lá na Hetzer, pessoal, eu só tenho o SSD.
Aqui eu já tenho a opção de usar o NVMe e com certeza é um pouco mais caro, tá?
Então vamos vir aqui, por exemplo, a máquina mais simples.
Vamos pegar aqui, a máquina mais simples, ó.
Regular, ela custa 6.
A máquina mais simples com NVMe custa 8, que é 1 e 1.
1 giga é uma CPU, tá?
Então, 2 dólares de diferença uma máquina dessa.
Eu recomendo, pessoal, que vocês comecem uma máquina regular de pelo menos 2 gigas e uma CPU.
Que é aqui a máquina de 12.
Caso você queira uma máquina com NVMe, tá?
Então, você iria aqui a máquina de 16 dólares, né?
Que tem 2 gigas e uma CPU, tá?
Por quê, pessoal?
Porque você já vai começar com uma máquina minimamente boa.
1 giga é muito pouco para uma máquina.
O seu celular aí deve ter no mínimo 6 gigas de memória, para mais.
Então, a VPS, pessoal, ela tem que ter memória, tá bom?
Para ela poder funcionar corretamente.
Então, no mínimo, 2 gigas e uma CPU, tá?
Luiz, preciso pegar essa Premium?
Precisa pegar ali?
Pessoal, olha, as máquinas já são bem rápidas, tá?
Ah, se você é uma pessoa crítica para desempenho,
nossa, tem que ser ali nos milésimos de segundo.
Então, vai, gasta um pouquinho a mais e pega aqui uma máquina Premium.
Mas se não é o seu caso, eu acho que não precisa, tá, gente?
Aqui, backup, né?
Não precisa falar, né?
A gente já conversou sobre isso.
Então, olha só, pessoal.
No DigitalOcean, eu vou ter duas modalidades de backup.
Eu vou ter a opção semanal e a opção diária.
Olha, pessoal, semanal é perigoso, hein?
Porque é o seguinte, né?
Você vai habilitar um backup semanal,
então, ele fez no domingo o backup, por exemplo.
Se a sua máquina deu pau na sexta-feira,
você perdeu a semana inteira de informação.
Então, eu recomendo que vocês habilitem aqui o backup diário, tá?
Então, ele vai custar 30% do custo do droplet.
Lá na Headster, o backup diário é 20% do custo.
No DigitalOcean, é 30% do custo, tá?
E uma coisa interessante que lá na Headster eu não tenho,
e aqui eu tenho,
é a flexibilidade de configurar a janela de horário.
Então, da meia-noite às quatro no UTC, tá?
Então, são quatro horas de janela no UTC.
Então, é legal que você pode saber mais ou menos ali
quando é que vai funcionar esse seu backup, né?
No nosso caso aqui, pessoal,
ele vai acontecer das nove da noite até a uma da manhã, tá?
Que vai acontecer essa janela de backup aqui.
Ah, Luiz, eu queria que fosse madrugada.
Então, você pega das quatro às oito.
Então, vai ser da uma às cinco da manhã
para o nosso horário aqui do Brasil, tá?
Aqui, pessoal, você vai poder digitar a sua senha, tá?
Diferente da Headster,
que ela vai mandar para você por e-mail a sua senha
para que, posteriormente, você crie uma senha definitiva,
o DigitalOcean, pelo painel aqui,
você já pode criar a sua VPS com uma senha definitiva, tá?
Então, recomendo que vocês venham aqui
e coloquem uma senha forte
que vai ser a sua senha definitiva, tá, pessoal?
Então, de novo, tá?
Ficar bem atento aqui na hora de digitar a senha
para não digitar a senha errada.
Pessoal, guarda essa senha 2024.
Olha o ano que nós estamos.
2024, pessoal, não é para esquecer senha, tá bom?
Então, usa aí o One Password, usa o Evernote,
salve em algum lugar.
Por mais inseguro que seja,
salva essa senha em algum lugar, pessoal.
Mas não perde, pelo amor de Deus,
não perde a senha da sua VPS.
Aqui no DigitalOcean,
você tem, sem a adição de custos,
uma opção interessante de monitoramento
na própria estrutura do DigitalOcean.
Então, ele vai enviar para você alerta de uso de disco,
uso de CPU.
Aqui no nosso curso, eu vou mostrar uma solução para vocês
com o Rectix Tools,
que vai ajudar bastante vocês a monitorarem o servidor de qualquer provedor.
Mas, para quem usa o DigitalOcean,
ele oferece já embutido no seu plano aí,
essa opção, tá?
E aqui, pessoal, você vai ter a opção, então,
de vir aqui e criar o nome,
seguindo aquele mesmo padrão,
Manager01,
para a primeira máquina que você for criar,
para os seus managers, tá?
Então, sempre seguir esse padrão.
E eu vou vir aqui, então,
eu vou colocar dentro do projeto
e aqui, pessoal,
eu vou trocar aqui a minha posição,
você vai ter aqui, então,
a opção Create Droplet,
que ele vai efetivamente, então,
criar essa VPS lá em Nova York,
para mim, tudo.
Ele vai associar um IP primário
para esse meu droplet.
Pode ver, pessoal,
que aqui mesmo dentro do projeto,
eu estou na home do projeto.
Então, eu tenho aqui um IP reservado
e eu tenho agora o meu Manager01, tá?
Então, é dessa maneira
que você vai criar.
Assim que eu terminar de criar
aqui o meu Manager, pessoal,
pode ver que ele associou um IP primário
para mim aqui.
O que eu vou fazer, pessoal?
Eu vou vir aqui, ó,
nesse meu Manager01,
eu vou abrir ele,
eu vou vir aqui em Networking,
tá?
Aqui em Networking,
cadê aqui a opção?
IP reservado,
habilitar agora,
e aí, pessoal,
ele vai me levar ali
para aquela aba Networking, né?
Então, eu vou poder vir aqui, ó,
e escolher.
Olha lá,
eu tenho aqui o Manager01,
eu vou poder escolher,
eu vou poder associar aqui, ó,
esse IP reservado
que eu estou com ele aqui, ó,
ele está associando agora,
então, agora,
eu já tenho,
eu tenho esse IP reservado
associado ao meu Manager,
caso você queira fazer isso.
Lembrando que você não é obrigado
a fazer isso daqui, tá?
Então, agora eu tenho um float IP
no meu Droplet.
Então, se eu voltar aqui em Droplets,
eu vou ter aqui um float IP
no meu Manager01, tá?
Então, ele vai ter o IP4,
o IP primário dele,
o IP local,
e esse IP reservado
que eu tenho aqui,
esse meu float IP
que eu tenho na minha VPS.
Então, está prontinho aqui
a minha máquina.
