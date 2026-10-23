---
tipo: mapa-mental
atualizado: 2026-10-23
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

## Ligações entre os temas

- **Perguntas pequenas** (fw 03) alimentam a **confiança** (fw 04): pergunta de um salto gera probabilidade mais confiável, e o limiar decide a ação.
- **Padrões de fluxo** (fw 05) e **agentes** (fw 06) são o mesmo gesto, montar o state, perguntar e ramificar, aplicado em lugares diferentes.
- **Custos** (fw 07) explicam o paradoxo de Jevons na prática: tarefas que nunca valeram a pena (dark data, classificar toda mensagem) passam a valer.
- **Limites** (fw 08) definem a fronteira com a LLM (fw 01): o que é texto, conta, multi-hop ou imagem volta para o modelo grande ou para o código.
