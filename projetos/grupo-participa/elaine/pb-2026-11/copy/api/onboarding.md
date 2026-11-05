---
tipo: copy
canal: api
atualizado: 2026-11-05
status: montado; a troca depende do teste e do ok do Marcos Paulo
---

# Onboarding do PB no n8n + Infobip 2976

## Fluxo atual (05/11)

1. **Template:** `pb_2026_11_on_mql_u5` e `pb_2026_11_on_ak1_u5`, imagem `pb_on_inscricao_v3.jpg`, um botão de resposta "Entrar no grupo" (`PB_GRUPO_MQL`, `PB_GRUPO_AK1`), sem link no corpo.
2. **Clique:** abre a janela de 24h e envia mensagem normal com a imagem `imagens/pb_on_grupo_material_v2.jpg` (sem data e sem botão desenhado), o aviso do material na descrição do grupo, a agenda e o botão de link "Entrar no grupo" (`/whatsapp/1/message/interactive/url-button`; a Messages API descarta o botão quando há imagem).
3. **Conferência:** `[pb-2026-11] ONBOARDING · CONFERÊNCIA` (5ulOr9X1YiRvg5hD), de 30 em 30 min, grava as abas "Inscritos · Receberam API" e "Inscritos · Não receberam API". O início é o primeiro envio real.

Os itens abaixo sobre `_u3` e "Acessar material" são a versão anterior.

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

## Primeira mensagem (template, imagem `imagens/pb_on_inscricao_v3.jpg`, com as 20 pessoas)

`pb_2026_11_on_mql_u3` e `pb_2026_11_on_ak1_u3`, aprovados como Utilidade. Botões: Entrar no grupo (link) e Acessar material. `_u4` é a reserva, sem "Falta só um passo". `_u1` e `_u2` não são mais usados.

> Olá, {{1}}! Sua inscrição no Patrimônio Brasil está confirmada.
>
> Falta só um passo: entrar no grupo oficial no WhatsApp. Os links de acesso às transmissões e os avisos referentes à sua inscrição serão enviados pelo grupo.
>
> *Para entrar no grupo clique em*: https://o.patrimoniobrasil.com.br/on-grupo-vip (MQL) ou /on-grupo-geral (Normal)
>
> Rodapé: Para parar mensagens, digite SAIR.

## Resposta a "Acessar material"

Mesmo texto nos dois públicos, com o link do grupo de cada um:

> 📂 *Seu material está na descrição do grupo oficial do Patrimônio Brasil.*
>
> Entre no grupo para acessar:
> 👉 link do grupo
>
> É pelo grupo também que você recebe o link de cada transmissão.
>
> 📅 *O Seminário Patrimônio Brasil acontece em 3 dias, sempre às 19h30 (horário de Brasília), ao vivo no YouTube:*
>
> *Segunda, 09/11:* Será que a sua família precisa de estruturação patrimonial?
>
> *Terça, 10/11:* Como evitar o inventário e proteger o seu patrimônio? Nesse dia, liberamos a calculadora O Número.
>
> *Quarta, 11/11:* A ferramenta que protege o seu patrimônio de vez.
>
> Toque no link acima e entre agora, para não perder nenhum aviso.
