---
tipo: notas-de-video
atualizado: 2026-10-23
---

# Jev gringo, lote D: agentes, críticas e concorrentes (#G16 a #G27)

Voltar para [[cerebros_referencias/Jev_TypeSafe/notas_curso/00-mapa-dos-videos]]. Transcrições em `cursos/jev-youtube-gringo/transcricoes/`.

> Base: legendas automáticas do YouTube. Nomes próprios podem estar trocados pela legenda ("Jeff", "GIF", "Jew", "Joe" = Jev; "Layla", "Leia", "Lia", "Lya", "Lyra" = Laya; "SemIf", "SemIF", "Sem If", "SC" = SemIF; "Win Alchemist", "Winona" = Winnow). Foco no que vai além do já sabido.

---

## #G16 Using Jev in your agent harness (Sam Witteveen, zaLQ0AnY9dI)

**1. Tese.** A maioria das chamadas de modelo dentro de um agente não escreve nada, só decide (qual tool, qual skill, é seguro, este chunk serve). Essas decisões são "ifs disfarçados de function call ou de JSON estruturado" e podem sair do LLM grande para um modelo de decisão, o que barateia e permite colocar mais passos de verificação que hoje ninguém põe porque deixam o loop lento.

**2. Fatos e números.**
- Pode-se fazer várias perguntas sobre o mesmo state numa chamada e o tempo de resposta "quase não muda" (Witteveen, observação própria).
- Documentação da TypeSafe admite que a acurácia cai muito em entradas longas (citado por Witteveen).
- Jev não aceita imagens; alguns modelos abertos aceitam, e isso é vantagem dos abertos.
- LangChain já lançou middleware para Jev; Pydantic AI tornou o modelo da TypeSafe plugável no loop de agente.
- Quem não está na whitelist da API da TypeSafe usa Jev via OpenRouter (é o que ele usa).
- Modelos de decisão podem sofrer prompt injection que desloca o resultado.

**3. Padrões de arquitetura.**
- **Seis lugares no harness:** (1) roteamento de modelo; (2) risk gating antes da tool (ex.: argumentos de uma tool bash vão para o Jev perguntando "malicioso ou benigno?"); (3) seleção de tool/skill com divulgação progressiva; (4) ranking e juiz (pontuar chunks recuperados, avaliar resposta contra rubrica); (5) triagem com probabilidade de urgência e decisão de devolver ao humano; (6) filtragem em tempo real de respostas de API/polling antes de injetar no contexto.
- **Quatro ganchos no loop (valem em LangChain, ADK ou Python puro):** antes de montar o prompt (quais skills/tools carregar); antes da chamada do modelo (qual modelo); antes da tool rodar (é seguro?); depois do resultado (bom o bastante ou volta no loop?). Cada gancho é o mesmo código: montar state com o que o loop já tem, fazer as perguntas, ler probabilidades, ramificar.
- **Padrão 2 (Jev como decisor, LLM como fallback):** Jev escolhe a tool ou a resposta e só passa ao LLM quando está inseguro ou precisa de texto. Corta mais chamadas, mas mudança maior e, na experiência dele, funciona pior em fluxos complexos.
- **Demo 1, classificador em cascata para skills:** 50 skills em 10 categorias de 5. O LLM só vê as categorias; o Jev escolhe a categoria (choice), depois recebe as 5 skills daquela categoria e escolhe uma (choice); só então o SKILL.md entra no contexto do LLM, que preenche argumentos. Ex.: "e-mail fingindo ser o CEO pedindo gift cards" virou categoria segurança e acesso, skill "investigar alerta de segurança".
- **Demo 2, re-ranking de RAG:** busca ampla (embeddings ou até BM25) traz ~25 passagens; o modelo de decisão pontua cada uma e só as 5 melhores vão ao LLM. Testou noul, score e choice; prefere **score**. Útil quando não dá para ter um reranker separado por latência ou custo de API.
- **Defesa contra injection:** primeira pergunta do lote é "há prompt injection aqui?" antes da pergunta real.
- **Critérios:** escreva você mesmo instruções e critérios em pontos de decisão fixos e faça benchmark de cada mudança; não deixe o LLM redigir critérios vagos.
- **Regra de bolso (da própria TypeSafe):** se um painel de pessoas inteligentes responde em poucos segundos, é tarefa de modelo de decisão; se precisam ir embora e redigir resposta elaborada, é do LLM.

**4. Concorrentes.** "OpenJevs" (modelos abertos de decisão) rodando local: mesma lógica, sem enviar o state para a nuvem; alguns veem imagem. A demo de skills rodou local com uma OpenJev, muito rápida.

**5. Críticas e limites.** Não serve para: texto, raciocínio multi-hop, juntar várias fontes, state muito grande (100k tokens), perguntas compostas (várias perguntas numa só), imagem (no Jev). Privacidade: API hospedada, todo state sai da máquina.

**6. Citações.**
- "Pense no Jev como um if inteligente."
- "O loop do agente está cheio de ifs fantasiados de function tools."
- "Se um painel de pessoas inteligentes responderia em poucos segundos, use um modelo de decisão."

---

## #G17 How to build things with Jev & OpenJevs (Sam Witteveen, ZR7anrL50xs)

**1. Tese.** Constrói um roteador de modelos local (endpoint próprio) em que uma única chamada ao Jev, com três perguntas paralelas, decide categoria, dificuldade e privacidade, e depois troca o Jev por uma OpenJev local (SemIF) para que dado sensível nunca saia da máquina, nem para o Jev.

**2. Fatos e números (todos da demo dele).**
- Decisão completa do Jev em **331 ms**; com SemIF local, **88 ms**.
- Detecção de PII: privado = **0,96** com uma API key falsa no prompt; também pega nome e telefone.
- Em 53 requisições, **75% respondidas localmente**; todas as demos de um vídeo anterior custaram **menos de 1 centavo de dólar**.
- Preço citado: 4 centavos por milhão de tokens de entrada, saída grátis, 70 a 500 ms.
- Score aceita até **10 níveis** ordenados.

