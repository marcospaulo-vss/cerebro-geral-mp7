---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "17 - Biblioteca de Funções (parte 1)"
aulas: "#F106 a #F121"
atualizado: 2026-10-28
---
# Módulo 17 — Biblioteca de funções (parte 1)

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

Funções do dia a dia além do básico: contar, calcular entre abas (inclusive referência 3D), espelhar tabela com TRANSPOR, esconder erro com SEERRO, ranquear com ORDEM.EQ, arredondar de verdade (ARRED, INT, TRUNCAR), multiplicar e somar de uma vez (SOMARPRODUTO) e a família condicional SOMASE/MÉDIASE/CONT.SE e suas versões com vários critérios (SOMASES/MÉDIASES/CONT.SES).

Bases usadas:
- **Vendas por estado (F107–F108):** abas idênticas "São Paulo", "Rio de Janeiro", "Minas Gerais" e uma aba de consolidação, todas com o mesmo layout (C3 = vendas de março do funcionário 1; 30 em cada estado).
- **Lista de compras (F110–F114):** item, valor total do pacote, unidades a comprar, preço unitário, valor final (14 itens).
- **Vendedores por categoria (F115–F121):** 52 linhas (linhas 3 a 54) com nome, categoria A/B/C, estado (SP/RJ/MG) e valor de venda; mini-tabela de critérios à direita (G3 = categoria, H3 = estado).

## Aulas

### #F106 — Funções de contagem (2,3 min)
- **O que ensina:** três contagens básicas.
- **Sintaxe:**
  - `CONT.NÚM(valor1; ...)` — conta só células com **número**.
  - `CONT.VALORES(valor1; ...)` — conta células **não vazias** (texto ou número).
  - `CONTAR.VAZIO(intervalo)` — conta células **vazias**.
- **Fórmulas da aula:**
  ```
  =CONT.NÚM(C3:C7)        → 5 (cinco valores numéricos)
  =CONT.VALORES(B3:B7)    → 5 (cinco nomes)
  =CONTAR.VAZIO(C3:C7)    → 2 (depois de apagar dois dados)
  ```
- **Pegadinhas:** o nome muda de padrão — `CONT.` nas duas primeiras, `CONTAR.VAZIO` na terceira. A barra de status também mostra "Contagem" (que é a do CONT.VALORES).
- **No Google Sheets:** `CONT.NÚM`, `CONT.VALORES` e `CONTAR.VAZIO` existem com os mesmos nomes. (não citado no curso)

### #F107 — Cálculos em diferentes planilhas (3,3 min)
- **O que ensina:** referenciar células de outras abas e editar várias abas de uma vez.
- **Sintaxe:** `'Nome da Aba'!Célula` — aspas simples quando o nome tem espaço; `!` indica "outra planilha".
- **Fórmulas da aula:**
  ```
  ='São Paulo'!C3+'Rio de Janeiro'!C3+'Minas Gerais'!C3   → 90 (30 + 30 + 30)
  ```
  Arrastando para a direita e para baixo, preenche a tabela consolidada.
- **Agrupar abas:** segure **Ctrl** e clique nas abas (São Paulo, Rio de Janeiro, Minas Gerais) — elas ficam agrupadas e o que você faz numa (apagar linhas, Limpar Tudo com a borracha, ajustar altura) acontece em todas. Clique numa aba fora do grupo para desagrupar.
- **Pegadinhas:** com abas agrupadas, toda edição vale para todas — desagrupe antes de voltar a digitar. (A frase "você tem que apagar uma por uma" na transcrição deve ser "não tem que", pelo contexto — transcrição incerta.)
- **No Google Sheets:** referência igual (`'São Paulo'!C3`). **Não existe** agrupar abas para edição simultânea. (não citado no curso)

