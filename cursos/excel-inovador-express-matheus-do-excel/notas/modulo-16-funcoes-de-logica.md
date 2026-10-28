---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "16 - Funções de Lógica"
aulas: "#F100 a #F105"
atualizado: 2026-10-28
---
# Módulo 16 — Funções de lógica

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

SE simples e SE aninhado ("composto") para classificar vendedores pela média de vendas, e as funções E e OU como testes lógicos — sozinhas devolvem VERDADEIRO/FALSO, dentro do SE devolvem o texto que você quiser.

Base usada nas aulas: coluna B com 5 funcionários fictícios, coluna F com a **média de vendas** (do módulo 15; valores do exemplo: 32; 39,99; 40; e dois acima de 40), coluna de **Status** para o resultado e, à direita, uma mini-tabela de critérios (N3 = "A", N4 = "B", N5 = "C"). Ele oculta as colunas de meses para focar só na média.

## Aulas

### #F100 — Função SE (simples) (7,4 min)
- **O que ensina:** classificar automaticamente: média ≥ 40 → vendedor tipo "A"; < 40 → tipo "B". Para ele, "uma das funções mais importantes do Excel".
- **Sintaxe:** `SE(teste_lógico; [valor_se_verdadeiro]; [valor_se_falso])`
  - `teste_lógico`: comparação que dá VERDADEIRO ou FALSO (`F3>=40`).
  - `valor_se_verdadeiro`: o que aparece se o teste passar.
  - `valor_se_falso`: o que aparece se não passar (o "único resultado possível" que sobra).
- **Fórmulas da aula:**
  ```
  =SE(F3>=40;"A";"B")          → 32 → B; 39,99 → B; 40 → A; acima de 40 → A
  =SE(F3>=40;$N$3;$N$4)        → mesmo resultado, buscando "A"/"B" nas células de critério
  ```
- **Pegadinhas e erros que ele aponta:**
  - Texto dentro de função vai **entre aspas** (`"A"`).
  - Ao trocar o texto por referência à célula de critério (N3, N4) e arrastar para baixo, as referências descem e o resultado vem **zerado**. É preciso **referência absoluta**: entrar na célula (F2, ou Fn + F2 no notebook), clicar na referência e apertar **F4 uma vez** → `$N$3`.
  - 39,99 não é ≥ 40: o teste é exato.
  - Dica extra: para ocultar colunas não contíguas, selecione um bloco, segure **Ctrl**, selecione o outro e clique direito > Ocultar.
- **No Google Sheets:** `SE` igual, F4 também alterna `$` (no Mac, Fn + F4 ou Cmd + T conforme o teclado). (não citado no curso)

### #F101 — SE composto (aninhado) (4 min)
- **O que ensina:** três faixas exigem **um SE dentro do outro**: > 40 → "A"; = 40 → "B"; < 40 → "C".
- **Sintaxe:** `SE(teste1; valor1; SE(teste2; valor2; valor_se_nenhum))`
- **Fórmulas da aula:**
  ```
  =SE(F3>40;$N$3;SE(F3=40;$N$4;$N$5))
  ```
  Resultado: as duas médias abaixo de 40 → C; a de exatamente 40 → B; as duas acima → A.
- **Pegadinhas e erros que ele aponta:**
  - Com 3 resultados, colocar "B" direto no `valor_se_falso` do primeiro SE não faz sentido: o falso do primeiro SE é o lugar do segundo SE.
  - O último caso (< 40) não precisa de teste: se não é maior nem igual, só pode ser menor.
  - **Feche um parêntese para cada SE**; o Excel colore os pares de parênteses (preto/vermelho) para conferir. Se faltar, ele oferece autocorreção.
  - Trancar com F4 todas as células de critério (N3, N4, N5) antes de arrastar.
- **No Google Sheets:** igual. Alternativa mais legível (Excel 2019/365 e Sheets): `=SES(F3>40;"A";F3=40;"B";VERDADEIRO;"C")`. (não citado no curso)

### #F102 — Função E (2,2 min)
- **O que ensina:** teste lógico que só é VERDADEIRO se **todas** as condições forem verdadeiras.
- **Sintaxe:** `E(lógico1; [lógico2]; ...)` — quantas condições quiser.
- **Fórmulas da aula:**
  ```
  =E(F3>40;F3<50)     → VERDADEIRO só para a média entre 40 e 50 (exclusive)
  ```
  32 → FALSO (falha no 1º teste); acima de 50 → FALSO (falha no 2º); exatamente 40 → FALSO, porque o teste é `>` e não `>=`. Trocando para `F3>=40`, o 40 vira VERDADEIRO.