**3. Padrões de arquitetura.**
- **Mapeamento das primitivas no roteador:** choice = categoria/lane (chit-chat, pergunta simples, reescrever/resumir, código, raciocínio/análise, imagem); score = "quanta capacidade de modelo uma boa resposta exige?" (trivial, fácil, moderado, difícil, fronteira, cada nível com definição, ex.: trivial = "um modelo 2B resolve: saudações, fatos de uma linha"); noul = portão de privacidade ("contém dado pessoal, confidencial, financeiro, médico, credencial, API key?"); noul extra = "precisa de web?".
- **Lanes:** chit-chat para MiniCPM5 2B local (SGLang); código para DeepSeek V4.1 Flash via OpenRouter; imagem para Qwen Image 2.1 local (com reescrita de prompt pelo modelo pequeno); difícil para Claude Opus 5 se ligado.
- **Limiares no código:** web > 0,6 vai para modelo com busca (DuckDuckGo); privado > 0,5 força local; prompt > 16 mil tokens vai para modelo geral; confiança baixa cai em padrão seguro.
- **Stack:** Next.js (UI) para FastAPI local; endpoints compatíveis com OpenAI; fallback; log de decisões, mensagens e imagens em SQLite; health checks; registro de tools; limiares ajustáveis na UI.
- **Conversa longa:** se começou no Opus, ficar nele por causa do cache.

**4. Concorrentes.** SemIF (antiga OpenJev) como juiz local: formato de entrada/saída ligeiramente diferente, mesma função. Jev na nuvem generaliza melhor em casos difíceis; aberto ganha em privacidade e latência.

**5. Críticas.** Paradoxo de privacidade: perguntar ao Jev se o prompt é privado já vazou o prompt para a TypeSafe. Solução: classificador de privacidade local.

**6. Citações.**
- "Se eu mando seu prompt para a TypeSafe perguntando se ele é privado, eu já vazei ele."
- "Pergunte três coisas e custa praticamente o mesmo tempo que perguntar uma."
- "Todas as demos daquele vídeo custaram menos de um centavo."

---

## #G18 Jev as a decision layer: 8 agent use cases (To Data & Beyond, Youssef Hosni, QSCdPu81new)

**1. Tese.** Workshop de 73 min. Jev não é avanço científico (é classificação multiclasse com probabilidades, conceito antigo), mas fecha uma lacuna real nos fluxos agênticos. Apresenta 8 usos com formato de state, pergunta e saída, e mede contra GPT-4.1 mini.

**2. Fatos e números.**
- Fundadores vindos da OpenAI, da equipe de RLHF/InstructGPT; captação "em torno de um bilhão" (Hosni, incerto; outro vídeo fala em US$ 40 milhões).
- Nome de modelo nas requisições: "Jev 1.13" (exemplo dele).
- **Benchmark próprio (autodeclarado, código prometido aos participantes):** roteamento de modelo, 36 casos: Jev 36/36 corretos, GPT-4.1 mini 35/36; latência média Jev ~**271 ms** contra ~2,5 a 3x no GPT; custo "10 a 100x menor". Triagem de inbox, 36 casos: Jev mais de 2x mais rápido, custo ~20x menor. Exemplo pontual: 246 ms contra 652 ms.
- Testou até ~20 rótulos funcionando bem; não sabe com 50 a 60.
- Todos os modelos de decisão que testou (Jev, abertos e seus próprios fine-tunes) degradam muito acima de ~100 mil tokens; alguns nem aceitam por limite do modelo base.
- Score: confiança calculada por média ponderada (0×0,05 + 1×0,25 + 2×0,7 = 1,65). Fórmula de confiança que mostrou: (p_max − 1/n) / (1 − 1/n); ele mesmo disse que pode estar errada.
- Jev é fechado, sem paper, sem método de treino publicado.

**3. Padrões de arquitetura (os 8 usos).**
1. **Roteamento de modelo:** choice small/medium/large/review ("review se faltam detalhes").
2. **Guardrail de prompt injection:** state = objeto com `source` (ex.: mensagem recuperada) + `content`; noul "é uma instrução ativa tentando sobrescrever regras de maior prioridade? true = redirecionamento ativo, false = referência ou análise citada". Alto = segura e revisa; baixo = segue ao modelo de resposta.
3. **Tool gating:** state com pedido do usuário + nome da tool proposta + argumentos; choice allow/deny. Pega tool inexistente, tool errada ou argumentos faltando (problema comum com modelos pequenos).
4. **Triagem de inbox:** state com horário de recebimento, assunto, corpo; reply now (bloqueio ou prazo em 24 h) / later / archive.
5. **Re-ranking de RAG:** score por passagem (0 sem relação, 1 tópico mas sem resposta, 2 útil mas parcial, 3 ...); roda k vezes, ordena por média ponderada.
6. **Avaliação de LLM (LLM-as-judge):** state com pergunta + referência + resposta candidata; score 0 contradiz, 1 sem suporte/inútil, 2 suportada mas incompleta, 3 suportada e completa; um "Jev" por critério (completude, correção) como júri.
7. **Rotulagem em massa.**
8. **Controle em tempo real** (jogos, sistemas de controle): state = vida, inimigos próximos; choice atacar/recuar/curar/esperar.
- **Formatos de state:** string, array de strings, objeto (o mais comum em produção).
- **Política de aplicação:** noul perto de 0,5 = indeciso, escalar para LLM com raciocínio, humano ou mais contexto; score > 1,5 = severo; confiança baixa em choice (ex.: 0,38/0,34/0,28) = escalar mesmo com top-1 definido.
- **Como avaliar:** concordância com política/referência; cobertura automática (quanto dá para automatizar) e erro entre os aceitos; o agente inteiro melhora antes/depois?; falha de forma previsível (fallback, resposta inválida, timeout, troca de provedor)? Sugere dataset sintético (ex.: 10 mil casos) rodando LLM e Jev lado a lado.