### #F108 — Cálculos com referência 3D (2 min)
- **O que ensina:** somar a mesma célula em um bloco de abas sem clicar uma por uma.
- **Sintaxe:** `SOMA('PrimeiraAba:ÚltimaAba'!Célula)`
- **Fórmulas da aula:**
  ```
  =SOMA('São Paulo:Minas Gerais'!C3)    → 90
  ```
  Montagem: `=SOMA(`, Tab, clique na aba São Paulo, **Shift + clique** na última aba, clique em C3, Enter.
- **Pegadinhas e erros que ele aponta:**
  - Só funciona com **função** (SOMA), não com o operador `+`.
  - Qualquer aba colocada **entre** a primeira e a última entra no cálculo.
  - **Todas as abas precisam ter o mesmo layout.** Ele recortou a tabela de uma aba para outro lugar e o total caiu de 90 para 60; Ctrl + Z voltou.
- **No Google Sheets:** **não existe referência 3D.** Use soma explícita (`='São Paulo'!C3+'Rio de Janeiro'!C3+...`) ou `=SOMA('São Paulo'!C3;'Rio de Janeiro'!C3;'Minas Gerais'!C3)`. (não citado no curso)

### #F109 — Função TRANSPOR (4,8 min)
- **O que ensina:** girar linhas ↔ colunas **mantendo vínculo** com a origem (diferente do Colar Especial > Transpor, que cola uma cópia estática).
- **Sintaxe:** `TRANSPOR(matriz)` — único argumento.
- **Fórmulas da aula:**
  ```
  =TRANSPOR(B2:E7)    → tabela de 6 linhas × 4 colunas vira 4 linhas × 6 colunas
  ```
  Forma 1 (Excel 365, matriz dinâmica): digitar em B14 e Enter; o resultado "espalha".
  Forma 2 (matricial clássica): **selecionar antes** o destino com as dimensões invertidas (4 linhas × 6 colunas — a Caixa de Nome mostra "4L x 6C" enquanto você arrasta), digitar `=TRANSPOR(B2:E7)` e apertar **Ctrl + Shift + Enter**. O Excel mostra `{=TRANSPOR(B2:E7)}`.
- **Pegadinhas e erros que ele aponta:**
  - A função **não traz formatação**: use o **Pincel de Formatação** a partir da tabela original.
  - Forma 1: se alguém digitar dentro da área do resultado, a função quebra (no 365 vira `#DESPEJAR!`).
  - Forma 2 protege: tentar alterar ou apagar uma célula dá "não é possível alterar parte de uma matriz".
  - As chaves `{ }` **não se digitam**: só aparecem com Ctrl + Shift + Enter.
  - Alterar ou apagar na origem reflete na cópia transposta.
- **No Google Sheets:** `=TRANSPOR(B2:E7)` espalha sozinho (sem Ctrl + Shift + Enter); se houver dado no caminho dá `#REF!`. Também existe Colar especial > Transposto. (não citado no curso)

### #F110 — Função SEERRO (4,4 min)
- **O que ensina:** trocar um valor de erro (`#DIV/0!`, `#N/D`, `#VALOR!`...) por algo apresentável.
- **Sintaxe:** `SEERRO(valor; valor_se_erro)` — `valor` é a conta/fórmula original; `valor_se_erro` é o que mostrar se ela der erro.
- **Fórmulas da aula:**
  ```
  =C3/D3                → preço unitário = 200 / 5 = 40 (desodorante)
                         → linhas com unidade zerada dão #DIV/0!
  =SEERRO(C3/D3;"-")    → mostra "-" onde daria erro
  ```
  O total (SOMA da coluna) volta a funcionar, porque SOMA ignora o texto "-" (com `#DIV/0!` no intervalo a SOMA também daria erro).
- **Pegadinhas:** não precisa reescrever: entre na célula e digite `SEERRO(` entre o `=` e a conta, depois `;"-")`. Texto entre aspas. SEERRO esconde **qualquer** erro, inclusive os que você gostaria de ver (comentário: não citado no curso).
- **No Google Sheets:** `SEERRO` igual; o 2º argumento é opcional (vazio se omitido). (não citado no curso)

