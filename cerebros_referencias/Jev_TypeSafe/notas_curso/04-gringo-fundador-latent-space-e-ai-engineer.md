---
tipo: notas-de-video
atualizado: 2026-10-23
---

# Notas gringo A: #G01 e #G02 (fundador da TypeSafe)

Voltar para [[cerebros_referencias/Jev_TypeSafe/notas_curso/00-mapa-dos-videos]]. Transcrições em `cursos/jev-youtube-gringo/transcricoes/`.

> Legendas automáticas: o nome do fundador aparece como "Diego", "Tiago" e "Yogo"; aqui uso Diogo Almeida. Minutos são aproximados (estimados pela posição no texto).
> Foco: o que vai além do que já sabemos (state + perguntas tipadas, choice/score/no, RLCD, 70 a 500 ms, US$ 0,042/M, Jevons, Kahneman, usos e limites básicos).

---

## #G01 Why I couldn't build Jev at OpenAI (Diogo Almeida)

Canal: Latent Space · 142 min · entrevista longa, gravada na semana do lançamento. O apresentador é o Sean (swyx), amigo do fundador, que revisou o manifesto da TypeSafe.

### 1. Tese central

A IA atual (RLHF e RLVR) foi otimizada para agradar o humano no loop ou para bater benchmark, não para ser consumida por código. Falta uma "classe nova de modelos", que a TypeSafe chama de "system one" ou "large programmable models", onde o consumidor é o programa. O valor econômico está em plugar inteligência confiável, calibrada e barata dentro do software, decompondo tarefas em decisões pequenas e verificáveis. Diogo diz que o lançamento foi quase uma "research preview" e que há mais modelos e "tipos" guardados.

### 2. Fatos e números novos (quem afirma)

- Mais de 1 trilhão de tokens por dia, inclusive de madrugada, sinal de máquinas chamando e não gente testando (fundador, autodeclarado).
- Vídeo de lançamento: 36 milhões de views segundo o apresentador; "já 38" segundo o fundador. O apresentador compara: "Navier Stokes" 74 mi, "Fable 5" 57 mi; diz que, como neolab lançada em 2026, é a número 1.
- Discord com cerca de 100 mil pessoas (apresentador). Os três trending topics do X eram deles, mas no feed pessoal (alguém corrigiu).
- "Acho que temos mais noves de uptime que a Anthropic, no lançamento mais sem precedentes da história" (fundador, autodeclarado).
- Versão atual em produção: **Jev 1.13.0** (fundador). Podem fazer um LTS temporário dela porque muita gente usa.
- Antes do lançamento: "quase nenhuma receita", mais da metade das pessoas que testaram "não entendeu", e quem entendeu perguntava "como passo isso no procurement" (fundador).
- Clientes pós-lançamento pedem tanto rate limit que oferecem até "dar GPUs" para a TypeSafe (fundador, autodeclarado). Grandes empresas: "pelo que vi nos prints, todas" (fundador, sem nomes).
- Termos de uso: cláusula contra benchmarking estava no período de preview e não foi retirada no lançamento; o fundador diz que vão tirar (pediu ao time checar com os advogados).
- Europa: só "3 vezes mais rápido em vez de 100 vezes" porque não há servidores lá ainda (fundador).
- História: foi coautor do InstructGPT/RLHF, GPT-4 e ChatGPT; treinou as primeiras versões do InstructGPT com um algoritmo próprio não publicado porque limpar os dados de PPO era lento; o InstructGPT "pegou 50% do mercado de LLMs da época" logo após o deploy (fundador).
- Origem da ideia: pensou no problema antes do ChatGPT; escreveu um documento e mostrou ao Sam Altman, que disse "isso é muito bom, vai trabalhar nisso". Fez um "hero run" no feriado de Ação de Graças usando GPUs da OpenAI (era a época do golpe/"blip" de novembro de 2023). Achou que levaria uma semana; levou anos.
- Empresa tem "2 ponto alguma coisa" anos. Cofundadores citados: Eric (primeiro a ser chamado) e Sasha (fechou a própria startup para entrar). Financiamento em 2 semanas; o time morou no apartamento dele. Chefe de gabinete: Kay.
- No fundraise do ano anterior "ninguém acreditava" porque se recusavam a mostrar benchmarks (fundador).
- "Poderíamos ter lançado o Jev um ano e meio atrás se quiséssemos ser burros" (fundador).
- Contrata "infinitas" pessoas de dados (chamam de "model capabilities"), plataforma/infra (latência por região), e times para "outras formas de inteligência". Não tem marketer.