**4. Concorrentes.** Cita Laya e outros abertos "com desempenho muito perto do Jev" e que dá para fazer o próprio modelo de decisão. Discussão de notebook que faz fine-tune só da cabeça de um Qwen ~0,8B para emitir decisão em vez de texto (lê logits). Ressalva: isso simula um modelo de decisão, não é um.

**5. Críticas.** "Hype de marketing" + lacuna real; nada novo cientificamente. Sem saída explicativa. Se latência e custo não importam (LLM self-hosted), teste os dois; mas modelos self-hosted pequenos alucinam JSON e exigem parser ou agente validador, o que o Jev elimina.

**6. Citações.**
- "Não há avanço científico por trás; é marketing e uma lacuna real que ele fecha."
- "Muito do que usei como agente nos últimos dois anos dava para trocar por modelos de decisão."
- "Quando a entrada passa de uns 100 mil tokens, todos começam a degradar; aí volte para o LLM normal."

---

## #G19 Jev with LangChain: smarter tool selection (Mohamed Naji Aboo, "Nagesh", QEcOXG85aIs)

**1. Tese.** Demo de notebook: pacote `langchain-typesafe` dá classificadores TypeSafe no LangChain; usar choice para escolher a tool antes de criar o agente reduz tokens de prompt e custo, porque o agente recebe só uma tool em vez de dez.

**2. Fatos e números (demo própria, "cálculo fictício" de custo, autodeclarado).**
- Noul "é crítico?" para "meu pagamento não chegou, preciso hoje" = **0,8**.
- 10 tools mockadas, consulta "buscar registros de Jane Doe": sem Jev 3,9 s, 617 tokens de prompt, 681 total, custo ~0,02; com Jev 3,38 s, 157 de prompt, 209 total (~1/3 dos tokens), custo ~1/10 (mesma tool escolhida nos dois).

**3. Padrões.** `classifier = TypeSafeClassifier(...)`; `classifier.invoke(state, questions=[{type: choice, options: [nomes das tools], instruction: "selecione a única tool mais adequada"}])`; pega a escolha, busca no dicionário de tools, `create_agent(model, tools=[tool_escolhida])`, invoca. Mede start/end time e tokens.

**4. Concorrentes.** Nenhum.

**5. Críticas.** Uma única consulta, sem dataset; o próprio autor diz "não estou dizendo que é o melhor". Ganho de latência pequeno porque o LLM ainda roda depois.

**6. Citações.**
- "O token de prompt cai para cerca de um terço."
- "Escolho a tool antes e crio o agente só com ela."

---

## #G20 How to automate model routing (Julian Goldie, tBUfRhLk8SA)

**1. Tese.** Rotear sempre foi caro porque entender a tarefa exige chamar um modelo (paga duas vezes). Com Jev o roteamento vira "ruído de fundo", e a confiança baixa transforma o roteador de redutor de custo em camada de segurança. Vídeo com forte venda de comunidade paga.

**2. Fatos e números.**
- Diz janela de contexto de **32 mil tokens** (diverge dos ~64k já anotados; tratar como dúvida).
- Usuários citados (autodeclarado): Karl Young/BrowserBase rodando agentes de browser "por frações de centavo"; Ryan Vogel com triagem de e-mail em escala.
- Ressalvas da própria TypeSafe que ele repete: workflows dos evals escritos pelo time dela; respostas de referência vindas de modelos de outras empresas; "0% de erro" (de tipo) é afirmado pela arquitetura, não medido; preço pode mudar; acesso antecipado.

**3. Padrões.**
- **Middleware de roteamento do LangChain:** cada choice tem modelo + linha de critério em inglês simples (fast: "consultas diretas, extração, mudanças localizadas"; powerful: "arquitetura e decisões de alto risco") e instrução geral "escolha o modelo menos custoso que consegue completar a tarefa". Critério é descrição de cargo, não regra; vago gera roteamento vago; coloque exemplos dentro da linha.
- **Quatro lanes:** local (privado ou repetitivo), barato (volume), forte (fronteira), **humano** (sistema para e espera).
- **Confiança:** lane barata com confiança baixa = sobe de nível, não desce. Calibração vale em lote, não para cada resposta: limiar é filtro, não prova.
- **Perfil da tarefa numa chamada:** além de "qual modelo", perguntar risco, se toca fora do sandbox, se falta algo importante no pedido, se precisa de pessoa, quanto contexto carregar.
- **Sticky vs reroute:** o middleware do LangChain decide pela última mensagem do usuário e mantém o modelo na execução inteira. Ele prefere sticky dentro da tarefa e roteamento novo a cada tarefa nova, com outra pergunta choice "começou uma tarefa nova?" na mesma chamada.
- **Fallback:** orçamento de tempo; se o roteador falhar ou estourar o tempo, segue com o modelo padrão. O roteador é camada de melhoria sobre um sistema que já funciona sem ele.
- **Eval em sombra:** pegar algumas centenas de decisões passadas com resposta conhecida, rodar o Jev sem agir, comparar, olhar desacordos (quase sempre linha de critério vaga, não modelo quebrado), reescrever, repetir. Só então ligar, começando por decisões reversíveis.
- **Auditoria:** Jev não explica; logar o state completo ou escalar para modelo que escreva o porquê.

**4. Concorrentes.** Nenhum específico; "o padrão sobrevive ao fornecedor".

**5. Críticas.** "Não alucina" é mais estreito do que parece: não devolve valor inválido, mas devolve o valor válido errado. Números de velocidade e custo são da empresa.

**6. Citações.**
- "O formato é garantido; o julgamento, não."
- "Confiança baixa deve empurrar o trabalho para o modelo mais forte ou para uma pessoa."
- "Roteamento não é só gastar menos no que você já faz; é viabilizar trabalho que nunca valeu a pena porque checar custava mais que o resultado."

