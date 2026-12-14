---
tipo: metodo
atualizado: 2026-12-14
---

# Automações do ActiveCampaign que se repetem a cada evento pago

Modelo montado no Holding Total (HT34, 30/11/2026) para valer em todo evento com venda pela Hotmart. As automações são fixas: a cada edição, troca-se só o nome e o conteúdo. Nunca se cria uma automação nova por edição.

## As três camadas

1. **Hotmart (fixa, ninguém mexe).** A integração põe a pessoa na lista do produto (HT: `Holding Total`, 403) e põe uma tag de evento: `[HT] Compra Aprovada`, `[HT] Abandono de Carrinho`, `[HT] Aguardando Pagamento`, `[HT] Compra Cancelada`, `[HT] Compra Reembolsada`, `[HT] Chargeback`, `[Recup] PIX Expirado`, `[Recup] Cancelado Cartão`, `[Recup] Aguardando Pgto`. No HT, ela também põe a tag da edição (`Holding Total Dez/26`). Essa lista e essas tags não mudam.
2. **Automações permanentes.** Cada uma dispara por uma tag da camada 1 e o gatilho nunca muda. Nome no padrão abaixo (desde 14/12/2026): `[Produto] - Etapa`, sem a edição no nome.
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

1. O nome não muda mais por edição (padrão de 14/12). A edição fica na tag e na lista da Compra Aprovada.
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

## Padrão de nome e inventário por produto (14/12/2026)

Pedido do Marcos Paulo: as automações de compra de cada produto vendido sempre ficam no AC, prontas, para a casa nunca ficar no escuro e ter a métrica do ano (quantos entraram em cada etapa). Não se criam por projeto.

- Nome: `[Produto] - Etapa`, produto por extenso: `[Holding Total] - Compra Aprovada`, `[Sessão de Viabilidade] - Abandono de Carrinho`.
- Produtos: Holding Total, Holding Masters, Sessão de Viabilidade, Encontro THB, Encontro THB Online, Acelera Holding, Aurum (era `[AR]`).
- Etapas, nesta ordem: Pop-up Pré Checkout, Abandono de Carrinho, Boleto/Pix Gerado, Aguardando Pagamento, Pix Expirado, Cartão Recusado, Compra Aprovada, Compra Cancelada, Compra Reembolsada (inclui chargeback), Compra Reclamada, Oferta Direta. Variação de oferta vai entre parênteses: `Compra Aprovada (oferta 0ulco7sq)`.
- O gatilho é a tag da Hotmart do produto (`[HT] Compra Aprovada`, `[SV] Abandono de Carrinho`...). As tags não mudaram, só o nome da automação.