### #F111 — Função ORDEM / ORDEM.EQ (4 min)
- **O que ensina:** posição (ranking) de um número dentro de uma lista.
- **Sintaxe:** `ORDEM.EQ(núm; ref; [ordem])`
  - `núm`: o valor a ranquear.
  - `ref`: a lista toda (travar com `$` ou usar a coluna inteira).
  - `ordem`: `0` ou omitido = **decrescente** (maior = 1º); `1` = **crescente** (menor = 1º).
  - `ORDEM(...)` é a versão para Excel 2007 ou anterior.
- **Fórmulas da aula:**
  ```
  =ORDEM.EQ(C3;C:C;0)   → item de 200 → 10º; o de 10.000 (colchão) → 1º
  =ORDEM.EQ(C3;C:C;1)   → crescente: o de 10.000 vira 14º (último de 14 itens)
  ```
- **Pegadinhas:** **empates recebem a mesma posição e a seguinte é pulada**: os dois itens de 200 ficam em 10º, não existe 11º, o de 199 vem em 12º. Na crescente, os dois 200 dividem o 4º e pula para o 6º. Se a célula vier com formato contábil herdado, troque para Geral.
- **No Google Sheets:** `ORDEM.EQ` e `ORDEM` existem; mesmo comportamento com empates. (não citado no curso)

### #F112 — Função ARRED (e arredondar para cima/baixo) (8 min)
- **O que ensina:** arredondar o **valor de fato**, e não só a aparência.
- **Sintaxe:**
  - `ARRED(núm; núm_dígitos)` — regra escolar: 5 ou mais sobe, 4 ou menos mantém.
  - `ARREDONDAR.PARA.CIMA(núm; núm_dígitos)` — sempre sobe.
  - `ARREDONDAR.PARA.BAIXO(núm; núm_dígitos)` — sempre desce.
  - `núm_dígitos`: casas decimais desejadas (0 = inteiro).
- **Fórmulas da aula** (número base ~12,24..., em H3 — valores exatos falados com transcrição incerta):
  ```
  =ARRED(H3;2)                    → 12,24; se a 3ª casa virar 5 ou mais → 12,25
  =ARRED(H3;1)                    → 12,2 (em formato contábil aparece 12,20)
  =ARRED(H3;0)                    → 12; com 12,5 ou 12,6 → 13
  =ARREDONDAR.PARA.CIMA(H3;0)     → 13
  =ARREDONDAR.PARA.CIMA(H3;1)     → 12,3 (de 12,2...)
  =ARREDONDAR.PARA.CIMA(H3;2)     → 12,25 (de 12,24...)
  =ARREDONDAR.PARA.BAIXO(H3;0)    → 12
  =ARRED(C3*D3;0)                 → valor final da lista de compras sem centavos
  ```
- **Pegadinhas e erros que ele aponta:**
  - Formato contábil sempre mostra 2 casas (preenche com 0) — o zero extra é formatação.
  - **Diminuir casas decimais** (Página Inicial > Número) muda só a **aparência**; o valor guardado continua com centavos e entra assim nas contas. Para tirar de verdade, use ARRED com 0.
- **No Google Sheets:** `ARRED`, `ARREDONDAR.PARA.CIMA` e `ARREDONDAR.PARA.BAIXO` existem com os mesmos nomes. (não citado no curso)

### #F113 — Funções INT e TRUNCAR (2,7 min)
- **O que ensina:** cortar a parte decimal; a diferença aparece nos **negativos**.
- **Sintaxe:**
  - `INT(núm)` — arredonda **para baixo** até o inteiro (em direção a −∞).
  - `TRUNCAR(núm; [núm_dígitos])` — **remove** a parte decimal (em direção a zero); opcionalmente mantém `núm_dígitos` casas.
- **Fórmulas da aula:**
  ```
  =INT(12,2445)       → 12
  =TRUNCAR(12,2445)   → 12
  =INT(-12,2445)      → -13   (o inteiro "mais baixo")
  =TRUNCAR(-12,2445)  → -12   (só tira os decimais)
  ```
