---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "15 - Funções Matemáticas e Estatísticas"
aulas: "#F092 a #F099"
atualizado: 2026-10-28
---
# Módulo 15 — Funções matemáticas e estatísticas

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

As funções de agregação básicas (SOMA, MULT, MÉDIA, MÁXIMO, MÍNIMO, MAIOR, MENOR), sempre aplicadas a uma tabela de vendas por funcionário e por mês (abril, maio e depois março), com a regra de ouro da sintaxe: **`:` quer dizer "até" e `;` quer dizer "e"**.

Base usada nas aulas: coluna B com o nome do funcionário (5 funcionários fictícios), colunas de vendas mensais preenchidas com ALEATÓRIO (por isso os números mudam a cada edição; F9 força o recálculo) e colunas de resultado à direita.

## Aulas

### #F092 — Função SOMA (7 min)
- **O que ensina:** a diferença entre **adição com operador** (`=C3+D3`) e a **função SOMA**; as várias formas de chegar na SOMA.
- **Sintaxe:** `SOMA(núm1; [núm2]; ...)` — cada argumento pode ser número, célula ou intervalo.
- **Fórmulas da aula:**
  ```
  =10+20                 → adição simples, não é a função SOMA
  =D3+D4                 → adição entre referências (resultado do exemplo: 86)
  =SOMA(D3;D4;D5)        → célula a célula, separadas por ;
  =SOMA(D3:D7)           → intervalo inteiro
  =SOMA(D3:D4;D6:D7)     → dois intervalos: "D3 até D4 E D6 até D7"
  ```
- **Formas de inserir:** digitar `=so`, escolher na lista e apertar **Tab** (ele recomenda sempre Tab: já abre o parêntese); atalho **Alt + =** (AutoSoma, seleciona o intervalo sozinho); guia Fórmulas > AutoSoma > Soma; Página Inicial > botão Σ; Inserir Função (fx) > "soma" > Ir > OK, que abre a caixa de argumentos; Fórmulas > Matemática e Trigonometria.
- **Replicar:** arrastar a alça de preenchimento (a referência muda: `C3:C7` vira `D3:D7` ao puxar para a direita) ou selecionar as células e **Ctrl + D** (preenche para baixo).
- **Pegadinhas e erros que ele aponta:**
  - Dois intervalos sem `;` entre eles dão erro; operador `+` não soma intervalos (`=D3:D4+D6:D7` não funciona como soma).
  - Se esquecer de fechar o parêntese, o Excel fecha sozinho ou oferece uma autocorreção (clicar Sim).
  - Com ALEATÓRIO na planilha, qualquer digitação recalcula tudo — não é erro da SOMA.
  - Ctrl + − (menos) exclui a coluna/linha selecionada.
- **No Google Sheets:** `SOMA` igual, com `;` na localidade Brasil. Não há Alt + = de AutoSoma; use o botão Σ (Funções) da barra ou digite. Ctrl + D funciona igual. (não citado no curso)

### #F093 — Operadores de subtração e divisão (1 min)
- **O que ensina:** o Excel **não tem função de subtração nem de divisão** (ele diz "até o momento"); usa-se operador.
- **Sintaxe:** `=A1-B1-C1` e `=A1/B1`.
- **Fórmulas da aula:**
  ```
  =C3-D3        → subtração
  =C3/D3        → divisão
  ```
- **Pegadinhas:** toda fórmula começa com `=`. O argumento dele para não existir "SUBTRAIR" (a partir do 3º número "vira soma porque menos com menos é mais") é confuso; na prática, para subtrair vários valores de um total use `=A1-SOMA(B1:B5)`.
- **No Google Sheets:** iguais. Sheets tem ainda `MENOS(a;b)` e `DIVIDIR(a;b)` como funções de dois argumentos. (não citado no curso)

### #F094 — Função MULT (1 min)
- **O que ensina:** multiplicar com `*` ou com a função MULT, que aceita intervalo.
- **Sintaxe:** `MULT(núm1; [núm2]; ...)` — mesma lógica da SOMA.
- **Fórmulas da aula:**
  ```
  =C3*D3          → operador
  =MULT(C3:E3)    → multiplica todos os valores do intervalo
  ```
- **Pegadinhas:** resultado grande aparece como `#####` — não é erro, é coluna estreita; **duplo clique na divisa do cabeçalho da coluna** ajusta a largura.
- **No Google Sheets:** `MULT` existe com o mesmo nome. (não citado no curso)

### #F095 — Função MÉDIA (2 min)
- **O que ensina:** média aritmética de um intervalo.
- **Sintaxe:** `MÉDIA(núm1; [núm2]; ...)` — com acento.
- **Fórmulas da aula:**
  ```
  =MÉDIA(C3;D3)    → abril e maio do funcionário 1
  =MÉDIA(C3:D3)    → forma preferida (intervalo) → R$ 32,00 no exemplo
  =MÉDIA(C3:D7)    → todos os valores → R$ 45,70
  ```
- **Outras formas:** selecionar o intervalo e ler a **barra de status** (canto inferior direito mostra Média, Contagem e Soma); Página Inicial > seta do Σ > Média; Fórmulas > AutoSoma > Média; Inserir Função.
- **Pegadinhas:** escrever sem acento não acha a função. Duplo clique na alça de preenchimento replica para as linhas de baixo.
- **No Google Sheets:** `MÉDIA` igual. A soma/média da seleção aparece no canto inferior direito (botão "Explorar"/resumo), com menu para trocar entre Soma, Média, Mín, Máx, Contagem. (não citado no curso)

