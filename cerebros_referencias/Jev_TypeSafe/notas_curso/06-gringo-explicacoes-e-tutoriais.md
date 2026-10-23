---
tipo: notas-de-video
atualizado: 2026-10-23
---

# Jev: notas dos vídeos gringos, lote C (#G05, #G07 a #G15)

Voltar para [[cerebros_referencias/Jev_TypeSafe/notas_curso/00-mapa-dos-videos]]. Transcrições em `cursos/jev-youtube-gringo/transcricoes/`.

Base já conhecida não repetida aqui (state + perguntas tipadas, 3 primitivas, RLCD, 70 a 500 ms, US$ 0,042/M de entrada, saída grátis, limites gerais). Legendas automáticas: nomes aparecem como "Jeff", "Jase", "Jaseci", "Jeb", "Types AI", "Dooo Almeida"; tudo é o Jev da TypeSafe.

Observação de preço que bate em vários vídeos: 4,2 M tokens = US$ 0,18 (Greg), 28 M tokens = US$ 1,19 (Ray), 10 k tokens por request = US$ 0,00042 (Mark falou "0,0042", mas a tabela dele de 1.000 requests = US$ 0,42 confirma US$ 0,042/M). Os números "40 a 200x mais rápido" (Caleb) e "40 a 400x mais barato" (Syntax) são variações mal citadas do oficial "20 a 200x / 4 a 400x".

---

## #G05 a16z: "How Jev turns AI into software that gets things done" (Ut3LOjKNJaE)

Entrevista longa (42 min) com o Diogo Almeida, conduzida por dois sócios da a16z (Martin é um deles).

**1. Tese central**
A IA ficou superinteligente, mas a automação não chegou ("cadê a porra da automação?"). Agentes de código só escrevem mais rápido o mesmo software de 10 anos atrás; o Jev é uma primitiva nova que você coloca DENTRO do código e amplia o que o software consegue fazer. O norte da empresa é inteligência por dólar e confiabilidade, não um "cérebro único".

**2. Fatos e números novos**
- Biografia do Diogo (ele mesmo): ex-"matleta" premiado; venceu uma competição Kaggle "automatizando tudo, mais loops aninhados", não por matemática sofisticada; a anfitriã era Isabelle Guyon (coinventora do SVM), que o "adotou" e o levou a palestrar no NeurIPS; trabalhou numa startup com Jeremy Howard, depois Google Brain, "aposentou" um tempo e entrou na OpenAI.
- Na OpenAI participou do lançamento do modelo do ChatGPT e achava que ele tinha "chance decente de ser AGI"; quando não foi, "meu mundo desabou". Diz que a virada de intuição foi no 4º trimestre de 2021.
- Opinião dele: RLHF generaliza bem; RLVR generaliza pior. GPT-3 "era bem calibrado na época"; o problema é que a indústria otimizou o juiz humano em vez da automação.
- Não acredita que estamos no caminho de RSI (autoaperfeiçoamento recursivo); acha a definição de AGI da OpenAI ("automatizar a maior parte do trabalho economicamente valioso") "extremamente factível".
- Lema da empresa citado pelos entrevistadores: "we build prod, not god" (construímos produção, não deus).
- Nome do input "state" foi intencional: é feito para morar dentro do estado interno dos programas.
- Confiabilidade, nas palavras dele, tem 3 camadas: uptime/SLA; determinismo (útil para teste unitário, não para sistema real); e robustez = "inteligência parecida toda vez" (ex.: colocar um UUID no prompt não deveria mudar a resposta). Meta máxima: devs programarem contra o Jev sem precisar testar queries de exemplo.
- "Jev é absolutamente um classificador. Classificadores são demais." Palpite dele: o Jev é melhor que ter um time de ML de 2019 construindo o modelo para você (autodeclarado).
- Diz que poderia ter lançado muito antes, mas segurou por confiabilidade (autodeclarado).
- Não previu o sucesso do lançamento; não sabe que fração do "Jev party" no X é dev.
- Martin cita estudo da a16z: o PR médio numa grande empresa tem cerca de 10 linhas, então agentes de código otimizam algo pequeno; o Jev adiciona capacidade nova.
- Anedota de suporte: empresas dizem resolver 95% dos chamados, mas são quase todos reset de senha; por unicidade, só uns 50%.
- "SaaSpocalypse invertido": quando saíram os agentes de código, ações de SaaS caíram; com o Jev, SaaS ficou empolgado. Diogo acha que SaaS será um dos maiores vencedores, porque sabe quais fluxos automatizar e já tem distribuição.
- Previsão dele: formulários de múltipla escolha podem desaparecer (o software mapeia linguagem natural direto para o valor).
- Por ora o Jev é "mais um banco de dados do que uma biblioteca padrão" (chamada remota), mas ele quer que vire biblioteca.
- Analogia com TCP: transformar o não confiável em confiável. A maioria das chamadas de IA no futuro será "nas entranhas" do software, não para consumo humano; "se você não mirar nas entranhas, demora a chegar lá".

**3. Como usar bem**
- Pense no Jev como um "portão lógico com um cerebrinho": linguagem natural entra, estado de máquina sai.
- Automatize primeiro o trabalho fácil e repetitivo, depois o difícil ("automate the easy work before the hard work").
- Decida por ROI: vale o esforço de automatizar se a tarefa se repete muito (virtude da preguiça do programador).
- Não se apaixone por demos e casos raros; busque o que roda em segundo plano sem acordar ninguém de madrugada.
- Caso de dev citado: controle do computador por voz, decidindo a todo instante "isso é comando ou texto a inserir? onde inserir?".
- Ideia de produto: SaaS existente adicionando decisões inteligentes no meio do fluxo, em vez de só um chatbot lateral.

