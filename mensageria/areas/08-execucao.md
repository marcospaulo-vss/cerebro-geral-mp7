---
tipo: area
atualizado: 2026-12-18
---

# Área 8 · Execução dos disparos

Dono: Marcos Paulo. Parte do [[../mapa-das-areas]]. Situação: **regras fechadas** em 18/12/2026 (rodadas 1 e 2); falta só aprovar a proposta de lotes e o canal do Slack.

## Quem envia

| Pessoa | Pode enviar | Precisa de aprovação |
|---|---|---|
| Marcos Paulo | sim | não |
| Arthur Galvão | sim | não |
| João Pedro | sim | não |
| Thomas, Caio Marcondes | sim | não |

Sempre com ordem do Marcos: template em Marketing; oferta e preço; envio que estoure o teto do projeto. Envio em massa não precisa de ordem (decisão de 18/12).

Todo envio feito por qualquer pessoa, em qualquer ferramenta (inclusive fluxo do n8n), é avisado ao Marcos no Slack (canal privado de mensageria, proposta).

## Regras

1. Tudo nasce Utilidade. Aprovou como Marketing: cria a variante Utilidade na hora, submete e registra o aprendizado.
2. Teste **10 minutos antes** de todo envio: API no 1203 e no Arthur; e-mail para Marcos e Arthur; grupo no Contingência. O Marcos revisa; **sem objeção dele, sai no horário**. Se ele disser "não envia", não sai.
3. Conta ou número conectado e sem bloqueio.
4. Lista refeita no minuto do envio: tira inscritos, compradores e quem não deve receber (economiza custo).
5. Link certo para o público (inscrito: sala; não inscrito: página), **sempre pelo Switchy**, para poder trocar o destino depois.
6. Horário nunca redondo: minuto múltiplo de 3 ou de 7, alternando como teste A/B; registrar qual foi usado e comparar o desempenho. Qualquer hora do dia é permitida.
7. Custo estimado dentro do teto do projeto; custo real gravado quando sair.
8. Linha na planilha do evento antes de sair.
9. Acima de 5 mil pessoas: lotes de 1.000 em sequência, sem esperar conferência. Proposta: só para sozinho se o primeiro lote tiver mais de 20% de recusa técnica (caso de 18/11, 9.226 recusados por parâmetro do template).
10. Ninguém recebe a mesma peça duas vezes.
11. Qualquer item falhou: **bloqueia, não envia**.

## Registro de cada envio (para medir e aprender)

Autor · data e hora · fase (aquecimento, CPL, replay, recuperação, carrinho…) · estratégia · copy · arte ou GIF · público e tamanho · link do Switchy · custo estimado · custo real · entregues, lidas, cliques · ação esperada e resultado · leitura (por que deu certo ou errado).

## Como funcionam as travas

- **Onde controlamos (scripts e Claude Code):** bloqueio antes do envio, item a item.
- **Onde não controlamos (painel do SendFlow, Infobip, AC, usado por várias pessoas):** não dá para travar o botão; o vigia do n8n detecta envio sem linha na planilha ou sem autor e avisa.

## Envio ao vivo

Padrão por evento (vai para o modelo de régua, área 1.2): grupo de 10 em 10 minutos, pitch no CPL3, APIs durante a live. Envio por comando: teste imediato para o Marcos e envio logo depois; sem objeção dele, sai.

## Pendências

1. Aprovar a proposta de lotes (regra 9).
2. Criar o canal privado do Slack para os avisos de envio e ligar o vigia a ele.
3. Régua de volume por fase (aquecimento, CPLs, replay, repique, recuperação, carrinho) e verba por fase, levantada dos eventos de 2026 (áreas 1 e 11).