### 3. Como funciona por dentro (o que revelou e o que recusou)

Revelou:
- **Dados são o centro**: "somos um laboratório de dados"; dados sintéticos próprios, com formato específico da tarefa RLCD (RLVR tem ambientes, RLHF tem preferência humana, RLCD tem "seu tipo único de dado"). Pessoas com gosto leem, acham a "jaggedness" (irregularidade) do núcleo cognitivo e corrigem "cirurgicamente, em todas as dimensões", no caso geral.
- **Não treina com dados dos usuários**, mesmo que pudesse: dado real tem viés de lei de potência (todos perguntam as mesmas coisas) e faria o modelo "overfitar o presente"; querem acertar casos de uso futuros.
- **"Monstro de Frankenstein de modelos"**: admite combinar modelos ("franken-signing them together") para juntar propriedades; o time pediu para ele não usar o termo. Fazem "coisas absolutamente nojentas" para ficar na fronteira de Pareto de inteligência por dólar.
- **Não pré-treina**: "se você me desse 1 bilhão de dólares, eu não pré-treinaria". Usa núcleos pré-treinados existentes ("super condensações de inteligência") e pós-treina. Vê o pré-treino como fenomenal; o problema está em como "desenterrar" a inteligência.
- **Zero RLVR** no Jev: "zero é a quantidade ótima para o nosso formato".
- **Sem raciocínio em string** (sem cadeia de pensamento); o raciocínio acontece dentro do modelo. Não descarta "formas de raciocínio menos lentas e frágeis".
- **Tese técnica contra RLHF**: o reward model tem assimetria parecida com a das GANs, punindo de forma óbvia a falta de confiança; isso gera mode dropping (colapso de modos), hiperconfiança, alucinação, bajulação e o estilo de "LM Arena" (negrito, emoji, pergunta de follow-up). Calibração é "veneno" para gerar strings longas, por isso modelos de string são ruins para decidir. Usa isso para explicar por que o slide do Yann LeCun ("LLMs estão condenados", erro crescendo com o tamanho da sequência) é "matematicamente óbvio, mas empiricamente errado".
- **Sem identidade no modelo**: não treinam "você é o Jev da TypeSafe" porque isso fratura a inteligência.
- **Sem alinhamento de segurança e sem recusa**: recusa é "um erro de tipo" numa dependência de software. Segurança fica fora da camada tecnológica ("inteligência vai ser mais como um banco de dados do que como um colega").
- **Contexto longo**: "pelo que vejo, o nosso é de longe o melhor em não degradar em contexto longo" (autodeclarado).
- **Determinismo**: não há seed; mesma entrada pode dar saída diferente. Ele prefere robustez (entradas semanticamente iguais dão saídas parecidas). Testam isso pondo UUIDs/nonces aleatórios no prompt e medindo se a resposta muda. Determinismo seria possível, mas custa inteligência por dólar.
- **Modelos não mudam depois de publicados** ("isso seria insano"), mas não prometem suporte longo; novas versões vão sair mais rápido que o mercado está acostumado. Pesquisam um jeito "pró-desenvolvedor" de LTS.
- Avaliação: têm evals internos e plotam custo x inteligência; guardam-nos "com mão de ferro" para não se enganarem.

Recusou ou desconversou:
- Paper sobre RLCD: "ainda não".
- Portar para outro silício (Cerebras, Etched) e foco em velocidade: "sem comentário", "veremos".
- JEPA/LeCun e detalhes internos de ML: "não devia falar muito das entranhas".
- Por que não chamam de "decision models": há "outros tipos nativos de máquina que não são decisões" a caminho.
- Fofoca do golpe na OpenAI: "na próxima".

### 4. Como usar bem