**4. Limites e críticas**
- Diogo admite que não sabe se o Jev está pronto para todas as aplicações prometidas; recusa "prometer demais e entregar de menos".
- Martin levanta dúvida: até onde isso vai em coisas que exigem garantias fortes (consistência de estado, durabilidade, controle de tráfego aéreo). Resposta: comece pelo fácil.
- Agentes de código provavelmente não conhecem o Jev (não está na distribuição de treino deles), então podem usá-lo mal.
- Agentes de código são "incrivelmente ruins em arquitetura"; arquitetura continua sendo parte humana.

**5. Citações**
- "A IA é inacreditavelmente inteligente e ainda assim é inútil para todo o resto. É trágico."
- "A OpenAI tenta automatizar atendimento ao cliente desde 2020. Não deu."
- "Imagine se toda tecnologia simplesmente fizesse o que você quer dizer. Isso não é ficção científica."

---

## #G07 IBM Technology: "What is Jev? The AI model that doesn't generate text" (YGgNBcIgI4s)

**1. Tese central**
Muitas decisões dentro de software são "Sistema 1" (julgamento rápido), não raciocínio longo. O Jev entrega probabilidades calibradas que o código usa com limiares; o LLM fica para o trabalho lento (redigir resposta). Os dois trabalham juntos, não um substitui o outro.

**2. Fatos e números novos**
- Explicação do porquê LLM não serve para confiança: perguntar ao LLM "quão certo você está?" devolve um número que não corresponde às probabilidades internas reais.
- RLHF tem efeito colateral: humanos preferem respostas confiantes, então o modelo aprende a soar seguro mesmo errado. RLVR premia só acerto final, não saber o quanto está certo.
- Calibração explicada com gráfico: diagonal; "80% de probabilidade deve acertar cerca de 80% das vezes".
- Entrada só texto "até hoje"; ruim em matemática e até em contar; vulnerável a instruções escondidas nos dados (prompt injection).
- Jevons: em 1865 notou que máquinas a vapor mais eficientes fizeram a Grã-Bretanha usar MAIS carvão.

**3. Como usar bem**
- Exemplo de request único com 3 perguntas sobre um e-mail "fui cobrado duas vezes, corrijam":
  - no/booleano: "é pedido de reembolso?" → 0,9
  - choice: "qual time?" (cobrança, suporte técnico, vendas) → cobrança 0,85
  - score: "urgência" (baixa a crítica) → alta/crítica
  - state pode incluir o e-mail E as cobranças recentes do cliente.
- Limiares de 3 faixas: acima de 0,9 vai direto para a fila de reembolso; entre 0,1 e 0,9 chama humano; abaixo de 0,1 ignora.
- Regra: quanto mais caro o erro, mais alto o limiar. Como a probabilidade é calibrada, o limiar diz aproximadamente com que frequência o caminho automático vai errar.
- Fluxo híbrido: Jev classifica entrada → LLM redige resposta → Jev classifica a resposta do cliente que volta.
- Guardrail em volta de chatbot: checar mensagens que entram e saem (tentativa de jailbreak).
- Lugares novos por ser barato: "cada linha de um banco de dados, cada linha de um arquivo de log".

**4. Limites e críticas**
- Pode escolher a opção errada; a probabilidade só diz quão provável é o erro.
- Não descarte LLMs.
- A TypeSafe publicou pouco sobre a arquitetura; o apresentador se limita ao que foi dito.

**5. Citações**
- "Muitas decisões dentro do software não são de fato Sistema 2; são só julgamentos rápidos."
- "Quanto mais um erro custar, mais alto você coloca o limiar."
- "Quando um julgamento é super rápido e super barato, ele pode ir para lugares onde um LLM seria lento ou caro demais hoje."

---

## #G08 Caleb Writes Code: "Jev explained in 7min" (vj7hysh0mOI)

**1. Tese central**
A pilha de IA foi moldada pela camada de aplicação (chat, depois agentes de código), e automação de fluxo ficou para trás. O Jev não faz nada que um LLM não consiga funcionalmente; a novidade é a latência e o custo, que tornam viáveis automação, jogos e triagem em massa. O mais importante é o crescimento "horizontal" de casos de uso, não a novidade técnica.

**2. Fatos e números novos**
- TypeSafe descreve um "cisma" na linha ortodoxa: otimizar para preferência humana e depois para recompensa verificável não se transfere para decisões rápidas sob incerteza (tese da empresa).
- Comparação de fronteira de Pareto: o Jev compete perto de modelos "Flash/Nano" (GPT 5.6 Luna, DeepSeek v4 Flash, Sonnet 5), mas só em tarefas de fluxo específicas.
- Exemplo: ordenar uma lista longa de plantas em "um ou dois segundos" contra um modelo autorregressivo (Claude Opus 5).
- Alguém no Reddit já fez um modelo parecido com BERT bidirecional, 421 milhões de parâmetros, código aberto, roda em hardware de consumidor.
- Vídeo tem patrocínio do Junie (JetBrains), sem relação com o Jev.

