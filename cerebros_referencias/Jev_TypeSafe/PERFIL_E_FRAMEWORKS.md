---
tipo: perfil
atualizado: 2026-10-23
---

# Jev, da TypeSafe AI (Cérebro de Referência)

Mapa mental: [[cerebros_referencias/Jev_TypeSafe/MAPA_MENTAL]] · origem do material: [[cerebros_referencias/Jev_TypeSafe/Jev_TypeSafe]] · onde usar no trabalho: [[cerebros_referencias/Jev_TypeSafe/aplicacao-mp7]]

> **O que é:** o Jev é um modelo de IA que **não gera texto**. Você manda um contexto (state) e perguntas fechadas, e ele devolve a decisão com a probabilidade de cada opção, em 70 a 500 ms, por US$ 0,042 por milhão de tokens de entrada, com saída grátis. É o primeiro "System One model" da TypeSafe AI (São Francisco), lançado em 15/09/2026 e fundado por Diogo Almeida (ex-OpenAI, coautor do InstructGPT, do RLHF e do ChatGPT). A versão em produção é a Jev 1.13.
> **Base de conhecimento:** 47 vídeos do YouTube (20 em português e 27 internacionais, 20 h no total), transcritos e lidos na íntegra em 2026-10-23. Entre eles, seis entrevistas e palestras do fundador. Números de adoção, captação e desempenho divulgados pela empresa estão marcados como autodeclarados.

---

## Tese central