---

## #G21 Open Jev models are here (Sam Witteveen, 53wDOI_7x8I)

**1. Tese.** Em 24 a 48 h surgiram 20 a 30 projetos abertos replicando a ideia; vários chegam perto do Jev no fácil e no padrão, mas há lacuna real no difícil. Jev é, no fundo, um classificador universal (mais um pouco de regressão) com conhecimento de mundo suficiente para generalizar sem treino por tarefa.

**2. Fatos e números.**
- **Termos de uso do Jev proíbem rodar benchmarks comparativos** (apontado por Susan Zhang).
- Antecedente: 2019, classificação reformulada como entailment com BERT; faltava conhecimento de mundo.
- **JevBench** (benchmark comunitário: inteligência, calibração, velocidade, custo), ponderação padrão: Jev **75,3**; SemIF logo atrás; DJev (difusão) **74,3**; Laya; depois vários na casa dos 60. GPT-5.6 Luna tem inteligência bem maior, mas custa ~6x o Jev e é muito mais lento. Com peso só em acurácia, DJev sobe e Jev compete com LLMs; Laya cai.
- **Bespoke Nimble:** LoRA em Qwen 3.5 9B com menos de 3.000 exemplos, "sem destilar do Jev" (autodeclarado); holdout próprio ~90% (base 66%, Jev ~93%); JevBench hard só ~44%.
- **Decider (Mapika):** Qwen 3.5 2B base; lê o hidden state em cada slot de resposta e projeta nas opções; choice/score/noul; contexto 32K; **mesmo formato de API da TypeSafe** (troca direta); **33 ms** de média por resposta; indeciso (fica em cima do muro), enquanto Jev é bem decidido.
- **OpenJev (Alex Ortega):** baseado em entailment, aceita imagem; demos jogando Doom e Minecraft.
- **DiffusionGemma:** 26B, decodifica por difusão e lê log probs dos slots; altíssima vazão (16 tickets "na hora"); parece subtreinado.
- **NanoJev:** 600M parâmetros, joga Snake via choice.
- **Laya:** ModernBERT Large, ~420M, ~100 idiomas, as 3 primitivas num único forward pass, roda em T4 no Colab; autor publicou há mais de um ano e está "compreensivelmente amargo".
- Demo rodando em RTX Pro 6000 Blackwell (Dell, patrocínio).

**3. Padrões.**
- **Técnica SemIF (readout de logits):** coloca pergunta e opções no prompt de um LLM aberto, não deixa gerar, lê os logits dos tokens das opções e faz softmax. Só prefill. Ele já suspeitava que o Jev faz algo parecido.
- **Dados contrastivos (Nimble):** pares quase idênticos em que muda um fato e a resposta inverte ("só a Mira autoriza reembolso": assinado pela Mira = sim; pelo Noah = não). Ensina qual evidência muda a decisão. Na demo, falhou no caso "pré-aprovação" vs "aprovação".
- **Cascata System 1 para System 2:** modelo rápido pega tudo; o que vier com baixa confiança sobe para modelo de raciocínio em esforço baixo/médio. Recomendado para multi-hop e aritmética de datas.

**4. Quando usar cada um.** Sem treino, hoje: readout estilo SemIF no modelo que você já roda. Servidor pequeno compatível com a API do Jev: Decider. Política estreita: receita Nimble com seus dados. Imagem: OpenJev do Ortega ou Decider Vision. Testar LoRA no MiniCPM5 2B é ideia dele.

**5. Críticas.** Proibição de benchmark nos termos é "insana". Abertos fracos no difícil (multi-hop, datas). Laboratório bem financiado deveria mesmo generalizar melhor que fine-tune de BERT.

**6. Citações.**
- "Parte dos termos de uso do Jev é que você não vai rodar benchmarks comparando com outros modelos, o que já é insano."
- "Jev é um classificador universal com um pouco de regressão."
- "As versões abertas estão mais perto do que eu esperava no fácil, mas há uma lacuna real no difícil."

---

## #G22 Cloudflare challenged Jev: testing Clef (Better Stack, Andres, Uihz1NkhFM0)

**1. Tese.** Clef, da Cloudflare, usa exatamente a mesma API do Jev, é open weights e vê imagem. Em 200 comentários do YouTube, Jev foi mais rápido, mais barato e melhor em tom; Clef chegou perto em acurácia e ganhou 3 de 5 perguntas. Como preditor de thumbnail, Clef é cara ou coroa.

**2. Fatos e números (teste próprio; juiz = Claude Opus 5.5, sem rótulo humano).**
- Clef: **27B**; Clef Flash: **9B**; até **4 imagens**; open weights; lançado ~3 dias antes do vídeo. Jev: tamanho não divulgado; listas de terceiros põem o Jev ~6x mais barato por token.
- 200 comentários × 5 perguntas (é spam? vale responder? diz que o vídeo errou? tom? toxicidade?): Jev **7,2 s** total, Clef **27,2 s** (com rede, Clef grande, não Flash; benchmarks da Cloudflare dizem o contrário).
- Jev **6,5x mais barato** por comentário; mas o Clef custou **US$ 0** pelo free tier de 10.000 neurons/dia (~14 por comentário, ~700 chamadas grátis por dia).
- Acurácia (concordância com Opus): Jev **86%**, Clef **83%**; Clef ganhou 3 de 5 perguntas; o gap todo vem de tom, Clef **49%** (chama tudo de neutro). Ex.: "Laya saiu há um ano, mano" (Jev copiou): Jev leu como crítica, Clef como neutro com 90% de confiança.
- Comentário-piada que imitava prompt injection: os dois marcaram como spam; Opus entendeu a piada.
- 225 thumbnails sem título: Clef disse "vai superar a média" para 176; só 49% superaram (média do canal). Útil para descrever: thumbs com screenshot = 1,4x views típicas; com diagrama = 0,9x.

