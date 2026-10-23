---
tipo: notas-de-video
atualizado: 2026-10-23
---

# Vídeos em português: fundamentos (#J01 a #J08)

Voltar para [[cerebros_referencias/Jev_TypeSafe/notas_curso/00-mapa-dos-videos]]. Transcrições em `cursos/jev-youtube/transcricoes/`.

## #J01 Jev explicado em 4 minutos (Max Carrau)

- Tese: desde 2022 todo modelo foi treinado para conversar e, desde 2025, para programar. Ficou de fora a automação, "fluxo que decide 1.000 vezes por dia". Adaptar modelo de chat a isso é "pino quadrado em buraco redondo".
- Jev não é concorrente do Claude: é uma gaveta nova na caixa de ferramentas (difícil e criativo, dia a dia, e agora automação).
- Você não conversa com o Jev: manda uma "ficha" (pergunta, opções, formato) e recebe outra ficha com a chance de cada opção. Três peças de montar: escolha, nota e nulo (sim/não). "Quase voltar para a porta lógica."
- Já existe parente aberto: alguém montou algo parecido com BERT bidirecional de 421 milhões de parâmetros que roda no notebook.
- Frase-chave: "Bateu no limite da arquitetura ou do treino? Treina um modelo pro limite certo."

## #J02 Agora você entende o que é o JEV (Elber Domingos)

- Demos: recomendador de carro por frase livre ("quero um carro divertido para dirigir na serra") que devolve a lista inteira com nota de confiança em menos de 2 s; escolha de stack a partir de uma frase; busca de ícones e logos num SaaS.
- O ponto que confunde: o Jev **não preenche** formulário nem lê imagem. Seu sistema extrai o texto (OCR ou outra LLM), pergunta ao Jev campo por campo e é o seu código que grava. "Ele só devolve o JSON."
- Exemplos: valor de nota fiscal (depois de virar texto), ranking de currículos contra um perfil de vaga.

## #J03 JEV explicado em 9 minutos (Matheus Fonseca)

- Exemplo de clínica: "Meu aparelho soltou, tem horário hoje?" vira três perguntas: choice (assunto: agendamento), score (urgência: hoje, 0,88), no (já é paciente: 90%).
- Formato de cada pergunta: `type`, `instructions`, `criteria` (três ou mais opções).
- Analogia: LLM faz prova dissertativa, Jev faz múltipla escolha.
- Arquitetura certa: o Jev faz a triagem e passa os campos já filtrados para a LLM escrever; a LLM nem precisa ler a mensagem original.
- Acesso: console da TypeSafe ou OpenRouter (US$ 0,04 por milhão de entrada, saída zero). Playground com "run decision".
- Caso dele: extensão de Chrome que marca quais posts do feed do Instagram são notícia, rotulando antes de o post aparecer na tela.

## #J04 O que é o Jev? (Escola de Aplicativos, aula 1 de curso)

- Pergunta que motivou o Jev, do deck para investidores: "Cadê toda a automação?" A IA resolve olimpíada de matemática, mas ainda há gente lendo e-mail por e-mail.
- Dor da LLM como classificadora: responde "Parece ser um caso de troca!" e quebra o código; demora; custa; e "responde com a mesma segurança quando acerta e quando chuta". "Você está usando um escritor para fazer o trabalho de quem carimba e encaminha."
- Contexto do lançamento (15/09/2026): post com mais de 39 milhões de visualizações, quase 2.000 pontos no Hacker News, 2º no Product Hunt, rodada de US$ 40 milhões.
- System 1 (Kahneman): julgamento rápido de especialista; a aposta é um System 1 "honesto sobre a própria certeza". Nome: Jevons (eficiência barateia e aumenta o uso).
- Desconfiança: já dava para forçar LLM a responder só com opções; em dias surgiram concorrentes, inclusive aberto.

## #J05 O que é o Jev? A nova IA que não escreve nada (Hashtag No Code & IA)

- Jev é "IA classificadora", como filtro de spam, antifraude de cartão e moderação de comentário, só que geral e sem treino.
- Exemplo Stripe: urgente? (sim), qual time? (técnico), irritação 1 a 5? (4).
- Uso no n8n: no nó de decisão do fluxo (irritação acima de 3 escala para o gerente; abaixo, o Claude responde sozinho), troque a LLM pelo Jev.
- Números citados: LLM 1 a 30 s, Jev menos de meio segundo; 10.000 mensagens decididas por cerca de US$ 0,13.
- Consistência: pergunte duas vezes ao ChatGPT "qual a confiança?" e ele diz 95, depois 89, 88, 93. O Jev é feito para o número ser estável e calibrado, o que permite **nível de corte** (ex.: só escala para a gerência acima de 90%).
- Os 5 usos: (1) separar o que chega misturado; (2) ler o acumulado que ninguém leu (ex.: 15.000 avaliações por menos de R$ 0,50); (3) fiscal de outra IA (prometeu desconto? saiu do tom? vazou dado pessoal?); (4) decidir no meio do fluxo (formulário de orçamento, busca do site, moderação de live); (5) **porteiro da LLM**: "ok, obrigado" e 👍 não vão para o ChatGPT; o Jev decide se precisa resposta e só aí a LLM escreve.
- A TypeSafe chama esses usos de **smart if statements**.
- Não faz: não escreve, não explica o porquê, lê pouco por vez (cerca de 64 mil tokens), foi mal em teste de previsão de Bitcoin.
- Pergunta para levar: "Onde eu estou pedindo texto para uma IA quando só precisava de A, B ou C?"