- **IA para software, não para gente.** Os LLMs foram treinados para agradar quem lê (RLHF) ou acertar o que dá para conferir (RLVR). Isso serve para assistência, com humano no loop, e não para automação, com milhares de decisões rodando sozinhas. "Temos um motor de automação turbinado sem as tomadas certas" (fundador, #G01).
- **Decisões, não strings.** A saída é tipada (`choice`, `score`, `no`) e já entra no código, sem parse e sem JSON quebrado. É um "if inteligente", uma "porta lógica com um cerebrinho" (#J05, #G05).
- **Confiança calibrada.** Treinado com RLCD (reinforcement learning for calibrated decisions), para que 90% queira dizer acertar 9 em 10. O código decide com base na incerteza: age sozinho na alta, escala na média, para na baixa (#J08, #G07).
- **Composição.** Tarefas complexas viram muitas perguntas pequenas e verificáveis, juntadas no código. Cada erro vira uma pergunta nova e um caso de teste: "ML sem o ML" (#G01).
- **Paradoxo de Jevons.** O nome vem do economista que viu o vapor mais eficiente aumentar o consumo de carvão. Decisão quase de graça vai colocar IA onde hoje nem se pensa (#J04).
- **"Prod, not god."** Foco em inteligência por dólar e confiabilidade, não num cérebro único (#G04, #G05).

**Em uma linha**: o Jev não substitui o Claude; ele tira do Claude as milhares de decisões pequenas que hoje são caras, lentas e inconsistentes, e deixa a LLM só para o que precisa escrever.

---

## Por onde começar

| Quero | Abra |
| ----- | ---- |
| Saber se o meu caso é de Jev ou de LLM | [[cerebros_referencias/Jev_TypeSafe/frameworks/01-quando-usar-jev]] |
| Onde usar no trabalho (mensageria, n8n, Claude Code), por prioridade | [[cerebros_referencias/Jev_TypeSafe/aplicacao-mp7]] |
| Montar a primeira chamada e configurar o acesso | [[cerebros_referencias/Jev_TypeSafe/frameworks/02-anatomia-da-chamada]] |
| Achar um vídeo pelo tema | [[cerebros_referencias/Jev_TypeSafe/notas_curso/00-mapa-dos-videos]] |
| Saber o que é verdade e o que é marketing | [[cerebros_referencias/Jev_TypeSafe/frameworks/08-limites-criticas-e-concorrentes]] |

## Frameworks

- [[cerebros_referencias/Jev_TypeSafe/frameworks/01-quando-usar-jev]]: regra em uma linha, teste de 7 perguntas, assistência x automação, onde ele é forte e o que não faz.
- [[cerebros_referencias/Jev_TypeSafe/frameworks/02-anatomia-da-chamada]]: state, perguntas e respostas; as três primitivas e o comando de código de cada uma; exemplo de chamada; limites técnicos; acesso, SDK, skill e integrações.
- [[cerebros_referencias/Jev_TypeSafe/frameworks/03-escrever-boas-perguntas]]: decompor (phishing de 62,6% para 95,1%), critérios como descrição de cargo, opção "não está claro", "ML sem o ML", dados contrastivos.
- [[cerebros_referencias/Jev_TypeSafe/frameworks/04-confianca-e-limiares]]: por que o LLM não sabe a própria confiança, política de três faixas, limiar pelo custo do erro, cascata, eval em sombra.
- [[cerebros_referencias/Jev_TypeSafe/frameworks/05-padroes-de-fluxo]]: porteiro da LLM, sanduíche Jev-LLM-Jev, if inteligente, portão único, fiscal de IA, dark data, tempo real, CRM, copiloto.
- [[cerebros_referencias/Jev_TypeSafe/frameworks/06-jev-em-agentes-e-claude-code]]: quatro ganchos no loop, roteador de skill, modelo e tool, guardrail, injection, rerank, juiz; o que vale e o que não vale no Claude Code.
- [[cerebros_referencias/Jev_TypeSafe/frameworks/07-custos-e-contas]]: preço, fórmula de bolso, tabela de custos reais medidos, latência real, multiplicadores honestos, quando não fecha.
- [[cerebros_referencias/Jev_TypeSafe/frameworks/08-limites-criticas-e-concorrentes]]: hype x comprovado, críticas que procedem, dados a favor, mapa de concorrentes e quando preferir cada um.

## Notas dos vídeos

- [[cerebros_referencias/Jev_TypeSafe/notas_curso/00-mapa-dos-videos]]: os 47 vídeos em tabela, com link, e um índice por tema.
- [[cerebros_referencias/Jev_TypeSafe/notas_curso/01-pt-fundamentos]]: #J01 a #J08 (o que é, System 1, classificador zero-shot, aula de 73 min com notebook).
- [[cerebros_referencias/Jev_TypeSafe/notas_curso/02-pt-analise-e-comparativos]]: #J09 a #J13 (Código Fonte TV, Montano cético, teste de tool calling do Vini, QuantBrasil com o caso MS, Battisti).
- [[cerebros_referencias/Jev_TypeSafe/notas_curso/03-pt-uso-pratico-e-negocio]]: #J14 a #J20 (Persua, crítica no Claude Code, n8n com Mautic da Promovaweb, 10 casos, agentes, Sales Copilot).
- [[cerebros_referencias/Jev_TypeSafe/notas_curso/04-gringo-fundador-latent-space-e-ai-engineer]]: #G01 e #G02 (a entrevista de 142 min com o fundador e a palestra de antes do lançamento).
- [[cerebros_referencias/Jev_TypeSafe/notas_curso/05-gringo-fundador-podcasts]]: #G03, #G04 e #G06 (perguntas duras, Série A, clones, "prod not god").
- [[cerebros_referencias/Jev_TypeSafe/notas_curso/06-gringo-explicacoes-e-tutoriais]]: #G05 e #G07 a #G15 (a16z, IBM, tutoriais com Claude Code, 10 usos), com ideias de uso consolidadas.
- [[cerebros_referencias/Jev_TypeSafe/notas_curso/07-gringo-agentes-criticas-e-concorrentes]]: #G16 a #G27 (agentes, checagem de fatos, arena de 12 modelos locais, Laya, Clef), com padrões de agente e o mapa completo de concorrentes.

---

## Os números que importam

| Item | Valor | Fonte |
| --- | --- | --- |
| Preço | US$ 0,042 por milhão de entrada, saída grátis | site e OpenRouter |
| Latência | 70 a 500 ms no slide; 250 a 550 ms medidos na prática | #J12, #J20, #G23 |
| Limites | até 255 opções no `choice`; até 11 níveis no `score`; contexto de cerca de 64 mil tokens | #G13, #J05 |
| Lançamento | 15/09/2026; post com cerca de 39 milhões de visualizações | #J04 |
| Captação | menos de US$ 40 milhões antes; Série A de US$ 870 milhões com valuation de US$ 7,5 bilhões, citada pelo entrevistador | #G04 |
| Multiplicadores | 193,6x e 444,6x no site; cerca de 25x e 76x contra o par justo | #G26 |
| Acurácia | 95,23% numa arena de 7.671 casos, a menos de 1 ponto dos melhores modelos locais de 4B a 12B | #G23 |

## Cuidados

- **O formato é garantido, o julgamento não.** "Não alucina" quer dizer que não quebra o schema; ele ainda escolhe a opção errada com cara de certa (#G20, #G26).
- **Rende mais em inglês.** Teste em português e em inglês antes de decidir (#J13, #J15).
- **Os dados saem da sua máquina e ficam retidos.** Zero retenção só no plano Enterprise; nunca mande dado de lead identificável (#G25).
- **Sem paper e sem benchmark público.** A confiança vem de testar com os seus dados, como o próprio fundador recomenda (#G04).
- **Há alternativas.** Decisions da OpenAI, Clef da Cloudflare (pesos abertos, vê imagem) e modelos locais como Decider e Laya ficam perto do Jev ([[cerebros_referencias/Jev_TypeSafe/frameworks/08-limites-criticas-e-concorrentes]]).
- **Assunto de outubro de 2026, mudando rápido.** Preço, versões e concorrentes vão mudar; a ideia de "decisão tipada com confiança" fica.