| ID | Nome atual | Ligada | Entradas | Nome antigo |
|---|---|---|---|---|
| 609 | [Acelera Holding] - Abandono de Carrinho | sim | 1590 | [AH] Abandono de Carrinho |
| 607 | [Acelera Holding] - Aguardando Pagamento | sim | 94 | [AH] Aguardando Pagamento |
| 608 | [Acelera Holding] - Boleto/Pix Gerado | sim | 0 | [AH] Boleto Emitido |
| 606 | [Acelera Holding] - Compra Aprovada | sim | 511 | [AH] Compra Aprovada |
| 330 | [Aurum] - Abandono de Carrinho | não | 242 | [AR] Carrinho Abandonado |
| 331 | [Aurum] - Aguardando Pagamento | não | 187 | [AR] Aguardando Pagamento |
| 325 | [Aurum] - Compra Aprovada | não | 454 | [AR] Compra Aprovada |
| 326 | [Aurum] - Compra Cancelada | não | 194 | [AR] Compra Cancelada |
| 328 | [Aurum] - Compra Reembolsada | não | 8 | [AR] Compra Reembolsada |
| 329 | [Aurum] - Oferta Direta | não | 813 | [AR] Oferta Direta |
| 327 | [Aurum] - Pop-up Pré Checkout | não | 775 | [AR] Pop-up Pré Checkout |
| 497 | [Aurum] - Sinal (oferta wf8gcs9f) | não | 38 | [AR] SINAL (off=wf8gcs9f) |
| 600 | [Encontro THB Online] - Compra Aprovada | não | 131 | [ETHB-ONLINE] Compra Aprovada |
| 357 | [Encontro THB] - Abandono de Carrinho | sim | 253 | [ETHB] Abandonado de Carrinho |
| 358 | [Encontro THB] - Aguardando Pagamento | não | 419 | [ETHB] Aguardando Pagamento |
| 354 | [Encontro THB] - Compra Aprovada | não | 1707 | [ETHB] Compra Aprovada |
| 355 | [Encontro THB] - Compra Cancelada | não | 0 | [ETHB] Compra Cancelada |
| 359 | [Encontro THB] - Compra Reembolsada | sim | 107 | [ETHB] Compra Reembolsada |
| 356 | [Encontro THB] - Pop-up Pré Checkout | não | 1495 | [ETHB]  Pop-up Pré Checkout |
| 316 | [Holding Masters] - Abandono de Carrinho | sim | 1601 | [HM] Abandono de Carrinho |
| 317 | [Holding Masters] - Aguardando Pagamento | sim | 1052 | [HM] Aguardando Pagamento |
| 404 | [Holding Masters] - Boleto/Pix Gerado | sim | 279 | [HM] Boleto Gerado |
| 310 | [Holding Masters] - Compra Aprovada | sim | 4500 | [HM] Compra Aprovada |
| 452 | [Holding Masters] - Compra Aprovada (oferta 0ulco7sq) | não | 14 | [HM] Compra Aprovada - Oferta 0ulco7sq |
| 500 | [Holding Masters] - Compra Aprovada (oferta hgph3cfh) | sim | 4 | [HM] Compra Aprovada - Oferta hgph3cfh |
| 453 | [Holding Masters] - Compra Aprovada (oferta pfkbv0ok) | não | 13 | [HM] Compra Aprovada - Oferta pfkbv0ok |
| 312 | [Holding Masters] - Compra Cancelada | sim | 1334 | [HM] Compra Cancelada |
| 314 | [Holding Masters] - Compra Reembolsada | não | 70 | [HM] Compra Reembolsada |
| 315 | [Holding Masters] - Oferta Direta | não | 1051 | [HM] Oferta Direta |
| 313 | [Holding Masters] - Pop-up Pré Checkout | não | 3878 | [HM] Pop-up Pré Checkout |
| 305 | [Holding Total] - Abandono de Carrinho | sim | 4535 | [HT] Abandono de Carrinho · HT34 |
| 306 | [Holding Total] - Aguardando Pagamento | sim | 122 | [HT] Aguardando Pagamento · HT34 |
| 567 | [Holding Total] - Cartão Recusado | sim | 613 | [HT] Cartão Recusado · HT34 |
| 303 | [Holding Total] - Compra Aprovada | sim | 8386 | [HT] Compra Aprovada · HT34 |
| 361 | [Holding Total] - Compra Aprovada VIP | não | 711 | [HT] Compra VIP |
| 304 | [Holding Total] - Compra Cancelada | sim | 569 | [HT] Compra Cancelada · HT34 |
| 392 | [Holding Total] - Compra Reclamada | não | 174 | [HT] Compra Reclamada |
| 308 | [Holding Total] - Compra Reembolsada | não | 531 | [HT] Compra Reembolsada |
| 309 | [Holding Total] - Oferta Direta | não | 344683 | [HT] Oferta Direta |
| 566 | [Holding Total] - Pix Expirado | sim | 90 | [HT] PIX Expirado · HT34 |
| 307 | [Holding Total] - Pop-up Pré Checkout | não | 16366 | [HT] Pop-up Pré Checkout |
| 351 | [Sessão de Viabilidade] - Abandono de Carrinho | sim | 697 | [SV] Abandono de Carrinho |
| 352 | [Sessão de Viabilidade] - Aguardando Pagamento | sim | 67 | [SV] Aguardando Pagamento |
| 423 | [Sessão de Viabilidade] - Boleto/Pix Gerado | sim | 58 | [SV] Boleto e/ou Pix Gerado |
| 346 | [Sessão de Viabilidade] - Compra Aprovada | sim | 352 | [SV] Compra Aprovada |
| 347 | [Sessão de Viabilidade] - Compra Cancelada | sim | 79 | [SV] Compra Cancelada |
| 349 | [Sessão de Viabilidade] - Compra Reembolsada | não | 54 | [Sessão de Viabilidade] - Compra Reembolsada |
| 350 | [Sessão de Viabilidade] - Oferta Direta | não | 0 | [SV] Oferta Direta |
| 348 | [Sessão de Viabilidade] - Pop-up Pré Checkout | sim | 3591 | [SV] Pop-up Pré Checkout |
| 488 | [Sessão de Viabilidade] - Pop-up Pré Checkout (carta de vendas) | não | 468 | [SV] Pop up pré checkout - Carta de vendas |
| 601 | [Sessão de Viabilidade] - Pop-up Pré Checkout (recuperação) | não | 0 | [SV] Pré Checkout - Recuperação |