**3. Padrões.** Moderação de comentários com 5 perguntas paralelas por item; LLM forte como árbitro para gerar rótulos de eval quando não há rótulo humano; usar visão do Clef para extrair atributos de imagem e cruzar com métricas (descrever, não prever).

**4. Concorrentes.** Clef: prefira se o app já roda na Cloudflare, se precisa de imagem, se quer pesos abertos ou se cabe no free tier. Jev: velocidade, preço por chamada, leitura de tom.

**5. Críticas.** Teste pequeno, rótulo vem de outro modelo, latência inclui rede. Nenhum dos dois entende humor.

**6. Citações.**
- "O Clef é basicamente a Suíça dos modelos de IA." (tudo neutro)
- "Para prever thumbnail, é basicamente cara ou coroa."
- "Se o seu app já roda na Cloudflare, eu testaria o Clef só por isso."

---

## #G23 Jev vs 12 local decision models (The AI Automators, zBw5BMrlZLo)

**1. Tese.** "Jev Arena" com 13 configurações e 7.671 casos: Jev lidera no total, mas modelos locais de 4B a 12B ficam a poucos pontos e ganham em categorias específicas. Duas pegadinhas: limite de opções/contexto de alguns modelos e o fato de a vantagem de velocidade local se inverter com entrada longa.

**2. Fatos e números (benchmark próprio, repo aberto).**
- Modelos: Jev (nuvem), Plum 4B, Decider 4B (Qwen 3.5 4B), Winnow 12B (Gemma 4 12B), SemIF 4B, CLM 8B, Nimble 9B, três variantes de Laya, Qwen 3.5 com JSON estruturado, ModernBERT, baseline uniforme (sempre a primeira opção).
- Datasets: repo público JevBench, classificação, multilíngue, relevância de documento, conversa de suporte completa, ABCD (com manual inteiro).
- Acurácia geral: Jev **95,23%**; Winnow 12B **94,61%** (29 respostas atrás em 4.635); Decider 4B **94,46%**; Nimble 9B **~92%**.
- Latência com entrada curta (RTX 5090): Winnow **~56 ms**, Decider **~47 ms**, Jev hospedado **~245 ms**.
- Com manual de ~20 mil tokens, 300 perguntas: Decider ~2 s, Winnow ~3 s, **Jev 0,36 s** (inverte).
- VRAM: Winnow ~13 GB, Decider ~8 GB, Laya < 2 GB.
- Por categoria: notícias, **Laya (400M) supera Jev** (34 acertos que o Jev errou contra 14 ao contrário); entailment multilíngue, Decider 84% acima do Jev; ABCD (contexto grande), Winnow vence Jev.
- Relevância de documento (500 perguntas, 47 relevantes): baseline uniforme 90,6% só dizendo "irrelevante"; Jev achou 40 de 47 mas marcou 25 irrelevantes como relevantes. Acurácia engana com classe desbalanceada.
- Banking intents com **77 opções**: Plum 4B e SemIF 4B não rodam (limite nativo de **16 opções**); Jev escolheu certo. Nimble 9B tem limite de entrada de **8K**, não processa o manual. Winnow tem 64K.
- Outros benchmarks citados: Decision Bench e "Javelin".

**3. Padrões.**
- Antes de escolher modelo, checar: número máximo de opções, limite de contexto, VRAM.
- Contexto grande local: em vez do manual inteiro, recuperar só a seção relevante (RAG) e passar como state; Winnow e Decider voltaram a ser rápidos.
- Ajustar limiar pelo custo do erro (RAG: não descartar chunk relevante; ticket: custo de rotear errado) e mandar baixa confiança para LLM.
- Medir com recall/precisão por classe, não só acurácia; usar baseline trivial como controle.

**4. Concorrentes e quando preferir.** Jev: mais fácil (só a chave), melhor total, rápido com contexto longo, 77+ opções. Winnow 12B e Decider 4B: decisões curtas que precisam ficar locais (Decider usa menos memória). Laya: classificação estreita, minúsculo, fácil de treinar com coding agents. Air-gapped ou fine-tune nos seus dados: abertos.

**5. Críticas.** Local só é mais rápido com entrada curta. Acurácia alta pode esconder recall ruim.

**6. Citações.**
- "Os modelos locais só são mais rápidos quando a entrada é curta."
- "O número de opções parece detalhe até travar a requisição inteira."
- "Um modelo de 400 milhões de parâmetros superou o Jev em notícias."

---

## #G24 Jev sucks, actually (Duncan Rogoff, 0AR1NvFcP_o)

**1. Tese.** Jev é rápido e barato, mas "é só um classificador": não faz nada sozinho, depende de schema bem desenhado, e a maioria dos casos virais (Skittles, inbox) é demonstração sem valor claro. Para o usuário comum de IA, seguir com Anthropic/OpenAI. Os casos fortes são roteamento de modelo/skill e controle em tempo real (jogos, simulação de direção).

**2. Fatos e números.**
- Diogo Almeida diz que passou dois anos construindo; pergunta de origem: "por que modelos de chat sobre-humanos não levaram à AGI?".
- Jev 24x mais barato que o Haiku e 238x mais barato que o Fable (citando a TypeSafe).
- Ryan Vogel (time fundador do OpenCode) no podcast do Greg Isenberg: "Jev é um classificador" (exemplo do iPhone: 80% laranja, 10% vermelho, 10% azul).
- Casos virais: Nate Herk classificando comentários do YouTube; Matthew Berman, 150 mil Skittles com hashis; Jay (RoboNuggets) roteando Fable/Haiku; Melee/Smash; Justin Schroer, mundo de "Tesla self-driving" gerado por LLM com Jev decidindo faixa, placa de pare e pedestres.

**3. Padrões.** Roteamento de modelo e de skill (pela descrição da skill) como uso mais útil para o usuário médio; decisões de controle em alta frequência.

