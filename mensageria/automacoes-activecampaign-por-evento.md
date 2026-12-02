---
tipo: metodo
atualizado: 2026-12-02
---

# Automações do ActiveCampaign que se repetem a cada evento pago

Modelo montado no Holding Total (HT34, 30/11/2026) para valer em todo evento com venda pela Hotmart. As automações são fixas: a cada edição, troca-se só o nome e o conteúdo. Nunca se cria uma automação nova por edição.

## As três camadas

1. **Hotmart (fixa, ninguém mexe).** A integração põe a pessoa na lista do produto (HT: `Holding Total`, 403) e põe uma tag de evento: `[HT] Compra Aprovada`, `[HT] Abandono de Carrinho`, `[HT] Aguardando Pagamento`, `[HT] Compra Cancelada`, `[HT] Compra Reembolsada`, `[HT] Chargeback`, `[Recup] PIX Expirado`, `[Recup] Cancelado Cartão`, `[Recup] Aguardando Pgto`. No HT, ela também põe a tag da edição (`Holding Total Dez/26`). Essa lista e essas tags não mudam.
2. **Automações permanentes.** Cada uma dispara por uma tag da camada 1 e o gatilho nunca muda. Nome: `[PRODUTO] Etapa · o que faz · EDIÇÃO` (ex.: `[HT] PIX Expirado · HT34`).
3. **O que muda por edição** (o checklist abaixo).

## Mapa (HT)

| Etapa | Automação | Gatilho (tag da Hotmart) | O que leva da edição |
|---|---|---|---|
| Lead | [HT] Fluxograma · entrega do PDF | tag da isca | PDF |
| Recuperação | [HT] Abandono de Carrinho (3 e-mails, d0/d1/d2) | `[HT] Abandono de Carrinho` | link do checkout |
| Recuperação | [HT] Aguardando Pagamento | `[HT] Aguardando Pagamento` | link do checkout |
| Recuperação | [HT] PIX Expirado (2 e-mails) | `[Recup] PIX Expirado` | datas, prazo de inscrição, link |
| Recuperação | [HT] Cartão Recusado | `[Recup] Cancelado Cartão`, `[Recup] Aguardando Pgto` | datas, prazo, link |
| Recuperação | [HT] Compra Cancelada | `[HT] Compra Cancelada` | link do checkout |
| Compra | [HT] Compra Aprovada (centro: tira as tags de recuperação, tira das automações de recuperação, põe na lista e na tag da edição) | `[HT] Compra Aprovada` | tag e lista da edição |
| Compra | [HT] Boas-vindas e acesso ao Óbvio · e-mail | tag da edição | datas, acesso ao Óbvio (login, senha padrão), grupo, matrícula |
| Compra | [HT] Onboarding API · webhook n8n | entrou na lista do produto | URL do webhook do n8n da edição |
| Ativação | [HT] Check-in Óbvio · planilha | tag de check-in que o Óbvio põe | tag e planilha da edição |

O webhook da API dispara pela lista, onde também entra quem não comprou. Por isso o fluxo do n8n só manda a quem está na aba de vendas aprovadas da edição (ver [onboarding-whatsapp-n8n.md](onboarding-whatsapp-n8n.md)).

## Checklist a cada edição

1. Nome de cada automação com a edição nova (`· HT34` → `· HT35`).
2. Datas, horário e prazo de inscrição no texto dos e-mails. Procurar datas antigas em todos (no HT34 estavam as de julho no PIX e no Cartão).
3. Link do checkout: confira se a oferta ainda existe. Os e-mails de recuperação podem ter uma oferta própria, com o mesmo preço da página, para separar as vendas da recuperação (no HT, `jqigl9li`); não unifique com a da página. Use também o `sck` no link para saber de qual e-mail veio.
4. Link do grupo dos compradores.
5. Tag e lista da edição na Compra Aprovada.
6. URL do webhook do n8n da edição: onboarding e recuperação por API (no HT34, um passo Webhook em cada automação de recuperação e na de boas-vindas, ver `projetos/.../holding-total-2026-12/pecas/sobe_recuperacao.py`).
7. Tag e planilha do check-in.
8. Desligar as automações de eventos que já passaram.

## O que a API do AC faz e não faz

- **Faz:** editar o HTML e o assunto de um e-mail (`PUT /messages/{id}`), renomear uma automação (`PUT /automations/{id}`) e trocar os parâmetros de um passo existente, como a URL do webhook, a tag ou a lista (`PUT /automationBlocks/{id}`, mandando `automation`, `parent`, `ordernum`, `type` e `params`).
- **Incluir passo novo (testado em 02/12):** o `POST /automationBlocks` cria o passo solto; em seguida um `PUT` no mesmo passo com `parent` (o passo de início ou o ramo) e `ordernum` o encaixa. Para pôr no início, antes empurre os outros filhos do início (`ordernum` + 1, do maior para o menor). Passos `else` não aceitam `PUT` ("action type not recognized"): onde há "se/senão", inclua o passo no fim de um ramo, sem mover nada.
- **Não faz:**
  - Trocar o gatilho.
  - Ligar ou desligar: o `PUT status` responde, mas o status não muda.
  - Esses três se fazem no editor.
- Antes de mudar, guarde o HTML e os passos de antes para poder desfazer.
