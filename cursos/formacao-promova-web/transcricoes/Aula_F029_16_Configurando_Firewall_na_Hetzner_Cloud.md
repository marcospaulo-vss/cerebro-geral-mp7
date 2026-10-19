---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "3. Configurações de Firewall"
tag: "#F029"
message_id: 31
tamanho_mb: 30.4
atualizado: 2026-10-19
---

# #F029 16. Configurando Firewall na Hetzner Cloud

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `3. Configurações de Firewall`
- **Tamanho do Arquivo Original:** `30.4 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:07] Pessoal, aqui na Hetzner, eu vou mostrar para vocês como é que é super fácil também vocês configurarem o firewall aqui, tá?
[00:08 - 00:17] Então aqui na Hetzner, na barra lateral, você vai ter aqui a opção Firewalls, está no plural porque eu posso ter mais de um firewall no meu projeto, todo meu projeto curso Docker aqui, né?
[00:17 - 00:27] E eu vou criar o meu firewall. Quando eu venho aqui, pessoal, pode ver que assim como no DigitalOcean, o firewall já vem com regrinhas ali que eu não quero.
[00:27 - 00:33] Eu não quero o ping aberto para o mundo. O ping, pessoal, é esse ICMP aqui. Então eu não quero o ping aberto para o mundo.
[00:34 - 00:40] Eu também não quero a porta 22. Então a porta que eu não quero aberto para o mundo, pessoal, é a porta 22. Então eu vou vir aqui, ó, eu vou remover.
[00:41 - 00:49] Então eu vou começar o meu firewall literalmente do zero. Vou clicar aqui, né? Eu vou apagar aqui, ó, vou apertar a barra de espaço para poder apagar isso daqui.
[00:49 - 00:54] Eu vou colar aqui, pessoal, os IPs. Quais IPs? Os IPs das minhas máquinas, ó.
[00:55 - 01:03] Então na porta 22 eu quero que as duas VPS se conversem. Eu quero abrir aqui também, pessoal, o meu IP e copiar o meu IP.
[01:04 - 01:05] O meu IP é esse daqui, ó.
[01:06 - 01:12] Então eu vou copiar esse IP e vou colocar aqui para que esse meu IP ele fique permitido.
[01:13 - 01:20] Então na minha porta 22, aqui ó, a minha porta SSH, né? Então só essas duas máquinas e só o meu computador pode acessar.
[01:21 - 01:24] Aqui, pessoal, nesse momento, o meu firewall bloqueou tudo.
[01:24 - 01:25] Está tudo bloqueado.
[01:26 - 01:31] Com exceção da porta 22, que está bloqueado com exceção para esses dois IPs aqui.
[01:31 - 01:33] Então é assim que o firewall funciona.
[01:33 - 01:38] Eu vou vir aqui agora e eu vou criar duas regras também, que são portas abertas.
[01:38 - 01:44] A porta 80, aí sim, qualquer IPv4 e qualquer IPv6 vai ter acesso aqui.
[01:45 - 01:46] E a porta 443.
[01:47 - 01:54] Então essas duas portas, pessoal, somente essas duas portas, 80 e 443, elas vão ficar abertas para o mundo, tá?
[01:54 - 01:55] Que são as portas HTTP.
[01:56 - 02:01] Todas as outras portas ou vão ficar fechadas ou vão estar fechadas com restrição.
[02:02 - 02:04] Luiz, tem uma porta aqui, cara, que não está, né?
[02:05 - 02:07] Então você vai vir aqui e você vai digitar aqui o número da porta.
[02:08 - 02:10] Vamos pegar o PostGree, que é a 5432.
[02:11 - 02:18] Então eu vou vir aqui no PostGree e vou falar assim, olha, o meu computador e essas duas máquinas aqui,
[02:19 - 02:22] elas podem acessar o PostGree.
[02:22 - 02:28] Qualquer outro computador nesse mundo inteiro não vai poder acessar o PostGree,
[02:29 - 02:31] porque não está atribuído o IP dele aqui no firewall.
[02:32 - 02:33] Pessoal, super simples.
[02:34 - 02:38] É muito prático, muito simples criar um firewall aqui na Hatchner, tá, pessoal?
[02:39 - 02:40] Então agora eu vou descer um pouquinho aqui, ó.
[02:40 - 02:44] Eu não vou criar nenhuma regra de saída, não vou ter necessidade de criar uma regra de saída.
[02:45 - 02:47] E aí, pessoal, eu vou vir aqui, ó, Apply to.
[02:48 - 02:50] Eu vou clicar aqui e eu vou colocar Server.
[02:50 - 02:55] E eu vou poder escolher quais são os servidores que eu quero colocar.
[02:55 - 02:58] Então eu vou escolher os meus servidores aqui e eu vou dar um Apply.
[02:59 - 03:02] E aí ele vai vir aqui e vai ficar disponível para mim aqui, ó.
[03:02 - 03:06] Então dois servers estão sendo aplicados agora esse firewall.
[03:06 - 03:08] Aqui embaixo eu vou poder dar um nome.
[03:08 - 03:11] Então eu vou chamar curso Docker fechado.
[03:13 - 03:18] E aí, pessoal, como vocês podem ver aqui, né, ó, ele vai ter a opção, o botãozinho Create Fire.
[03:18 - 03:23] Quando eu clicar no Create Fire, ele já vai aplicar para mim esse firewall nas máquinas, ó.
[03:23 - 03:26] Então tá, tá rodando, ó, Fully Applied.
[03:26 - 03:28] Então terminou de rodar, aplicar aqui o firewall.
[03:28 - 03:30] Se eu clicar no firewall, eu vou ver as regras.
[03:30 - 03:35] Se eu clicar aqui em Resources, eu vou poder ver os servidores, tá.
[03:35 - 03:41] E aí eu vou vir aqui e vou poder adicionar mais servidores dentro dessa minha regra de firewall, caso necessário.
[03:41 - 03:47] Se eu for no servidor, eu vou no servidor, eu vou clicar aqui, eu vou vir aqui em Firewalls e vai estar aqui, ó.
[03:47 - 03:49] Quais são os firewalls que eu tenho.
[03:50 - 03:53] Como eu tenho só um firewall, esse botão está desabilitado.
[03:53 - 03:59] Mas se eu criasse mais firewalls, mais regras de firewalls, eu poderia atribuir mais firewalls aqui, tá, pessoal?
[03:59 - 04:03] Então, aqui na Hatcher é muito flexível trabalhar com isso daí.
[04:03 - 04:08] Então eu posso vir tanto no menu Firewalls, clicar no Firewalls, clicar em Resources e aplicar numa máquina,
[04:08 - 04:13] ou eu posso ir na máquina, na abinha Firewalls da VPS e aplicar o firewall lá.
[04:13 - 04:16] Fica bem simples e bem prático de poder trabalhar assim.

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui na Hetzner, eu vou mostrar para vocês como é que é super fácil também vocês configurarem o firewall aqui, tá?
Então aqui na Hetzner, na barra lateral, você vai ter aqui a opção Firewalls, está no plural porque eu posso ter mais de um firewall no meu projeto, todo meu projeto curso Docker aqui, né?
E eu vou criar o meu firewall. Quando eu venho aqui, pessoal, pode ver que assim como no DigitalOcean, o firewall já vem com regrinhas ali que eu não quero.
Eu não quero o ping aberto para o mundo. O ping, pessoal, é esse ICMP aqui. Então eu não quero o ping aberto para o mundo.
Eu também não quero a porta 22. Então a porta que eu não quero aberto para o mundo, pessoal, é a porta 22. Então eu vou vir aqui, ó, eu vou remover.
Então eu vou começar o meu firewall literalmente do zero. Vou clicar aqui, né? Eu vou apagar aqui, ó, vou apertar a barra de espaço para poder apagar isso daqui.
Eu vou colar aqui, pessoal, os IPs. Quais IPs? Os IPs das minhas máquinas, ó.
Então na porta 22 eu quero que as duas VPS se conversem. Eu quero abrir aqui também, pessoal, o meu IP e copiar o meu IP.
O meu IP é esse daqui, ó.
Então eu vou copiar esse IP e vou colocar aqui para que esse meu IP ele fique permitido.
Então na minha porta 22, aqui ó, a minha porta SSH, né? Então só essas duas máquinas e só o meu computador pode acessar.
Aqui, pessoal, nesse momento, o meu firewall bloqueou tudo.
Está tudo bloqueado.
Com exceção da porta 22, que está bloqueado com exceção para esses dois IPs aqui.
Então é assim que o firewall funciona.
Eu vou vir aqui agora e eu vou criar duas regras também, que são portas abertas.
A porta 80, aí sim, qualquer IPv4 e qualquer IPv6 vai ter acesso aqui.
E a porta 443.
Então essas duas portas, pessoal, somente essas duas portas, 80 e 443, elas vão ficar abertas para o mundo, tá?
Que são as portas HTTP.
Todas as outras portas ou vão ficar fechadas ou vão estar fechadas com restrição.
Luiz, tem uma porta aqui, cara, que não está, né?
Então você vai vir aqui e você vai digitar aqui o número da porta.
Vamos pegar o PostGree, que é a 5432.
Então eu vou vir aqui no PostGree e vou falar assim, olha, o meu computador e essas duas máquinas aqui,
elas podem acessar o PostGree.
Qualquer outro computador nesse mundo inteiro não vai poder acessar o PostGree,
porque não está atribuído o IP dele aqui no firewall.
Pessoal, super simples.
É muito prático, muito simples criar um firewall aqui na Hatchner, tá, pessoal?
Então agora eu vou descer um pouquinho aqui, ó.
Eu não vou criar nenhuma regra de saída, não vou ter necessidade de criar uma regra de saída.
E aí, pessoal, eu vou vir aqui, ó, Apply to.
Eu vou clicar aqui e eu vou colocar Server.
E eu vou poder escolher quais são os servidores que eu quero colocar.
Então eu vou escolher os meus servidores aqui e eu vou dar um Apply.
E aí ele vai vir aqui e vai ficar disponível para mim aqui, ó.
Então dois servers estão sendo aplicados agora esse firewall.
Aqui embaixo eu vou poder dar um nome.
Então eu vou chamar curso Docker fechado.
E aí, pessoal, como vocês podem ver aqui, né, ó, ele vai ter a opção, o botãozinho Create Fire.
Quando eu clicar no Create Fire, ele já vai aplicar para mim esse firewall nas máquinas, ó.
Então tá, tá rodando, ó, Fully Applied.
Então terminou de rodar, aplicar aqui o firewall.
Se eu clicar no firewall, eu vou ver as regras.
Se eu clicar aqui em Resources, eu vou poder ver os servidores, tá.
E aí eu vou vir aqui e vou poder adicionar mais servidores dentro dessa minha regra de firewall, caso necessário.
Se eu for no servidor, eu vou no servidor, eu vou clicar aqui, eu vou vir aqui em Firewalls e vai estar aqui, ó.
Quais são os firewalls que eu tenho.
Como eu tenho só um firewall, esse botão está desabilitado.
Mas se eu criasse mais firewalls, mais regras de firewalls, eu poderia atribuir mais firewalls aqui, tá, pessoal?
Então, aqui na Hatcher é muito flexível trabalhar com isso daí.
Então eu posso vir tanto no menu Firewalls, clicar no Firewalls, clicar em Resources e aplicar numa máquina,
ou eu posso ir na máquina, na abinha Firewalls da VPS e aplicar o firewall lá.
Fica bem simples e bem prático de poder trabalhar assim.
