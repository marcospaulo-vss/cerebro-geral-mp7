---
tipo: notas-de-video
atualizado: 2026-10-23
---

# Vídeos em português: uso prático e negócio (#J14 a #J20)

Voltar para [[cerebros_referencias/Jev_TypeSafe/notas_curso/00-mapa-dos-videos]]. Transcrições em `cursos/jev-youtube/transcricoes/`.

## #J14 Uso real do Jev (Lucas Montano, app Persua)

- O Persua é um copiloto de reuniões em tempo real (transcrição local com Apple Speech, resposta com GPT 5.6 Luna). O Jev entrou como **if statement**, não como classificador de categorias:
  - "A outra pessoa está pedindo resposta ou ação?" mesmo sem ponto de interrogação; fala estável por cerca de 275 ms já pode ser avaliada, o que antecipa a sugestão.
  - "O usuário está em dúvida?" na pausa; resultado baixo poupa uma geração. Com fragmentos curtos seguidos, o limiar cai de 0,9 para 0,7.
  - "A nova sugestão repete a anterior?" Se sim, restaura o cartão antigo (menos troca repetida na tela).
- Entrada para o Jev: recorte de até 8 mensagens finalizadas mais a fala ao vivo, o objetivo do assistente e a sugestão visível. Chamada via função autenticada no servidor (chave nunca no app).
- **Fallback**: se uma requisição ao Jev falhar na sessão, desliga o Jev e o app segue com as regras antigas. Não confia no SLA de terceiro.
- Custo: cerca de US$ 0,30 por hora de reunião, absorvido na assinatura. Ganho: perguntas detectadas mais cedo, menos ajuda desnecessária.

## #J15 JEV no Claude Code: o 10x é real? (mano deyvin, cético)

- O "10x mais rápido" da documentação compara o Jev com ele mesmo: 13 perguntas separadas (2,71 s) contra as 13 numa chamada só (0,27 s). Lição útil: **agrupe as perguntas na mesma chamada**.
- Para quem usa Claude Code em plano fixo, a economia de tokens não volta para o bolso. Não vale configurar só para "turbinar" o Claude Code.
- Onde faz sentido: agentes que tomam centenas de decisões por dia (OpenClaw, Hermes) no VPS. O OpenClaw tem **plugin oficial** da TypeSafe (seletor de decisão ao lado do modelo principal, que avisa que probabilidade não é garantia nem permissão para agir); o Hermes tem plugin da comunidade para escolher skill e modelo (0,6 a 1,2 s por mensagem, não os 100 ms do slide). Teste da TypeSafe com catálogo de skills do Hermes: skill errada caiu de 16,8% para 7,3% (autodeclarado).
- Fraquezas da própria documentação: **não é calculadora**, não compara datas (deixe no código); idioma principal é o inglês.
- Classificador antigo pode ganhar: embedding com regressão logística deu 93% contra 83% do Jev, em 9 ms local.
- Lição mais valiosa: teste de 2.000 e-mails (metade phishing). Pergunta direta "é golpe?": Jev 62,6%, Haiku 81,3%. **Quebrando em cinco perguntinhas simples** (domínio do remetente bate com o do link? link encurtado ou hospedagem grátis? pede login ou abrir documento? tem pressão, prazo ou ameaça? Gmail fingindo ser empresa?) e somando numa conta: **95,1%**. Uma regex sozinha deu 91,6%.
- Escolha de até 255 opções no `choice`.
- Analogia: o Jev é o **porteiro** do prédio. Não conserta nada; decide quem sobe, quem espera o síndico.

## #J16 O Jev é isso tudo? Testei na prática (Luís, Promovaweb)

- Valor principal para ele: **previsível**. A FAQ da TypeSafe diz que não é determinístico; prefere **consistência** (decisões parecidas mesmo se mudar uma palavra). É melhor que regex, melhor que um monte de if e switch, melhor que LLM "que a cada hora faz uma loucura".
- Já entra e sai estruturado: no n8n, dispensa o output parser do LangChain e a segunda chamada de verificação.
- Abre o que antes não cabia no bolso: classificar toda mensagem que chega, lead score contínuo, análise de toda conversa.
- Fluxo no n8n: puxa do Mautic o contato e a linha do tempo de atividades (e-mails abertos, cliques, vídeo assistido), concatena num JSON grande e pergunta:
  - `choice` estágio do relacionamento: ativo, passivo, inativo, dormente, evidência insuficiente. Resultado: ativo 0,68.
  - `score` engajamento em 5 níveis (nenhuma interação até interações frequentes, recentes e consistentes). Resultado: 3,38.
  - `no` por tag de interesse: vibe coding 0,94, interesse em eventos, intenção comercial (com a regra "uma abertura isolada de e-mail não conta").
- Ideias: tags automáticas no Mautic e no Chatwoot; mover o cartão do pipeline sozinho conforme a conversa ("manda o Pix" leva o cartão para fechamento); melhor dia e hora de follow-up pelo histórico; priorizar convite de workshop; série temporal do score do contato.
- Conta dele (OpenRouter, mesmo payload): 1.000 avaliações custam US$ 1,12 no Jev, US$ 6,21 no GPT 5.6 Luna e US$ 8,70 no 4.1 mini; 100.000 conversas por mês cerca de US$ 111 contra 600 e 800. O Jev contou cerca de 40% mais tokens de entrada, mas custa 82% menos.
- Velocidade: o Luna e o 4.1 mini levam segundos; o Jev volta quase na hora. Viabiliza tempo real.

