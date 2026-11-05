---
name: estrategia-erico
description: Monta uma estratégia no método do Érico Rocha (Fórmula de Lançamento) para um cenário concreto, escolhendo o caminho pelas regras de decisão do cérebro dele. Use quando o Marcos Paulo disser "o que o Érico faria", "monta um lançamento", "qual tipo de lançamento", "quero fazer uma live ou evento", "monta o script de vendas", "como faço a régua do evento".
---

# Estratégia Érico

O método mora em `cerebros_referencias/Erico_Rocha/`. A árvore de decisão é a seção **Decisões** de `cerebros_referencias/Erico_Rocha/MAPA_MENTAL.md`; os tipos de lançamento estão na seção **Modos**. Esta skill não copia o método: lê a árvore, escolhe o caminho e abre só os frameworks indicados.

Os caminhos desta skill partem da raiz do repositório aberto; fora dele, use o checkout principal em `/Users/admcsm/orca/cerebro-geral-mp7`.

## Passos

1. **Diagnóstico.** Liste o que o pedido já diz. Pergunte, numa mensagem só, apenas o que mudaria a regra escolhida. Se o pedido já permite decidir, ou se o Marcos pedir para assumir, não pergunte: assuma o que faltar e liste as premissas no topo do plano. Pontos a cobrir:
   - objetivo (validar oferta, escalar, reativar base, gerar reuniões);
   - o que se vende, faixa de ticket e se a oferta já foi validada;
   - tamanho e temperatura da lista (inscritos, leads, clientes);
   - formato possível (live, webinário, série de aulas, reunião);
   - verba de tráfego e meta;
   - prazo e o que já existe (lista, provas, depoimentos, time).
2. **Decisão.** Leia as seções Decisões e Modos do mapa. Escolha o tipo de lançamento (ou "não lançar") e o fechamento (direto ou indireto) pelas regras, e diga quais regras usou e por quê. Se nenhuma casa, diga isso e marque a incerteza.
3. **Fonte.** Abra só os frameworks e seções que as regras escolhidas apontam. Para modelo adaptado à holding, consulte `cerebros_referencias/Erico_Rocha/aplicacao-participa.md` só nas seções pertinentes, buscando pelo título (o arquivo é grande; nunca abra inteiro).
4. **Casa.** Confira a estratégia da casa para o tema: a skill `cerebro-do-marcio`, se estiver disponível, e as regras da mensageria em `mensageria/CONTEXT.md` quando o tema for disparo. Se não der para consultar, escreva "estratégia da casa não conferida" e deixe `[X]` no que depender dela.
5. **Plano.** Entregue:
   - tipo de lançamento ou caminho escolhido e o porquê;
   - calendário em fases (captação, aquecimento, evento, carrinho ou reuniões, pós);
   - peças necessárias (promessa, árvore de objeções, CPLs ou aulas, script, régua de lembretes, recuperação), com modelos adaptados e `[X]` onde depende do playbook ou do jurídico;
   - verba calculada a partir da meta, se houver meta e verba;
   - alternativas descartadas e por quê;
   - fontes: os links dos frameworks usados;
   - riscos, checados em `cerebros_referencias/Erico_Rocha/frameworks/11-riscos-e-limites.md`.
6. **Quando mesclar.** Se o cenário é venda contínua, 1 a 1 ou abordagem no WhatsApp, avise que o Leandro Ladeira cobre isso de outro jeito e sugira a skill `conselho-de-especialistas`.

## Regras

- Só propõe. Nunca envia mensagem, nunca grava no CRM, nunca cria arquivo sem o Marcos pedir.
- Ticket alto de holding vai para fechamento indireto (aplicação, conversa, reunião), não para checkout.
- Holding é serviço jurídico e contábil: nada de garantia de resultado, depoimento sem autorização, escassez ou âncora falsa, divisão de honorários com quem não é advogado, grupo de WhatsApp que expõe telefones.
- Número do curso entra como referência marcada "(duvidoso)", nunca como meta.
- O que o curso marca como autopromoção ou pressão de compra não entra no plano.
- Se a estratégia da casa (cérebro do Márcio) contradisser o Érico, a da casa vale.
