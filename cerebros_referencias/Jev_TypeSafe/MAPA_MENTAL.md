---
tipo: mapa-mental
atualizado: 2026-11-05
---

# Mapa mental do Jev

Voltar para [[cerebros_referencias/Jev_TypeSafe/PERFIL_E_FRAMEWORKS]].

```mermaid
mindmap
  root((Jev · TypeSafe))
    O que é
      Não gera texto
      State + perguntas tipadas
      Decisão + probabilidade
      System One · Kahneman
      Nome de Jevons
    Primitivas
      no = if
      choice = switch · até 255
      score = limiar · até 11 níveis
    Por que funciona
      RLCD · calibração
      Paralelo · não autorregressivo
      Saída grátis
    Como perguntar
      Decompor em perguntas pequenas
      Critério como descrição de cargo
      Opção não está claro
      ML sem o ML
    Confiança
      Três faixas
      Limiar pelo custo do erro
      Cascata para LLM ou humano
      Eval em sombra
    Padrões
      Porteiro da LLM
      Jev · LLM · Jev
      Portão único
      Fiscal de IA
      Dark data
      Tempo real
    Agentes
      4 ganchos no loop
      Roteador de skill e modelo
      Guardrail de tool
      Rerank de RAG
      Juiz
    Limites
      Formato garantido · julgamento não
      Inglês primeiro
      Sem conta, data, imagem
      Dados retidos
      Sem paper
    Concorrentes
      OpenAI Decisions
      Clef · Cloudflare
      Decider · Winnow · SemIF
      Laya
    No MP7
      Respostas ao disparo
      Fiscal de copy
      Utilidade x Marketing
      Grupos SendFlow
      Reativação
```

