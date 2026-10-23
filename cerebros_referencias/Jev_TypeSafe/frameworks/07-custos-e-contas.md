---
tipo: framework
atualizado: 2026-10-23
---

# 07. Custos e contas

Voltar para [[cerebros_referencias/Jev_TypeSafe/PERFIL_E_FRAMEWORKS]].

## Preço

- **US$ 0,042 por milhão de tokens de entrada** (US$ 42 por bilhão). **Saída grátis.** É o mesmo preço no OpenRouter (#J12, #G26).
- Por que importa: na LLM a saída costuma custar até 5x a entrada, e o Jev zera essa parte (#J06).
- O Jev conta mais tokens de entrada que o GPT para o mesmo payload (cerca de 40% a mais no teste do Luís), mas mesmo assim sai uns 82% mais barato (#J16).
- Alertas: o preço pode mudar e a saída grátis pode acabar (#J07, #G20). Crédito inicial de US$ 5 durou 2 dias de uso pesado (#G12).

## Fórmula de bolso

`custo ≈ (tokens do state + tokens das perguntas) × chamadas × US$ 0,042 / 1.000.000`

- Requisição de 10 mil tokens ≈ US$ 0,00042. Mil requisições ≈ US$ 0,42; cem mil ≈ US$ 42 (#G14).
- Agrupar perguntas na mesma chamada não multiplica o state: pague o contexto uma vez e pergunte muitas (#G01).

## Custos reais medidos (o que os criadores gastaram)

| Tarefa | Custo | Fonte |
| --- | --- | --- |
| 1.700 e-mails (categoria, prioridade, spam, merece resposta) | US$ 0,18 | #G12 |
| 500 e-mails | menos de US$ 0,04 | #J06 |
| 1.018 artigos | US$ 0,08 | #J17, #G11 |
| 40 tickets | US$ 0,016 | #J17 |
| Code smells de uma base inteira (28 M tokens) | US$ 1,19 | #G13 |
| Benchmark inteiro de tool calling, várias vezes | US$ 0,08 | #J11 |
| Copiloto de reunião | cerca de US$ 0,30 por hora | #J14 |
| Doom a 10 chamadas por segundo | cerca de US$ 7 por hora | #G15, #G26 |
| 100.000 avaliações de contato por mês (n8n) | cerca de US$ 111 (Luna: 600; 4.1 mini: 800) | #J16 |
| 100.000 leads com score BANT | cerca de US$ 7 (GPT Sol: 500 a 1.500) | #J06 |
| 1 milhão de checagens de qualidade de atendimento | US$ 160 (modelo da Anthropic: US$ 33.000), 90% de concordância | #J17 |
| MotherDuck: 100.000 linhas em SQL | US$ 0,50 em 40 s (LLM: US$ 37 em 32 min) | #J09 |

## Latência real (não a do slide)

- Slide: 70 a 500 ms. Medido pelos criadores: 104 ms de inferência mais cerca de 300 ms de rede (#J12); 300 a 550 ms pelo OpenRouter, pior caso 814 ms (#J20); cerca de 245 ms com entrada curta (#G23); 0,6 a 1,2 s por mensagem no plugin do Hermes (#J15).
- Com contexto longo o Jev segura: 0,36 s com manual de 20 mil tokens, enquanto modelos locais vão a 2 a 3 s (#G23).
- Europa ainda sem servidor: lá o ganho é só de cerca de 3x (#G01). No Brasil, meça.

## Os multiplicadores, com honestidade

A TypeSafe anuncia 193,6x mais rápido e 444,6x mais barato, contra as piores bases. Contra o GPT-5.6 Terra, que ela mesma aponta como par, uma análise independente chegou a cerca de **25x em velocidade e 76x em custo** (#G26). Na prática dos vídeos: 6 a 7x mais rápido e 80% mais barato que o DeepSeek V4 Flash (#J12); 3x mais rápido que o DeepSeek Flash na triagem (#J13).

## Quando a conta não fecha

- Pouco volume: o ganho em centavos não paga a troca de ferramenta (#J06).
- Plano fixo do Claude Code: a economia de token não volta para você (#J15).
- Quando um classificador local ou uma regex já resolvem com 9 ms e custo zero (#J15).
