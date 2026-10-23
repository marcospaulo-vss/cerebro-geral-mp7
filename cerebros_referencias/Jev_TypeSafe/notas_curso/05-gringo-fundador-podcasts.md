---
tipo: notas-de-video
atualizado: 2026-10-23
---

# Jev gringo, lote B: entrevistas e palestra do fundador

Voltar para [[cerebros_referencias/Jev_TypeSafe/notas_curso/00-mapa-dos-videos]]. Transcrições em `cursos/jev-youtube-gringo/transcricoes/`.

Fontes lidas na íntegra: #G03 (TWIML, 89 min), #G04 (MAD Podcast, 68 min), #G06 (AI Council, 36 min). Legenda automática: o nome sai como "Diego" ou "Diogo" e a empresa às vezes como "Typeface". Os minutos são aproximados, estimados pela posição no texto.

Observação de contexto: o #G06 é uma palestra de **antes do lançamento** ("vamos lançar daqui a alguns meses", formulário de lista de espera). Não fala do Jev pelo nome; é a tese que deu origem a ele.

---

## #G03 "Asking Jev's creator the hard questions" (TWIML AI Podcast, Sam Charrington, código 9Aato-NfjoU)

### 1. Tese central
A IA atual é "absurdamente inteligente e absurdamente inútil" para automação porque **você recebe aquilo que otimiza**: os LLMs foram otimizados para strings consumidas por humanos, e automação precisa de decisões discretas consumidas por software. O avanço real do Jev não seria velocidade nem custo ("velocidade e custo são coisas ruins; o ideal é instantâneo e grátis"), e sim **confiabilidade e inteligência calibrada**. A meta declarada é "IA tão previsível que fica chata, como SQL".

### 2. Fatos e números novos
- Gravado cerca de 3 semanas após o lançamento. O entrevistador diz que em poucos dias surgiram clones open source e que a OpenAI anunciou no DevDay (na véspera da gravação) seus próprios "decision models" (entrevistador).
- Versão atual citada: **Jev 1.13**; ele especula que talvez seja preciso um "Jev 1.16" para os usos de agente (fundador).
- Fundador ficou 4,5 anos na OpenAI; antes foi do Google, se "aposentou" um tempo (videogame competitivo, improviso) e voltou. A empresa ficou **2 anos em stealth** (fundador).
- Ele achava que o projeto levaria **uma semana**; levou anos. Diz que na época era "no pior caso empatado com o melhor do mundo em pós-treino" (autodeclarado).
- Escreveu na OpenAI um documento chamado **"We could have had AGI last year"**, defendendo que um esforço do tamanho do RLHF (menos de 1 ano) bastaria para criar modelos "machine native". Hoje admite que o RLCD não caberia em 1 ano: "foi muito, muito mais difícil" (fundador).
- Investidores disseram que era "o melhor pitch que já ouviram"; ele respondeu que era o mesmo pitch do ano anterior e que eles reagiam ao product-market fit (fundador).
- Blog posts dele citados: **"The Bitterest Lesson"**, **"Lies, Damned Lies and Benchmarks"**, **"KV Cache Rules Everything Around Me" (C.R.E.A.M.)** e um Google Doc público com um design interno de como usar o Jev em agentes de código (fundador).
- Exemplo de mercado: a Anthropic teria tido um salto com o Claude Code por volta de **novembro de 2025**, que ele atribui a dados "em distribuição" e não ao harness (opinião do fundador, "de fora").
- Waymo é seu padrão-ouro de engenharia: decomposição em partes compreendidas, não ponta a ponta (opinião).
- Dados de calibração: modelos pré-treinados são "razoavelmente calibrados"; **RLHF e RLVR destroem a calibração** porque gerar strings bem exige excesso de confiança (perda que "dropa modos"). Cita o paper do GPT-4 e o trabalho antigo da Anthropic com "P(IK)" (probabilidade de saber) (fundador, com referências).