## #J06 A IA nova mais quente explicada para todos (Deborah Folloni)

- Quatro diferenciais: velocidade, transparência (nível de confiança em toda resposta), preço e **paralelismo** (várias perguntas saem juntas; LLM responde em sequência).
- Conceitos do playground: `state` (o conteúdo, ex.: currículo), `questions` (o que avaliar) e tipos primitivos (`no`, `score` de 0 a 1, `choice`). Daí o nome "type safe".
- Caso real (Epic Labs): CRM que dá nota às inscrições de clientes em quatro dimensões BANT (budget, authority, need, timeline), cada uma um score de 0 a 3, depois média ponderada. Lead bom deu 3/3/3/2,94; lead fraco 0/0,03/0,5/0.
- Conta de 100.000 leads: Jev cerca de US$ 7; GPT Sol US$ 500 a 1.500; GPT 5.6 até US$ 3.000.
- Como começar: em console.typesafe.ai, copie o prompt pronto e cole no Claude; ele instala uma **skill** que ensina o Claude (ou Codex) a montar as chamadas.
- Projetos da comunidade: filtros em linguagem natural no Zillow (estilo moderno, estado da reforma); Riley Brown classificou 500 e-mails por menos de US$ 0,04; diretório de startups buscado pelo problema; breakdown de criativos (gancho, formato, estágio do funil); previsor de viralidade de tweet (diz acertar 2 em 3; no teste dela errou 2 de 3); previsão de qual outbound funciona por lead.
- Opinião: em pouco volume não vale trocar de ferramenta; vale em volume. O que mais impressiona é a velocidade, não o preço.

## #J07 Jev: o que é e para que serve (Educa Prática, tom de cientista de dados)

- Histórico: Transformer (2017), encoder virou BERT (classificação), decoder virou GPT (geração token a token). GPT-3 trocou fine-tuning por prompt.
- Tese crítica: **Jev é, na prática, um classificador zero-shot** (define as classes na hora da execução), não um LLM. "System One" é nome comercial.
- Quatro problemas da LLM como classificadora: custo, latência, reprodutibilidade (é estocástica) e saída estruturada (sempre há parse).
- Desvantagens: interface restrita, produto novo, **não é o mais acurado**. Benchmark da Mind Studio no Banking77: BERT de 22 milhões de parâmetros 93%, Jev 80%.
- O que é realmente novo: juntar num produto só decisão tipada, zero-shot, confiança calibrada, latência baixíssima e custo mínimo.
- Melhor uso para ele: **roteamento de agentes** numa harness (camada Jev decide para qual agente vai).
- Alerta: hoje a TypeSafe não cobra saída; isso pode mudar.

## #J08 JEV: aula completa (Anwar Hermuche, 73 min)

- Treino dos LLMs: pré-treino (próximo token), SFT (pares pergunta/resposta), RLHF com reward model. O reward model pode sofrer **reward hacking** (aprende que resposta longa e confiante é melhor), daí alucinação e excesso de confiança. RLCD mira **calibração**: 90% deve significar acertar 9 em 10.
- Classificador clássico é ótimo no domínio e cego fora dele (regressão logística treinada em notícias deu "Sci/Tech" com 97% para "esqueci minha senha"). NLI zero-shot (premissa e hipótese por rótulo) é universal mas fraco. Jev = cérebro de modelo de fronteira treinado para calibração, n perguntas em paralelo, universal.
- Notebook dele: AG News, regressão logística no domínio 88%; NLI 71% (tickets 65%); Jev 87% (tickets **95%**) sem treino.
- Benchmarks de terceiros: Jev muito bom com **muitas opções** (Banking77, 77 classes).
- Calibração no teste dele: o Jev **não** saiu tão calibrado (ECE parecido com NLI; a regressão logística no domínio foi a mais calibrada). Teste você mesmo.
- Laya: versão aberta de 0,4B parâmetros que imita o RLCD; acerta 16/20 com 1.000 tokens, cai para 8/20 com 7.000 tokens.
- Como ele implantou: pediu ao Codex para ler a documentação e trocar todos os classificadores da plataforma (moderação de dúvidas de alunos, que antes usava SLMs com structured output) pelo Jev; caiu custo e latência.
- Detalhes técnicos: `no` vem de Bernoulli (probabilidade do sim); dá para descrever o que é sim e o que é não; `choice` aceita descrição por opção; `score` = soma de (índice do nível × probabilidade), então os níveis precisam estar em **ordem semântica**.
- Aplicações mostradas: roteamento de intenção (LLM barata, LLM cara, humano, bot de FAQ); **guardrail de tool call** (bloquear `delete_rows` em `customers` com destrutivo 0,92 e raio de impacto alto; liberar leitura de um arquivo); **rerank de RAG** com `is_relevant` e `contains_injection`; decisão automática no lugar do modo auto do Claude Code.
- Fragilidade: "Apple" é fruta 99% sem contexto. Ajustar as instruções foi necessário no domínio dele.