- **Pegadinhas:** `>` ≠ `>=`. Se você altera a fórmula de uma única linha, aparece o **triângulo verde** de "fórmula inconsistente" com as vizinhas — é aviso, não erro.
- **No Google Sheets:** `E` igual. (não citado no curso)

### #F103 — SE com E (3,5 min)
- **O que ensina:** trocar o VERDADEIRO/FALSO do E por um texto útil, colocando o E como **teste lógico do SE**.
- **Sintaxe:** `SE(E(cond1; cond2); valor_se_verdadeiro; valor_se_falso)`
- **Fórmulas da aula:**
  ```
  =SE(E(F3>40;F3<50);"Vendeu";"Não vendeu")
  ```
  Só a média entre 40 e 50 mostra "Vendeu"; as demais, "Não vendeu".
- **Pegadinhas:** os parênteses do E fecham **antes** do `;` que leva ao valor_se_verdadeiro do SE. Ele mesmo errou na gravação esquecendo a célula na 2ª condição (`<50` sozinho): cada condição precisa repetir a referência (`F3<50`). Textos entre aspas.
- **No Google Sheets:** igual. (não citado no curso)

### #F104 — Função OU (1,6 min)
- **O que ensina:** VERDADEIRO se **pelo menos uma** condição for verdadeira.
- **Sintaxe:** `OU(lógico1; [lógico2]; ...)`
- **Fórmulas da aula:**
  ```
  =OU(F3=40;F3>40)    → 32 → FALSO; 39,99 → FALSO; 40 → VERDADEIRO; acima de 40 → VERDADEIRO
  ```
- **Pegadinhas:** didático, mas `OU(F3=40;F3>40)` equivale a `F3>=40`; o OU brilha quando as condições são de colunas diferentes (não citado no curso).
- **No Google Sheets:** `OU` igual. (não citado no curso)

### #F105 — SE com OU (2,1 min)
- **O que ensina:** OU como teste lógico do SE.
- **Sintaxe:** `SE(OU(cond1; cond2); valor_se_verdadeiro; valor_se_falso)`
- **Fórmulas da aula:**
  ```
  =SE(OU(F3=40;F3>40);"Vendeu";"Não vendeu")    → 39,99 → "Não vendeu"
  ```
- **Pegadinhas:** ele esqueceu a aspa de abertura de "Não vendeu" e o Excel ofereceu correção; aceitar a correção às vezes cola o texto sem espaço — revise depois.
- **No Google Sheets:** igual. (não citado no curso)

## Tabela-resumo das funções do módulo

| Função | Sintaxe | Para quê |
| --- | --- | --- |
| SE | `SE(teste; se_verdadeiro; se_falso)` | Devolver um valor ou outro conforme uma condição |
| SE aninhado | `SE(t1; v1; SE(t2; v2; v3))` | Três ou mais faixas/categorias |
| E | `E(cond1; cond2; ...)` | VERDADEIRO só se todas forem verdadeiras |
| OU | `OU(cond1; cond2; ...)` | VERDADEIRO se ao menos uma for verdadeira |
| SE + E / SE + OU | `SE(E(...); ...)`, `SE(OU(...); ...)` | Classificar com várias condições combinadas |

Operadores de comparação usados: `>`, `<`, `=`, `>=`, `<=` (e `<>` para "diferente", não citado no curso).

## Ideias-chave do módulo

- Monte o SE lendo em voz alta: "Se [teste], então [verdadeiro], senão [falso]". O `;` é o "então" e o "senão".
- Critérios em células separadas (N3, N4...) deixam a regra editável, mas exigem `$` (F4) antes de arrastar.
- No SE aninhado, o segundo SE ocupa o lugar do valor_se_falso; a última faixa não precisa de teste. Um `)` por SE.
- E = todas; OU = qualquer uma. Sozinhos dão VERDADEIRO/FALSO; dentro do SE viram texto legível.
- `>` e `>=` mudam o resultado na fronteira (o vendedor com exatamente 40): decida a regra antes de escrever.
- Texto dentro de fórmula sempre entre aspas duplas.