Pontos abertos (14/12):

- Etapas desligadas em produto que vende o ano todo: o AC só conta entradas com a automação ligada. Antes de ligar, revisar o e-mail de cada uma (pode estar com data, link ou oferta antiga).
- `[Encontro THB] - Compra Aprovada` (354) e `[Encontro THB Online] - Compra Aprovada` (600) disparam pela tag da edição de agosto/26, não por uma tag fixa do produto.
- `[Holding Masters] - Compra Aprovada (oferta hgph3cfh)` (500) dispara pela tag da oferta 0ulco7sq: nome e gatilho não batem.
- `[Sessão de Viabilidade] - Oferta Direta` (350) dispara pela tag genérica `Oferta Direta`, sem produto.
- Fora do padrão ainda: `[PLT]` e `[DMT]` (332–345, nunca usadas, gatilhos sem produto), `[H+]` 537, `[CAC]` 530, `[PDE]` 462, `[EID]/[EDI]` 494–496, `[CTHB]` 467, Clínica, Imersão, `[MP]` e `[SV-PB]`.

### Revisão de 14/12/2026

- Ligadas: `[Holding Total] - Pop-up Pré Checkout`, `- Compra Reembolsada`, `- Compra Reclamada`, `[Holding Masters] - Pop-up Pré Checkout`, `- Compra Reembolsada` (só marcam tag e campo, sem e-mail).
- Link quebrado corrigido: o domínio `s.guardioesdolegado.com.br` (Switchy) está com o certificado HTTPS falhando. Os 5 e-mails da Sessão de Viabilidade (Compra Cancelada, Pop-up, Abandono, Aguardando, Boleto/Pix) agora apontam direto para `guardioesdolegado.com.br/sv/` com `utm_campaign=sv-automacao`. Cópia do HTML anterior guardada fora do git.
- A revisar (data, preço, prazo): HT Pix Expirado (2 e-mails) e Cartão Recusado com "18, 19 e 20 de dezembro" e "inscrições até 10/12"; HM Abandono, Aguardando e Compra Cancelada com "última chance do ano" e "contratos a partir de R$ 35 mil"; `[Holding Masters] - Compra Aprovada (oferta hgph3cfh)` ligada com datas de 2025/2026; HM Boleto/Pix Gerado de 2024 (Zoom, "Treinamento"); Encontro THB com link `timeholdingbrasil.com.br/ethb/` em 404 e datas de agosto.
- Links de oferta que mudam por edição (HT `off=jqigl9li` e `fnq9ba0x`): trocar por um link curto fixo por produto e só redirecionar a cada edição.
- Webhooks: as recuperações do HT chamam os fluxos `ht34-rec-*` do n8n; `[Holding Masters] - Compra Aprovada` chama um webhook do Make.

### Copies ajustadas e estrutura (14/12/2026, 2ª parte)

- 13 e-mails editados no mesmo lugar (HTML anterior guardado fora do git): HT Abandono 1, Pix Expirado 1 e 2, Cartão Recusado; HM Compra Cancelada, Abandono, Aguardando, Boleto/Pix; SV Compra Cancelada, Pop-up, Abandono, Aguardando, Boleto/Pix. Saíram datas, prazos, "última chance do ano", "R$ 35 mil", Zoom e "Treinamento"; entraram os entregáveis (HT e SV pelos arquivos do produto no gp-operacoes). HM não tem entregáveis escritos (pendente com o Arthur), por isso ficou sem lista. Links não foram mexidos.
- Desligadas: `[Holding Masters] - Compra Aprovada (oferta hgph3cfh)` (500) e `[BF26 THB VENCIDOS] ... CONFIRMACAO DE INSCRICAO` (628).
- Gargalos de estrutura encontrados:
  1. Tag que não sai: as automações disparam quando a tag entra. A Sessão de Viabilidade (Abandono, Aguardando, Boleto/Pix, Pop-up, Cancelada), o Acelera Holding e as recuperações do HT não tiram a própria tag no fim. Quem abandonar de novo em outra edição não entra de novo (HM e Encontro THB já tiram).
  2. `[DES]` Qualificação, Cliques e Abertura mandam para `[DES] descadastramento` (293), que está desligada desde 04/2026: a limpeza da base não acontece.
  3. `[EGM]` (pontuação de engajamento) só recebe entradas das automações do HM e da SV; as campanhas e o HT não alimentam. O placar não reflete a base.
  4. `[Holding Total] - Compra Aprovada` põe a tag `[HT33] OBVIO` em todo comprador (sobra do HT33) e a tag/lista da edição (Dez/26, lista 735) fixas.
  5. `[Holding Masters] - Compra Aprovada` manda para um webhook do Make (fora de uso).
  6. Etapas que faltam: HT sem Boleto/Pix Gerado; HM e SV sem Pix Expirado e Cartão Recusado; Acelera sem Pop-up, Cancelada e Reembolsada; SV Reembolsada com dois e-mails vazios.