### 3. Por dentro: arquitetura e treinamento
- **Não é pós-treino de um único modelo.** É um "monstro de Frankenstein" de **vários modelos open weights** diferentes, cada um com trocas distintas; eles "arrancam peças fundamentais e rearranjam, usando peças de outras coisas". Diz que chamar isso de pós-treino "vai parecer impreciso em retrospecto" e que o campo ainda não tem nome para o que fazem.
- Correção deliberada: disse "open weight models", **não "transformers"**, e quis deixar a distinção registrada (recusa parcial).
- **Não fizeram pré-treino** ("se pré-treinássemos melhor que o mundo com nosso orçamento, o mundo estaria frito").
- Ele evita o termo LLM: o núcleo é "uma bateria de inteligência comprimida" com um andaime em cima que a transformava em modelo de linguagem; eles trocam o andaime.
- **RLCD** = classe geral de algoritmos que otimizam decisões calibradas; têm "muitos algoritmos" testados. Possibilidade de publicar um paper "está nas cartas", mas sem prazo porque o time está atolado. Distingue algoritmo de **tarefa**: outros vão criar outros algoritmos dentro da mesma tarefa.
- Como obtêm calibração: "trabalho duro, sangue, suor e lágrimas"; a única pista dada é que dá para **bootstrapar calibração** a partir da calibração do pré-treino, do mesmo jeito que o RLVR bootstrapa raciocínio sem humanos escreverem o raciocínio.
- **API interna e externa são basicamente iguais.** Não há botões escondidos: o "botão" entregue ao dev é a própria probabilidade, como se a OpenAI devolvesse logits de todo token e deixasse você escolher a amostragem.
- Sacrifício consciente: o Jev é muito pior em gerar texto; o "Jev chat" é "fofo, mas obviamente burro".
- **Recusou** dizer o que o Jev faz além de decisões ("não vou contar, mas dou uma pista": haverá mais que decisões, e um dia será óbvio). Também evitou o nome "decision models" de propósito.
- Ordem de facilidade de generalização por tarefa (opinião): RLHF é a mais fácil, depois RLCD, depois RLVR.

### 4. Como usar bem
- **Decomponha no nível de abstração certo**: nem pergunta genérica demais, nem cem sub-perguntas ("quebrar 'essa pessoa quer reembolso?' em 100 cenários até funciona, mas é uma dor"). Decomposição legível por um engenheiro e mantível, não sobreajustada a uma pergunta.
- Jev não conta letras ("r" em strawberry); a maior parte do trabalho real é **julgamento semântico**, que é onde ele serve. Para tarefas de contagem, decompor (lista) "funciona, mas é trapaça".
- **Use as probabilidades, não só o rótulo**: cada ação tem custo e benefício diferentes. Exemplo: limiar de escalar para humano que varia conforme o valor do cliente e a ocupação da equipe no momento.
- **Logit bias por ação/ferramenta**: tese de que nenhuma API de function calling deveria existir sem viés por função (Walmart e Costco teriam políticas diferentes de reembolso). Em vez de "rezar para o system message", ajuste o limiar.
- **Agentes**: usar Jev para controlar quando inserir ferramentas no contexto sem envenená-lo; escapar do KV cache só-anexa; padrões de fan-out, filtragem, reordenação, "pop" de contexto da pilha, buscas hierárquicas (log n) dentro do contexto; sub-agentes e roteamento (que hoje falham por causa do cache).
- **Híbridos**: futuro é software crescendo em volta dos harnesses (Claude Code, Codex) até virar mais código e menos "while loop mágico". Exemplo: o "dynamic workflows" do Claude Code escreve um workflow de map-reduce sobre os documentos da empresa e chama Jev em cada documento, em vez de pôr o Opus 5.5 para raciocinar sobre tudo.
- Pense no Jev como **um nó de n8n** ou editor visual: a lógica e os dados são seus.
- **Exige código.** Para não programador ele diz que o produto não faz sentido; serve para aumentar o poder do código, não para escrever código.
- Quando vale engenharia: fluxo valioso, de alto volume, rodando em segundo plano como dependência permanente. Para tarefa pontual, "dê ao LLM e confira".
- Público que adotou primeiro: quem vive de **saídas estruturadas** (comunidade DSPy), que sentiu "um membro fantasma devolvido".

