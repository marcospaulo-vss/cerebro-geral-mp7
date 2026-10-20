---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "4. Mautic"
tag: "#F074"
message_id: 76
tamanho_mb: 130.35
atualizado: 2026-10-19
---

# #F074 35. Mautic - Visão Geral

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `4. Mautic`
- **Tamanho do Arquivo Original:** `130.35 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:19] Olá, nesse módulo eu vou mostrar para vocês como instalar e configurar o Mautic. O Mautic, pessoal, é uma plataforma de automação de marketing que já existe há 10 anos. O Mautic não está aqui desde agora, ele está aqui desde sempre praticamente, 10 anos há bastante tempo no mundo do open source.
[00:19 - 00:45] E eu sei que recentemente, vamos colocar aí nos últimos 2, 3 anos, a automação de marketing ficou muito popular. Então o Mautic, ele já é um sistema muito consolidado nessa área. No universo open source, pessoal, ele é praticamente unânime, só existe ele nessa questão. E o Mautic, ele briga ali, pessoal, o foco dele é muito o ActiveCampaign, o Salesforce, né?
[00:45 - 00:53] Então ele é um sistema que ele se posiciona como uma automação mais tradicional. Então a gente vai ter aqui na plataforma o curso de Mautic, né?
[00:54 - 01:04] Mas a ideia dele, pessoal, é fazer aquela automação mais clássica, tá bom? Então ele não é um sistema de bot, ele não é um sistema, por exemplo, de CRM, ele é um sistema de automação.
[01:04 - 01:21] São 10 anos que ele está se aperfeiçoando cada vez mais nesse universo de segmentação de contatos, gerenciamento de leads, campanhas de automação, e-mails de broadcast, gerenciamento de links, de ativos, rastreamento de contatos.
[01:21 - 01:24] Então o foco maior do Mautic é esse, tá?
[01:24 - 01:34] E ele, pessoal, ele é um sistema que não é difícil de manter, não tem nenhum tipo de dificuldade técnica em manter o Mautic, até certo limite.
[01:35 - 01:40] Eu acredito que a grande maioria de vocês não vão chegar nesse limite.
[01:40 - 01:46] Mas essa instalação que eu vou fazer com vocês aqui, pessoal, vai garantir para vocês um bom uso por muito tempo.
[01:46 - 01:59] E eu até queria que vocês, não só com o Mautic, mas com todos os sistemas daqui para frente, entendesse, pessoal, que vocês não precisam ter um sistema escalável se vocês não precisam escalar esse sistema.
[02:00 - 02:08] É uma questão, é até meio estranho falar isso, mas assim, eu não preciso ter um carro de corrida se eu ando a 20 por hora na rua e a cada 100 metros é uma lombada.
[02:10 - 02:12] Então assim, não tem necessidade disso, tá gente?
[02:12 - 02:20] Então é bom vocês começarem com esse Mautic, esse Mautic que ele vai atender vocês por um bom tempo, daqui a pouquinho eu vou falar mais sobre limite com eles, tá?
[02:20 - 02:24] Mas entenda, pessoal, que vai começar aqui, tudo tem um começo, o começo vai ser esse.
[02:24 - 02:29] Lá na frente, se precisar, vocês vão criar a estratégia de escalabilidade dele.
[02:29 - 02:37] Aqui na Promo Web eu vou gravar curso disso, mas vocês não precisam, nem com o Mautic, nem com nenhum outro sistema, pessoal, de já começar escalando.
[02:37 - 02:40] Vocês estão do zero, no zero não tem que escalar.
[02:40 - 02:43] Vocês vão escalar, pessoal, quando vocês chegarem no limite do software.
[02:44 - 02:47] E dificilmente a maioria chega no limite do software.
[02:47 - 02:54] Então por mais que vai ter curso aqui de escalabilidade, segura a onda, pessoal, pra você poder perder menos tempo com isso, tá?
[02:54 - 03:01] Perder menos tempo com isso, perder menos dinheiro em ter uma infra estufada, uma infra muito grande pra ter lá mil contatos.
[03:02 - 03:06] Então eu acho que é legal de conversar sobre isso, e eu vou falar sobre isso em todos os sistemas,
[03:07 - 03:10] que você não precisa começar já na Fórmula 1.
[03:11 - 03:17] Você começa no kart, você vai avançando até que você chegue na Fórmula 1, se você chegar, se precisar.
[03:18 - 03:18] Tá bom?
[03:18 - 03:24] Então nesse nosso curso a instalação do Mautic, ela é padrão, vai atender muito bem vocês, tá bom?
[03:24 - 03:25] Muito bem vocês.
[03:26 - 03:29] Eu tenho certeza que vocês vão fazer muito bom uso aqui do Mautic.

---

## 📄 Transcrição Integral Contínua

Olá, nesse módulo eu vou mostrar para vocês como instalar e configurar o Mautic. O Mautic, pessoal, é uma plataforma de automação de marketing que já existe há 10 anos. O Mautic não está aqui desde agora, ele está aqui desde sempre praticamente, 10 anos há bastante tempo no mundo do open source.
E eu sei que recentemente, vamos colocar aí nos últimos 2, 3 anos, a automação de marketing ficou muito popular. Então o Mautic, ele já é um sistema muito consolidado nessa área. No universo open source, pessoal, ele é praticamente unânime, só existe ele nessa questão. E o Mautic, ele briga ali, pessoal, o foco dele é muito o ActiveCampaign, o Salesforce, né?
Então ele é um sistema que ele se posiciona como uma automação mais tradicional. Então a gente vai ter aqui na plataforma o curso de Mautic, né?
Mas a ideia dele, pessoal, é fazer aquela automação mais clássica, tá bom? Então ele não é um sistema de bot, ele não é um sistema, por exemplo, de CRM, ele é um sistema de automação.
São 10 anos que ele está se aperfeiçoando cada vez mais nesse universo de segmentação de contatos, gerenciamento de leads, campanhas de automação, e-mails de broadcast, gerenciamento de links, de ativos, rastreamento de contatos.
Então o foco maior do Mautic é esse, tá?
E ele, pessoal, ele é um sistema que não é difícil de manter, não tem nenhum tipo de dificuldade técnica em manter o Mautic, até certo limite.
Eu acredito que a grande maioria de vocês não vão chegar nesse limite.
Mas essa instalação que eu vou fazer com vocês aqui, pessoal, vai garantir para vocês um bom uso por muito tempo.
E eu até queria que vocês, não só com o Mautic, mas com todos os sistemas daqui para frente, entendesse, pessoal, que vocês não precisam ter um sistema escalável se vocês não precisam escalar esse sistema.
É uma questão, é até meio estranho falar isso, mas assim, eu não preciso ter um carro de corrida se eu ando a 20 por hora na rua e a cada 100 metros é uma lombada.
Então assim, não tem necessidade disso, tá gente?
Então é bom vocês começarem com esse Mautic, esse Mautic que ele vai atender vocês por um bom tempo, daqui a pouquinho eu vou falar mais sobre limite com eles, tá?
Mas entenda, pessoal, que vai começar aqui, tudo tem um começo, o começo vai ser esse.
Lá na frente, se precisar, vocês vão criar a estratégia de escalabilidade dele.
Aqui na Promo Web eu vou gravar curso disso, mas vocês não precisam, nem com o Mautic, nem com nenhum outro sistema, pessoal, de já começar escalando.
Vocês estão do zero, no zero não tem que escalar.
Vocês vão escalar, pessoal, quando vocês chegarem no limite do software.
E dificilmente a maioria chega no limite do software.
Então por mais que vai ter curso aqui de escalabilidade, segura a onda, pessoal, pra você poder perder menos tempo com isso, tá?
Perder menos tempo com isso, perder menos dinheiro em ter uma infra estufada, uma infra muito grande pra ter lá mil contatos.
Então eu acho que é legal de conversar sobre isso, e eu vou falar sobre isso em todos os sistemas,
que você não precisa começar já na Fórmula 1.
Você começa no kart, você vai avançando até que você chegue na Fórmula 1, se você chegar, se precisar.
Tá bom?
Então nesse nosso curso a instalação do Mautic, ela é padrão, vai atender muito bem vocês, tá bom?
Muito bem vocês.
Eu tenho certeza que vocês vão fazer muito bom uso aqui do Mautic.
