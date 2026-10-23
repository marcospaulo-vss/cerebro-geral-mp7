---
tipo: framework
atualizado: 2026-10-23
---

# 02. Anatomia da chamada: state, perguntas e as três primitivas

Voltar para [[cerebros_referencias/Jev_TypeSafe/PERFIL_E_FRAMEWORKS]].

## As três partes

1. **state**: o contexto da decisão. Aceita string, array de strings ou objeto JSON aninhado (o mais comum em produção). Mande só o que a decisão precisa (#J09, #G18).
2. **questions**: uma lista de perguntas tipadas, cada uma com `type`, `instructions` e `criteria` (opções ou níveis, com descrição de cada um). Todas vão na mesma chamada e são avaliadas em paralelo (#J03, #J09).
3. **answers**: o valor escolhido, `probabilities` de cada opção e `confidence`. Sem texto, sem parse, sem JSON quebrado (#J09).

## As três primitivas e o comando de código equivalente

| Primitiva | O que devolve | Vira no código | Use quando |
| --- | --- | --- | --- |
| `no` (de Bernoulli) | Probabilidade de 0 a 1 de ser verdade | `if` | É sim ou não (#J08, #G01) |
| `choice` | Uma opção da lista, com a probabilidade de cada uma | `switch` em enum | Escolher entre categorias sem ordem (até 255 opções) (#G13) |
| `score` | Número contínuo sobre níveis ordenados (até 11 níveis, 0 a 10) e probabilidade por nível | ordenação ou limiar (maior que, menor que) | Dá para pôr num espectro (urgência, irritação, qualidade do lead) (#G13) |

Regra de escolha (#G13): é sim ou não, `no`; dá para ordenar num espectro, `score`; senão, `choice`.

**Detalhes que mudam resultado:**
- `score` é a soma de (índice do nível × probabilidade). Os níveis precisam estar em **ordem semântica** (0 cosmético, 1 quebrado, 2 bloqueante), senão o número não significa nada (#J08). Um 1,43 quer dizer "entre quebrado e bloqueante".
- `score` não é inteiro: não force para int ou float com Pydantic ou Instructor (fundador, #G01).
- Em `no` dá para descrever o que é sim e o que é não; em `choice`, cada opção pode ter descrição. Critérios mudam o resultado: "cachorro-quente é sanduíche?" foi de 58% para 77% com a definição de sanduíche (#J18); fatura falsa de 85% para 94% fraude colando os sinais de fraude (#G13).

## Exemplo de uma chamada (triagem de mensagem)

```json
{
  "model": "jev-1.13",
  "state": {
    "canal": "whatsapp",
    "mensagem": "Fui cobrado duas vezes, preciso resolver hoje",
    "historico_cliente": "cliente desde 2025, 3 compras"
  },
  "questions": [
    {"id": "time", "type": "choice", "instructions": "Qual time deve atender `mensagem`?",
     "criteria": {"financeiro": "cobrança, reembolso, nota fiscal", "suporte": "acesso, erro técnico", "comercial": "quer comprar ou tirar dúvida de produto", "nao_claro": "não dá para saber"}},
    {"id": "reembolso", "type": "no", "instructions": "O cliente está pedindo reembolso?"},
    {"id": "urgencia", "type": "score", "instructions": "Qual a urgência?",
     "criteria": ["pode esperar", "precisa de atenção", "urgente", "crítico"]}
  ]
}
```

Formato ilustrativo montado a partir dos vídeos (#J03, #J09, #G07, #G18); confira os nomes exatos dos campos na documentação ou na skill oficial antes de codar.

## Boas práticas de estrutura (fundador, #G01)

- Mande state, instruções e critérios como **JSON estruturado**, nunca como template de string nem system message ("variáveis globais nojentas").
- Referências entre crases (`` `mensagem` ``) para deixar claro a que a pergunta se refere; ele lê de forma literal.
- **State grande, muitas perguntas**: ponha um ID em cada mensagem do state e faça uma pergunta por ID. Você paga o state uma vez.
- Agrupe as perguntas: 13 perguntas separadas levaram 2,71 s; as 13 numa chamada, 0,27 s (#J15). "Três perguntas custam quase o mesmo tempo que uma" (#G17).

## Limites técnicos conhecidos

- Versão em produção: **Jev 1.13** (#G01, #G03).
- **Conferido no OpenRouter em 2026-10-23:** `typesafe/jev-1.13` (build 20260917), US$ 0,042 por milhão de entrada e saída zero, **contexto de 262 mil tokens** e entrada de **texto e imagem** (os vídeos falavam em 64 mil e só texto; a ficha mudou). Há também `typesafe/jev-router`, um roteador que escolhe modelo e esforço para cada pedido e cobra o preço do modelo escolhido.
- Contexto: cerca de 64 mil tokens (alguns citam 32 mil, #G20); a acurácia cai em entrada muito longa e todos os modelos de decisão degradam acima de uns 100 mil (#G16, #G18).
- Idioma: melhor em inglês. Português funciona, mas teste; traduzir antes é uma saída (#J13, #J15).
- Entrada muito curta (duas palavras) derruba a confiança (#G15).
- Sem seed, logo não é determinístico; a TypeSafe mira **consistência** (respostas parecidas para entradas parecidas). Rodadas repetidas variam 2 a 3% (#J16, #G01, #G13).
- O modelo não muda depois de publicado, mas não há promessa de suporte longo por versão (#G01).

## Acesso e setup

- **Console** console.typesafe.ai (lista de espera; liberações em cerca de um dia): playground com "run decision", chave de API, uso e docs com patterns e cookbooks (#J12, #J13, #G13).
- **OpenRouter** (sem lista de espera, endpoint compatível com a API da OpenAI) e **Vercel AI Gateway** (#J12, #G11, #G15).
- **Skill oficial para agentes**: no console, copie o prompt e cole no Claude Code; ou instale por `npx`. Ela ensina o agente a montar as chamadas. Agentes de código não conhecem o Jev de fábrica (#J06, #J13, #G05, #G13).
- **SDK** próprio (importa `choice`, `no`, `score`; volta objeto tipado; há um "inspector") e integrações: middleware do LangChain (`langchain-typesafe`, `TypeSafeClassifier`), Pydantic AI, plugin oficial do OpenClaw, plugin comunitário do Hermes (#J15, #G11, #G16, #G19).
- **Chave sempre no servidor**, nunca no navegador ou no app (#J13, #J14).