### 5. Limites, críticas e perguntas duras
- **"É só um classificador"**: responde que classificador é uma interface, "o formato da utilidade"; Meta e Google rodam em classificadores. Ser chamado de "classificador geral zero-shot" seria "o maior elogio". Chama os críticos de "pessoal de ML ranzinza".
- **"Embedding + regressão logística ou modelo pequeno fazem igual"**: "você recebe a inteligência de uma regressão logística sobre embeddings". O ponto é inteligência, não interface.
- **Clones e decision models da OpenAI**: diz que copiam interface, custo e velocidade, não inteligência; teme que versões ruins "queimem" a categoria inteira.
- **Generalização fora da distribuição** (pergunta do entrevistador sobre fluxo contábil atípico em que o modelo seria "confiante e errado"): ele desviou para filosofia ("o ChatGPT parecia geral?") e para a tese de que RLVR cria fragilidade. No fim admite: Jev é a **primeira release, "um ChatGPT inicial"**; hoje deve ser **pior em decisão que os maiores modelos de raciocínio (RLVR)** e melhor que os RLHF sem raciocínio. Pede relatos de burrice para corrigir.
- **Workflow rígido gera dívida técnica?** Concede que, para trabalho pontual, LLM solto é melhor; para automação, os trilhos são "uma feature" (montanha-russa sem trilho não tem graça).
- Admite: não é especialista em agentes; não quis falar mal de concorrentes (conselheiros dizem que ele é "bonzinho demais").
- O que **não** fazer: tratar o Jev como chat, usar sem código, esperar aritmética/contagem, achar que a interface copiada entrega a mesma confiabilidade.

### 6. Futuro e mercado
- Visão de **"machine native intelligence"**: inteligência como banco de dados, chamada quando o código precisa; "uma quarta porta lógica"; uma nova era de ouro da engenharia de software.
- Roadmap insinuado: mostrar "por que chamamos de modelos System 1"; **vários modelos** no tanque (lançaram um só para simplificar); **programa de acesso antecipado** a modelos mais novos sem o "selo de confiabilidade"; cortes contínuos de custo e latência ("esperem").
- Cada "nove" de confiabilidade vai destravar casos novos; "jornada para a vida inteira".
- Contratando muito.
- Crítica ao mercado: ciclo "demo, seed/série A, promete confiabilidade, nunca entrega, pivota para humano no loop". OpenAI mostra demo de atendimento desde 2020 e o atendimento ainda não está resolvido; drive-thru segue sem automação.

### 7. Citações
1. "A IA é inacreditavelmente inteligente e, ao mesmo tempo, inacreditavelmente inútil nas coisas em que você esperaria que fosse útil." (~1 min)
2. "Velocidade e custo são coisas ruins. A velocidade ideal é instantânea, o custo ideal é zero. As pessoas não percebem que estão pagando por inteligência." (~28 min)
3. "Quero ser um exemplo de tornar a IA tão confiável que ela fica chata, como SQL." (~31 min)
4. "Nenhuma API de function calling deveria existir sem logit bias para a própria função." (~50 min)
5. "Eu rejeito a noção de harness. É uma coisa de carruagem sem cavalo, tentando fazer a inteligência parecer um humano." (~68 min)

---

## #G04 "Jev's creator: we could have had AGI last year" (The MAD Podcast, Matt Turck, código 9YsM1LPPz-A)

### 1. Tese central
Jev é **IA machine native**: inteligência embutida dentro do software como porta lógica, não chat ao lado. "System 1" é detalhe de implementação; a IA já é forte em System 1 e o System 2 ainda é frágil ("95% Einstein, 5% Mr. Bean"). Tarefas complexas devem ser **compostas** a partir de caixinhas confiáveis e replicáveis, como software. O mercado do Jev é separado do de LLMs e vai explodir pelo paradoxo de Jevons, como semicondutores. "Prod, not god".

### 2. Fatos e números novos
- **Série A de US$ 870 milhões a valuation de US$ 7,5 bilhões**, anunciada na véspera da gravação (entrevistador). Antes disso tinham levantado **menos de US$ 40 milhões** (fundador).
- Em ~3 semanas: vídeo de lançamento com **40 milhões de views**, **1 milhão de usuários por dia**, **1 trilhão de tokens por dia**, **um terço da Fortune 500** (números citados pelo entrevistador como "alguém falou"; o fundador não confirma nem nega e diz que "não importam") (não verificado).
- "O modelo mais copiado da IA": **Cloudflare (versão open source), Databricks, Microsoft (Satya anunciou uma categoria "decision" na noite anterior), OpenAI (produto "Decisions")** (entrevistador).
- Ele elogia a OpenAI por lançar Decisions **sem benchmarks**: "melhores que todos os outros nos meus livros" (fundador).
- Ainda **sem time de marketing**; o anúncio da rodada foi escrito por outra pessoa e ele achou "a coisa mais chata que já li" (fundador).
- Precisou de terapia para aparecer no vídeo de lançamento (fundador).
- "Intelligence per dollar caiu duas ordens de grandeza" (autodeclarado).
- Ele começou a trabalhar no RLHF no fim de 2020; o time era "a ovelha negra da OpenAI" (fundador).
- No #G06 ele cita que o Google FLAN publicou antes; aqui reforça que o FLAN foi "pior que nada".
- Gravado num sábado; nega ser empresa "996" (fundador).

