---
tipo: copy
canal: api
atualizado: 2026-11-04
status: montado; a troca depende do teste e do ok do Marcos Paulo
---

# Onboarding do PB no n8n + Infobip 2976

Migração das automações do Unnichat `MQL_1 - ONBOARDING (v2)` e `AK1_1 - ONBOARDING (07.10)`. Enquanto os endereços abaixo não forem ligados, o onboarding segue no Unnichat.

## Endereços de entrada (POST)

| Público | Endereço |
|---|---|
| MQL (grupo VIP) | `https://n8n.grupoparticipa.app.br/webhook/pb-2026-11-on-mql-a41f7c9e2b60` |
| Normal (grupo GERAL) | `https://n8n.grupoparticipa.app.br/webhook/pb-2026-11-on-geral-7d3e58c1f0a9` |

Aceita formulário do ActiveCampaign (`contact[phone]`, `contact[first_name]`) e JSON do site. Telefone: `phone`, `telefone`, `whatsapp`, `celular` ou `fone`. Nome: `first_name`, `nome` ou `name`. O número não recebe duas vezes (o final 1203 não trava, para teste).

## Fluxos

- `[pb-2026-11] ONBOARDING · INSCRITO → TEMPLATE · Infobip 2976` (xKTqpuz814wTqTsB)
- `[pb-2026-11] ONBOARDING · BOTÕES · Infobip 2976` (qkxyZxiexWmz9TsR)
- A Infobip só aceita uma assinatura de entrada por número, e a do 2976 aponta para `[sem-atm-27-2026-10] ONBOARDING API`. Por isso esse fluxo ganhou um ramo que encaminha ao PB os botões com código `PB_`.
- Tabelas: `pb_2026_11_onboarding_enviados`, `pb_2026_11_onboarding_cliques`; quem sai entra na mesma lista de saída já usada nos envios do PB.

## Primeira mensagem (template, imagem `imagens/pb_on_inscricao_v2.jpg`)

`pb_2026_11_on_mql_u1` e `pb_2026_11_on_ak1_u1`: botões Acessar material, Parar mensagens e Entrar no grupo. `_u2` é a reserva sem o botão de link.

> Olá, {{1}}! Sua inscrição no Patrimônio Brasil está confirmada.
>
> *Para entrar no grupo oficial no WhatsApp, clique em*: https://o.patrimoniobrasil.com.br/on-grupo-vip (MQL) ou /on-grupo-geral (Normal)
>
> Os links de acesso às transmissões e os avisos referentes à sua inscrição serão enviados pelo grupo.
>
> Para receber o material, toque em Acessar material.

## Respostas aos botões

**Acessar material, MQL:**

> Entre em nossos canais oficiais para ficar informado com as principais novidades do evento!
>
> 👉 https://o.patrimoniobrasil.com.br/on-grupo-vip
>
> Nos vemos nas transmissões, dias 9, 10 e 11/11, sempre às 19h30! 🚀

**Acessar material, Normal:**

> 📂 Seu material já está disponível!
>
> Você encontra tudo na descrição do grupo oficial do Patrimônio Brasil no WhatsApp.
>
> Ainda não entrou no grupo? Toque aqui:
> 👉 https://o.patrimoniobrasil.com.br/on-grupo-geral
>
> Nos vemos nas transmissões, dias 9, 10 e 11/11, sempre às 19h30! 🚀

**Parar mensagens:**

> Pronto. Você não vai mais receber nossas mensagens sobre o Patrimônio Brasil.