- **As primitivas mapeiam para programação**: choice = switch/match em enum (pode "hidratar" em chamada de função); no = if; score = ordenação ou limiar (maior/menor que). Vão surgir mais tipos, sempre mapeados a primitivas de programação. Score não é int: mapear scores para int/float via Instructor ou Pydantic "te deixa cozido".
- **Nome "no"** vem de Bernoulli (a grafia é um pedaço do nome); quase se chamou "pool party". Tudo no Jev é probabilidade.
- **State, instruções e critérios aceitam JSON estruturado aninhado.** Não transforme em template de string nem em system message: "system messages são variáveis globais nojentas". Pense no Jev como uma "função de IA": que subconjunto do meu estado passo aqui? Cada nível de aninhamento é mais difícil, mas estão otimizando para isso.
- **Decomponha até a menor unidade semântica** e faça muitas perguntas em paralelo, independentemente de o modelo dar conta hoje. Cada decisão vira algo avaliável e verificável. Torne fácil adicionar perguntas.
- **Escrita das perguntas**: muito estruturada e explícita, referências entre crases (backticks) para deixar claro a que se refere; o modelo deve ser literal.
- **Exemplo de recusa/guardrail**: não pergunte "devo recusar?"; faça várias perguntas independentes, uma por situação de recusa. Achou um caso que escapou? Adicione a pergunta, defina o limiar, guarde como caso de teste. "É ML sem o ML."
- **Limiares**: escolha o limiar de cada fator com exemplos reais; use a confiança para escalar para humano (ex.: "sarcasmo vindo de cliente VIP" vai para humano).
- **Truque de custo para estado grande**: coloque IDs em cada mensagem do estado e faça uma pergunta por ID; paga o estado uma vez e pergunta muitas vezes (perguntas paralelas são baratas).
- **Cascata de modelos**: se o Jev está muito confiante, aceite; se ficar no meio, mande para um modelo maior. Proporção sugerida pelo apresentador: 10 a 100 chamadas Jev por chamada de raciocínio; o fundador prefere algo como "metade das chamadas de raciocínio e 10 Jev cada".
- **Latência**: abaixo de 100 ms, cortar pela metade o tempo dá para fazer o dobro de chamadas sequenciais; em jobs de fundo tipo map-reduce, custo importa mais que latência.
- **Multi-hop**: o apresentador testou no dia 1: single hop é estado da arte ("nunca use outra coisa"); multi-hop cai de forma monotônica conforme aumentam os saltos.
- **Integrações citadas**: SDKs próprios; skill do Jev para coding agents; cookbooks (feitos a partir de problemas reais de clientes, "tem alfa ali"); botão "report issue" e Discord para reclamar. Integração com Instructor "talvez exista em algum lugar".
- **Casos citados**: demo de computer use por voz (abrir Arc, buscar no Google, abrir X.com, criar nota) feita pela comunidade; demo do Doom (NPCs controlados, do "Alli"); "linguagem de programação como Jev"; agentes de código abertos estão "jevando".
- **Quatro famílias de uso mapeadas antes do lançamento** (fundador): (1) dark data, pilhas de dados que nunca valeu jogar LLM por custo, "sonho de cientista de dados"; (2) tempo real (e-commerce, assistentes, jogos, computer use); (3) "verificar tudo", checar todas as chamadas de LLM, tipo observabilidade; (4) software inteligente e componível. Dark data e coding agents seriam "os que dão dinheiro" pelo volume.
- **Plataforma**: público é desenvolvedor; waitlist e signups "não importam"; o gargalo real é rate limit, porque um "for loop" de um power user vale mais que todo mundo testando no chat.

### 5. Limites, críticas e o que NÃO fazer

- Não é chatbot: muita gente entrou, digitou consultas e "não entendeu".
- Sem seed/determinismo; sem promessa de suporte longo por versão; modelos vão mudar rápido (risco de dependência quebrar).
- Calibração não é perfeita: "eu não disse isso". O apresentador critica que a única alavanca é reescrever/decompor a pergunta ou mexer no limiar; não há fine-tuning hoje (o fundador "consegue imaginar", mas teme virar "foot gun", já que OpenAI, Anthropic e Gemini lançaram e recuaram).
- Multi-hop degrada; tarefas system 2 não são o forte (o certo nelas seria confiança baixa).
- Não use para trading automatizado: "deixem com os profissionais".
- Não tente "jevar tudo": o que é system one é questão empírica.
- Não use templates/system message gigante; não confie em um prompt só para várias regras (context rot).
- Apresentador alerta para o risco de quantização silenciosa por falta de GPU; fundador responde que não mudam modelo publicado.
- Sem vision/multimodal hoje; sem raciocínio; sem servidores na Europa.
- Postura sem recusa e sem alinhamento de segurança: o fundador diz que não é problema da API saber o uso final; para quem aplica, o guardrail é responsabilidade sua (riscos de uso indevido, como o apresentador levanta com uso militar).
- Sem paper, sem benchmark público por princípio ("benchmarks públicos são extremamente gameáveis"); confiança vem de testar no seu próprio fluxo. Ele é "medianamente" a favor de benchmarks privados.
- GPU é gargalo de longo prazo: rate limits apertados.

### 6. Futuro, roadmap, concorrência e mercado

