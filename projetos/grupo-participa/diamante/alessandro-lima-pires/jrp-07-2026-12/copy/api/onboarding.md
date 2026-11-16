---
tipo: copy
projeto: jrp-07-2026-12
canal: api (ManyChat · WhatsApp)
status: v2 (16/11) aguardando aprovação; tags e campos criados no ManyChat
atualizado: 2026-11-16
---

# Onboarding · API (ManyChat)

Voltar: [[projetos/grupo-participa/diamante/alessandro-lima-pires/jrp-07-2026-12/README|JRP dezembro]]. Regras do template: [[mensageria/template-utility]].

**Entrada:** AC (lista 6) → webhook → Make → ManyChat: cria ou acha o contato pelo telefone e dispara o fluxo `[jrp-07-2026-12] ONBOARDING API`. Para um contato novo, a primeira mensagem tem de ser um template aprovado pela Meta.

## Fluxo `[jrp-07-2026-12] ONBOARDING API` (v2, 16/11)

Mesmo desenho do modelo que funciona (F1 - Captação Isca Digital, maio/26), com a ordem pedida: **primeiro o grupo, depois o formulário**. Cada mensagem dá um motivo para a ação. Mapa visual: `copy/api/imagens/fluxo_onboarding_api.png`.

| # | Bloco | O que faz | Ações (tags e campos) |
|---|---|---|---|
| 0 | Template `jrp_07_2026_12_insc_u1` | Avisa a inscrição; botões **QUERO O LINK** e **Sair** | |
| 0b | Sair | Mensagem de saída | + `[jrp-07-2026-12] saiu`, + `BLOQUEAR CONTATO`, − `[jrp-07-2026-12] lead` |
| 1 | QUERO O LINK → Mensagem 1 | Agenda + motivo para entrar no grupo; botões **ENTRAR NO GRUPO** e **VOU ENTRAR DEPOIS** | + `[jrp-07-2026-12] quer-o-link` |
| 2 | ENTRAR NO GRUPO → Mensagem 2 | Botão de link **ENTRAR NO GRUPO** | no clique: + `[jrp-07-2026-12] clicou-grupo`, `jrp_07_2026_12_grupo` = sim |
| 3 | VOU ENTRAR DEPOIS → Mensagem 3 | Motivo para não deixar para depois + botão de link **ENTRAR NO GRUPO** | + `[jrp-07-2026-12] entrar-depois`, `jrp_07_2026_12_grupo` = depois; no clique: as mesmas do bloco 2 |
| 4 | Atraso de 1 min após o clique no grupo → Mensagem 4 | O pedido e o presente: botão de link **QUERO O E-BOOK** | no clique: + `[jrp-07-2026-12] clicou-formulario`, `jrp_07_2026_12_formulario` = sim |
| 5 | Saindo do bloco 3: atraso de 3 h → condição "não tem a tag clicou-grupo" → Mensagem 5 | Lembrete com o botão do grupo (dentro das 24 h, sem custo de template) | no clique: as mesmas do bloco 2, depois segue para o bloco 4 |

Tags e campos já criados no ManyChat do ALP em 16/11 (pela API):

| Tipo | Nome | ID |
|---|---|---|
| Tag | `[jrp-07-2026-12] lead` (posta pelo Make) | 101706086 |
| Tag | `[jrp-07-2026-12] quer-o-link` | 101921577 |
| Tag | `[jrp-07-2026-12] clicou-grupo` | 101921580 |
| Tag | `[jrp-07-2026-12] entrar-depois` | 101921582 |
| Tag | `[jrp-07-2026-12] clicou-formulario` | 101921587 |
| Tag | `[jrp-07-2026-12] saiu` | 101921590 |
| Tag | `BLOQUEAR CONTATO` (já existia) | 73641733 |
| Campo | `jrp_07_2026_12_grupo` (texto: sim / depois) | 15166413 |
| Campo | `jrp_07_2026_12_formulario` (texto: sim) | 15166414 |
| Campo | `phone` (o Make grava, para achar o contato) | 14492645 |

Não usei os campos antigos `entrou_grupo` e `preencheu-formulario`: eles já têm valores de maio e misturariam os eventos.

## Artes (v4 despoluída; v3 em 16/11, 1080x1350, em `copy/api/imagens/`)

Pouca foto do Alessandro (pedido do MP): só a arte da inscrição tem a foto dele. Modelo: onboarding do ATM Elaine ("98% concluída").

| Mensagem | Arte | O que mostra |
|---|---|---|
| 0 · Template (se tiver cabeçalho de imagem) | `jrp_api_inscricao.jpg` | Foto dele no círculo, "98% concluída", "Falta só 1 passo: entre no grupo", botão "Toque em Quero o link" |
| 1, 2, 3 e 5 · Grupo | `jrp_api_grupo.jpg` | Celular com o convite do grupo (foto do grupo, nome, botão verde "Entrar no grupo") |
| 4 · Formulário | `jrp_api_ebook.jpg` | Capa do e-book "5 problemas…", selo "grátis na hora", o que recebe e os 3 passos |