## #J17 10 casos reais de uso do JEV (NoCode StartUp)

- Adoção: em 24 h virou o modelo mais rápido adotado na história do gateway da Vercel (dobro da família GPT 5.6, seis vezes o Fable 5.1) (autodeclarado pela TypeSafe/Vercel).
- Good Start Labs: 6.000 validações reais de qualidade de robô de atendimento; 1 milhão de checagens custaria US$ 33.000 com modelo da Anthropic e US$ 160 com o Jev, concordando com o modelo caro em 90% das vezes.
- Exemplos para não-dev: triagem de WhatsApp (já é cliente 0,91, está reclamando sim, irritação 1,7 de 2: vai direto ao dono no topo da fila); currículo com `no` por requisito e **pesos no código** (liderança 40%, tempo 30%, ferramenta 20%) dando 9,1 de 10; comentários (elogio, dúvida, crítica, spam; merece resposta?); pedido com cara de fraude (risco alto mas confiança 0,49: modelo dividido, vai para humano).
- Onde achar casos: repositórios no GitHub, X/Twitter e sites que agregam casos por categoria. Casos: classificação em tempo real de tom; 1.018 artigos por US$ 0,08; busca de voos por US$ 0,0039; Tetris e jogos; carro autônomo de brinquedo; 40 tickets por US$ 0,016; 724 criativos analisados em 40 s; SEO e achar clientes no Reddit; melhor mensagem de LinkedIn por lead.

## #J18 Jev + ChatGPT = fim do trabalho manual? (Gustavo, Empresa 1P)

- Exemplo da TypeSafe: "esse comprovante é fraude?" com três saídas (fraude, limpo, revisar): 0,07 / 0,88 / 0,05 em 0,1 s.
- Uso clássico de WhatsApp: o filtro "a pessoa quer falar com humano?" que hoje é uma LLM devolvendo a palavra "humano" vira um `no` do Jev, mais barato, rápido e assertivo.
- Playground: `criteria` mudam o resultado. "Cachorro-quente é sanduíche?" deu 58% sem critério e 77% com a definição de sanduíche; variáveis no template (food) para testar vários itens.
- Ofereceu uma skill própria que avalia um projeto e sugere onde o Jev ajuda. No app Próxima Cena, a skill recomendou: reordenar candidatos por semelhança de história (score por tema e por conflito) e **não** usar o Jev para filtros exatos (nota, ano, streaming), que ficam no código.
- Model routing: o Jev escolhe o modelo certo por pergunta.

## #J19 5 formas de usar JEV para construir agentes melhores (Vini Lana)

1. **Jev como juiz** no fim do loop do coding agent: recebe pedido original, diff, testes e logs e devolve passou, retry ou humano no loop. Mais barato que LLM-as-judge.
2. **Orquestração**: alerta de erro 500 no checkout; o Jev escolhe o subagente (pesquisador, corretor, avisar no Slack) a cada volta do ciclo.
3. **Roteador de modelo e esforço** conforme a tarefa e o orçamento: "alocar inteligência na medida necessária".
4. **Triagem de portão único**: tudo que chega (bug, reclamação, feedback, lead, alerta) entra num lugar só e o Jev distribui para o agente ou workflow certo.
5. **Eval da harness**: comparar duas versões (com e sem uma skill) rodando várias vezes, com o Jev julgando qual entrega igual com menos passos ou tokens. "Se não consegue metrificar, está só vibe codando."
- Avaliação dupla: em tempo de execução (terminou? a resposta atende?) e depois, como observabilidade (o agente fez o melhor caminho?).

## #J20 JEV: onde vejo dinheiro de verdade com IA (Kelvin Cleto, Sales Copilot)

- Produto: copiloto de vendas que transcreve a call ao vivo, extrai dados para o CRM e sugere ao closer o próximo passo do playbook. Hoje custa cerca de US$ 4 (R$ 20 a 30) por reunião de 40 a 50 min, com chamadas de 3,5 a 4 s.
- Arquitetura com Jev: transcrição, limpeza, **Jev extrai, classifica e decide** (tipo de lead, intenção de compra, dores, objeções, faturamento, segmento, urgência, próximas etapas, probabilidade de fechamento), regra de negócio no código (atualiza CRM, dispara ação) e **só chama a LLM quando precisa gerar a sugestão** ao closer.
- Perguntas reais: "o lead terminou de responder?", "a pergunta atual foi respondida?" (`no`) e, para cada pergunta preparada do roteiro, "adequada agora, já respondida ou ficou inválida?" (`choice`). Limiar: acima de 0,80 passa.
- Conta: uma chamada a cerca de US$ 0,000128; mesmo no pior caso de 2 chamadas por segundo em reunião de 2 h, cerca de R$ 11 só de classificação. Meta: cair de R$ 20 a 30 para R$ 5 por reunião (projeção, ainda não medida).
- Latência real pelo OpenRouter: 300 a 550 ms (814 ms no pior).
- Outras frentes: compliance, análise de risco, crédito, perfil de cliente, decidir se a LLM chama tool.