- **Pegadinhas:** para positivos, INT = TRUNCAR; para negativos, não. Em valores financeiros negativos (estornos, saldos), TRUNCAR costuma ser o esperado.
- **No Google Sheets:** `INT` e `TRUNCAR` iguais. (não citado no curso)

### #F114 — Função SOMARPRODUTO (3,5 min)
- **O que ensina:** multiplicar linha a linha duas (ou mais) colunas e somar tudo, sem coluna auxiliar.
- **Sintaxe:** `SOMARPRODUTO(matriz1; [matriz2]; ...)` — matrizes do mesmo tamanho.
- **Fórmulas da aula:**
  ```
  Jeito longo: =C3*D3 em cada linha (40 × 5 = 200) e depois somar a coluna → R$ 5.663
  =SOMARPRODUTO(C3:C16;D3:D16)    → R$ 5.663 direto (preço unitário × unidades)
  ```
- **Pegadinhas:** se selecionar a **coluna inteira** e houver linha de total ou outros números abaixo, eles entram na conta — nesses casos, selecione só o intervalo de dados.
- **No Google Sheets:** `SOMARPRODUTO` igual. (não citado no curso)

### #F115 — Função SOMASE (8,2 min)
- **O que ensina:** somar só as linhas que atendem **um** critério (venda total por categoria A, B, C numa lista embaralhada de 52 linhas).
- **Sintaxe:** `SOMASE(intervalo; critérios; [intervalo_soma])`
  - `intervalo`: onde procurar o critério (coluna da categoria).
  - `critérios`: o que procurar (célula com "A" ou o texto `"A"`).
  - `intervalo_soma`: o que somar (coluna de vendas). **Vem por último.**
- **Fórmulas da aula:**
  ```
  =SOMASE($C$3:$C$54;G3;$E$3:$E$54)    → soma das vendas da categoria em G3
  ```
  Arrastando para baixo, G3 vira G4 (B) e G5 (C).
- **Como o Excel pensa (como ele explica):** percorre a coluna C; cada vez que acha "A", olha para o lado na coluna E e acumula.
- **Pegadinhas e erros que ele aponta:**
  - Se arrastar sem travar, os intervalos descem (C4:C55, C5:C56...) e linhas do topo deixam de ser somadas. **Trave os dois intervalos com F4** (`$C$3:$C$54`, `$E$3:$E$54`) e **deixe o critério solto** (G3) para ele descer.
  - Atalho para selecionar até o fim dos dados: **Ctrl + Shift + seta para baixo**.
  - Para 2 ou mais critérios, não é SOMASE: é SOMASES (F118).
- **No Google Sheets:** `SOMASE` igual. (não citado no curso)

### #F116 — Função MÉDIASE (5,7 min)
- **O que ensina:** mesma lógica do SOMASE, mas tira a **média** (média de vendas por categoria).
- **Sintaxe:** `MÉDIASE(intervalo; critérios; [intervalo_média])`
- **Fórmulas da aula:**
  ```
  =MÉDIASE(C:C;G3;E:E)                     → coluna inteira: não precisa trancar
  =MÉDIASE($C$3:$C$54;G3;$E$3:$E$54)       → com intervalo: precisa trancar início E fim
  ```
- **Pegadinhas e erros que ele aponta:**
  - Com **coluna inteira** (`C:C`), não há o que travar — arraste à vontade.
  - Com intervalo, travar só o início (`$C$3:C54`) ou só o fim (`C3:$C$54`) não basta: um lado anda e linhas ficam de fora. Trave os dois.
  - O critério (G3) nunca se trava, senão todas as linhas calculam só a categoria A.
  - Acentue: `MÉDIASE`, senão a função não aparece.
- **No Google Sheets:** `MÉDIASE` igual; coluna inteira escreve-se `C:C` também. (não citado no curso)

