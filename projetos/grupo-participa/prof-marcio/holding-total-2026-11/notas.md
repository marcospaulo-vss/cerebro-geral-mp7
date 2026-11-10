---
tipo: notas-de-projeto
projeto: holding-total-2026-11 (HT33)
atualizado: 2026-11-10
---

# Holding Total 33 · notas da mensageria

Evento nos dias 20, 21 e 22/11/2026, com ingresso de R$ 297 vendido na Hotmart. A etiqueta do projeto, no ClickUp e em todas as peças, é `holding-total-2026-11`. Fonte: canal #imersao-holding-total no Slack, mensagem do Arthur de 10/11. Toda automação passa pelo Victor Hugo. A mensageria é do Marcos Paulo.

## Peças no ar

| Peça | Onde | Situação |
|---|---|---|
| Grupo "Imersão Online Holding Total" | SendFlow, campanha holding-total-2026-11 (link sndflw.com/i/KFHgyVwFyMlb8avQxDfj) | Criado pelo 9725, com até 450 pessoas, foto e descrição. Só administradores falam |
| Link rastreado do grupo para a API | o.holdingtotal.com.br/ht33-on-api (Switchy), que leva ao link da campanha | Ativo |
| Lista do AC | holding-total-2026-11 · compradores (ID 709) | Criada e vazia. Falta ligar a Hotmart a ela (Victor Hugo) |
| Automação do AC | [holding-total-2026-11] Onboarding API · webhook n8n (ID 650): quando o contato entra na lista, o AC chama o webhook | Criada **inativa**. Ativar depois que o template for aprovado |
| Template de WhatsApp | ht33_on_u1, Utilidade, no 7946, com os botões Entrar no grupo e Sair | Enviado à Meta em 10/11 às 15h20. **PENDENTE** |
| Fluxo n8n de entrada | [holding-total-2026-11] ONBOARDING · COMPRADOR → TEMPLATE · Infobip 7946, webhook /webhook/ht33-on-entrada-78d4fe0314e3 | Ativo. Normaliza o telefone, respeita quem saiu e quem já recebeu, e só marca como enviado quando a Infobip aceita |
| Fluxo n8n dos botões | [holding-total-2026-11] ONBOARDING · BOTÕES · Infobip 7946, webhook /webhook/ht33-on-botoes-7cf025a21398 | Ativo. HT33_GRUPO manda as informações e o botão do grupo. HT33_SAIR confirma a saída e guarda o número |
| Roteador da Infobip | [infobip] ROTEADOR · botões 7946: os botões HT33_ vão para o fluxo dos botões | Atualizado em 10/11. Os MP0911_ e o porteiro continuam como estavam |
| Tabelas n8n | ht33_onboarding_enviados, ht33_onboarding_cliques e ht33_saida | Criadas |

## Diário

- 10/11, 11h10: grupo criado pelo 9725, depois que o 2536 foi banido. Ver [[mensageria/sendflow-contas-e-admins]].
- 10/11, 12h40: nome "Holding Total 21/11", foto do Marcio com 21/11 e descrição. O link da campanha foi enviado ao Jonathan pelo Slack.
- 10/11, 16h05: foto do grupo trocada para "20 A 22/11" pelo 1410. O 9725 tinha saído das contas associadas desta campanha, fora daqui.
- 10/11, 16h13: pedido dele: foto com "20/11" e nome "Imersão Online Holding Total", pelo 1410.
- 10/11, 15h20: onboarding por API montado (lista, template, link, fluxos, roteador e automação). Teste do clique em Entrar no grupo simulado para o 1203: a Infobip aceitou a mensagem livre.

## Pendências

- Aprovação do template ht33_on_u1. Depois dela, teste completo no 1203 e ativação da automação 650.
- Hotmart → lista 709: falta a integração dos compradores (Victor Hugo).
- Confirmar o horário dos três dias e a plataforma (Zoom ou Óbvio). A mensagem 2 ainda não traz horário.
- Admins do grupo que faltam: 0541, 5975 e 6209.