**3. Como usar bem**
- Encare as primitivas como portas lógicas e registradores: o valor vem das abstrações que você monta em cima (combinações de choice/score/no).
- O que mais aparece nos demos virais é velocidade, não profundidade: ordenar e-mails, melhorar RAG, jogar, rotear modelo.

**4. Limites e críticas**
- Classificadores estreitos especializados existiam antes da IA generativa; o mérito é recolocar no mapa modelos otimizados para a restrição certa.
- Pessoas acostumadas com LLM "travam" porque as regras de uso são outras (entrada estruturada, saída distribuição).
- TypeSafe não revelou como o RLCD funciona.

**5. Citações**
- "Funcionalmente, os LLMs atuais fazem tudo o que o Jev oferece; o que não fazem é responder em 70 a 500 ms."
- "Parece que voltamos às portas lógicas e registradores, e agora precisamos construir as abstrações em cima."

---

## #G09 Two Minute Papers: "Yes, Jev is insane, but there's a catch" (qBBRRsH0rQc)

**1. Tese central**
É útil e impressionante, mas a ideia de classificador tem uns 90 anos; o novo é a combinação de 3 ingredientes. Também está inflado por hype e marketing viral. "É novo? Em parte."

**2. Fatos e números novos**
- Os 3 ingredientes (segundo a descrição de alto nível do site, sem paper): arquitetura feita para decidir em vez de gerar tokens; avaliar todas as respostas de uma vez (amostragem paralela); RLCD.
- Já existem papers abertos "surpreendentemente próximos em espírito" e a comunidade já está soltando implementações open source.

**3. Como usar bem**
- Dentro de um agente pesado (tipo Fable), delegar ao Jev as microdecisões: "qual arquivo abrir?", "qual falha importa?", "tentar de novo ou seguir?". Segundo ele, em alguns casos acelera o sistema e corta uso de tokens.
- Usar a confiança como gatilho de fallback: confiança baixa sobe para o modelo maior e mais inteligente.
- Jogos em tempo real: o state é o mundo do jogo e as opções são os movimentos.

**4. Limites e o "catch"**
- Sem paper, só descrição no site.
- Ideia não é nova; hype amplificado.
- Calibração não é acerto: "80% confiante deve acertar umas 80 de 100, não sempre".

**5. Citações**
- "Por que se empolgar com uma IA que nem escreve texto?"
- "É incrível? Sim. Está inflado por hype e marketing viral? Sim. É novo? Em parte."

---

## #G10 Krish Naik: "Will Jev replace LLMs?" (2vYV4K1RQ1w)

**1. Tese central**
Não substitui, complementa. O Jev tira do LLM as decisões de roteamento e verificação que hoje consomem tokens de raciocínio. Ele propõe uma arquitetura padrão para apps agênticos: Jev na entrada, LLM no meio, Jev na saída.

**2. Fatos e números novos**
- Comparação mostrada da página da TypeSafe: tarefa completada em 8,5 s com LLM contra 0,114 s com o Jev; custo 0,013 contra 0,00081 (autodeclarado pela TypeSafe).
- Krish diz que já fazia isso em projetos: classificador antes do LLM.
- Afirma que a página mostra menos alucinação (porque só decide sim/não); é leitura dele do gráfico da empresa.

**3. Como usar bem**
- Arquitetura em 3 camadas:
  1. Usuário → Jev (classificar, rotear, pontuar, decidir: qual ferramenta, RAG ou agente).
  2. LLM (raciocinar, gerar, explicar).
  3. Jev de novo (julgar, verificar, pontuar, porta lógica sim/não) → aceitar ou regenerar.
- Exemplo chatbot de empresa de cursos: "tenho dúvidas sobre um curso que quero comprar" → suporte 0,3 / financeiro 0,1 / vendas 0,6 → manda para vendas (LLM, humano ou código próprio).
- Agente com 5 ferramentas (SQL, busca web, Python, calculadora, enviar e-mail): "receita dos últimos 6 meses" → SQL 0,96 / Python 0,02 / web 0,01 / calculadora 0,005 → chama SQL direto, sem o loop ReAct.
- Multiagente: "por que o gasto de GPU na AWS subiu 30%?" → roteia para agente financeiro (vs código, pesquisa).
- Guardrail de saída: antes de entregar resposta do LLM, classificar seguro / não seguro / regenerar.

**4. Limites e críticas**
- Vídeo conceitual, sem demo prática; promete série de tutoriais.
- A redução de alucinação é argumento lógico dele, não medição.

**5. Citações**
- "Se você acha que o Jev vai substituir o LLM, a resposta é um claro não."
- "O futuro é de quem souber otimizar tokens."

---

## #G11 Syntax (CJ): "Jev explained: demos and use cases" (QbYBRjOaGOo)

**1. Tese central**
O Jev é o "primeiro da fila" num fluxo de agente: uma chamada rápida classifica a mensagem e seu código determinístico age. Substitui prompts gigantes cheios de regras e saídas estruturadas frágeis. Ele mostra até um chatbot sem LLM nenhum, só Jev + ferramentas MCP.