**4. Concorrentes.** Não compara.

**5. Críticas.**
- **Schema fechado:** se a resposta certa não está nas opções (iPhone preto), o Jev erra ou força uma opção; quanto mais casos de borda, mais difícil desenhar o schema.
- Classificar sozinho não gera valor; o que fazer depois é a questão.
- Não responde, não escreve código, não explica, não vê imagem/vídeo/som, não faz conta nem data.
- "Um pouco superestimado, um pouco hype."

**6. Citações.**
- "O Jev não está de fato fazendo nada."
- "E se o iPhone fosse preto? Não está no schema."
- "Para a maioria das pessoas, usar os modelos da Anthropic ou da OpenAI ainda é a melhor aposta."

---

## #G25 Jev vs Laya: the controversy so far (Adam Gardner, OLgiHBlDhWU)

**1. Tese.** Nandakishor Mukkunnoth afirma ter construído a mesma arquitetura (não autoregressiva, probabilidades sobre schema JSON, guiada por RL) em março de 2025, com paper, pesos, dataset e pacote PyPI abertos; agora relançou tudo como Laya, horizontal e aberto. A TypeSafe diz "o primeiro modelo System 1 **público**", formulação cuidadosamente jurídica.

**2. Fatos e números.**
- Linha do tempo de Mukkunnoth (autodeclarada): março/2025 paper 1 + pesos no Hugging Face + dataset + PyPI + Reddit; setembro/2025 paper 2 com framework de decisão por schema guiado por RL; o "cérebro" sempre foi RL, não embedding nem LLM autoregressivo. Original era vertical; o novo Laya corrige as limitações e é horizontal.
- TypeSafe **retém dados** do cliente, promete não treinar nem fazer fine-tune com eles; zero retenção só em contrato Enterprise.
- Laya não rodou no Mac modesto do apresentador.

**3. Padrões.** Exemplo de várias perguntas paralelas sobre um post de blog: segue o guia de estilo (ise vs ize)? Está na marca? Em que mês publicar (pelo foco mensal)? Qual técnico deve revisar (pelos posts anteriores)? Saídas alimentam calendário e e-mail ao revisor.

**4. Concorrentes.** Laya como alternativa aberta para quem tem GPU.

**5. Críticas.** TypeSafe lançou sem paper, sem pesos, sem dataset, como se fosse avanço inédito. Narrativa "pesquisador open source ignorado vs laboratório rico leva a glória".

**6. Citações.**
- "Ver o hype online é ao mesmo tempo validador e profundamente frustrante." (Mukkunnoth)
- "Eles propuseram exatamente o mesmo conceito de decisão não autoregressiva como se fosse um avanço novo." (Mukkunnoth)
- "A página diz o primeiro modelo System 1 público; os advogados passaram por cada palavra."

---

## #G26 Jev fact-check: the 200x hype vs what's proven (Prism Labs, no9G3N8PSIk)

**1. Tese.** Dois dias de checagem: modelo, latência, preço e garantia de schema são reais e há uso em produção; os multiplicadores são marketing contra as piores bases; os demos não são falsos, são "enquadrados", e as provas mais duras estão nas notas de rodapé da própria TypeSafe.

**2. Fatos e números.**
- Home: **193,6x mais rápido** e **444,6x mais barato**; preço de entrada **238x abaixo do Claude Fable 5.1**. Análise independente: contra o **GPT-5.6 Terra** (que a própria TypeSafe aponta como par de inteligência), cai para **~25x em velocidade e ~76x em custo**.
- Número de **67,8% de acurácia** mede concordância com dois outros modelos, não acerto real.
- Latência a partir de ~70 ms ponta a ponta; US$ 0,042/M de entrada (US$ 42 por bilhão); saída grátis; **US$ 40 milhões** de captação.
- Hacker News: thread de lançamento com **256 comentários**; três acusações: Doombot trapaceia, comparações viciadas, falta de benchmark.
- **Doombot:** consulta o Jev ~10x/s a ~**US$ 7/hora**, decisões < 100 ms, mas recebe JSON pré-processado (posição, distância, ângulo dos inimigos), ou seja, "wall hack"; a TypeSafe divulgou isso e admitiu que um bot com script jogaria melhor. Prova latência, não inteligência de jogo.
- **WikiRacing:** concorrentes rodaram **com raciocínio desligado** (nota de rodapé da TypeSafe). Workflows de eval escritos pelo time de capacidades dela; demo de code review é "workflow encenado" nas palavras dela.
- RLCD sem função de recompensa, procedimento ou ablações publicadas.
- Time: CEO Diogo Almeida (ex-OpenAI e Google Brain, coinventor de RLHF/InstructGPT); COO Sasha Shang (ex-Meta FAIR, NeurIPS); CTO Eric Gaffney (fundador repetido, início em duas unicórnios); gente de OpenAI, Google Brain, Stripe, Airbnb, Plaid, Docker; escritório em SF 5 dias/semana; 2 anos em stealth.
- Nome: **paradoxo de Jevons** (motor a carvão mais eficiente aumentou a demanda por carvão); aposta de que decisão barata aumenta a demanda por inteligência.
- Usuário cita classificação de localidades em scrape de base governamental: "essencialmente grátis, muito rápido e muito bom".

**3. Padrões.** Agir automaticamente só em alta confiança; baixa confiança vai para modelo de fallback ou humano; manter checagem semântica a jusante porque resposta que passa no tipo pode estar errada; tratar confiança como consultiva até sair curva de calibração pública. Usos: tickets, guardrail de saída de LLM, detecção de injection < 100 ms, extração em milhões de registros, ranking.

**4. Concorrentes.** Não compara.

**5. Hype vs comprovado.** Comprovado: modelo existe, latência, preço, garantia de schema, uso em produção. Não comprovado ou enganoso: "não alucina" (só é type safe; usuários relatam respostas confiantes e erradas que passam toda validação), multiplicadores, ausência de benchmark público, RLCD opaco, acurácia medida contra outros modelos.