- "Temos coisas no tanque"; follow-up launches "antes do que você pensa". Vários tamanhos de modelo Jev ("absolutamente"); escolha dinâmica de tamanho por parte da stack; até fine-tuning automático (sci-fi, "não é promessa").
- Novos "tipos" nativos de máquina além de decisões; por isso "system one" e não "decision models". Mais primitivas mapeadas a programação.
- Tudo deve caber nos três eixos do manifesto ("plano mestre secreto" estilo Elon/Tesla: "a forma da IA nativa de máquina e componível").
- Vision "está nas cartas", como tudo; debate interno entre dar o que o dev pede e o que ele precisa. Contexto maior é exemplo do que outros deram "por pedir".
- Determinismo e LTS possíveis se a demanda provar valor.
- Pode haver modelo de "inteligência por segundo" (latência extrema), mas "não deve ser o nicho do Jev".
- Visão "AWS da inteligência" com várias camadas: Jev seria o "TCP" (LLMs seriam o "UDP"). Quer substituir até regex no futuro.
- Mercado: "SaaS apocalypse ao contrário": SaaS vai ser turbinado. Meta citada no manifesto: crescimento de PTF (produtividade total dos fatores) de 3% em 5 anos. Hoje todos os modelos estão "empatados em zero" do trabalho economicamente valioso (menos de 1%).
- Coding agents: Claude Code e Codex são feitos para "um mundo de um modelo só"; agentes abertos podem usar Jev para criar uma função matadora que os fechados não copiam fácil. Ele escreveu um documento interno de padrões de design para coding agents e quer publicar.
- Pesquisa que ele "doaria" a outros: (a) jogos inteligentes (NPCs com máquinas de estado, tipo Stardew Valley; Jev fora do game loop por custo); (b) coding agents "livres da tirania do KV cache" (artigo "KV cache rules everything around me"): estado rotulado, árvore de subtarefas pesquisável, subagentes lendo estado uns dos outros, Jev coordenando locks, memória barata em vez de "aprendizado contínuo". O apresentador cita "Prime Agent" e o trabalho de RLMs (recursive language models).
- Crítica ao mercado: "a maioria das neolabs é lixo"; quem quer só pesquisar deve ficar nos grandes labs. Discorda do movimento "pausar a fronteira" assinado pelos grandes labs: parte da premissa de que todos precisam de mais RLVR.
- Concorrentes/clones: gente diz "fiz um decision model há um ano"; o fundador diz que não liga para benchmark mesmo ganhando ou perdendo, e que "por enquanto somos obviamente os melhores" (autodeclarado). Se a TypeSafe sumisse, o resto levaria "um ou dois anos" para alcançar (autodeclarado).
- Quer créditos para projetos da comunidade quando a infra permitir; fala em open source e caridade "um dia".

### 7. Citações marcantes

1. "Como a IA pode resolver problemas do milênio em matemática e ainda não automatizar o trabalho mais básico? Temos um motor de automação turbinado que não tem as tomadas certas." (~min 33)
2. "Recusa é obviamente um erro de tipo. Você quer que o software quebre de forma estocástica porque um usuário mandou uma mensagem estranha?" (~min 13)
3. "System messages são variáveis globais nojentas: você joga todas as instruções ali e torce para todas serem cumpridas, em vez de fazer as perguntas em paralelo." (~min 64)
4. "Você conserta o bug adicionando aquela pergunta, o limiar, guarda como caso de teste, e está resolvido para sempre. É ML sem o ML." (~min 69)
5. "Se você me desse um bilhão de dólares, eu não pré-treinaria. Frankensteinar não é o mais elegante, mas resolve problema." (~min 111)

---

## #G02 Jev CEO: I made ChatGPT, now I'm building what's next

Canal: AI Engineer · 18 min · palestra do fundador. **Atenção: é anterior ao lançamento** ("ainda somos meio stealth", "vamos lançar em breve", "estou tentando começar um Twitter"). O nome Jev não aparece; ele fala de TypeSafe e do que vem depois do RLHF.

### 1. Tese central

Existem dois "cultos": a IA vai insanamente bem (benchmarks batidos, autonomia crescendo exponencialmente) e a IA vai insanamente mal (bolha, financiamento circular, tudo é chat). A explicação mais simples: as tarefas em que a IA brilha têm como objetivo agradar o humano no loop (assistência); as que ela não faz pedem remover o humano (automação). Toda a IA herdou o RLHF, otimizado para preferência humana, então é ótima em assistência e ruim em automação. Claude Code ainda é era da assistência. O próximo passo é automação real e "software mais inteligente", com a pilha de IA redesenhada para confiabilidade.