**2. Fatos e números novos**
- SDK: instala o pacote da TypeSafe AI, chama "system one", importa `choice`, `null` (no) e `score`; volta objeto fortemente tipado. Há um "Jev inspector" que mostra o fluxo das perguntas.
- Docs têm "patterns" e "cookbooks"; o demo de assistente de casa inteligente está nos docs como ponto de partida.
- Acesso: lista de espera (ele entrou em um dia) ou via Vercel AI Gateway (talvez um pouco mais caro, usa seu plano existente).
- Casos de terceiros mostrados:
  - Browser Use: achar voo em 7 s.
  - 1.000+ papers de IA classificados por US$ 0,08, 256 ms por classificação.
  - Hiring Cafe (criador "JMED"): currículo serve para a vaga? 10x mais barato que LLMs pequenos, com tabela de acurácia.
  - Inbox pessoal do Vogle: prioridade, spam, "devo responder?".
  - Análise de texto em tempo real enquanto se digita: tom, convicção, urgência, "parece escrito por IA" (com regras determinísticas suas).
  - Extensão do X que esconde rage bait, cripto e política.
  - Checagem de fatos em debate ao vivo, frase a frase ("medidor de BS").
  - Tetris e simulador de direção autônoma (acelerar, parar, quanto virar).
  - Code review com matriz de risco por arquivo modificado.
  - Junior, bot do Slack da Sentry: roteador de modelo trocado por 2 perguntas ao Jev: "quanto raciocínio exige?" e "qual perfil?" (cada perfil = um modelo).
