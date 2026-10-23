---
tipo: framework
atualizado: 2026-10-23
---

# 04. Confiança e limiares: o que fazer com a probabilidade

Voltar para [[cerebros_referencias/Jev_TypeSafe/PERFIL_E_FRAMEWORKS]].

## Por que isso é o coração do Jev

O LLM responde com a mesma segurança quando acerta e quando chuta; peça a confiança duas vezes e ele diz 95, depois 89, 93 (#J04, #J05). O número que ele escreve "é só texto gerado" (#G15). O Jev foi treinado (RLCD) para que **90% signifique acertar cerca de 9 em 10**, e isso deixa o seu código decidir com base na incerteza (#J08, #G07).

Por que o LLM perde isso: modelos pré-treinados são razoavelmente calibrados; o RLHF (o juiz de treino pune a dúvida, efeito parecido com GANs) e o RLVR destroem a calibração. O RLCD recupera e amplia a partir da calibração do pré-treino (fundador, #G01, #G03).

## A política de três faixas

| Faixa | Ação | Exemplo |
| --- | --- | --- |
| Alta | Age sozinho | Acima de 0,9 vai direto para a fila de reembolso (#G07) |
| Média | Cautela: modelo maior decide, usuário confirma, revisão humana ou pedir mais dados | 0,1 a 0,9 vai para humano (#G07); 0,5 a 0,9 pede confirmação na transferência (#J12) |
| Baixa | Não age; humano ou ignora | Abaixo de 0,1 ignora (#G07) |

## Como escolher o limiar

- **Não existe limiar universal.** Ajuste ao custo do erro de cada ação: ver saldo aceita 0,5; aprovar transferência só acima de 0,9 (#J12).
- **Quanto mais caro o erro, mais alto o limiar.** Como a probabilidade é calibrada, o limiar diz mais ou menos com que frequência o caminho automático vai errar (#G07).
- **Pense em falso positivo x falso negativo.** Errou um e-mail de investidor? Baixe o limiar: "aceito falso positivo, não aguento falso negativo" (fundador, #G04).
- **O limiar pode variar com o contexto**: valor do cliente, ocupação da equipe no momento (#G03); fragmentos curtos baixam o limiar de 0,9 para 0,7 no Persua (#J14).
- **Ação por faixa de `score`**: lead de 0 a 3; acima de 2,5 o fundador responde no dia, 1,5 a 2,5 vendedor na semana, abaixo resposta automática (#G13). Log de 0 a 3; acima de 2,5 aciona o plantão (#G13).
- **`choice` com top-1 apertado** (0,38 / 0,34 / 0,28) deve escalar mesmo tendo um vencedor (#G18). `no` perto de 0,5 é indecisão (#G18).

## Cascata (System 1 para System 2)

O Jev pega tudo; o que volta com confiança baixa ou média sobe para um modelo de raciocínio (esforço baixo ou médio) ou para uma pessoa. **Confiança baixa sobe de nível, nunca desce** (#G01, #G09, #G20, #G21). Proporção sugerida: dezenas de chamadas Jev para cada chamada de raciocínio (#G01).

## Cuidados

- **Calibração vale em lote, não para uma resposta isolada**: o limiar é filtro, não prova (#G20).
- **Teste a calibração no seu caso.** No teste do Anwar o Jev saiu menos calibrado que a regressão logística treinada no domínio (#J08). Trate a confiança como consultiva até medir (#G26).
- **Mantenha uma checagem semântica a jusante**: resposta que passa no tipo pode estar errada (#G26).
- **Confiança e probabilidade não são permissão para agir** (aviso do próprio plugin do OpenClaw, #J15).

## Como calibrar antes de ligar (eval em sombra, #G20)

1. Junte algumas centenas de decisões passadas com a resposta conhecida.
2. Rode o Jev sem agir e compare.
3. Olhe os desacordos (quase sempre é critério vago, não modelo quebrado) e reescreva.
4. Escolha os limiares olhando precisão e recall por classe, não só acurácia (com classe desbalanceada, dizer sempre "irrelevante" dá 90,6%, #G23).
5. Ligue começando pelas decisões reversíveis.