### 3. Por dentro
- **Não é autorregressivo**: "preferimos essa descoberta paralela e gradual da coisa certa" (fundador). Joga fora "a parte lenta e cara da geração de texto".
- Velocidade não se discute sem inteligência: "se eu quisesse um modelo mais rápido, cortava metade da rede". O ganho vem de cortar o lento **e** "alisar" a inteligência.
- Base: **combinação de modelos open weights**, "coisas nojentas" e "MacGyver"; "uma bastardização do pós-treino; o pessoal de pós-treino não ia querer ser associado".
- **Dados 100% feitos em casa**, num formato novo que não existia (como os dados de preferência do RLHF e os ambientes do RLVR). "Obviamente não precisamos de dados de usuário."
- RL é "uma fatia pequena da pizza": a tarefa inclui formato de entrada/saída, instrução a rotuladores, North Star, balanceamento de datasets, dificuldade dos dados.
- Hoje há **três tipos** de primitiva; "teremos muitos mais e vamos mostrar por que não chamamos de decision models".
- **Open source**: debatido muito, nada decidido; pode vir no futuro, sobretudo para modelos menores e **on-device**. No curto prazo acha que open weights seria "um tiro no pé" para os usuários; API permite iterar mais rápido e dar "vitaminas que as pessoas não sabem que precisam".

### 4. Como usar bem
- **Exemplo do assistente de e-mail/agenda** (preferido a atendimento, que acha complexo demais): em vez de um system prompt gigante com "se for investidor faça X, se for inbound faça Y", crie **um classificador para cada "if"**: "if statements inteligentes".
  - Vantagens: cada if é medível, nenhum é esquecido, todo erro vira item de eval. Começa pior que o LLM (que tem defaults sensatos), mas melhora de forma controlada.
  - Exemplos de regras: filtrar inbound de vendas; filtrar recrutadores (que têm e-mail próprio); se outra pessoa da equipe está na thread, eu não preciso ver, **a menos que** escrevam "Diogo, pode olhar isso?"; e-mails da chefe de gabinete nunca são spam mesmo que "escreva como IA".
- **Não pergunte "devo escalar?"**: é alto nível demais e exige experiência e confiança. Desça para perguntas de baixo nível.
- **Limiar por aplicação**: exemplo do entrevistador, "irritado = 0,85; acima de 0,9 dispara ação". Disney e Character.AI teriam limiares de recusa diferentes. Se errou um e-mail de investidor importante, baixe o limiar: "aceito falso positivo, não aguento falso negativo".
- **Composição**: caixa confiável, copiada e chamada 100 vezes por outra caixa; "inteligência em cada linha ou coluna de banco de dados".
- Jev é porta lógica dentro do software; Cursor e Cognition são "engenheiros de software". Papéis complementares.
- Maior parte do uso atual é gente **migrando de LLM** em fluxos de classificação que "nunca deveriam ter sido de LLM".

### 5. Limites, críticas e perguntas duras
- **Copiado por todo mundo em 3 semanas, sobrou o quê?** Resposta: ele mesmo fez algo igual na primeira semana e "era tão burro que dava vergonha". Copiar interface é fácil; acha que os clones estão **"anos atrás" em confiabilidade**, mas quer medir antes de afirmar publicamente (autodeclarado).
- Quem ele acha que copiou: pegaram um LLM comum, tiraram o texto e forçaram probabilidade, sem o trabalho de confiabilidade (concorda com a leitura do entrevistador).
- **Benchmarks** prejudicam justamente quem não tem tempo de testar. Diz que têm "formas melhores de medir inteligência" e que vão publicar a comparação (promessa, sem dados).
- Pedido honesto: "não precisa acreditar na gente, teste nosso modelo também e fique com o que funcionar"; se outro modelo resolve, use o outro.
- Não contrata "pesquisador de ML que quer crédito".
- RLHF deixa os modelos **um pouco mais burros em decisão** que os pré-treinados e infla expectativas; mode dropping deixa estilo repetitivo.
- **Como faz mais rápido?** Recusa separar velocidade de inteligência; não detalha arquitetura além de "não autorregressivo".
- Não fazer: confiar em interface copiada sem testar; achar que o Jev é estreito (ele diz que classificação é **AI-completa**).