## Decisões
- **Se** a saída da etapa é um valor que o código usa para ramificar **então** considere o Jev; se é um texto que uma pessoa vai ler, use LLM · fonte: [[cerebros_referencias/Jev_TypeSafe/frameworks/01-quando-usar-jev#A regra em uma linha|Regra em uma linha]]
- **Se** dá para resolver com regex, campo, data, conta ou filtro numérico **então** fica no código; o Jev entra só no julgamento semântico com respostas que você lista antes · fonte: [[cerebros_referencias/Jev_TypeSafe/frameworks/01-quando-usar-jev#Teste rápido (responda em ordem)|Teste rápido]]
- **Se** a tarefa é pontual ou tem pouco volume **então** não troque de ferramenta: dê ao LLM e confira; o esforço só vale em fluxo de alto volume que roda sempre · fonte: [[cerebros_referencias/Jev_TypeSafe/frameworks/01-quando-usar-jev#Quando vale o esforço de engenharia|Quando vale]]
- **Se** a decisão tem risco alto **então** use o Jev só com faixa humana obrigatória · fonte: [[cerebros_referencias/Jev_TypeSafe/frameworks/01-quando-usar-jev#Teste rápido (responda em ordem)|Teste rápido]]
- **Se** a pergunta direta acerta pouco **então** quebre em perguntas pequenas e independentes e junte as respostas no código com pesos; em phishing foi de 62,6% para 95,1% no teste do #J15 · fonte: [[cerebros_referencias/Jev_TypeSafe/frameworks/03-escrever-boas-perguntas#Passo a passo|Decompor]]
- **Se** vai escrever os critérios **então** escreva você mesmo, como descrição de cargo, com exemplos na linha, e inclua a opção "não está claro" · fonte: [[cerebros_referencias/Jev_TypeSafe/frameworks/03-escrever-boas-perguntas#Passo a passo|Critérios]]
- **Se** a pergunta é composta ou as opções não cobrem a realidade **então** separe a pergunta e complete as opções, porque ele força uma opção errada com cara de certa · fonte: [[cerebros_referencias/Jev_TypeSafe/frameworks/03-escrever-boas-perguntas#Erros comuns|Erros comuns]]
- **Se** um caso escapou **então** adicione a pergunta, defina o limiar e guarde o exemplo como caso de teste, em vez de aumentar um prompt com dez regras · fonte: [[cerebros_referencias/Jev_TypeSafe/frameworks/03-escrever-boas-perguntas#"ML sem o ML" (o ciclo de melhoria do fundador)|ML sem o ML]]
- **Se** as perguntas são em português **então** teste em português e em inglês antes de decidir; ele rende mais em inglês e traduzir antes é uma saída · fonte: [[cerebros_referencias/Jev_TypeSafe/frameworks/02-anatomia-da-chamada#Limites técnicos conhecidos|Limites técnicos]]
- **Se** vai ligar em produção **então** rode antes em sombra com centenas de decisões passadas, reescreva os critérios pelos desacordos, escolha limiares por precisão e recall por classe e comece pelo reversível · fonte: [[cerebros_referencias/Jev_TypeSafe/frameworks/04-confianca-e-limiares#Como calibrar antes de ligar (eval em sombra, #G20)|Eval em sombra]]
- **Se** vai definir o limiar **então** ajuste ao custo do erro de cada ação, mais alto quanto mais caro o erro; `choice` com top-1 apertado ou `no` perto de 0,5 escala mesmo com vencedor · fonte: [[cerebros_referencias/Jev_TypeSafe/frameworks/04-confianca-e-limiares#Como escolher o limiar|Escolher o limiar]]
- **Se** a resposta volta com confiança baixa ou média **então** sobe para um modelo de raciocínio ou para uma pessoa, nunca desce · fonte: [[cerebros_referencias/Jev_TypeSafe/frameworks/04-confianca-e-limiares#Cascata (System 1 para System 2)|Cascata]]
- **Se** a confiança veio alta **então** não trate como prova nem como permissão para agir: vale em lote, é consultiva até você medir no seu caso e pede checagem semântica depois · fonte: [[cerebros_referencias/Jev_TypeSafe/frameworks/04-confianca-e-limiares#Cuidados|Cuidados com a confiança]]
- **Se** o Jev entra num fluxo que já funciona **então** deixe fallback para a regra antiga e logue state, perguntas e probabilidades, porque ele não explica as decisões · fonte: [[cerebros_referencias/Jev_TypeSafe/frameworks/05-padroes-de-fluxo#Regras que valem para todos os padrões|Regras dos padrões]]
- **Se** o state pode levar dado pessoal **então** filtre antes com um classificador local: a TypeSafe retém o state, zero retenção só no Enterprise, e perguntar ao Jev "isso é privado?" já vaza o dado · fonte: [[cerebros_referencias/Jev_TypeSafe/frameworks/08-limites-criticas-e-concorrentes#Críticas que procedem|Críticas que procedem]]
- **Se** toda mensagem que chega iria para uma LLM **então** ponha o Jev na frente como porteiro: "ok, obrigado" e 👍 param ali e só pergunta de verdade sobe · fonte: [[cerebros_referencias/Jev_TypeSafe/frameworks/05-padroes-de-fluxo#1. Porteiro da LLM|Porteiro da LLM]]
- **Se** uma LLM escreve e o texto vai para fora **então** o Jev confere pontos fixos, como promessa, tom, dado pessoal e fonte, um por critério, e o duvidoso vai para fila humana · fonte: [[cerebros_referencias/Jev_TypeSafe/frameworks/05-padroes-de-fluxo#5. Fiscal de outra IA|Fiscal de outra IA]]
- **Se** a ideia é economizar token no Claude Code com plano fixo **então** não vale, porque a economia não volta; use como ferramenta que ele chama em tarefa grande, depois de rodar numa amostra e ver o custo · fonte: [[cerebros_referencias/Jev_TypeSafe/frameworks/06-jev-em-agentes-e-claude-code#Jev no Claude Code (o que vale e o que não vale)|Jev no Claude Code]]

## Ligações com outros cérebros
- Bruno Bracaioli: a probabilidade do Jev não é permissão para agir; o limiar escolhe o que sobe e a prévia com confirmação continua valendo em tudo que envia ou gasta · [[cerebros_referencias/Jev_TypeSafe/frameworks/04-confianca-e-limiares|Jev 04 Confiança]] x [[cerebros_referencias/Bruno_Bracaioli/frameworks/11-operacao-autonoma-e-gate-humano|Bruno 11 Gate humano]]
- Bruno Bracaioli: ele usa modelo barato para bot de WhatsApp; o porteiro do Jev corta antes disso, decidindo se o modelo precisa ser chamado · [[cerebros_referencias/Jev_TypeSafe/frameworks/05-padroes-de-fluxo|Jev 05 Padrões]] x [[cerebros_referencias/Bruno_Bracaioli/frameworks/10-mensageria-meta-e-whatsapp|Bruno 10 Mensageria]]
- Luiz Eduardo (Promovaweb): o canal dele mostra o Jev no n8n com Mautic (#J16); o trilho do fluxo (normalizar, fila, erro por código) vem do Luiz e a decisão de julgamento vem do Jev · [[cerebros_referencias/Jev_TypeSafe/frameworks/05-padroes-de-fluxo|Jev 05 Padrões]] x [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/03-arquitetura-n8n-queues-redis-rabbitmq|Promovaweb 03 n8n]]

## Ligações entre os temas

- **Perguntas pequenas** (fw 03) alimentam a **confiança** (fw 04): pergunta de um salto gera probabilidade mais confiável, e o limiar decide a ação.
- **Padrões de fluxo** (fw 05) e **agentes** (fw 06) são o mesmo gesto, montar o state, perguntar e ramificar, aplicado em lugares diferentes.
- **Custos** (fw 07) explicam o paradoxo de Jevons na prática: tarefas que nunca valeram a pena (dark data, classificar toda mensagem) passam a valer.
- **Limites** (fw 08) definem a fronteira com a LLM (fw 01): o que é texto, conta, multi-hop ou imagem volta para o modelo grande ou para o código.
