---
tipo: copy
atualizado: 2026-12-02
status: enviado à Meta em 02/12 (ordem dele); fluxo no n8n travado até a ordem de ligar
---

# API de recuperação e pós-compra · HT34 (Infobip 7946)

Disparo automático: a automação do ActiveCampaign chama o webhook do n8n (passo Webhook) e o n8n manda o template. Não consulta planilha. Todos em Utilidade (~R$ 0,08 por envio). Fonte das datas e do prazo: e-mails do HT34 no AC (18, 19 e 20/12, 10h às 18h, inscrições até 10/12).

Links dos botões:
- Checkout: `https://pay.hotmart.com/G56454430C?checkoutMode=10&off=jqigl9li&sck={{1}}` (oferta da recuperação; o `sck` diz de qual mensagem veio).
- Equipe: `https://hm.nivelouro.com.br/contato01` (o mesmo dos e-mails).
- Sair: resposta rápida `HT34REC_SAIR` (vai para a lista de quem pediu para sair).

| Código | Template | Automação do AC | Quando sai |
|---|---|---|---|
| api-rec-01 | `ht34_rec_carrinho_u1` | [HT] Abandono de Carrinho | 20 min depois |
| api-rec-02 | `ht34_rec_aguardando_u1` | [HT] Aguardando Pagamento | 10 min depois |
| api-rec-03 | `ht34_rec_pix_expirado_u1` | [HT] PIX Expirado | junto com o e-mail 1.2 (~24 h), no ramo de quem não pagou |
| api-rec-04 | `ht34_rec_cartao_u1` | [HT] Cartão Recusado | junto com o e-mail (1 h), no ramo de quem não pagou |
| api-rec-05 | `ht34_rec_cancelada_u1` | [HT] Compra Cancelada | 30 min depois |
| api-pos-01 | `ht34_pos_checkin_u1` | [HT] Boas-vindas e acesso ao Óbvio | 24 h depois da compra (vai a todos os compradores; o texto diz "se ainda não fez") |

Fora das 8h às 21h, a mensagem espera até as 8h. Cada pessoa recebe cada mensagem uma vez só.

## api-rec-01 · Carrinho abandonado

> Olá, {{1}}. Aqui é o Prof. Marcio Carvalho de Sá.
>
> Aviso: a sua inscrição no Holding Total foi iniciada e ainda não foi concluída. O evento acontece nos dias 18, 19 e 20 de dezembro, das 10h às 18h, ao vivo.
>
> Para concluir, toque em *Concluir inscrição*. Se travou em algum passo, toque em *Falar com a equipe*.

Botões: Concluir inscrição · Falar com a equipe · Sair

## api-rec-02 · Aguardando pagamento (boleto ou Pix gerado)

> Olá, {{1}}. Aqui é o Prof. Marcio Carvalho de Sá.
>
> Aviso: o seu pedido do Holding Total foi gerado, com pagamento por boleto ou Pix. A inscrição é confirmada quando o pagamento compensar: no Pix, na hora; no boleto, de 1 a 3 dias úteis.
>
> O boleto e o código Pix foram enviados pela Hotmart para o seu e-mail. Se preferir pagar de outra forma, toque em *Gerar novo pedido*.

Botões: Gerar novo pedido · Falar com a equipe · Sair

## api-rec-03 · Pix expirado

> Olá, {{1}}. Aqui é o Prof. Marcio Carvalho de Sá.
>
> Aviso: o código Pix do seu pedido do Holding Total venceu antes do pagamento, e a inscrição não foi concluída. As inscrições vão até 10 de dezembro.
>
> Para gerar um novo código, toque em *Concluir inscrição*.

Botões: Concluir inscrição · Falar com a equipe · Sair

## api-rec-04 · Cartão recusado

> Olá, {{1}}. Aqui é o Prof. Marcio Carvalho de Sá.
>
> Aviso: o pagamento no cartão do seu pedido do Holding Total não foi aprovado pela operadora, e a inscrição não foi concluída.
>
> Você pode tentar com outro cartão ou pagar por Pix. Toque em *Concluir inscrição*.

Botões: Concluir inscrição · Falar com a equipe · Sair

## api-rec-05 · Compra cancelada

> Olá, {{1}}. Aqui é o Prof. Marcio Carvalho de Sá.
>
> Aviso: o seu pedido do Holding Total foi cancelado, e a inscrição não foi concluída. As inscrições vão até 10 de dezembro.
>
> Se quiser fazer um novo pedido, toque em *Concluir inscrição*. Se o cancelamento não foi pedido por você, toque em *Falar com a equipe*.

Botões: Concluir inscrição · Falar com a equipe · Sair

## api-pos-01 · Check-in pendente no Óbvio

> Olá, {{1}}. Aqui é o Prof. Marcio Carvalho de Sá.
>
> Aviso: se você ainda não fez o check-in na área de membros do Holding Total, faça agora. Sem ele, você não entra no evento.
>
> 1. Toque em *Área de membros*, abaixo.
> 2. Entre com o e-mail da sua compra.
> 3. No primeiro acesso, a senha é *12345678*.
> 4. Crie a sua senha e aceite o acordo de participante.
>
> Travou em algum passo? Toque em *Falar com a equipe*.

Botões: Área de membros (`https://holdingtotal.obv.io/login`) · Falar com a equipe · Sair
