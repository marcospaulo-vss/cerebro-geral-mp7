---
tipo: framework
curso: mastering-obsidian
tema: fluxo de captura e processamento (inbox, Readwise, Zettelkasten)
atualizado: 2026-10-19
---

# Fluxo de captura e processamento

O caminho de uma informação desde a captura até virar conhecimento próprio e ligado: captura rápida (inbox), fonte de terceiro guardada (referência), nota com as próprias palavras (literatura), ideia independente (permanente) e, se for o caso, peça publicada. Mais a rotina que impede o acúmulo: semanal, mensal e anual. Estrutura das pastas em [[cerebros_referencias/Especialistas_Obsidian/frameworks/01-estrutura-do-vault-e-mocs]]; modelos em [[cerebros_referencias/Especialistas_Obsidian/frameworks/03-templates-e-templater]]; consultas de fila em [[cerebros_referencias/Especialistas_Obsidian/frameworks/04-dataview-consultas-prontas]].

## Princípio

- "Sem a etapa de processamento você está só arquivando" (vídeo 30). Destacar não exige pensar; resumir e escrever o que aprendeu é que faz pensar (vídeo 31).
- Nota permanente nasce quando vários links já apontam para ela: "metade já está escrita" (vídeo 31).
- Só estudar o que vai aplicar logo; aquisição, aprendizado e prática juntos (vídeo 23).
- Revisão periódica é o que mantém o cofre vivo: órfãs todo mês (vídeo 9), revisão semanal (vídeos 8 e 16), metas do ano revistas todo mês (vídeo 26).

## As camadas, neste cérebro

| Camada (vídeo 31) | O que é | Onde mora aqui |
|---|---|---|
| Passageira | captura rápida, para apagar | [[inbox]], uma linha por item |
| Referência | fala ou texto de terceiro, sem opinião | transcrições de curso e de vídeo (ex.: os `Video_NN` desta pasta) |
| Literatura | o que eu tirei da fonte, com minhas palavras | `notas_curso/` dos cérebros de referência, notas de estudo em `cursos/` |
| Permanente | ideia independente, atômica, com link | `frameworks/` (técnica) e notas próprias em `notas/` e `conteudo/` |
| Publicada | peça montada com várias permanentes | `conteudo/`, propostas em `negocios/` |

## Passo a passo

### 1. Capturar (vídeos 4, 20, 30 e 31)

1. Pensamento, tarefa ou ideia solta: uma linha na [[inbox]], no formato que ela já define. Nada de lead (CLAUDE.md).
2. Material de terceiro: cai numa pasta de referência com a tag de fila. No vídeo 30, toda importação do Readwise nasce com `readwise-inbox`; aqui, usar `#processar` em transcrição ou nota importada que ainda não foi estudada.
3. Destaques de leitura: Kindle Highlights (vídeo 2) ou Readwise (vídeo 30), que exportam para uma pasta própria. Ambos ligam conta de terceiro: opcional.
4. Vídeo e áudio com tempo: anotação com marcação de tempo clicável (Memex no vídeo 4, PodNotes no vídeo 20). Para curso, a transcrição já cumpre esse papel.

### 2. Processar a fila (vídeos 30 e 31)

Para cada item com `#processar`:

1. Abrir a referência de um lado e a nota de literatura do outro.
2. Escrever "Resumo" e "Principais conclusões" com as próprias palavras; curto ("o máximo com o mínimo").
3. Ligar cada ponto à origem exata (`[[referência#Cabeçalho]]` ou `[[referência#^bloco]]`).
4. Criar links (mesmo vazios) para as ideias que aparecem; não escrever a permanente ainda.
5. Ligar a nota a um MOC ou `CONTEXT.md`.
6. Tirar a tag `#processar`.

### 3. Escrever a nota permanente (vídeo 31)

Quando um link vazio já tem várias notas apontando para ele:

1. Uma ideia só; cabe na tela sem rolar.
2. Compreensível para quem não leu as fontes.
3. Pelo menos um link para outra nota.
4. Cabeçalho `tipo` e `atualizado`.

### 4. Aprender e fixar (vídeo 23)

1. Projeto pequeno real (ex.: aplicar um capítulo do curso numa tarefa do Comercial).
2. Cada conceito novo vira nota e, no fim dela, cartões `o que faz;;como faz` (plugin Spaced Repetition, separador definido nas opções).
3. Revisar os cartões; ao errar, abrir a nota de origem pelo nome do arquivo.
4. Só cartão do que você mesmo precisou; nada de baralho de terceiro.

### 5. Rotina de revisão

| Quando | O quê | Origem |
|---|---|---|
| Diário (opcional) | nota do dia com "o que está na minha mente"; título que lembre o dia | vídeos 8 e 17 |
| Semanal | esvaziar a [[inbox]]; revisão semanal (realizado, melhorar, metas, gratidão, cor da semana) | vídeos 8 e 16; CLAUDE.md |
| Mensal | grafo com órfãs ligado (ou consulta de órfãs) e procurar ligações; notas paradas descem de ativo para inativo na Home; reler as metas do ano | vídeos 5, 9 e 26 |
| Anual | revisão anual: o que vale lembrar (links das 12 notas mensais), favoritos, o que aprendi, hábitos, relações, trabalho; no máximo três grandes metas, sobre o que se controla | vídeo 26 |

Hábito medido por média, não por sequência (vídeo 26); gráficos com o Tracker (vídeo 22).

## Quando usar

- Toda vez que entra material novo (curso, vídeo, livro, reunião resumida).
- Na revisão semanal, como checklist.
- Antes de escrever conteúdo: procurar o link com mais notas apontando para ele; é o tema mais maduro.

## Erros comuns

- Parar na captura: centenas de destaques que nunca mais são vistos (vídeos 30 e 31).
- Misturar a fala do autor com a própria opinião na mesma nota; perde-se o que é de quem (vídeo 31). Nos cérebros de referência, "Uso para o Marcos" separa as duas.
- Nota permanente longa, com várias ideias (vídeo 31).
- Forçar ligação de nota órfã: se não há conexão, esperar o mês seguinte (vídeo 9).
- Meta sobre o que não se controla (seguidores, vendas do mês) em vez do que se faz (vídeo 26).
- Transcrição bruta de reunião no cofre: entra só o resumo revisado (CLAUDE.md).
- Fila sem página que a mostre: a tag `#processar` só funciona com a consulta de fila do framework 04.

## Origem

Vídeos 2, 4, 5, 8, 9, 16, 17, 20, 22, 23, 26, 30 e 31. Detalhe por vídeo em [[cerebros_referencias/Especialistas_Obsidian/notas_curso/04-fluxos-de-uso-conteudo-diario-ia]].
