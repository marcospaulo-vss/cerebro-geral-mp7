---
tipo: notas-de-video
atualizado: 2026-10-23
---

# Vídeos em português: análise e comparativos (#J09 a #J13)

Voltar para [[cerebros_referencias/Jev_TypeSafe/notas_curso/00-mapa-dos-videos]]. Transcrições em `cursos/jev-youtube/transcricoes/`.

## #J09 Jeev: o novo hype de IA para devs (Código Fonte TV)

- Dor que o Jev ataca: o agente precisa decidir se chama uma ferramenta, e para chegar num sim ou não você manda contexto para um LLM, espera raciocinar, gera JSON, faz parse, valida.
- Chamada em três partes: **state** (só a informação necessária para a decisão), **questions** tipadas (choice, score, no) e **answers** (valores prontos com `probabilities` e `confidence`). Todas as perguntas na mesma chamada, avaliadas em paralelo.
- "Zero erro de esquema" quer dizer saída sempre válida no tipo, **não** decisão sempre certa.
- Casos citados: Vercel trocou o GPT 5.6 Luna pelo Jev nos comandos de segurança, até 18x mais rápido; MotherDuck criou função SQL `prompt_jev`: 100.000 linhas em 40 s por US$ 0,50 contra 32 min e US$ 37 com LLM.
- Regra prática: **se a saída da etapa é um valor que o código usa para ramificar, considere o Jev; se é um texto que uma pessoa vai ler, use LLM.**
- Não é wrapper de outro modelo; é foundation model próprio. Inscrições chegaram a fechar por excesso de demanda.

## #J10 JEV vs ChatGPT e Claude (Lucas Montano)

- Cético: sem paper, só tweets e vídeos. Diz conseguir reproduzir a demo com LLM comum e output tipado (ele já usa isso no app Persua).
- Mostra o tweet de alguém que, com Qwen 2.5 e inferência em lote de todas as chaves do JSON, ficou 5x mais rápido sem novo treino.
- Mudou um pouco de ideia com resultados: Vercel (agente de terminal) com Jev 5 a 18x mais rápido e mesma acurácia do GPT 5.6 Luna; bot de trading; browser-use para busca de voos usando o DOM como state, com LLM pequeno de fallback.
- Xadrez: perdeu para o GPT 6 Astra, ganhou do Fable 5. Velocidade não substitui entender o problema.
- Método da TypeSafe: decompor a política em regras programáticas mais julgamentos inteligentes independentes, código sempre que possível; assim todos os modelos ficam mais precisos e baratos do que com a política inteira num prompt.
- Conclusão: para CRM que qualifica lead e para qualquer "qualificar alguma coisa" no software, usaria sim.

## #J11 JEV é hype? (Vini Lana, com repositório de testes)

- Teste próprio: usar o Jev como **camada de seleção de tool** para LLMs (Gemini 3.8 Flash, DeepSeek V4.1 Flash, GPT 5.6 Luna e Sol, Opus 5, Fable 5.1, GPT 6 Astra, Qwen 3.8 27B), comparando com o reasoning do próprio modelo. Framework: Eve da Vercel, com evals por etapa.
- Resultado: campeão foi o **Gemini 3.8 Flash com Jev** (puro ficou entre os últimos), no nível do Astra com Jev. Todos os modelos gastaram muito menos tokens de entrada com o Jev. Rodar todos os benchmarks custou US$ 0,08 de Jev.
- Custos: com Jev, em média **um passo a mais** por tarefa e alguma tool errada às vezes (perda de acerto pequena no Gemini Flash); sem contexto bem estruturado ele erra a seleção (pulou `contact_search` e foi direto para `calendar_find_free_slot`).
- "Não alucina" quer dizer que não inventa o formato; ainda pode dar probabilidade errada entre tools parecidas (`flights_book` x `flights_list`).
- Lição: olhe o caminho do agente (evals), não só entrada e saída.

## #J12 Por que o lançamento do Jev é maior do que parece (Rafael Quintanilha, QuantBrasil)

- Manifesto da TypeSafe: tornar a inteligência **composable**, como software (camadas auditáveis uma sobre a outra). IA treinada para falar com humano exige humano no loop; IA para máquina deve se comportar como código: previsível, estruturada, tipada.
- Não é "structured output glorificado": structured output é coagir um gerador de texto; o Jev nasce estruturado.
- Teste real no QuantBrasil (análise de sentimento de notícias que hoje roda com DeepSeek V4 Flash):
  - Latência média 2,6 s (DeepSeek) contra 0,4 s (Jev).
  - Custo projetado por 1.000 classificações: US$ 0,14 contra US$ 0,02 (cerca de 80% menos).
  - Notícia "Trump proíbe CNN, MS NOW e Politico": o DeepSeek percebeu que MS não era Morgan Stanley (neutro); o Jev errou (negativo, confiança 0,25). **Menos inteligente que LLM.**
  - Correção por arquitetura: primeiro filtra a short list de tickers mencionados, depois pergunta ao Jev um `no` por empresa ("está referenciando o Morgan Stanley?"). Aí acerta (0,09 e 0,12) e sai cerca de 200x mais barato que o GPT 6 Astra com o mesmo resultado. Perguntar as 1.667 ações de uma vez não escala e erra.
- Política de confiança (da documentação): alta, age sozinho; média, prossegue com cautela (confirmação do usuário, revisão, pedir mais dados); baixa, vai para humano. **Não existe limiar universal**: ajuste ao risco da ação (ver saldo com 0,5 basta; aprovar transferência só acima de 0,9, senão pede confirmação).
- Disponível no OpenRouter sem lista de espera e grátis por tempo limitado na Vercel.

## #J13 Lançaram uma IA que se recusa a escrever (Matheus Battisti)

- Linha do tempo: 2022 modelos de chat (agradar quem lê), 2025 modelos de raciocínio (acertar, custando tempo e token), 2026 Jev (escolher e dizer o quanto confia).
- Faz: criar tickets e comentários, classificar e rotear leads, moderação, antispam, guardrail. Não faz: chat, código, explicar raciocínio, buscar na internet.
- Acesso: lista de espera com questionário (liberou rápido), console com docs, playground, uso e chave de API; quick start para Claude Code com prompt ou `npx` que instala a skill.
- Demo construída com Claude Code: painel de triagem com uma chamada e três perguntas (setor, frustração em três níveis, urgência), **regra de corte**: confiança abaixo de 0,6 pinta a linha de amarelo para revisão manual. A chave fica no servidor, nunca no navegador.
- Comparativo lado a lado com DeepSeek Flash: 8 mensagens em 3.000 ms contra 9.000 ms, custo muito menor, zero respostas fora do formato. A skill avisou que a acurácia é melhor em inglês; mensagem em português ("plano anual com nota fiscal para CNPJ") ficou com 53% em comercial. Sugestão: traduzir antes.