### #F117 — Função CONT.SE (2,2 min)
- **O que ensina:** contar quantas vezes um critério aparece.
- **Sintaxe:** `CONT.SE(intervalo; critérios)`
- **Fórmulas da aula:**
  ```
  =CONT.SE(C:C;G3)    → A: 22 · B: 16 · C: 14 (total 52)
  ```
- **Pegadinhas:** com coluna inteira, nada a travar. Se aparecer `#NOME?`, a função foi digitada incompleta — corrija na barra de fórmulas.
- **No Google Sheets:** `CONT.SE` igual. (não citado no curso)

### #F118 — Função SOMASES (6,7 min)
- **O que ensina:** somar com **dois ou mais critérios** (categoria **e** estado).
- **Sintaxe:** `SOMASES(intervalo_soma; intervalo_critérios1; critérios1; [intervalo_critérios2; critérios2]; ...)`
- **Fórmulas da aula** (nesta base: B = categoria, C = estado, E = vendas):
  ```
  =SOMASES(E:E;B:B;G3;C:C;H3)    → categoria A em São Paulo → R$ 646,00
                                  → (linha seguinte) categoria B no Rio de Janeiro → R$ 263,00
  ```
- **Pegadinhas e erros que ele aponta:**
  - **Ordem invertida em relação ao SOMASE:** no SOMASES o intervalo de soma vem **primeiro**; no SOMASE vem **por último**.
  - Os critérios vêm sempre em **pares** (intervalo; critério). Dá para encadear critério 3, 4...
  - Quem não atende a todos é descartado (um A do Rio não entra na soma de A + SP).
  - Com colunas inteiras, não precisa trancar; G3 e H3 descem juntos.
- **Exercício proposto:** montar mini-tabelas com as 3 categorias × 3 estados (SP, RJ, MG) e calcular cada combinação.
- **No Google Sheets:** `SOMASES` igual, mesma ordem de argumentos. (não citado no curso)

### #F119 — Função MÉDIASES (2,6 min)
- **O que ensina:** média com vários critérios.
- **Sintaxe:** `MÉDIASES(intervalo_média; intervalo_critérios1; critérios1; [intervalo_critérios2; critérios2]; ...)`
- **Fórmulas da aula:**
  ```
  =MÉDIASES(E:E;B:B;G3;C:C;H3)   → média da categoria A em SP; nas linhas abaixo, B/RJ e C/MG
  ```
- **Pegadinhas:** na lista de autocompletar aparecem MÉDIASE e MÉDIASES em sequência — escolha a segunda. Intervalo da média vem primeiro (igual ao SOMASES). Com intervalo em vez de coluna, travar.
- **No Google Sheets:** `MÉDIASES` igual. (não citado no curso)

### #F120 — Função CONT.SES (4 min)
- **O que ensina:** contar linhas que atendem a todos os critérios.
- **Sintaxe:** `CONT.SES(intervalo_critérios1; critérios1; [intervalo_critérios2; critérios2]; ...)` — **não tem intervalo de soma/média**: começa direto pelo primeiro par.
- **Fórmulas da aula:**
  ```
  =CONT.SES(B:B;G3;C:C;H3)   → A em SP: 12 · B no RJ: 4 · C em MG: 3
  ```
- **Pegadinhas:** se a célula herdar formato contábil, o número aparece como moeda — mude para Geral.
- **No Google Sheets:** `CONT.SES` igual. (não citado no curso)

### #F121 — SOMASES com teste lógico (3,4 min)
- **O que ensina:** usar uma **comparação como critério** (somar só vendas acima de R$ 70) além de categoria e estado.
- **Sintaxe:** o critério de comparação vai **entre aspas**: `">70"`, `">=70"`, `"<50"`, `"<>SP"`.
- **Fórmulas da aula:**
  ```
  =SOMASES(E:E;B:B;G3;C:C;H3;E:E;">70")
  =SOMASES(E:E;B:B;G3;C:C;H3;E:E;">=70")   → variante "maior ou igual"
  ```
  A mesma coluna E aparece duas vezes: como intervalo de soma e como intervalo do 3º critério. Um vendedor A de SP com R$ 50 é pulado.