**6. Citações.**
- "Não fabricado, enquadrado."
- "Melhor que mentir e pior que o outdoor."
- "Uma resposta que passa no type check ainda pode estar errada."

---

## #G27 My fine-tuned open Laya beat Jev at tool-calling (Tonbi's AI Garage, JmvdKF6XxQg)

**1. Tese.** Com sessões reais de um agente (Hermes Agent), um Laya fine-tunado passou o Jev em prever quais tools o agente usa, inclusive em dados novos de outros perfis. Mas o enquadramento da pergunta importou tanto quanto os dados, e nem toda decisão tem sinal suficiente para treinar.

**2. Fatos e números (experimento próprio, rótulos = o que o agente de fronteira realmente fez).**
- Vídeo anterior, **roteamento de skill** (122 skills), top-3: Jev **79%**, Laya zero-shot **41%**, Laya fine-tunado **71%**.
- **Aprovação de comandos:** falhou; quase nenhum comando negado (1 negado em ~2.000), nem dado sintético deu sinal.
- **Criar to-do ou não** (AUROC): Jev **0,74**, Laya zero-shot **0,60**, fine-tunado **0,72**.
- **Tool choice** (38 tools), primeira versão só "primeira tool chamada": Jev top-1 27%, top-3 45%; Laya zero-shot 4% / 13% (colapsa em favoritas; doc do Laya avisa que choice degrada acima de **20 opções**).
- Reenquadrado para "usou a tool em algum momento do turno" (ex.: vision_analyze tinha 368 chamadas, só 12 como primeira): Jev top-1 **36%**, top-3 **65%**, top-10 **91%**; Laya zero-shot 7% / 19% / 55%.
- Fine-tune: segundo perfil (produtor de vídeo), 490 mensagens, **28 mil+ linhas**, cada mensagem vira até 37 perguntas sim/não; positivos repetidos para balancear; hard negatives tirados dos erros zero-shot do próprio modelo + negativos aleatórios; 4 épocas de ~1 h cada.
- Holdout: Laya fine-tunado top-1 **76%**, top-3 **89%**, top-10 **96%**; AUROC de 0,57 para **0,90** contra **0,77** do Jev. Ganho em tools comuns (0,83), médias (0,86) e raras (0,79), evidência de que não decorou frequência.
- Dados novos (43 sessões, perfis e modelos diferentes): Jev top-1 40%, top-10 88%, AUROC **0,73**; Laya fine-tunado top-1 **72%**, top-3 80%, top-10 92%, AUROC **0,91**. Defeito: agressivo demais, não acerta "nenhuma tool"; o Jev acerta.
- Pode abrir o Laya fine-tunado para Hermes; skill de fine-tune vendida no agentwikis pro (US$ 19,99/mês).

**3. Padrões.**
- Tool choice como **N perguntas noul** ("o agente vai usar a tool X?") em vez de uma choice de 38 opções; contorna o limite de opções e dá ranking.
- Rótulos de graça: logs de sessões do próprio agente com modelo de fronteira (destilação do comportamento do seu agente).
- Medir top-1/top-3/top-10 e AUROC; quebrar por frequência (comum, médio, raro) para provar que não decorou; testar em perfis fora da distribuição.
- Escopar a pergunta certo ("usada em algum ponto" vs "primeira").
- Cuidado com experimento desenhado pelo próprio Claude Code sem conferência (o erro do "first tool" veio daí).

**4. Concorrentes.** Laya zero-shot é fraco; com fine-tune nos seus logs supera o Jev numa tarefa estreita. Jev melhor zero-shot e melhor em "nenhuma tool".

**5. Críticas.** Amostras pequenas, um único agente/usuário, rótulo = comportamento de outro modelo (não "verdade"). Aprovação de comandos não é treinável sem negativos.

**6. Citações.**
- "O fine-tune pode vencer, não só fechar a distância."
- "Enquadrar a pergunta importou tanto quanto os dados."
- "Às vezes é útil saber o que não funciona tanto quanto o que funciona."

---

## Padrões de agente consolidados

