---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "3. Configurações de Firewall"
tag: "#F027"
message_id: 29
tamanho_mb: 130.4
atualizado: 2026-10-19
---

# #F027 14. Visão Geral do Edge Firewall

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `3. Configurações de Firewall`
- **Tamanho do Arquivo Original:** `130.4 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:10] Pessoal, então, agora que vocês já entenderam o que é um firewall, que é um controle das portas, que é um bloqueio que você aplica, eu tenho que explicar para vocês o que é o Edge Firewall.
[00:11 - 00:17] Então, você vai ter o firewall tradicional e você vai ter esse Edge Firewall que ele roda na nuvem.
[00:17 - 00:26] Então, pessoal, com o Edge Firewall, você coloca um bloqueio a nível do seu provedor e não a nível da sua VPS.
[00:27 - 00:29] Então, vamos fazer uma continha rapidinha aqui, pessoal.
[00:30 - 00:32] A sua máquina, ela tem memória e CPU.
[00:33 - 00:38] Conforme você usa o software, você vai consumindo a memória e o CPU da sua máquina.
[00:38 - 00:47] Se você instala o firewall na sua máquina, você vai ter um bot enviando milhares, milhões de requisições para uma porta.
[00:47 - 00:52] Então, você vai gastar a memória e CPU da sua máquina para poder bloquear aquilo.
[00:53 - 00:54] Esse é o firewall tradicional.
[00:55 - 00:57] Qual o problema disso, pessoal?
[00:57 - 01:02] Vocês, às vezes, já tem até uma máquina muito limitada de recurso ali, porque a gente quer economizar, a gente não quer gastar tanto.
[01:03 - 01:05] Então, eu já estou no limite para rodar as minhas aplicações.
[01:06 - 01:08] Eu ainda vou ter que rodar um firewall ali.
[01:09 - 01:13] Então, o Edge Firewall, ele tira o firewall de dentro da VPS.
[01:14 - 01:17] A gente não vai colocar nenhum firewall na VPS.
[01:17 - 01:23] Eu vou colocar o firewall na nuvem, no meu provedor de serviço, no DigitalOcean ou na Hetzner.
[01:23 - 01:31] Então, a hora que acontecer uma situação de algum bot, algum tipo de invasão, algum sistema que enviar milhares, milhões de requisições para uma porta,
[01:32 - 01:36] quem vai gastar memória e CPU é o DigitalOcean, não a minha VPS.
[01:36 - 01:37] É problema dele.
[01:37 - 01:40] Eu terceirizei para ele a segurança da minha rede.
[01:40 - 01:45] Eu uso a Hetzner, eu uso o DigitalOcean porque eles permitem que eu configure um firewall lá.
[01:46 - 01:47] Alguns provedores não têm.
[01:47 - 01:49] O Contabo, por exemplo, não tem a opção de firewall.
[01:50 - 01:52] Então, ali, pessoal, você está exposto.
[01:52 - 01:55] Um dos motivos de eu não indicar o Contabo em nenhum curso é esse.
[01:56 - 01:59] Eles não te dão nenhuma segurança nesse sentido.
[01:59 - 02:02] De falar assim, não, eu vou fechar aqui, eu vou proteger minha VPS.
[02:02 - 02:06] Somente esses IPs aqui, esses sistemas podem acessar os recursos.
[02:07 - 02:07] Outros não.
[02:08 - 02:10] Então, pessoal, é importante entender isso.
[02:11 - 02:14] O firewall comum, ele roda na sua máquina, consome os seus recursos.
[02:14 - 02:18] O Edge Firewall, ele roda na nuvem, ele consome recursos da nuvem.
[02:18 - 02:20] E não os recursos da sua máquina.
[02:20 - 02:25] Então, a gente vai configurar aqui no curso o firewall no DigitalOcean e na Hetzner
[02:25 - 02:28] para que vocês entendam como é que vocês vão acessar o painel
[02:28 - 02:31] e como que funciona toda a mecânica do firewall nos dois sistemas.
[02:32 - 02:37] E também vou apresentar para vocês as principais portas que vocês vão utilizar ali
[02:37 - 02:42] para poder configurar o firewall utilizando aqui o Docker Swarm,
[02:42 - 02:46] os sistemas que vocês vão aprender aqui no nosso curso de Docker.
[02:46 - 02:49] Então, assiste com bastante atenção esse curso.
[02:49 - 02:52] Não fica avançando aula, não fica avançando vídeo.
[02:52 - 02:56] Assiste com calma porque é um dos cursos mais importantes aqui da nossa jornada.
[02:56 - 03:01] Então, Edge Firewall roda na nuvem, Firewall normal roda na sua máquina.
[03:02 - 03:05] Firewall normal consome os seus recursos e a gente não quer isso.
[03:05 - 03:09] Firewall na nuvem, o Edge Firewall consome recursos do seu provedor.
[03:09 - 03:14] E aí, pessoal, terceirizei lá para ele, é problema dele aguentar o tranco lá das requisições.
[03:14 - 03:16] Então, é importante ter essa definição aí.

---

## 📄 Transcrição Integral Contínua

Pessoal, então, agora que vocês já entenderam o que é um firewall, que é um controle das portas, que é um bloqueio que você aplica, eu tenho que explicar para vocês o que é o Edge Firewall.
Então, você vai ter o firewall tradicional e você vai ter esse Edge Firewall que ele roda na nuvem.
Então, pessoal, com o Edge Firewall, você coloca um bloqueio a nível do seu provedor e não a nível da sua VPS.
Então, vamos fazer uma continha rapidinha aqui, pessoal.
A sua máquina, ela tem memória e CPU.
Conforme você usa o software, você vai consumindo a memória e o CPU da sua máquina.
Se você instala o firewall na sua máquina, você vai ter um bot enviando milhares, milhões de requisições para uma porta.
Então, você vai gastar a memória e CPU da sua máquina para poder bloquear aquilo.
Esse é o firewall tradicional.
Qual o problema disso, pessoal?
Vocês, às vezes, já tem até uma máquina muito limitada de recurso ali, porque a gente quer economizar, a gente não quer gastar tanto.
Então, eu já estou no limite para rodar as minhas aplicações.
Eu ainda vou ter que rodar um firewall ali.
Então, o Edge Firewall, ele tira o firewall de dentro da VPS.
A gente não vai colocar nenhum firewall na VPS.
Eu vou colocar o firewall na nuvem, no meu provedor de serviço, no DigitalOcean ou na Hetzner.
Então, a hora que acontecer uma situação de algum bot, algum tipo de invasão, algum sistema que enviar milhares, milhões de requisições para uma porta,
quem vai gastar memória e CPU é o DigitalOcean, não a minha VPS.
É problema dele.
Eu terceirizei para ele a segurança da minha rede.
Eu uso a Hetzner, eu uso o DigitalOcean porque eles permitem que eu configure um firewall lá.
Alguns provedores não têm.
O Contabo, por exemplo, não tem a opção de firewall.
Então, ali, pessoal, você está exposto.
Um dos motivos de eu não indicar o Contabo em nenhum curso é esse.
Eles não te dão nenhuma segurança nesse sentido.
De falar assim, não, eu vou fechar aqui, eu vou proteger minha VPS.
Somente esses IPs aqui, esses sistemas podem acessar os recursos.
Outros não.
Então, pessoal, é importante entender isso.
O firewall comum, ele roda na sua máquina, consome os seus recursos.
O Edge Firewall, ele roda na nuvem, ele consome recursos da nuvem.
E não os recursos da sua máquina.
Então, a gente vai configurar aqui no curso o firewall no DigitalOcean e na Hetzner
para que vocês entendam como é que vocês vão acessar o painel
e como que funciona toda a mecânica do firewall nos dois sistemas.
E também vou apresentar para vocês as principais portas que vocês vão utilizar ali
para poder configurar o firewall utilizando aqui o Docker Swarm,
os sistemas que vocês vão aprender aqui no nosso curso de Docker.
Então, assiste com bastante atenção esse curso.
Não fica avançando aula, não fica avançando vídeo.
Assiste com calma porque é um dos cursos mais importantes aqui da nossa jornada.
Então, Edge Firewall roda na nuvem, Firewall normal roda na sua máquina.
Firewall normal consome os seus recursos e a gente não quer isso.
Firewall na nuvem, o Edge Firewall consome recursos do seu provedor.
E aí, pessoal, terceirizei lá para ele, é problema dele aguentar o tranco lá das requisições.
Então, é importante ter essa definição aí.