- Demo dele: chatbot sem LLM para clima, Wikipedia, receitas, to-do, conversão de unidades e Home Assistant. Ligar/desligar luz, brilho 100%, mudar para verde: 300 ms do pedido à ação.
- Afirma que o Jev consegue EXTRAIR trecho do state (ex.: a cidade "Denver", com probabilidades por candidato) e APONTAR a linha do state que responde à pergunta (citar a frase da Wikipedia com a altura do Monte Rainier). Também escolhe ferramenta e valor do argumento numa única resposta de até ~200 ms. (Atenção: o Sam Witteveen, #G15, diz o contrário: que o Jev só escolhe a ferramenta e não extrai argumentos. Provavelmente o recurso de "apontar/extrair do state" existe como tipo específico nos docs; conferir.)

**3. Como usar bem**
- Pegue o prompt monolítico ("qual a intenção? é seguro? precisa de humano? qual ferramenta? suportamos isso?") e quebre em perguntas Jev; o código ramifica.
- Roteamento de atendimento: status de pedido → chama ferramenta direto, sem LLM; dúvida de produto → LLM gera resposta; cliente irritado ou confuso → humano; jailbreak → bloqueia.
- Pipeline de podcast (Syntax/Sentry): transcrição (Deepgram) → LLM escreve notas, tópicos, capítulos → Jev verifica cada afirmação contra a transcrição (anti-alucinação). Também substituir a lista de correções de grafia ("Sentry", "Syntax") que hoje mora no prompt.
- Chatbot sem LLM em 3 passos: (1) "o usuário fez pedido, confirmou ou cancelou?"; (2) "qual ferramenta atende a última mensagem?" entre as ferramentas MCP existentes, sem modificar; (3) extrair parâmetros (cidade, quando, unidade) → chamada determinística. Histórico da conversa vai no state para follow-ups ("e a máxima em Celsius?" → chama conversor, não calcula).
- Respostas factuais "aterradas": toda resposta vem de ferramenta, nada inventado.

**4. Limites e críticas**
- Ele próprio diz que o chatbot "não é tão impressionante", porque LLM já fazia; o ganho é velocidade e determinismo.
- Saída estruturada de LLM exige try/catch (corta, inventa propriedade); o argumento é que o Jev sempre respeita o schema.

**5. Citações**
- "Pense no Jev como o primeiro na linha de frente do seu fluxo de agente."
- "Pedido de status? Chama a ferramenta na hora. Nenhum LLM necessário."
- "Hoje o LLM despeja um monte de texto e você não faz ideia de onde veio."

---

## #G12 Greg Isenberg com Ryan Vogle (Open Code): "Jev is here. How to use it" (4mTLpuQpB80)

**1. Tese central**
O Jev é um "guarda de trânsito" de IA: onde há uma decisão rápida sobre um dado, coloque o Jev. A oportunidade de negócio é achar empresas com uma fila cara de informação entrando e pôr o Jev na frente dela. É tão barato que o limite passa a ser a criatividade.

**2. Fatos e números novos**
- Ryan: 1.700 e-mails classificados (categoria, prioridade em 5 níveis, spam score, "% merece resposta") com 4,2 M tokens de entrada e 500 mil de saída: US$ 0,18 no total.
- Crédito inicial de US$ 5 na conta da equipe do Open Code durou 2 dias de uso pesado; "põe US$ 10 e dura uns 3 meses" (estimativa dele).
- ~200 ms por query "não importa a estrutura de entrada e saída" (relato dele).
- Bitcoin: robô de compra/segura/vende a cada minuto foi mal; o GPT-6 Astra se saiu um pouco melhor por cruzar notícias. Não use em carteira de ações ou cripto.
- Hack: gerar texto letra a letra (A a Z como opções, uma decisão por letra) funciona, mas mal; prova que não é modelo de conversa.
- Clipes: transcrição palavra a palavra de um vídeo → Jev pontua 17 momentos em ~3 s (1,1 M tokens); feito em 10 minutos.
- Browser Use: voo Zurique → Londres em 7,1 s.
- Acesso: lista de espera; acesso imediato pelo Vercel AI Gateway.

**3. Como usar bem**
- Mental model: não se "pergunta" ao Jev; passa-se um input + schema de saída. Opções do schema são o que você define; ele não inventa categoria.
- Padrão de e-mail: input = objeto completo do e-mail (assunto, corpo, remetente) sem tratamento; saídas = categoria (compras, trabalho, marketing, finanças, segurança...), prioridade, spam (no), "merece resposta" (no).
- Qualificação de lead da agência de design da namorada do Ryan: formulário de contato → "é bom lead?" 0 a 1; 98% responde já; vago exige mais esforço.
- Varredura de histórico: rodar em todos os e-mails antigos para achar leads perdidos e clientes de alto valor para reativar.
- Faixas de ação (Greg): confiança alta + lead grande (ex.: CMO da Coca-Cola) → humano agora; média/local → automação ou LLM rascunha; baixa → ignora.
- Dica de setup: dê ao seu agente de IA o link dos docs da TypeSafe e pergunte "como começo a experimentar?"; e peça "quais fluxos do meu dia a dia se beneficiariam de um decisor como o Jev?".
- Ideias de negócio: orçamento instantâneo em formulários ("cotação instantânea" que hoje vira "respondemos até o fim do dia"); marketplace de serviços locais que casa pedido ("lavar a calçada") com o prestador mais adequado; ferramenta de cortes para criadores; triagem de suporte por produto.

**4. Limites e críticas**
- Papel "fortemente consultivo"; não para 100% das interações.
- Não serve para previsão de mercado nem decisões que exigem muita inteligência e contexto externo.
- Sem raciocínio visível, algumas pessoas não confiam (ou ele raciocina rápido no servidor, "não sabemos").

**5. Citações**
- "Ache um negócio com uma fila cara de informação entrando e coloque o Jev na frente dessa fila." (Greg)
- "Se você está olhando um dado e pensando 'preciso decidir algo sobre isso', pense em colocar o Jev nessa camada."
- "É perigosamente viciante."

---

## #G13 Ray Amjad: "How to use Jev + Claude Code" (ScvXFi4MUSc)

**1. Tese central**
Combine Sistema 1 (Jev) com Sistema 2 (Claude Code, Codex, Fable, Astra): o Jev dá "reflexos" baratos ao agente (roteamento de skill, verificação, linters qualitativos, code review de mil ângulos) e o modelo pesado só olha o que passou no filtro. O Sistema 2 revisa decisões e reescreve os critérios do Sistema 1, num ciclo de treino.

**2. Fatos e números novos**
- Setup: lista de espera → console.typesafe.ai → Playground; há uma skill oficial da TypeSafe para agentes (link na descrição); chave de API no console.
- Playground: primitiva bool/no, score, choice; campo de critério ("matches the following") muda o resultado: invoice falsa foi de 85% para 94% "fraude" ao colar sinais de fraude. Rodadas repetidas variam 2 a 3%. Respostas em ~100 ms.
- Limites de schema: choice aceita até 255 opções; score aceita até 11 níveis de rubrica (0 a 10).
- Cookbook oficial: agente Hermes com 182 skills; agente sozinho (Haiku 4.5) carrega a skill errada 17% das vezes; com sugestão do Jev, 7,3% (autodeclarado pela TypeSafe). Ray estima tirar ~10.000 tokens do contexto escondendo as skills atrás do Jev.
- Browser Use + Jev: voo em ~7 s por ~0,4 centavo de dólar; código aberto.
- Time que fez suíte adversarial: dezenas de navegadores em paralelo tentando quebrar cada release "por centavos". Ray estima US$ 5 a 10/dia para milhares de sessões; o gargalo vira computação (sandbox), não tokens.
- Comentários de código: 150 comentários em 9,3 s por ~1 centavo; base inteira estimada em US$ 0,57, ~1.700 comentários a reescrever.
- Code smells em toda a base: 28 M tokens, US$ 1,19.
- Agente Opus 5 dele estimou que um code review baseado em Jev corta em 10x o que o modelo lê (não substitui o review nativo do Claude Code).
- Sentry: engenheiro relatou pipeline de segurança mais de 5x mais barato e rápido que LLMs pequenos (inclusive GPT-OSS 120B), com acurácia alta (relato de terceiro).
- Minecraft: GPT-5.6 Astra planeja, Jev executa em tempo real (via mod controlador); chegou a picareta de diamante e ao Nether em ~20 a 30 min.
- Vídeo tem bastante autopromoção (coorte "Agent to Engineer", AgentStack).

**3. Como usar bem**
- Escolha da primitiva: é sim/não → bool; dá para ordenar num espectro → score; senão → choice.
- Rubrica de score para lead: 0 estudante/hobbyista sem orçamento; 1 time pequeno; 2 empresa com problema nomeado e prazo; 3 enterprise. Lead enterprise deu 2,91. Ações: acima de 2,5 o fundador responde no mesmo dia; 1,5 a 2,5 vendedor responde na semana; 0,5 a 1,5 resposta automática.
- Rubrica de log para plantão: 0 rotina, 3 queda; "pool de conexões esgotado" deu 2,99; acima de 2,5 chama o engenheiro na hora. Monitoramento quase em tempo real.
- Várias perguntas no mesmo request: diff de agente de código → "resolve a tarefa?", "enfraqueceu algum teste?", "quão forte é a verificação?" (rubrica), "superfície de risco".
- Estrutura de input para agente em tempo real (Minecraft): objetivo intermediário + estado atual (vida, fome, hora, progresso) + histórico recente + lista de tarefas disponíveis (choice).
- Ciclo Sistema 2 treina Sistema 1: registre decisões e resultados → modelo pesado analisa periodicamente → reescreve critérios, exemplos e limiares → Jev continua.
- Roteador de skills no Claude Code: Jev lê o prompt e o contexto e escolhe a skill relevante, em vez de carregar todas as descrições.
- Verificação de feature: depois que Opus/Fable implementa, um agente de navegador com Jev testa centenas de fluxos de usuário e devolve "isto quebrou".
- Prompt usado no Claude Code (com a skill e a chave): "Meu objetivo é melhorar os comentários de toda a base. Use o Jev para identificar todos com critérios que você achar úteis. Confirme os critérios comigo antes, faça uma lista curta dos que valem melhorar e distribua para agentes Haiku reescreverem. Faça numa amostra pequena primeiro e me diga quanto custa a base toda."
- Linters qualitativos: "o nome da função descreve tudo o que ela faz, incluindo efeitos colaterais?"; "que tipo de valor está sendo logado?" (segredo ou valor financeiro → erro; dado pessoal → aviso). Rodar em todo PR.
- Code review em funil: checklist de 50 a 500 itens por PR (invariantes, smells, rubricas) → triagem ampla (segurança, compatibilidade) → perguntas extras por categoria → só os mais graves vão para agentes especializados (ele sugere GLM 5.3 para segurança porque Claude e GPT recusam).
- Combine com análise estática: o próprio Claude separou os smells que a análise estática pega e os que vão para o Jev.

**4. Limites e críticas**
- Robô de trading: "não acho que seja lucrativo"; não opere com isso.
- Alguns code smells não são detectáveis pela forma como o Jev funciona.
- Agentes atuais não conhecem o Jev; use a skill oficial.

**5. Citações**
- "Pense nele como um switch statement muito inteligente."
- "Seu custo limitante deixa de ser tokens e passa a ser computação."
- "Imagine uma checagem instintiva de qualquer PR por 100 ou 1.000 ângulos diferentes."

---

## #G14 Mark Kashef: "Jev fully explained: 10 practical ways to use it" (zZNm4zP_lEE)

**1. Tese central**
Você define o "espaço de solução" (as respostas possíveis) e o Jev sempre respeita, com nível de confiança visível; LLMs dão respostas levemente diferentes a cada rodada e às vezes inventam categoria. Ideal para checar trabalho de LLM em escala e para decisões repetidas com cenários predefinidos.

**2. Fatos e números novos**
- Generalização: diferente dos classificadores antigos (treino com centenas de milhares de imagens de gato/cachorro), o Jev classifica só com pergunta + opções.
- Vem com uma skill pronta para copiar; os docs podem ser dados a qualquer LLM para ele aprender a usar a API.
- Custo: request de 10 mil tokens ≈ US$ 0,00042; 1.000 requests ≈ US$ 0,42; 10 mil ≈ US$ 4,20; 100 mil ≈ US$ 42.
- Demo pública dele com US$ 7 de crédito: "de que cor é o céu?" sem espaço de solução devolve "informação insuficiente"; "humanos respiram oxigênio?" (sim/não) = 97% sim.
- LLM, segundo ele, inventa uma categoria fora das opções "uma vez a cada cem ou mil requests".
- Lembra o escândalo do roteador do GPT-5 mandando pedidos bons para modelos fracos; o Jev permite seu próprio roteador.

**3. Como usar bem**
- 3 formatos de pergunta: "X atende meus requisitos?" (rubrica 1 a 5); "qual opção escolho, A, B ou C?"; "o que deve acontecer agora, decisão A, B, C ou D?".
- Substituir LLM-como-juiz: juízes LLM empilhados compõem o mesmo erro e custam tokens; o Jev checa se a saída cabe nos critérios. Ex.: contrato está "em revisão", "pronto para QA final" ou "pronto para enviar ao cliente"?
- Agulha no palheiro em documentos: hotel com "cancelamento grátis até 24 h" → atende "devolve dinheiro"? Não: reembolso em crédito do hotel válido por 12 meses.
- Os 10 usos: (1) checagem de fatos (evidência sustenta a afirmação "café aumenta a vida" ou pede reescrita?) em milhares de papers; (2) roteamento de transcrição de suporte para 1 de 3 departamentos; (3) revisão de contrato jurídico com humano no loop se confiança < 90 a 95%; (4) thread de 100 e-mails: "o lançamento mudou para quinta, sexta ou sábado?"; (5) roteador de modelo (Codex, Claude, open source); (6) substituir passos de raciocínio/loop de verificação de agente por uma chamada Jev; (7) roteamento para subagentes; (8) uso de navegador ("há botão de downloads na tela? sim/não"); (9) saúde: clínico recebe lista curta de conversas/pacientes que exigem atenção; (10) finanças: alertas em "ignorar", "revisar" ou "lista de observação".
- Como começar: ache uma decisão que você toma com frequência e que tenha cenários/categorias predefinidos. Se precisa de explicação ou geração, use LLM.

**4. Limites e críticas**
- Arquitetura não revelada; "parece muito um classificador", tecnologia com mais de 10 anos.
- Sem espaço de solução definido, a resposta é ruim ("informação insuficiente").
- Ambos os modelos são imperfeitos; a vantagem é transparência da confiança.

**5. Citações**
- "Você cria o espaço de respostas, e ele não só sempre respeita como mostra o nível de confiança."
- "Se o juiz número um alucina e você adiciona outro juiz, você começa a compor o mesmo erro."
- "Procure uma decisão que você toma com frequência e que já tenha cenários possíveis definidos."

---

## #G15 Sam Witteveen: "Jev: the ultimate classification model?" (X117w2Rark8)

**1. Tese central**
Enquanto os laboratórios correm atrás de raciocínio longo, a TypeSafe foi no sentido oposto: um modelo com que não se conversa. Use como um "if inteligente" com perguntas pequenas de instinto, combinadas em código. Pode ser o fim de fazer fine-tuning de BERT para classificação, se entregar o que promete.

**2. Fatos e números novos**
- Diogo foi um dos principais autores do paper InstructGPT (origem do ChatGPT). Time ficou 2 anos em modo stealth.
- Disponível no OpenRouter com endpoint compatível com a API da OpenAI; preço "4,20 centavos por milhão de entrada, zero de saída".
- Testes dele:
  - Identificação de idioma (5 classes) correta, inclusive tailandês em escrita tailandesa e romanizada.
  - Sentimento como score 0 a 2: positivo 2/2, negativo 0; texto misto varia entre rodadas e a confiança cai. Custo ~0,0014 centavo por chamada.
  - "Esse texto é uma pergunta?" funciona mesmo sem ponto de interrogação. "Can you help?" dá baixa certeza; "Can you help find my cat?" 95%; "feed my cat" cai um pouco.
  - Entradas curtas (duas palavras) derrubam a confiança; quanto mais longo o input, mais confiante.
  - Roteamento: "fui cobrado duas vezes" → cobrança; caso ambíguo → classe "unclear" que ele mesmo incluiu, com tendência a técnico. "Tempo sensível": 7% com "please refund", 60 a 70% com "right now".
  - Detecção de prompt injection, sarcasmo (razoável), PII, spam, segurança de código: bons resultados.
  - Cadeia de 20 tarefas em sequência: pouco mais de 1/20 de centavo.
  - Doom a 10 queries por segundo custa cerca de US$ 7/hora.
- Especulação dele: provavelmente é um transformer que usa só a fase de prefill e uma cabeça de classificação/regressão; isso explicaria saída grátis.
- "Não alucina" (alegação da TypeSafe, autodeclarado) significa na prática: não quebra o schema, sem JSON quebrado, sem nome de ferramenta inventado. Ainda pode escolher a opção errada.

**3. Como usar bem**
- Não faça uma pergunta grande e vaga ("avalie este pitch"); faça várias pequenas ("qual a viabilidade?", "que tipo de mercado?") e combine em código. Quando algo muda, você altera um número no código, não um prompt.
- Inclua uma opção "unclear/não está claro" nas choices para capturar ambiguidade.
- Dê contexto suficiente: textos muito curtos geram baixa confiança.
- Encadeie muitas classificações (ou rode em paralelo) para montar respostas complexas a preço irrisório.
- Se você usa BERT ajustado para classificação, teste o Jev no seu caso.

**4. Limites e críticas**
- Seleção de ferramenta: segundo ele, o Jev diz QUAL ferramenta, mas não extrai os argumentos; modelos de function calling ainda são necessários para isso (contradiz o demo do Syntax; conferir nos docs).
- Estocástico: resultados variam um pouco a cada chamada.
- Sem paper nem diagrama de arquitetura; não se sabe se é um LLM pequeno treinado diferente ou arquitetura nova.
- Pede relatos de onde NÃO funcionou; espera clones open source em um mês.

**5. Citações**
- "Chat é a interface errada para software. Software não quer um parágrafo; quer um valor que possa usar na hora."
- "Muitas vezes o número que você recebe no JSON é só texto gerado: é o modelo escrevendo o caractere 0,9."
- "Quando algo muda, você só troca um número no código; não precisa mexer em prompt."

---

## Ideias de uso acumuladas (consolidado, sem repetição)

### Marketing e conteúdo
- Cortes para Reels/Shorts: transcrição palavra a palavra de live ou aula → Jev pontua momentos fortes em segundos (#G12).
- Checagem de afirmações de material gerado por LLM (notas de episódio, resumos, copy) contra a transcrição ou fonte (#G11, #G14).
- Correção de grafia de nomes próprios e marcas na transcrição sem prompt gigante (#G11).
- Análise de texto em tempo real enquanto se escreve: tom, convicção, urgência, "parece escrito por IA" com regras próprias (#G11). Útil para revisar copy antes de disparar.
- Filtro de feed/comentários (rage bait, cripto, política, spam) e moderação em tempo real (#G11, #G13).
- Fact-check de alegações contra evidências em escala ("a evidência sustenta?" sim ou "reescrever") (#G14).
- Detectar idioma e sentimento de comentários e respostas (#G15).

### Vendas e leads
- Qualificação de lead de formulário: "é bom lead?" (no) ou rubrica 0 a 3 (estudante, time pequeno, empresa com problema e prazo, enterprise) com ação por faixa: fundador no dia, vendedor na semana, resposta automática, ignorar (#G12, #G13).
- Reativação: varrer e-mails e conversas antigas para achar leads perdidos e clientes de alto valor (#G12).
- Intenção de compra no chatbot: suporte/financeiro/vendas com probabilidade e encaminhamento (#G10).
- Cotação/orçamento instantâneo e "match" de pedido com prestador em marketplace (#G12).
- Currículo x vaga (modelo replicável para "perfil x produto") (#G11).
- "Esse contato é provável comprador?" com probabilidade (#G12).

### Atendimento, WhatsApp e e-mail
- Triagem de mensagem em 1 request: é reembolso? qual time? urgência? cliente irritado? (#G07, #G11, #G15).
- Limiares: acima de 0,9 automático, 0,1 a 0,9 humano, abaixo de 0,1 ignora; erro caro = limiar mais alto (#G07).
- Status de pedido ou dúvida factual → chama ferramenta direto, sem LLM; dúvida aberta → LLM responde; irritado → humano; jailbreak → bloqueia (#G11).
- Classificar a resposta que o cliente devolve depois do LLM responder (loop Jev → LLM → Jev) (#G07).
- Inbox: categoria, prioridade 5 níveis, spam, "merece resposta" em milhares de e-mails por centavos (#G11, #G12).
- Thread longa: "a data mudou para quinta, sexta ou sábado?" (#G14).
- "Tempo sensível" detectado por palavras como "agora" (#G15).
- Detecção de PII antes de gravar ou logar mensagem (#G13, #G15).
- Opção "não está claro" nas choices para mandar ao humano (#G15).

### Automação e operações
- Monitorar logs quase em tempo real com rubrica de gravidade e acionar plantão (#G13); classificar cada linha de log ou cada linha de banco (#G07).
- Alertas financeiros: ignorar, revisar, lista de observação (#G14).
- Revisão de contratos e documentos: status (revisão, QA, enviar) e agulha no palheiro (cláusula de cancelamento, reembolso em crédito) com humano se confiança < 90 a 95% (#G14).
- Fraude em nota fiscal com critérios colados no campo de critério (#G13).
- Saúde: lista curta de casos que exigem atenção do clínico (#G14).
- Formulários de múltipla escolha substituídos por texto livre mapeado para valores (#G05).
- Controle por voz: comando ou ditado? (#G05). Casa inteligente em ~300 ms (#G11).

### Agentes e LLMs
- Roteador de modelo: "quanto raciocínio exige?" + "qual perfil?" → modelo (Sentry Junior) (#G11, #G14).
- Roteador de ferramenta/agente/subagente sem loop ReAct (SQL x web x Python...) (#G10, #G14).
- Arquitetura padrão: Jev na entrada (classificar, rotear) → LLM (gerar) → Jev na saída (verificar, aceitar ou regenerar) (#G10).
- Substituir LLM-como-juiz e passos de raciocínio de verificação (#G14).
- Microdecisões dentro de agente pesado: qual arquivo abrir, qual falha importa, tentar de novo ou seguir (#G09).
- Fallback por confiança para modelo maior (#G09).
- Chatbot sem LLM, só Jev + ferramentas MCP existentes, respostas aterradas (#G11).
- Agente de navegador rápido: voo em 7 s, "há botão X na tela?" (#G11, #G12, #G13, #G14).
- Sistema 2 planeja, Sistema 1 executa em tempo real (Minecraft, Doom, Tetris, direção) (#G11, #G13, #G15).
- Ciclo de melhoria: registrar decisões e resultados → modelo pesado reescreve critérios, exemplos e limiares (#G13).

### Claude Code e desenvolvimento
- Roteador de skills: Jev escolhe a skill em vez de carregar todas as descrições (cookbook: erro 17% → 7,3%; ~10 k tokens a menos) (#G13). Aplicável ao nosso `.claude/skills/`.
- Skill oficial da TypeSafe + chave no console; deixar o Claude propor critérios, testar em amostra e estimar custo antes de rodar na base toda (#G13, #G14).
- Verificação de feature por agente de navegador Jev depois que o Claude implementa (#G13).
- Suíte adversarial paralela por PR, US$ 5 a 10/dia (#G13).
- Linters qualitativos (nome descreve efeitos colaterais? log com segredo/financeiro/PII?) (#G13).
- Code smells, comentários inúteis, segurança em toda a base por ~US$ 1 (#G13).
- Code review em funil: checklist de centenas de perguntas por diff → só os graves para o Claude ou agente especializado; corta ~10x a leitura (#G11, #G13).
- Avaliar diff de agente: resolveu a tarefa? enfraqueceu teste? força da verificação? risco (#G13).
- Classificar em massa material de estudo (ex.: papers, transcrições de curso por tema/módulo) por centavos (#G11).

### Ideias de produto e negócio
- "Fila cara de informação + Jev na frente" como tese de startup (#G12).
- SaaS existente ganhando decisões embutidas, não chatbot lateral ("SaaSpocalypse invertido") (#G05).
- Extensões de navegador que filtram conteúdo (X, YouTube) (#G11).
- Medidor de BS em debate ou live (#G11).
- Ferramenta de cortes automáticos para criadores (#G12).

### O que NÃO fazer (consolidado)
- Previsão de mercado, trading, cripto (#G12, #G13).
- Gerar texto, explicar, extrair números/contas (#G07, #G12, #G14).
- Pergunta vaga sem opções definidas ("de que cor é o céu?") (#G14) ou uma pergunta grande em vez de várias pequenas (#G15).
- Entrada muito curta sem contexto (#G15).
- Confiar 100% sem faixa humana em decisões caras (#G07, #G12, #G14).
- Ignorar prompt injection nos dados (#G07).
- Assumir que extrai argumentos de ferramenta sem testar (divergência #G11 x #G15).
