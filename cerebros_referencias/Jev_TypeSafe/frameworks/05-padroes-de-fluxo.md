---
tipo: framework
atualizado: 2026-10-23
---

# 05. Padrões de fluxo: onde o Jev entra numa automação

Voltar para [[cerebros_referencias/Jev_TypeSafe/PERFIL_E_FRAMEWORKS]].

## 1. Porteiro da LLM

O Jev fica na frente e decide se a LLM precisa ser chamada. "Ok, obrigado" e 👍 param ali; só pergunta de verdade vai para o modelo que escreve. 10 mil mensagens decididas por cerca de US$ 0,13 (#J05). No Persua, "o usuário está em dúvida?" baixo poupa uma geração (#J14). Analogia: o porteiro não conserta nada, decide quem sobe (#J15).

## 2. Sanduíche Jev, LLM, Jev

Jev na entrada classifica e roteia; a LLM gera a resposta já com os campos filtrados (nem precisa ler a mensagem original); o Jev na saída verifica e aceita ou manda regenerar, e depois classifica a resposta que o cliente devolve (#J03, #G07, #G10).

## 3. If inteligente (smart if statement)

Tudo no sistema que seria um `if`, mas que não dá para fazer de forma determinística: "a outra pessoa está pedindo uma ação?" mesmo sem ponto de interrogação; "a nova sugestão repete a anterior?" (#J14). Um classificador para cada regra, no lugar de um prompt com dez regras (#G04). Nome usado pela própria TypeSafe (#J05).

## 4. Portão único de triagem

Tudo que chega (bug, reclamação, feedback, lead, alerta) entra num lugar só e o Jev distribui para o agente, o workflow ou a pessoa certa (#J19). Status de pedido chama a ferramenta direto sem LLM; dúvida aberta vai para a LLM; cliente irritado vai para humano; jailbreak é bloqueado (#G11).

## 5. Fiscal de outra IA

A LLM escreve, o Jev confere pontos fixos: prometeu desconto? saiu do tom? vazou dado pessoal? cada afirmação bate com a fonte? O duvidoso vai para fila humana (#J05, #G11, #G14). Mais barato que LLM-as-judge e não compõe o erro de juízes empilhados (#G14). Um score por critério, como júri (#G18).

## 6. Dark data (o acumulado que ninguém leu)

Varrer o que nunca valeu jogar na LLM por custo: 3 anos de chamados, 15.000 avaliações (menos de R$ 0,50), 1.700 e-mails (US$ 0,18), e-mails antigos para achar leads perdidos e clientes para reativar (#J05, #G12). O fundador aponta esse e os coding agents como os usos que dão dinheiro pelo volume (#G01).

## 7. Tempo real

Decisões em menos de meio segundo viabilizam o que a LLM não acompanha: copiloto de reunião e de vendas (#J14, #J20), rotular o feed antes do post aparecer (#J03), moderação de live (#J05), busca do site que abre com os filtros certos (#J05), cortes de live (17 momentos pontuados em 3 s, #G12), jogos, voz e casa inteligente em 300 ms (#G11).

## 8. Enriquecimento contínuo de contato (CRM e marketing)

O fluxo do Luís (#J16): puxar o contato e a linha do tempo de atividades (e-mails, cliques, vídeo assistido) num JSON e perguntar estágio do relacionamento (`choice`), engajamento (`score`) e uma tag por interesse (`no`, com regra do tipo "uma abertura isolada de e-mail não conta como intenção"). Saída: tags automáticas, cartão andando no pipeline conforme a conversa ("manda o Pix" leva o cartão para fechamento), melhor dia e hora de follow-up, série temporal do score. Lead scoring BANT com quatro `score` de 0 a 3 e média ponderada no código (#J06).

## 9. Copiloto que só chama a LLM quando precisa

Arquitetura do Kelvin (#J20): transcrição, limpeza, **o Jev extrai, classifica e decide** (tipo de lead, intenção, dores, objeções, urgência, probabilidade de fechamento, "a pergunta foi respondida?"), regra de negócio no código (atualiza o CRM, dispara ação) e **só no fim a LLM** escreve a sugestão. Meta: de R$ 20 a 30 para R$ 5 por reunião.

## Regras que valem para todos os padrões

- **Fallback**: se o Jev falhar ou estourar o tempo, o fluxo segue com a regra antiga ou o modelo padrão. O Jev é melhoria sobre algo que já funciona (#J14, #G20).
- **Logue tudo** (state, perguntas, probabilidades): o Jev não explica as decisões, então a auditoria depende do log (#G20).
- **Comece pelo reversível** e pelo que se repete muito (#G05, #G20).
- **Dado sensível**: o state sai da sua máquina e a TypeSafe retém os dados (zero retenção só no Enterprise, #G25). Para PII, um classificador local antes (#G17).