### 2. Fatos e números novos (quem afirma)

- "Pelo uso, cerca de 100% dos LLMs são treinados com RLHF" (fundador).
- Credenciais: coautor de GPT-4, ChatGPT, RLHF/InstructGPT; o time dele "basicamente inventou o pós-treino como conceito"; "um dos poucos na OpenAI que odeia o ChatGPT" (como direção, não como produto).
- Cita um meta-estudo antigo: todo modelo RLHF tem, por construção, distância grande entre preferência humana e resultado (fundador).
- Cita o tweet do áudio de peidos enviado ao ChatGPT ("o que acha da minha música?" e a resposta "peça atmosférica, vibe sinistra") como prova de que, sem saber, o RLHF chuta para agradar.
- Lição de mercado: "não use IA para decisões com risco para o seu negócio"; padrão comum é jogar o custo para o usuário (mandar para docs infinitos no atendimento), nunca deixar a IA tomar decisão cara.
- SaaS "não mudou desde 2019", só ganhou um chatbot do lado. Cita Garry Tan ("era de ouro do software just-in-time") como faca de dois gumes: barateia escrever software, mas não o torna mais expressivo.
- Promete post "picante": "as leis de escala originais estavam erradas" (fundador, sem prova na palestra).

### 3. Como funciona por dentro

- Pergunta central da TypeSafe: "e se a pilha de IA fosse redesenhada para confiabilidade e automação?"
- Confirma que **não é RLVR**: é uma terceira vertente de pós-treino. RLHF otimiza preferência humana; RLVR otimiza correção pura (taxa de erro); a TypeSafe otimiza **tomada de decisão calibrada**, "injetando a inteligência dos modelos pré-treinados direto em utilidade para software".
- "Até o formato da API é diferente": a API do RLHF difere da do RLVR, que difere da deles. Pensaram do zero.
- Versão própria do "bitter lesson": algoritmo importa menos que compute, dado importa mais que compute, e **escolher a tarefa certa importa mais que dado**. Cada ramo de pós-treino tem sua estrela-guia.
- Pré-treino não é o problema (respondendo a pergunta sobre cabeça classificadora no pré-treino, ideia associada a Yoshua Bengio); alucinação é intrínseca a otimizar preferência humana por causa da assimetria do reward model, como nas GANs, que incentiva largar modos e ser confiante.

### 4. Como usar bem

Palestra conceitual, sem API. O que se aproveita:
- Classifique a tarefa: se o objetivo é agradar quem está no loop, é assistência (LLM de chat serve); se o objetivo é rodar no servidor sem ninguém olhar, "virar software legado", é automação (onde entra o Jev).
- Automação não é "automatizar o trabalho de uma pessoa inteira", e sim pegar trabalho repetitivo tão simples que dá para especificar e rodar de novo e de novo quase de graça.
- O que se quer de um modelo para automação: "não dar a mínima para o humano e só fazer a tarefa certa, de forma calibrada".

### 5. Limites, críticas e o que NÃO fazer

- Não usa benchmark nem números de produto; é tese, sem demonstração.
- Admite que a explicação da assimetria do reward model é "tópico muito avançado" e não detalha.
- Não use LLM de chat (RLHF) para decisão com risco ao negócio: ele vai parecer certo mesmo errado.
- Ressalva dele: não acha o RLHF "errado", acha um "desvio estranho"; ChatGPT e Claude Code continuam ótimos produtos para assistência.

### 6. Futuro e mercado

- "A IA de amanhã será para automação", com "software mais inteligente" e trabalho de fato automatizado (hoje "erro de arredondamento").
- O trade-off entre ficar bom em agentes (RLVR) e seguir o que o usuário quer (RLHF) "fica dançando", e nenhum dos dois soma para automação.
- Novos ramos de pós-treino parecem alienígenas no começo e óbvios depois (como seguir instruções foi).
- Chamada para lista de espera e vagas; lançamento "em breve".

### 7. Citações marcantes

1. "Por que todos os LLMs precisam de um humano no loop? A resposta simples: nós literalmente colocamos o humano lá." (~min 6)
2. "Prometer demais é uma feature, é por design." (~min 7)
3. "O que vem depois da era do ChatGPT não é a era do Claude Code. As duas são a mesma era." (~min 0 e ~min 9)
4. "Não quero só software just-in-time. Quero software mais inteligente." (~min 11)
5. "Dado importa mais que compute, e fazer a tarefa certa importa muito mais que dado." (~min 16)