### #F096 — Função MÁXIMO (1,7 min)
- **O que ensina:** maior valor de um intervalo. A tabela ganha a coluna de março (3 meses).
- **Sintaxe:** `MÁXIMO(núm1; [núm2]; ...)`.
- **Fórmulas da aula:**
  ```
  =MÁXIMO(C3:E3)   → maior venda dos 3 meses do funcionário 1 → 40 (maio)
  ```
- **Dica da barra de status:** por padrão só mostra Média, Contagem e Soma; **clique direito na barra de status** e marque **Máximo** e **Mínimo** para vê-los ao selecionar um intervalo. AutoSoma > Máximo calcula a coluna acima da célula ativa (no exemplo, coluna G → 74).
- **Pegadinhas:** não incluir a coluna de MÉDIA no intervalo do MÁXIMO/MÍNIMO — ela é derivada dos próprios meses.
- **No Google Sheets:** `MÁXIMO` igual. (não citado no curso)

### #F097 — Função MÍNIMO (2 min)
- **O que ensina:** menor valor de um intervalo.
- **Sintaxe:** `MÍNIMO(núm1; [núm2]; ...)`.
- **Fórmulas da aula:**
  ```
  =MÍNIMO(C3:E3)   → menor venda dos 3 meses (ex.: 48, em maio, para um funcionário)
  ```
- **Replicar:** selecionar a célula e as de baixo com **Shift + seta para baixo** e **Ctrl + D**.
- **Pegadinhas:** mesma regra — selecionar só os meses, não a média. Em planilha real os intervalos são maiores, mas a regra é a mesma.
- **No Google Sheets:** `MÍNIMO` igual. (não citado no curso)

### #F098 — Função MAIOR (2,4 min)
- **O que ensina:** diferença entre MÁXIMO e MAIOR: MÁXIMO só devolve o 1º maior; **MAIOR devolve o k-ésimo maior** (1º, 2º, 3º...).
- **Sintaxe:** `MAIOR(matriz; k)` — `matriz` = intervalo; `k` = posição (1 = maior, 2 = segundo maior...).
- **Fórmulas da aula:**
  ```
  =MAIOR(C3:E3;1)   → 40 (igual ao MÁXIMO)
  =MAIOR(C3:E3;2)   → 30
  =MAIOR(C3:E3;3)   → 24 (o último, pois só há 3 meses)
  ```
  Pela caixa Inserir Função, no outro intervalo do exemplo, o 2º maior deu 41.
- **Pegadinhas:** `k` não pode passar do número de valores do intervalo (com 3 meses, k máximo = 3; acima disso dá `#NÚM!` — não citado no curso).
- **No Google Sheets:** `MAIOR` igual. (não citado no curso)

### #F099 — Função MENOR (2,3 min)
- **O que ensina:** o k-ésimo menor valor; e uma dica de **congelar painéis**.
- **Sintaxe:** `MENOR(matriz; k)`.
- **Fórmulas da aula:**
  ```
  =MENOR(C3:E3;2)   → 30 (segundo menor; o primeiro menor é 24)
  ```
- **Dica de congelar:** Exibir > Congelar Painéis > **Congelar Primeira Coluna** congela a **primeira coluna visível na tela**. Se a coluna A (vazia) estiver visível, ela é que fica presa. Solução: descongelar, rolar até a coluna B (nomes) ser a primeira visível e só então congelar.
- **No Google Sheets:** `MENOR` igual. Congelar no Sheets é sempre a partir da coluna A (Ver > Congelar > até a coluna atual), não depende da rolagem. (não citado no curso)

## Tabela-resumo das funções do módulo

| Função | Sintaxe | Para quê |
| --- | --- | --- |
| SOMA | `SOMA(núm1; [núm2]; ...)` | Somar células e intervalos (atalho Alt + =) |
| `-` e `/` | `=A1-B1`, `=A1/B1` | Subtrair e dividir (não há função no Excel) |
| MULT | `MULT(núm1; [núm2]; ...)` | Multiplicar todos os valores de um intervalo |
| MÉDIA | `MÉDIA(núm1; [núm2]; ...)` | Média aritmética |
| MÁXIMO | `MÁXIMO(núm1; ...)` | Maior valor |
| MÍNIMO | `MÍNIMO(núm1; ...)` | Menor valor |
| MAIOR | `MAIOR(matriz; k)` | k-ésimo maior valor (ranking do topo) |
| MENOR | `MENOR(matriz; k)` | k-ésimo menor valor |

## Ideias-chave do módulo

- Leia toda fórmula em voz alta: `:` é "até", `;` é "e". `SOMA(D3:D4;D6:D7)` = "de D3 até D4 e de D6 até D7".
- Prefira selecionar o intervalo a clicar célula por célula; entre na função com Tab.
- Para conferir rápido sem fórmula, selecione e olhe a barra de status — e ligue Máximo e Mínimo nela com o clique direito.
- MÁXIMO/MÍNIMO respondem "qual o extremo"; MAIOR/MENOR com `k` respondem "quem está em 2º, 3º...".
- `#####` é coluna estreita, não erro: duplo clique na divisa da coluna.
- Nunca misture no intervalo uma coluna calculada (média, total) com os dados de origem.
