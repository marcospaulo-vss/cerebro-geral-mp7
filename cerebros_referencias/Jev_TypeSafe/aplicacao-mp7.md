---
tipo: aplicacao
atualizado: 2026-10-23
---

# Jev no trabalho do Marcos: onde usar, por prioridade

Voltar para [[cerebros_referencias/Jev_TypeSafe/PERFIL_E_FRAMEWORKS]]. Frente: [[automacao/CONTEXT]] e [[mensageria/CONTEXT]].

São propostas para testar, ainda não implantadas. Valem as regras da casa: tudo que envia, grava em sistema de fora ou gasta passa por prévia e confirmação; dado de lead não é gravado neste repositório (o fluxo roda no n8n, no CRM ou na planilha do projeto); chave da TypeSafe só em `.env` ou `~/.config/`, nunca em arquivo daqui.

## Por que o Jev serve para a mensageria

A mensageria é exatamente o terreno dele: **volume alto** (dezenas de milhares de contatos por evento), **decisões repetidas e fechadas** (inscrito ou não, responde ou não, Utilidade ou Marketing, quente ou frio) e **custo por toque que importa** (teto de R$ 2.500 a 3.000 de API por evento). Classificar cada resposta ou cada contato com LLM nunca coube no bolso; com o Jev, 10 mil decisões saem por centavos de dólar ([[cerebros_referencias/Jev_TypeSafe/frameworks/07-custos-e-contas]]).

## Prioridade 1: testes baratos, sem risco (só leem e classificam)

1. **Triagem das respostas ao disparo de API (WhatsApp)**. Cada resposta que volta ao número de envio passa por uma chamada com: `choice` intenção (quer o link, dúvida sobre o evento, quer falar com humano, pedido para sair, já se inscreveu, sem relação, não está claro); `no` "precisa de resposta?" (o "ok, obrigado" e o 👍 param aqui); `no` "pede para não receber mais?"; `score` urgência. Resultado: lista de quem pediu saída (para tirar da base antes do próximo disparo), fila de quem precisa de humano e números para o PAINEL. Padrão: porteiro e portão único ([[cerebros_referencias/Jev_TypeSafe/frameworks/05-padroes-de-fluxo]]).
2. **Fiscal de copy antes do disparo**. Junto do `revisor-de-disparo` que já está nas pendências, o Jev confere regras fixas em cada peça: está em primeira pessoa do especialista? cita "Holding Masters"? o link é o certo para a lista (inscrito vai para a sala, não inscrito para a página)? promete algo proibido? tem a tag do evento no nome do template? Cada regra é um `no` com limiar; o que ficar no meio vai para você revisar. É o "um classificador para cada if" do fundador ([[cerebros_referencias/Jev_TypeSafe/frameworks/03-escrever-boas-perguntas]]).
3. **Prever Utilidade x Marketing do template** antes de submeter, como camada barata da skill `whatsapp-template-utility`: `choice` categoria provável e `no` para cada gatilho que a Meta reclassifica (oferta, preço, urgência comercial, chamada para compra). Não substitui a skill; só filtra rápido muitos rascunhos.
4. **Classificar comentários e mensagens dos grupos do SendFlow** durante a live e depois: dúvida, elogio, objeção de preço, pedido de link, spam. Saída: perguntas para responder ao vivo, objeções para a copy do dia seguinte e spam para moderar.

## Prioridade 2: dados que nunca valeu analisar (dark data)

5. **Varrer o histórico de conversas e e-mails de eventos anteriores** para achar quem demonstrou intenção e não comprou (reativação) e quais objeções mais aparecem. Roda no n8n ou num script sobre a exportação; o resultado vai para a planilha do projeto, nunca para cá.
6. **Engajamento por contato no ActiveCampaign** (padrão do Luís, #J16): puxar a linha do tempo (abriu, clicou, assistiu) e perguntar estágio (`choice` ativo, passivo, dormente, evidência insuficiente), engajamento (`score`) e interesse por tema (`no`). Serve para escolher quem entra em cada régua e para a lista de reativação.
7. **Organizar as transcrições de cursos** (`cursos/`) por tema e módulo e marcar o trecho que responde a uma pergunta, por centavos, em vez de abrir a transcrição inteira.

## Prioridade 3: dentro do Claude Code e dos agentes

8. **Roteador das skills do cérebro**: com o número de skills crescendo, o Jev escolhe qual carregar a partir do pedido. Cookbook da TypeSafe: erro de skill caiu de 17% para 7,3% (autodeclarado) ([[cerebros_referencias/Jev_TypeSafe/frameworks/06-jev-em-agentes-e-claude-code]]). Só vale quando o catálogo ficar grande.
9. **Guardrail antes de ações que enviam**: um `no` "este comando dispara mensagem, grava em sistema externo ou gasta?" antes de rodar, somado às travas que já existem em `.claude/hooks/`. Não substitui o gate humano; ajuda a pegar o que escapou.
10. **Revisão em massa de material**: checar todas as copies de uma pasta `copy/` contra as regras, ou todas as transcrições de um curso, numa tarefa só do Claude Code com a skill oficial.

## Como começar (roteiro de uma tarde)

1. Pegar acesso pelo OpenRouter (sem lista de espera) e guardar a chave em `~/.config/typesafe` ou no `.env`.
2. Escolher o caso 1 (respostas ao disparo) e montar um conjunto de teste com 100 a 200 respostas reais **anonimizadas**, com o rótulo que você daria.
3. Escrever as perguntas em português e também em inglês e comparar, porque o Jev rende mais em inglês ([[cerebros_referencias/Jev_TypeSafe/frameworks/02-anatomia-da-chamada]]).
4. Rodar em sombra (sem agir), olhar os desacordos e reescrever os critérios ([[cerebros_referencias/Jev_TypeSafe/frameworks/04-confianca-e-limiares]]).
5. Definir as três faixas por ação: tirar da base quem pediu saída só com confiança alta; o resto vai para revisão.
6. Só então ligar no n8n, com fallback (se o Jev falhar, o fluxo segue como hoje) e log de cada decisão para o PAINEL.
7. Registrar o custo real por mil respostas e comparar com a LLM que faria o mesmo.

## O que não fazer aqui

- Não deixar o Jev decidir sozinho quem recebe disparo ou quem sai da base sem faixa de revisão nas primeiras semanas.
- Não mandar dado sensível de lead para a API sem pensar: a TypeSafe retém os dados (zero retenção só no Enterprise). Mande só o texto necessário para a decisão, sem nome e telefone.
- Não usar para escrever copy, explicar decisão ou calcular (custo, datas, contagem).
- Não trocar por regex o que regex já resolve, nem o contrário.
