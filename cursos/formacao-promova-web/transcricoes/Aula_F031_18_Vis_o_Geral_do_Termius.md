---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "4. Acesso Via SSH da VPS com Termius"
tag: "#F031"
message_id: 33
tamanho_mb: 120.5
atualizado: 2026-10-19
---

# #F031 18. Visão Geral do Termius

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `4. Acesso Via SSH da VPS com Termius`
- **Tamanho do Arquivo Original:** `120.5 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] pessoal, nesse módulo eu vou falar com vocês sobre o acesso SSH ao seu servidor, então em algum momento você vai ter que acessar o SSH, então no setup inicial do servidor a gente usa ele via SSH ou no momento de emergência onde o Portainer não está acessível a gente vai usar o SSH, para diversas manutenções nos sistemas a gente vai usar o SSH, então é muito importante que você tenha o SSH de todos os seus servidores de maneira bem simples
[00:30 - 00:59] bem fácil e bem organizada, bem acessível também aí para você no seu dia a dia. E para esse curso aqui pessoal eu vou usar o Termius, o Termius é um dos melhores sistemas que eu já vi até hoje assim de gerenciamento de SSH, ele gerencia brilhantemente e ele tem uma versão gratuita que é o que eu vou usar aqui nesse módulo que você vai poder instalar no Mac e no Windows para você ter acesso aí aos seus terminais
[00:59 - 01:29] SSH. Então pessoal, eu vou deixar para vocês aqui o link nessa página para você poder acessar o site do Termius e fazer o download. Então aqui pessoal no site do Termius ele fala que ele é um cliente SSH, um terminal SSH e pessoal é um dos melhores que tem, ele é muito prático. Aqui pessoal nesse módulo eu vou mostrar para vocês como que vocês vão gerenciar ali as suas senhas, os seus servidores
[01:29 - 01:59] usando a versão gratuita. Mas eu aconselho você que quer ser um gestor de VPS, você que vai ter seus VPS a assinar o Termius. Ele é bem barato. Pessoal, se você instalar o Termius no seu Android e você vai entrar, vai logar nele certinho, você vai pagar R$15,00 por mês. No iPhone também é um preço bem acessível. Já na web, se você assinar ele pela web, já vai cair ali para em torno de R$50,00 por mês. Então assina pelo
[01:59 - 02:19] seu celular, você vai ter um descontão aí na assinatura do Termius. E a ideia dele pessoal é ele sincronizar os seus servidores nos seus dispositivos usando a versão paga. Então o maior benefício para mim é que eu estou na rua pessoal, hoje eu tenho dois celulares e um tablet. Um celular de serviço, um pessoal e um tablet que eu uso para trabalhar.
[02:19 - 02:32] Eu tenho dois Mac e um Windows. Então eu tenho vários dispositivos pessoal. E por quê? Porque eu tenho a minha mobilidade. Então dependendo de onde eu for, eu vou levar meu notebook, eu vou levar aqui o celular, eu vou levar o tablet.
[02:32 - 02:46] Porque eu preciso dar algum tipo de suporte para algum cliente, eu preciso olhar algum servidor caso trave alguma coisa. Então pessoal, eu não posso ficar travado em... Nossa, que cem que é mesmo? Qualquer IP daquela máquina. Não pode acontecer isso pessoal.
[02:47 - 02:55] Eu tenho que ser rápido, eu tenho que ser ágil. Nesse caso pessoal, nesse caso específico, o Termius me resolve o problema 100%.
[02:55 - 03:00] De todos os sistemas que eu assino pessoal, eu acho que o que eu assino com mais gosto é o Termius.
[03:01 - 03:06] Porque toda vez que eu precisei dele, foi num apuro e graças a ele eu consegui resolver rapidamente o problema.
[03:07 - 03:12] Então pessoal, eu recomendo, tá? Se for possível, você está dentro das suas possibilidades aí, assina o Termius.
[03:13 - 03:14] Ele é um sistema fantástico.
[03:15 - 03:24] Então, só o fato de estar disponível para Android, iPhone, Mac e Windows, já é legal porque você vai sincronizar em todos os computadores, em todos os seus dispositivos,
[03:24 - 03:31] até mesmo com a equipe, a sua equipe, e você vai poder compartilhar os acessos aos seus servidores.
[03:31 - 03:35] Então, pessoal, você aí que quer entrar nessa área, você que está...
[03:35 - 03:43] Luiz, eu estou almejando aqui entrar nessa área de trabalhar com sistemas, trabalhar com servidores, é obrigatório você ter o Termius hoje em dia.

---

## 📄 Transcrição Integral Contínua

pessoal, nesse módulo eu vou falar com vocês sobre o acesso SSH ao seu servidor, então em algum momento você vai ter que acessar o SSH, então no setup inicial do servidor a gente usa ele via SSH ou no momento de emergência onde o Portainer não está acessível a gente vai usar o SSH, para diversas manutenções nos sistemas a gente vai usar o SSH, então é muito importante que você tenha o SSH de todos os seus servidores de maneira bem simples
bem fácil e bem organizada, bem acessível também aí para você no seu dia a dia. E para esse curso aqui pessoal eu vou usar o Termius, o Termius é um dos melhores sistemas que eu já vi até hoje assim de gerenciamento de SSH, ele gerencia brilhantemente e ele tem uma versão gratuita que é o que eu vou usar aqui nesse módulo que você vai poder instalar no Mac e no Windows para você ter acesso aí aos seus terminais
SSH. Então pessoal, eu vou deixar para vocês aqui o link nessa página para você poder acessar o site do Termius e fazer o download. Então aqui pessoal no site do Termius ele fala que ele é um cliente SSH, um terminal SSH e pessoal é um dos melhores que tem, ele é muito prático. Aqui pessoal nesse módulo eu vou mostrar para vocês como que vocês vão gerenciar ali as suas senhas, os seus servidores
usando a versão gratuita. Mas eu aconselho você que quer ser um gestor de VPS, você que vai ter seus VPS a assinar o Termius. Ele é bem barato. Pessoal, se você instalar o Termius no seu Android e você vai entrar, vai logar nele certinho, você vai pagar R$15,00 por mês. No iPhone também é um preço bem acessível. Já na web, se você assinar ele pela web, já vai cair ali para em torno de R$50,00 por mês. Então assina pelo
seu celular, você vai ter um descontão aí na assinatura do Termius. E a ideia dele pessoal é ele sincronizar os seus servidores nos seus dispositivos usando a versão paga. Então o maior benefício para mim é que eu estou na rua pessoal, hoje eu tenho dois celulares e um tablet. Um celular de serviço, um pessoal e um tablet que eu uso para trabalhar.
Eu tenho dois Mac e um Windows. Então eu tenho vários dispositivos pessoal. E por quê? Porque eu tenho a minha mobilidade. Então dependendo de onde eu for, eu vou levar meu notebook, eu vou levar aqui o celular, eu vou levar o tablet.
Porque eu preciso dar algum tipo de suporte para algum cliente, eu preciso olhar algum servidor caso trave alguma coisa. Então pessoal, eu não posso ficar travado em... Nossa, que cem que é mesmo? Qualquer IP daquela máquina. Não pode acontecer isso pessoal.
Eu tenho que ser rápido, eu tenho que ser ágil. Nesse caso pessoal, nesse caso específico, o Termius me resolve o problema 100%.
De todos os sistemas que eu assino pessoal, eu acho que o que eu assino com mais gosto é o Termius.
Porque toda vez que eu precisei dele, foi num apuro e graças a ele eu consegui resolver rapidamente o problema.
Então pessoal, eu recomendo, tá? Se for possível, você está dentro das suas possibilidades aí, assina o Termius.
Ele é um sistema fantástico.
Então, só o fato de estar disponível para Android, iPhone, Mac e Windows, já é legal porque você vai sincronizar em todos os computadores, em todos os seus dispositivos,
até mesmo com a equipe, a sua equipe, e você vai poder compartilhar os acessos aos seus servidores.
Então, pessoal, você aí que quer entrar nessa área, você que está...
Luiz, eu estou almejando aqui entrar nessa área de trabalhar com sistemas, trabalhar com servidores, é obrigatório você ter o Termius hoje em dia.