- **Pegadinhas e erros que ele aponta:**
  - `E:E;>70` sem aspas **dá erro**: o operador e o número precisam estar juntos entre aspas duplas.
  - Ele fala ora "maior que", ora "maior ou igual a 70" — escolha conscientemente `>` ou `>=`.
  - Para comparar com um valor que está numa célula, concatene com `&`: `">"&J1` (não citado no curso).
- **No Google Sheets:** igual, inclusive `">70"` e `">"&J1`. (não citado no curso)

## Tabela-resumo das funções do módulo

| Função | Sintaxe | Para quê |
| --- | --- | --- |
| CONT.NÚM | `CONT.NÚM(valor1; ...)` | Contar células com número |
| CONT.VALORES | `CONT.VALORES(valor1; ...)` | Contar células não vazias |
| CONTAR.VAZIO | `CONTAR.VAZIO(intervalo)` | Contar células vazias |
| Ref. outra aba | `'Aba'!C3` | Usar dado de outra planilha |
| Ref. 3D | `SOMA('Aba1:AbaN'!C3)` | Somar a mesma célula num bloco de abas (só Excel) |
| TRANSPOR | `TRANSPOR(matriz)` | Girar linhas/colunas mantendo vínculo |
| SEERRO | `SEERRO(valor; valor_se_erro)` | Trocar erro por texto/valor |
| ORDEM.EQ | `ORDEM.EQ(núm; ref; [0/1])` | Posição no ranking (0 = decrescente) |
| ARRED | `ARRED(núm; dígitos)` | Arredondar de verdade |
| ARREDONDAR.PARA.CIMA / .BAIXO | `(núm; dígitos)` | Sempre para cima / para baixo |
| INT | `INT(núm)` | Inteiro para baixo (−12,2 → −13) |
| TRUNCAR | `TRUNCAR(núm; [dígitos])` | Cortar decimais (−12,2 → −12) |
| SOMARPRODUTO | `SOMARPRODUTO(m1; m2; ...)` | Σ de preço × quantidade sem coluna auxiliar |
| SOMASE | `SOMASE(intervalo; critério; intervalo_soma)` | Somar com 1 critério |
| MÉDIASE | `MÉDIASE(intervalo; critério; intervalo_média)` | Média com 1 critério |
| CONT.SE | `CONT.SE(intervalo; critério)` | Contar com 1 critério |
| SOMASES | `SOMASES(int_soma; int1; crit1; int2; crit2; ...)` | Somar com vários critérios |
| MÉDIASES | `MÉDIASES(int_média; int1; crit1; ...)` | Média com vários critérios |
| CONT.SES | `CONT.SES(int1; crit1; int2; crit2; ...)` | Contar com vários critérios |

## Ideias-chave do módulo

- **SE singular vs SES plural:** no SOMASE/MÉDIASE o intervalo a calcular vem **por último**; no SOMASES/MÉDIASES vem **primeiro**. CONT.SE/CONT.SES não têm intervalo de cálculo.
- **Travar ou usar coluna inteira:** com intervalo, trave início e fim (`$C$3:$C$54`); com `C:C`, não precisa. A célula de critério nunca se trava.
- **Critério com operador vai entre aspas** (`">70"`); para comparar com célula, `">"&J1`.
- **Formatação não é valor:** diminuir casas decimais só esconde centavos; ARRED, INT e TRUNCAR mudam o número de fato. INT e TRUNCAR divergem nos negativos.
- **Referência 3D e agrupar abas exigem layouts idênticos** — e não existem no Google Sheets; lá, some aba por aba.
- **SEERRO no fim, não no começo:** monte e confira a conta, depois envolva com SEERRO para limpar `#DIV/0!` e similares sem esconder erros reais durante a construção.