As versões anteriores (6 artes com foto) foram para `copy/api/imagens/APAGAR/`. Prévia: `jrp_api_previa.png`. Gerador: `pecas/fonte/gera-artes-api.js`.

## Bloco 0 · Template `jrp_07_2026_12_insc_u1` (Utilidade)

Botões de resposta rápida: **QUERO O LINK** e **Sair**. Rodapé: `Para parar de receber mensagens, toque em Sair.`

> Aviso: a sua inscrição na Jornada da Revolução Patrimonial está registrada. As lives são ao vivo, às 19h30 (horário de Brasília), a partir de 23/11.
>
> Os links de acesso são enviados somente no grupo oficial do WhatsApp.
>
> Toque em Quero o link para receber o acesso ao grupo.
>
> Alessandro Lima Pires

Reserva `_u2` (a mais neutra, se a Meta reprovar ou classificar como Marketing):

> Inscrição registrada na Jornada da Revolução Patrimonial. Lives ao vivo às 19h30 (horário de Brasília), a partir de 23/11. Os links de acesso são enviados no grupo oficial do WhatsApp. Toque em Quero o link para receber o acesso.

## Bloco 0b · Sair

> Pronto. Você não vai mais receber as minhas mensagens sobre a Jornada. Um forte abraço.

## Bloco 1 · Mensagem 1 (depois do QUERO O LINK)

Motivo da ação: o link de cada live só sai no grupo, e tem um presente lá dentro.

> Que bom ter você comigo, {{first_name}}! 🙏
>
> Aqui é o Alessandro Lima Pires, advogado de planejamento patrimonial e sucessório da família.
>
> Anote na sua agenda, sempre às 19h30 (horário de Brasília):
>
> 📌 *23/11* · Testamento, doação ou seguro de vida: qual deles realmente evita o inventário?
> 📌 *26/11* · Lula reeleito: o que pode mudar no seu patrimônio e na herança dos seus filhos?
> 📌 *30/11* · Como a reforma tributária muda o futuro dos seus filhos?
> 📌 *03/12* · Pré-seminário
> 📌 *07, 08 e 09/12* · Seminário da Jornada da Revolução Patrimonial
>
> Agora o passo mais importante: *entrar no grupo oficial da Jornada*. É por lá que eu envio o link de cada live. Quem não está no grupo, não recebe. E lá dentro tem um presente esperando por você. 🎁

Botões: **ENTRAR NO GRUPO** · **VOU ENTRAR DEPOIS**

## Bloco 2 · Mensagem 2 (ENTRAR NO GRUPO)

Motivo: não ficar sem o link da primeira live.

> Perfeito! Toque no botão abaixo e entre agora, para não correr o risco de ficar sem o link da primeira live, no dia 23/11. 👇

Botão de link **ENTRAR NO GRUPO** → `https://sndflw.com/i/jornadarevolucao?utm_source=api&utm_medium=onboarding&utm_campaign=jrp-07-2026-12`

## Bloco 3 · Mensagem 3 (VOU ENTRAR DEPOIS)

Motivo: o link chega primeiro no grupo, e deixar para depois faz perder o começo.

> Tudo bem, {{first_name}}. 😊
>
> Só um alerta: o link de cada live chega *primeiro no grupo*, e quem deixa para a última hora costuma perder o começo. Entrar leva 5 segundos e você já fica garantido. 👇

Botão de link **ENTRAR NO GRUPO** → mesmo link

## Bloco 4 · Mensagem 4 (o formulário, depois do clique no grupo)

Motivo: a Jornada é preparada a partir das respostas, e quem responde ganha o e-book na hora.

> Enquanto as lives não começam, tenho um pedido e um presente para você.
>
> Quero preparar a Jornada para a *sua* realidade, e não para uma família genérica. Responda à minha pesquisa: leva uns 2 minutos e não pede nome, telefone nem e-mail. Com as suas respostas, eu escolho os exemplos e as dúvidas que vou responder ao vivo.
>
> No final, você recebe na hora o e-book *5 problemas que você evita ao fazer uma estrutura patrimonial*. 👇
>
> Um forte abraço,
> Alessandro Lima Pires

Botão de link **QUERO O E-BOOK** → `https://forms.gle/AiL1bNjU44RwbJ2T7`

## Bloco 5 · Mensagem 5 (lembrete, 3 h depois, só para quem não clicou no grupo)

Motivo: a primeira live está chegando e o link sai só no grupo.

> {{first_name}}, passando para lembrar: a primeira live da Jornada é no dia *23/11, às 19h30*, e o link sai *somente no grupo*.
>
> Entre agora e garanta o seu lugar. 👇

Botão de link **ENTRAR NO GRUPO** → mesmo link

## Custo

Orçamento de R$ 3.000 de API no evento. O template Utilidade custa perto de R$ 0,05 por entrega na Meta (conferir a tabela do ManyChat). Se a Meta classificar como Marketing, fica cerca de 7 vezes mais caro: por isso a `_u2` neutra de reserva. As mensagens 1 a 5 são livres (dentro das 24 h abertas pelo clique no template). Só o template é cobrado.
