---
tipo: copy
projeto: jrp-07-2026-12
canal: e-mail (ActiveCampaign)
status: versão simples no AC (automação 13, inativa) desde 13/11; versão longa abaixo fica como opção
atualizado: 2026-11-13
---

# Onboarding · E-mail

## No ar no AC: v2 (13/11, 14h30)

Pedido do Marcos Paulo: a v1 ficou feia e direta demais. A v2 tem fundo branco e nenhuma imagem, títulos em Playfair Display e texto em Montserrat (com Georgia e Arial de reserva), tom acolhedor, a agenda com os temas das lives, "o que você vai levar", uma dica, dois botões verdes bem chamativos para o grupo (`utm_content=botao_topo` e `botao_final`) e a assinatura com frase dele. HTML: `copy/email/html/onboarding_v2.html`. Prévia: `copy/email/imagens/onboarding_v2_previa.png`.

**Remetente:** Alessandro Lima Pires · contato@alimapires.com.br (o Gmail não envia: domínio não verificado).
**Assunto:** %FIRSTNAME%, sua inscrição na Jornada está confirmada ✅

**Não abrir no editor do AC:** o e-mail nasceu no editor de arrastar e, ao ser aberto, ele regrava o design da IA por cima do HTML. Mudança só pela API (`message_edit` da v1).
**Pré-cabeçalho:** Seja bem-vindo! Falta só 1 passo para você receber os links das lives: entrar no grupo VIP.

![[projetos/grupo-participa/diamante/alessandro-lima-pires/jrp-07-2026-12/copy/email/imagens/onboarding_v2_previa.png]]

## v1 (substituída)

Automação **13** `[jrp-07-2026-12] ONBOARDING` (inativa): entrou na lista 6 → tag 30 → webhook do Make → e-mail (campanha 102, mensagem 77). HTML em `copy/email/html/onboarding_v1.html`. Remetente: Alessandro Lima Pires · alimapiresadv@gmail.com. Assunto: "Inscrição confirmada: Jornada da Revolução Patrimonial". Pré-cabeçalho: "Falta 1 passo: entre no grupo VIP para receber os links das lives." Texto curto com a agenda e um botão só, **ENTRAR NO GRUPO VIP** → `https://sndflw.com/i/jornadarevolucao?utm_source=email&utm_medium=onboarding&utm_campaign=jrp-07-2026-12`.

Atenção: o HTML foi gravado pela API. Se alguém abrir esse e-mail no editor visual do AC e salvar, o editor pode voltar ao modelo que a IA do AC gerou (com foto de banco de imagens e botão sem link). Editar só pelo código.

## Versão longa (opção, não usada)

Voltar: [[projetos/grupo-participa/diamante/alessandro-lima-pires/jrp-07-2026-12/README|JRP dezembro]]. Modelo: onboarding do ATM 2 da Dra. Elaine.

**Nome no AC:** `[jrp-07-2026-12] E-MAIL · ONBOARDING · v1`. **Gatilho:** entrou na lista 6.
**Remetente:** Alessandro Lima Pires (endereço a confirmar).
**Assunto:** Inscrição confirmada: Jornada da Revolução Patrimonial
**Pré-cabeçalho:** Falta 1 passo para você receber os links das lives e do seminário.
**Botão:** ENTRAR NO GRUPO VIP → `https://sndflw.com/i/jornadarevolucao?utm_source=email&utm_medium=onboarding`

## Texto

> Olá, %FIRSTNAME%, tudo bem?
>
> Aqui é o Alessandro Lima Pires. A sua inscrição na **Jornada da Revolução Patrimonial** está registrada. Seja muito bem-vindo, seja muito bem-vinda.
>
> Eu preparei esta Jornada para trazer luz, sem juridiquês, a um assunto que a maioria das famílias brasileiras só descobre no pior momento: o inventário. E, pasmem, senhores: ele é hoje o maior inimigo da família brasileira.
>
> **Vem comigo. Tudo ao vivo, às 19h30 (horário de Brasília):**
>
> - **23/11 · Live 1:** Testamento, doação ou seguro de vida: qual deles realmente evita o inventário?
> - **26/11 · Live 2:** Lula reeleito: o que pode mudar no seu patrimônio e na herança dos seus filhos?
> - **30/11 · Live 3:** Como a reforma tributária muda o futuro dos seus filhos?
> - **03/12:** Pré-seminário
> - **07, 08 e 09/12:** Seminário da Jornada da Revolução Patrimonial
>
> **Os links de acesso saem somente no grupo VIP do WhatsApp.** E lá dentro tem um presente esperando por você.
>
> **[ENTRAR NO GRUPO VIP]**
>
> No grupo, só eu e a minha equipe enviamos mensagens. Não é grupo de conversa: é o seu canal de acesso à Jornada.
>
> Quem não se planeja é engolido pelo sistema. Não precisa ser assim.
>
> Fique com Deus, um forte abraço.
> **Alessandro Lima Pires**
> Advogado · Planejamento patrimonial e sucessório da família