- O Pop-up do HT põe a pessoa na lista Holding Total (403), que dispara o onboarding do HT34 no n8n. O fluxo do n8n só manda a quem está na planilha de vendas e uma vez por pessoa, então não chega a quem não comprou.

### Planilha única e o que só o construtor faz (14/12/2026, 3ª parte)

- Planilha única: [Automações de compra · todos os produtos](https://docs.google.com/spreadsheets/d/1ktQjyI5pxX09IigQdpzonD3zmhMlNvPtGt0nrtmzTzs/edit). Abas LEIA-ME, RESUMO (produto × etapa), AUTOMAÇÕES (uma linha por automação, com o que corrigir), HISTÓRICO e GARGALOS. Só números, nenhum dado de lead.
- HISTÓRICO se enche sozinho: n8n `SAuT5MK4fvAh33bL` "[geral] AC · foto diária das automações de compra → planilha", todo dia às 23h50, grava status, entradas e pessoas com a tag de cada etapa. A diferença entre dois dias é o movimento do dia. Automação nova precisa entrar no nó Mapa (id e ids das tags do gatilho).
- Teste dos 13 e-mails revisados enviado para marcospaulo@advmais.com (todos "Message sent"). Identidade visual: HM tem o cabeçalho da marca; HT e SV são e-mails só de texto, sem cabeçalho.
- Correção do diagnóstico: o que impede a pessoa de receber de novo não é só a tag. Quase todas terminam com **espera de 1 ano**, e a pessoa fica dentro da automação esse tempo todo. Acelera Holding roda uma vez só por pessoa.
- A edição por IA do AC (MCP) só mexe em automação pausada e não apaga nem muda a espera de 1 ano (testado na 306: ganhou espera de 7 dias + remover tag, a de 1 ano ficou). Por isso estas mudanças ficam para o construtor, com a automação pausada uns 2 minutos:
  1. Em cada recuperação (HT 304, 305, 306, 566, 567; HM 312, 316, 317, 404; SV 347, 348, 351, 352, 423; ETHB 355 a 358; AH 606 a 609): apagar a espera de 1 ano; no fim, espera de 7 dias e "Remover tag" da etapa.
  2. Acelera 606 a 609: gatilho "Runs multiple times".
  3. HT 303: tirar o passo que põe `[HT33] OBVIO`. Fazer de madrugada, porque é a que dá acesso ao comprador.
  4. HM 310: apagar os 2 webhooks do Make.
  5. SV 349 (ligada): 2 e-mails vazios e webhooks `http://`; revisar ou desligar.

### Recuperações liberadas sem o construtor (14/12/2026, 4ª parte)

- A recuperação só dispara quando a tag da etapa entra; quem já tinha a tag (ou estava parado na espera de 1 ano) não recebia de novo.
- Limpeza única em 14/12 com `automacao/sistema-mensageria/ferramentas/liberar_recuperacoes.py`: em 18 recuperações (HT 304, 305, 306, 566, 567; HM 312, 316, 317, 404; SV 347, 348, 351, 352, 423; ETHB 355 a 358), quem estava com a tag há mais de 7 dias perdeu a tag e saiu da automação. Cerca de 2.200 tags removidas e 308 pessoas tiradas das automações.
- Daqui para a frente: n8n `ma5FQrjKtQMxuk7b` "[geral] AC · liberar recuperações após 7 dias", todo dia às 4h, faz o mesmo. Teste de 14/12: 226 pessoas com tag recente, nenhuma com mais de 7 dias.
- Tags de compra e o Acelera ficam de fora. Automação de recuperação nova precisa entrar no nó Etapas (automação e id da tag).