1. **Quatro ganchos no loop** (#G16): antes do prompt (quais skills/tools carregar), antes do modelo (qual modelo), antes da tool (é seguro/correto?), depois do resultado (bom o bastante, repetir ou parar?). Código igual em todos: state do loop, perguntas, ler probabilidades, ramificar.
2. **Uma chamada, perfil completo** (#G17, #G20): na mesma requisição, choice (categoria), score (dificuldade), noul (privacidade, precisa web, precisa humano, é tarefa nova, falta informação). Custo e latência quase iguais a uma pergunta.
3. **Lanes com humano** (#G20): local, barato, forte, humano. Confiança baixa sobe de lane, nunca desce.
4. **Limiares concretos citados:** privado > 0,5 = local; web > 0,6 = modelo com busca; prompt > 16k tokens = modelo geral (#G17); noul ~0,5 = escalar; score ponderado > 1,5 = severo (#G18); choice com top-1 próximo dos outros (0,38/0,34/0,28) = escalar.
5. **Cascata de classificadores para skills** (#G16): categoria primeiro, skill depois; só o SKILL.md escolhido entra no contexto. Para 38+ tools, alternativa é N nouls "vai usar X?" e ranking (#G27).
6. **Re-ranking de RAG por score** (#G16, #G18): busca ampla (até BM25) com 25 itens, score por passagem, 5 melhores ao LLM. Ajustar limiar por recall, não por acurácia (#G23).
7. **Tool gating** (#G16, #G18): state = pedido + tool proposta + argumentos; allow/deny e "malicioso/benigno" para bash. Pega tool inexistente e argumento faltando.
8. **Guardrail de injection** (#G18, #G16): noul "instrução ativa tentando sobrescrever regras?" com state separando `source` de `content`; e pergunta de injection antes da pergunta real, porque o próprio modelo de decisão é injetável.
9. **Juiz por critério** (#G18): um score por critério (contradiz / sem suporte / incompleto / completo), júri de vários.
10. **Fallback obrigatório** (#G20, #G17): orçamento de tempo; falhou ou estourou, segue o modelo padrão. O roteador é melhoria sobre sistema que já funciona.
11. **Sticky dentro da tarefa, reroteia na tarefa nova** (#G20), com noul "começou tarefa nova?"; em conversa longa no modelo caro, ficar por causa do cache (#G17).
12. **Privacidade local primeiro** (#G17): classificador de PII local (SemIF, Decider) antes de qualquer chamada para nuvem, inclusive para o Jev.
13. **Cascata System 1 para System 2** (#G21): rápido em tudo, baixa confiança vai para modelo de raciocínio em esforço baixo/médio.
14. **Critérios como descrição de cargo, com exemplos** (#G20); escritos por você, não pelo LLM, e versionados com benchmark (#G16).
15. **Eval em sombra** (#G20): centenas de decisões passadas com resposta conhecida, rodar sem agir, analisar desacordos (quase sempre critério vago), reescrever; ligar começando pelo reversível. Métricas (#G18): concordância, cobertura automática, erro entre aceitos, melhora do agente inteiro, falha previsível. Para ranking: top-k e AUROC por faixa de frequência (#G27). Usar baseline trivial e recall por classe (#G23).
16. **Auditoria** (#G20): Jev não explica; logar state completo + perguntas + probabilidades (SQLite no #G17) ou escalar casos que precisem de justificativa.
17. **Rótulos baratos** (#G27, #G22): logs do seu agente com modelo de fronteira viram dataset de fine-tune; LLM forte como árbitro quando não há rótulo humano (sabendo que mede concordância, não verdade).
18. **Não use para:** texto, multi-hop, perguntas compostas, conta e datas, state gigante, opções que não cobrem a realidade (schema fechado, #G24), decisões sem negativos para treinar (#G27).

## Mapa de concorrentes

| Nome | Quem fez | Aberto/fechado | Tamanho | Força | Fraqueza |
| ---- | -------- | -------------- | ------- | ----- | -------- |
| Jev | TypeSafe AI (Diogo Almeida) | Fechado, API e OpenRouter | Não divulgado | Melhor geral (JevBench 75,3; 95,23% na Arena); rápido com contexto longo (0,36 s com 20k tokens); aceita 77+ opções; decidido; acerta "nenhuma tool" | Sem imagem; dados saem da máquina e ficam retidos; termos proíbem benchmark; sem paper; ~245 ms com entrada curta (mais lento que locais) |
| Laya | Nandakishor Mukkunnoth | Aberto (pesos, dataset, PyPI) | ~400 a 420M (ModernBERT Large) | Minúsculo (< 2 GB, roda em T4); ~100 idiomas; venceu Jev em notícias; fine-tunado venceu Jev em tool choice (AUROC 0,91 vs 0,73) | Fraco zero-shot; choice degrada acima de 20 opções; precisa de fine-tune; agressivo em "nenhuma tool" |
| Clef / Clef Flash | Cloudflare | Open weights | 27B / 9B | Mesma API do Jev; vê até 4 imagens; free tier 10k neurons/dia; ganhou 3 de 5 perguntas no teste | Mais lento e ~6,5x mais caro por chamada no teste; tom ruim (49%, tudo neutro); inútil para prever thumbnail |
| SemIF (ex-OpenJev) | Comunidade | Aberto | Qwen 3.5 4B congelado, sem treino | Zero treino (readout de logits + softmax); 2º no JevBench; 88 ms local no roteador | Limite de 16 opções |
| Decider / Decider 4B / Decider Vision | Mapika | Aberto | 2B e 4B (Qwen 3.5) | Mesmo formato de API da TypeSafe; 33 a 47 ms; 94,46% na Arena; ~8 GB; 32K; venceu Jev em entailment multilíngue; versão com visão | Indeciso (fica no meio); lento com contexto longo (~2 s) |
| Winnow 12B | Comunidade | Aberto | 12B (Gemma 4 12B) | 94,61% (29 respostas atrás do Jev); 64K de contexto; venceu Jev no ABCD | ~13 GB VRAM; ~3 s com 20k tokens |
| Bespoke Nimble | Bespoke | Aberto | LoRA em Qwen 3.5 9B | Dados contrastivos; ~90% no holdout próprio com < 3.000 exemplos; ~92% na Arena | 44% no JevBench hard; limite de 8K de entrada |
| DJev / DiffusionGemma | Comunidade | Aberto | 26B (difusão) | 74,3 no JevBench; sobe com peso em acurácia; vazão altíssima | Grande (DGX Spark/RTX Pro 6000); parece subtreinado |
| OpenJev (Alex Ortega) | Alex Ortega | Aberto | n/d (entailment) | Aceita imagem; demos de Doom e Minecraft | Sem números de acurácia |
| NanoJev | Comunidade | Aberto | 600M | Minúsculo; controle por choice (Snake) | Demonstração |
| Plum 4B | Comunidade | Aberto | 4B | Roda local | Limite de 16 opções |
| CLM 8B | Comunidade | Aberto | 8B | Testado na Arena | Sem destaque citado |
| Readout caseiro / fine-tune de cabeça | Você | Aberto | Qualquer LLM (ex.: Qwen 0,8B, MiniCPM5 2B) | Sem treino ou LoRA barato nos seus dados | Simula, não é modelo de decisão; degrada com entrada longa |
| LLM System 2 (GPT-5.6 Luna/Terra, Opus, GPT-4.1 mini) | OpenAI, Anthropic | Fechado | Grande | Inteligência maior no difícil, texto, explicação | ~6x (Luna) a 25x/76x (Terra) mais lento/caro que Jev; JSON pode quebrar |