### 6. Futuro e mercado
- **Jevons**: o "nosso sabor" de inteligência vai se comportar como silício (quanto mais barato, mais uso), não como gasolina. Rodar um fluxo de valor 10 a 100 vezes mais.
- LLMs e System 1 são **mercados diferentes**; sobreposição só temporária.
- **RSI (autoaperfeiçoamento recursivo)**: não estamos nesse caminho. Compara com o hype de neural architecture search, que "foi pro lixo". Lei de Amdahl e retornos decrescentes.
- **Inverno da IA**: pode haver correção de mercado (todos precificam um "momento Deus"), mas o inverno que ele temia, a IA seguir inútil para automação, "não vai mais acontecer".
- Futuro foco em **inteligência por dólar** mais que por segundo; plataforma enterprise em construção.
- AGI: a definição da OpenAI é "barra baixa"; os modelos já são muito inteligentes, só falta juntar com software.

### 7. Citações
1. "95% Einstein, 5% Mr. Bean. E se ele não avisa quando é o Mr. Bean, como você vai automatizar alguma coisa?" (~0 min e ~38 min)
2. "Escrevi um documento na OpenAI: 'Poderíamos ter tido AGI no ano passado'. E ainda acredito nisso." (~6 min)
3. "Pré-treino é uma lixeira em chamas de desperdício de recursos." (~44 min)
4. "Agora você consegue expressar em software coisas que antes não conseguia: if statements inteligentes." (~22 min)
5. "Estamos construindo prod, não god." (~47 min)

---

## #G06 "Jev: ChatGPT co-creator's answer to RLHF" (AI Council, palestra, código o-y1HJ6buGQ)

### 1. Tese central
Título da palestra: "AI: too good to be true, too bad to be useful". O abismo entre a superpromessa e a subentrega dos LLMs tem uma explicação simples: **quase tudo foi otimizado para assistência (humano no loop), não para automação (máquina no loop)**. O RLHF otimiza preferência humana, o que gera respostas plausíveis mas não decisões confiáveis. Dá para fazer melhor mudando a **tarefa** de otimização. Palestra pré-lançamento: é a origem conceitual do Jev.

### 2. Fatos e números novos
- Ele se apresenta como coautor de **GPT-4, InstructGPT, ChatGPT e RLHF** (fundador).
- Fala de uma "tomada pela Anthropic" e diz ter estado na OpenAI "na era de ouro, agora é de prata" (fala dele; contexto não explicado, possível piada ou erro de legenda).
- **Gráfico do InstructGPT**: um modelo do tamanho do **GPT-2** com RLHF bateu o **GPT-3 175B**, melhor modelo da época, em seguir instruções; nem o GPT-3 com prompt muito otimizado chega perto (fundador, mostrando o plot do paper).
- Na época do GPT-3.5 o time viu que os modelos eram **sobre-humanos em seguir instruções** e se perguntou "isso é AGI?". Pesquisadores de segurança não queriam lançar; ele (capacidades) votou "dane-se, vamos". Resultado: uso foi **~90% copywriting** (autodeclarado).
- Na OpenAI havia **três métodos de pós-treino** e o RLHF era "o menos querido", por ser projeto de alinhamento e caro (fundador).
- **"Lição do FLAN"**: o paper do Google (cerca de 6.000 citações) cunhou "instruction tuning" e abriu os dados; a OpenAI descobriu que **a quantidade ótima desses dados era zero**. Lição: o estado da arte pode estar errado porque benchmarks enganam (fundador).
- Contagem de "curvas na estrada" em ~6,5 anos de LLM: RLHF (1) e RLVR (meio ponto). "Fazer a tarefa certa" é raríssimo (opinião).
- Ascensão da Anthropic explicada por ter um **North Star claro**; a OpenAI gasta mais em dados e tem mais compute, mas oscila entre chatbot, raciocínio científico e alcançar o código (opinião).
- GPQA sobre-humano teria sido o gatilho do "golpe" na OpenAI (demissão de Sam Altman), e aquele modelo era pior que o o1 (opinião).
- Estudo citado (do ano anterior, modelos antigos): desenvolvedores percebem ganho de velocidade com IA, mas o resultado real não aparece (referência sem nome).
- Thinking Machines anunciou foco em "banda humano-IA" na véspera; ele acha direção correta para quem não resolve automação.
- Na época: lista de espera com formulário; "lançamos em alguns meses"; cofundador presente; Bryan Bischof aparece num e-mail como quem o proibiu de contar detalhes.

