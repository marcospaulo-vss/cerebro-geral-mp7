---
tipo: area
atualizado: 2026-12-18
---

# Área 8 · Execução dos disparos

Dono: Marcos Paulo. Parte do [[../mapa-das-areas]]. Situação: **regras fechadas** em 18/12/2026 (rodadas 1 a 3). Falta construir (ver Pendências).

## Quem envia

| Pessoa | Pode enviar | Precisa de aprovação |
|---|---|---|
| Marcos Paulo | sim | não |
| Arthur Galvão | sim | não |
| João Pedro | sim | não |
| Thomas, Caio Marcondes | sim | não |

Sempre com ordem do Marcos: template em Marketing; oferta e preço; envio que estoure o teto do projeto. Envio em massa não precisa de ordem (decisão de 18/12).

Todo envio feito por qualquer pessoa, em qualquer ferramenta (inclusive fluxo do n8n), é avisado ao Marcos no Slack no canal privado **#mensageria-vigia** (criado em 18/12; ligado ao fluxo `[mensageria 2027] Avisos no Slack` em 18/12).

## Regras

1. Tudo nasce Utilidade. Aprovou como Marketing: cria a variante Utilidade na hora, submete e registra o aprendizado.
2. Teste **10 minutos antes** de todo envio: API no 1203 e no Arthur; e-mail para Marcos e Arthur; grupo no Contingência. O Marcos revisa; **sem objeção dele, sai no horário**. Se ele disser "não envia", não sai.
3. Conta ou número conectado e sem bloqueio.
4. Lista refeita no minuto do envio: tira inscritos, compradores e quem não deve receber (economiza custo).
5. Link certo para o público (inscrito: sala; não inscrito: página), **sempre pelo Switchy**, para poder trocar o destino depois.
6. Horário nunca redondo: minuto múltiplo de 3 ou de 7, alternando como teste A/B; registrar qual foi usado e comparar o desempenho. Qualquer hora do dia é permitida.
7. Custo estimado dentro do teto do projeto; custo real gravado quando sair.
8. Linha na planilha do evento antes de sair.
9. Acima de 5 mil pessoas: lotes de 1.000 em sequência, sem esperar conferência. Aprovado em 18/12: só para sozinho se o primeiro lote tiver mais de 20% de recusa técnica (caso de 18/11, 9.226 recusados por parâmetro do template).
10. Ninguém recebe a mesma peça duas vezes.
11. Qualquer item falhou: **bloqueia, não envia**.

## Registro de cada envio (para medir e aprender)

Autor · data e hora · fase (aquecimento, CPL, replay, recuperação, carrinho…) · estratégia · copy · arte ou GIF · público e tamanho · link do Switchy · custo estimado · custo real · entregues, lidas, cliques · ação esperada e resultado · leitura (por que deu certo ou errado).

## Como funcionam as travas

- **Onde controlamos (scripts e Claude Code):** bloqueio antes do envio, item a item.
- **Onde não controlamos (painel do SendFlow, Infobip, AC, usado por várias pessoas):** não dá para travar o botão; o vigia do n8n detecta envio sem linha na planilha ou sem autor e avisa.

## Envio ao vivo

Padrão por evento (vai para o modelo de régua, área 1.2): grupo de 10 em 10 minutos, pitch no CPL3, APIs durante a live. Envio por comando: teste imediato para o Marcos e envio logo depois; sem objeção dele, sai.

## Avisos no #mensageria-vigia (aprovado 18/12)

Toda mensagem marca o Marcos Paulo (pop-up), postada pelo app **"Mensageria Marcos Paulo"** (bot @mensageria-marcos-paulo) no **Slack próprio dele** (workspace "Marcos Paulo", marcos-paulo-mundo.slack.com), canal privado #mensageria-vigia; criado em 18/12 porque o Slack da empresa (gratuito) bateu o limite de 10 apps. Marcação: usuário U0CU2UTK42V. Credencial no n8n: "Slack · Vigia da Mensageria" (yaOOXZPn5K24eClH). O canal #mensageria-vigia criado no Slack da empresa ficou sem uso.

| Nível | Quando | Conteúdo |
|---|---|---|
| 🔴 Alerta | na hora | envio que não saiu, envio sem linha na planilha, número caiu, template virou Marketing, saldo Infobip < R$ 3 mil, cota do AC > 80% |
| 🟢 Resumo de envios | a cada 30 min, só se saiu algo | quantos envios, canais, pessoas, custo, quem enviou |
| 📊 Fechamento do dia | 21h | tudo por projeto, custo e pendências |

## 8.2 API (Infobip)

Decidido em 18/12/2026.

1. **Números por casa**, sem misturar: Prof. Marcio e Dra. Elaine (cerca de 2 cada na Infobip; o Patrimônio Brasil usa os da Elaine). Diamante (ALP e outros) tem configuração, API e conectores à parte. Inventário exato: área 6.
2. **Agendamento no n8n** (servidor), não no Mac: se o Mac cair, o envio sai.
3. **Nome do template:** `<tag do evento>_<fase>_u1` (u2, u3 nas variantes). Fase: aquecimento, cpl1, cpl2, cpl3, replay, recuperacao, carrinho… Sem tema nem nome da peça.
4. **Botão:** link direto para uma ação só. Botão de resposta ("Ver detalhes") só quando houver um fluxo depois.
5. **Janela de 24 h obrigatória:** quem falou com o número nas últimas 24 h recebe mensagem normal, não template.
6. **Falha técnica:** uma nova tentativa só para quem não recebeu, 30 min depois. Quem recebeu nunca recebe de novo.
7. **Saldo:** o vigia avisa no #mensageria-vigia quando a Infobip ficar abaixo de R$ 3 mil, com o pedido de recarga pronto (valor pela verba dos próximos eventos).
8. **SAIR:** quem pede para sair sai de **todas** as listas, de todos os projetos.
9. Desejo: um live chat para ver e responder as conversas da Infobip (hoje não há).

## Pendências (construir)

Detalhe em [[automacao/mensageria-2027/README]].

1. Ligar o vigia ao #mensageria-vigia e o alerta de saldo: **feito em 18/12** (`[mensageria 2027] Avisos no Slack`, ativo, posta alerta, resumo de 30 min e fechamento das 21h marcando o Marcos; lê `msg_alertas`). O alerta de saldo continua construído e desligado; quando ligar, cai no Slack sozinho.
2. Agendamento de API no n8n: **construído, desligado** (`[mensageria 2027] Agendador de API`).
3. Trava de lotes (1.000, para com mais de 20% de recusa) e de não repetir contato: **construído, desligado** (dentro do agendador).
4. Conferência da janela de 24 h: **preparada** (conta os números; falta alimentar `msg_janela24h` pelo roteador e o texto de sessão).
5. Nova tentativa única em 30 min: **construído, desligado** (`[mensageria 2027] Nova tentativa única`).
6. Lista de descadastro única: **tabela criada** (`msg_descadastro`); falta ligar o SAIR do roteador do 7946 depois do HT34.
7. Live chat da Infobip: a fazer.
8. Régua de volume por fase e verba por fase, levantada de 2026 (áreas 1 e 11).
9. Antes de ativar: teste com o 1203 e o Arthur.
9. Comando pelo Slack: escrever no #mensageria-vigia e o pedido chegar sozinho (Slack → n8n → sessão do Claude), respondendo no canal; mesmas regras de ordem e teste. Antes disso: escopo groups:history no app para leitura sob pedido ("lê o vigia").