### 3. Por dentro
- Não revela nada técnico do produto ("não posso contar o que fazemos").
- Base teórica que sustenta o Jev:
  - **Mode dropping/mode collapse**: o RLHF funciona como um GAN, escolhe o modo seguro e descarta minorias. Isso explica por que respostas longas não degradam exponencialmente (refutando o argumento de LeCun) e por que tudo parece "plausivelmente correto". É o "pacto com o diabo" do RLHF: feature, não bug.
  - O pré-treino é **mode covering** (imagem borrada entre modos): mais criativo e mais calibrado, mas se encadear 10 mil decisões assim, a sequência falha.
  - **Não dá para ter os dois**: otimizar assistência e automação ao mesmo tempo "estilhaça o espaço de otimização" e produz a inteligência serrilhada (jagged frontier). Nove de confiabilidade exigem foco.
- **"The Bitterest Lesson"**: dados importam mais que compute, e a **tarefa certa** importa mais que dados. Sutton vale para jogos de RL, onde tarefa e dados vêm do compute.
- "Type safe" o adjetivo: ir além de strings e integrar à programação. Daí o nome da empresa.

### 4. Como usar bem (critério de decisão)
- **Navalha para saber se uma tarefa é de assistência ou automação**: o fluxo envolve literalmente um humano no loop? Código, debatível, é linguagem para humanos; coding agent também é assistência.
- **Sinal de tarefa otimizada para assistência**: respostas plausíveis, bonitas e erradas.
- **Teste prático**: você confiaria num coding agent **sem controle de versão**? Se não, ele não toma decisão com risco sozinho.
- O Jev **não serve** para assistente com humano no loop; é para "automação hardcore, chata, de finalmente automatizar empregos".
- Nova primitiva desejada: LLM como **banco de dados ou API**, não como "fac-símile de colega de trabalho". Pergunta-chave: que fração das chamadas seriam coisas simples para computadores?

### 5. Limites, críticas e riscos
- **Não deixe LLM tomar decisão com risco (stakes).** O máximo de risco que ele viu funcionar foi controlar um calendário.
- **OpenClaw**: "tenho muito medo"; lição número 1 que ignoraram é manter humano no loop. Instalar OpenClaw para onboarding? Só se não houver risco ou houver segurança contra dano.
- Atendimento por IA nunca toma ação porque o custo recai sobre o usuário; isso alimenta a raiva do público contra a IA.
- **Consultoria/FDEs não resolvem**: empresas do fundo da OpenAI "automatizam tão pouco quanto as outras"; não é "skill issue".
- **ChatGPT "não está frito, o mundo é que está"**: otimização de engajamento em escala de produção vai gerar algo como brain rot; "estamos na era MySpace do ChatGPT"; pede preparo e governo.
- No curto prazo, para quem usa LLM hoje: vá **all in em assistência** e desista de automação, a menos que seja pesquisador; quem aposta em composição com LLMs "está frito" porque a otimização é feita nos bastidores.

### 6. Futuro e mercado
- A revolução econômica da IA ainda pode acontecer; hoje a maioria só tem "uma aba a mais, tipo Google" (ChatGPT, Claude Code), "desperdício de tecnologia".
- Motivação pessoal: se a bolha estourar sem ele tentar evitar, terá "arrependimento eterno pelo papel que teve" (via RLHF). Chama o RLHF de "curva na estrada que não precisava acontecer".
- Metas dos crentes caíram de "automatizar a maior parte do trabalho econômico" para "US$ 100 bilhões de receita/lucro"; ele acha isso pouco.
- O futuro inevitável do campo é **IA em camadas** ("inteligência barata demais para medir").

### 7. Citações
1. "Quase todos os LLMs de hoje são otimizados para assistência. Isso causa o abismo entre a superpromessa e a subentrega." (~9 min)
2. "À medida que a necessidade de precisão sobe, a utilidade da IA cai. Isso está correto para os LLMs de hoje, mas é totalmente novo para machine learning." (~8 min)
3. "Você confiaria num agente de código sem controle de versão?" (~18 min)
4. "Não deixe a IA tomar decisões com risco. Isso só dá má fama à IA." (~33 min)
5. "O ChatGPT não está frito. O mundo é que está." (~20 min)
