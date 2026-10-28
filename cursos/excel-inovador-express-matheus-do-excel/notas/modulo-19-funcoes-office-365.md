---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "19 - Funções do Office 365"
aulas: "#F147 a #F156"
atualizado: 2026-10-28
---
# Módulo 19 — Funções do Office 365 (matriz dinâmica)

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

As funções de matriz dinâmica do Microsoft 365 (ÚNICO, CLASSIFICAR, FILTRO, PROCX) escrevem o resultado numa célula e "despejam" o resto sozinhas; combinadas (CLASSIFICAR(ÚNICO(...)), ÚNICO(FILTRO(...))) substituem filtro manual, remover duplicadas e PROCV, mas só funcionam onde também houver Microsoft 365.

## Aulas

### #F147 — O que você precisa saber antes de tudo

- **O que ensina:** o que são "funções do Office 365": funções que só existem na assinatura Microsoft 365 (não estão no Excel 2010/2013/2016/2019 de licença avulsa).
- **Sintaxe / passo a passo:**
  - Ver a versão: **Arquivo > Conta** → aparece "Produto de Assinatura Microsoft 365" ou a edição (2016, 2019 etc.). Os ícones novos dão uma pista, mas não é a forma certa.
  - Sem 365? Use alternativas dos outros módulos: no lugar do PROCX, **PROCV**; se não der PROCV, **ÍNDICE + CORRESP**; no lugar do ÚNICO, **Dados > Remover Duplicatas**.
- **Pegadinhas e erros que ele aponta:**
  - Arquivo feito em casa (365) e aberto no trabalho/faculdade sem 365 "dá pau": a função não calcula. Antes de usar, confira se quem vai receber a planilha tem 365.
  - Ele diz que não ganha nada indicando a assinatura (sem link na nota).
- **No Google Sheets:** não há divisão por versão: UNIQUE, SORT, FILTER e XLOOKUP existem para todos, de graça (não citado no curso). O Sheets aceita o nome da função em inglês e, com localidade Brasil, usa `;` como separador.

### #F148 — Como remover dados duplicados usando apenas a função ÚNICO

- **O que ensina:** tirar a lista sem repetição de uma coluna (ex.: quais países existem numa base de ~250 linhas de vendas).
- **Sintaxe / passo a passo:** `ÚNICO(matriz; [por_col]; [apenas_uma_vez])`. Nesta aula só o 1º argumento. Copie o título da coluna para o lado, escreva a fórmula embaixo, **Tab** para entrar na função, selecione o intervalo (clique na 1ª célula de dados + **Ctrl+Shift+↓**).
- **Fórmulas da aula:**
  ```
  =ÚNICO(D:D)          → traz "País" (o título) + os países + um 0 no fim (células vazias)
  =ÚNICO(D2:D251)      → só os países, sem título e sem 0
  ```
- **Pegadinhas e erros que ele aponta:**
  - Escreva **com acento** (`ÚNICO`); sem acento a função não aparece na lista.
  - Selecionar a coluna inteira traz o título e um **0** (representa vazio). O 0 também aparece se o intervalo tiver linha vazia. Para tirar a linha vazia da tabela: **Shift+Espaço** (seleciona a linha) e **Ctrl+−** (exclui).
  - Para apagar o resultado despejado, apague a **primeira célula** (onde está a fórmula); as outras são só o "derramamento".
  - **Use Formatar como Tabela:** dentro de uma Tabela o intervalo cresce sozinho; ao digitar um país novo na linha de baixo ele aparece na lista. Fora de tabela (ele converte com **Design da Tabela > Converter em Intervalo**), o intervalo fixo `O2:O251` não enxerga a linha 252 e o país novo não aparece.
- **No Google Sheets:** `=UNIQUE(D2:D)`. Intervalo aberto (`D2:D`) já pega linhas novas sem precisar de Tabela; o vazio vira linha em branco no resultado, não 0; filtre com `=UNIQUE(FILTER(D2:D;D2:D<>""))` (não citado no curso).

### #F149 — Entendendo os dois argumentos opcionais da função ÚNICO

- **O que ensina:** os argumentos entre colchetes (colchete = opcional) `[por_col]` e `[apenas_uma_vez]`.
- **Sintaxe / passo a passo:**
  - `por_col`: `0`/FALSO ou vazio = compara **linhas** (padrão); `1`/VERDADEIRO = compara **colunas** (tira colunas idênticas).
  - `apenas_uma_vez`: `0`/FALSO ou vazio = cada item distinto (padrão); `1`/VERDADEIRO = só os itens que aparecem **exatamente uma vez**.
  - VERDADEIRO vai **sem aspas**: é valor lógico, não texto.
- **Fórmulas da aula:**
  ```
  Exemplo 1: duas colunas idênticas (Brasil várias vezes, Argentina uma vez)
  =ÚNICO(B2:C8)        → 2 colunas: Brasil|Brasil e Argentina|Argentina (tira linhas repetidas)
  =ÚNICO(B2:C8;0)      → igual ao anterior
  =ÚNICO(B2:C8;1)      → 1 coluna só, porque as duas colunas são iguais
                          (troque um valor numa coluna e voltam as 2 colunas)

  Exemplo 2: uma coluna de países
  =ÚNICO(B2:B8;0;0)    → igual a =ÚNICO(B2:B8): Brasil, Argentina
  =ÚNICO(B2:B8;0;1)    → só Argentina (único que aparece 1 vez)
                          (incluir "México" uma vez → aparece; duplicar o México → some)
  ```
  (Intervalos ilustrativos; o vídeo não mostra os endereços exatos.)
- **Pegadinhas e erros que ele aponta:** o resultado respeita o formato da matriz: duas colunas selecionadas devolvem duas colunas. Os zeros finais não mudam nada; só o `1` muda o comportamento.
- **No Google Sheets:** `=UNIQUE(intervalo; por_coluna; exatamente_uma_vez)` com os mesmos dois opcionais (VERDADEIRO/FALSO) (não citado no curso).

### #F150 — Como classificar dados usando a função CLASSIFICAR

- **O que ensina:** pôr em ordem alfabética/crescente uma lista (ex.: o resultado do ÚNICO, que sai na ordem em que os países aparecem).
- **Sintaxe / passo a passo:** `CLASSIFICAR(matriz; [índice_classificação]; [ordem_classificação]; [por_col])`. Só com a matriz já classifica de A a Z pela 1ª coluna.
- **Fórmulas da aula:**
  ```
  =CLASSIFICAR(H2:H7)   → países em ordem alfabética
  ```
- **Pegadinhas e erros que ele aponta:** aula curta; classificar a coluna original traz os repetidos (resolvido na aula seguinte).
- **No Google Sheets:** `=SORT(H2:H7)`; ordem é `VERDADEIRO` (crescente) ou `FALSO` (decrescente), não 1/−1 (não citado no curso).

### #F151 — Utilizando as funções CLASSIFICAR e ÚNICO juntas

- **O que ensina:** tirar duplicadas e ordenar numa fórmula só.
- **Sintaxe / passo a passo:** primeiro vem CLASSIFICAR ("ela classifica algo") e o "algo" (a matriz) é o ÚNICO. Feche primeiro o parêntese do ÚNICO (fica colorido), depois o do CLASSIFICAR. Se não enxergar a célula, acompanhe pela **barra de fórmulas**.
- **Fórmulas da aula:**
  ```
  =CLASSIFICAR(D2:D51)            → ordenado, mas com repetidos (errado para o objetivo)
  =CLASSIFICAR(ÚNICO(D2:D51))     → países únicos em ordem alfabética
  =CLASSIFICAR(ÚNICO(B2:B51))     → nomes de funcionários únicos em ordem alfabética
  ```
- **Pegadinhas e erros que ele aponta:** a ordem de aninhamento importa: CLASSIFICAR por fora, ÚNICO por dentro.
- **No Google Sheets:** `=SORT(UNIQUE(D2:D51))` (não citado no curso).

### #F152 — CLASSIFICAR e ÚNICO juntas, exemplo prático (tabela inteira)

- **O que ensina:** ÚNICO sobre a **tabela inteira** só remove linhas em que **todas** as colunas são iguais; e escolher por qual coluna ordenar, e em que sentido.
- **Sintaxe / passo a passo:**
  - Base pequena com 5 colunas (ID produto, Funcionário, Produto, País, Data). Linhas amarelas = totalmente duplicadas; azuis = só o nome repete.
  - `índice_classificação` = número da coluna **dentro da matriz** (1 = ID, 2 = Funcionário, 5 = Data).
  - `ordem_classificação`: `1` crescente (padrão), `-1` decrescente.
  - Para editar, clique na **primeira célula** do resultado (canto superior esquerdo); nas outras células a fórmula não é editável.
- **Fórmulas da aula:**
  ```
  =CLASSIFICAR(ÚNICO(A2:E12))         → ordena pela coluna 1 (ID), crescente
  =CLASSIFICAR(ÚNICO(A2:E12);2)       → ordena por Funcionário, A→Z
  =CLASSIFICAR(ÚNICO(A2:E12);5)       → por Data, da mais antiga para a mais nova
  =CLASSIFICAR(ÚNICO(A2:E12);5;-1)    → por Data, da mais nova para a mais antiga
  ```
  (Intervalo ilustrativo.) Resultado: um funcionário que aparecia 4 vezes na base aparece 3 vezes, porque 2 das 4 linhas eram idênticas. Igualando aos poucos ID, produto e data de outro funcionário, as 4 linhas dele caem para 2 (países diferentes) e depois para 1.
- **Pegadinhas e erros que ele aponta:** ÚNICO de várias colunas compara a linha inteira, não só o nome. Para nomes únicos, aplique o ÚNICO só na coluna do nome.
- **No Google Sheets:** `=SORT(UNIQUE(A2:E12);5;FALSO)` (não citado no curso).

### #F153 — Retornando valores (repetidos) usando a função FILTRO

- **O que ensina:** trazer só as linhas que atendem a uma condição (ex.: produtos de origem Brasil), sem usar o filtro manual.
- **Sintaxe / passo a passo:** `FILTRO(matriz; incluir; [se_vazia])`.
  - `matriz` = **matriz de resposta** (o que você quer ver; mesma ideia da matriz do ÍNDICE). Selecione sem o título.
  - `incluir` = o teste: coluna de critério `= "valor"`.
  - Texto dentro de fórmula sempre **entre aspas**.
- **Fórmulas da aula:**
  ```
  =FILTRO(C2:D251;D2:D251="Brasil")   → Produto e País de todas as vendas do Brasil
  ```
- **Pegadinhas e erros que ele aponta:** o resultado vem **com repetições** (o mesmo produto várias vezes); a próxima aula resolve.
- **No Google Sheets:** `=FILTER(C2:D251;D2:D251="Brasil")` (não citado no curso).

### #F154 — FILTRO e ÚNICO juntas para remover duplicidades (e o argumento se_vazia)

- **O que ensina:** filtrar sem repetição; tratar filtro sem resultado; filtrar a tabela inteira; o erro de misturar coluna com intervalo.
- **Sintaxe / passo a passo:**
  - ÚNICO **por fora**, FILTRO **por dentro**.
  - Trocar o país: edite na célula onde está a fórmula (troque "Brasil" por "Argentina").
  - `se_vazia` (3º argumento do FILTRO): o que mostrar se nada atende ao critério.
  - Truques que ele mostra para apagar linhas vazias da base: (1) filtro na coluna (**Ctrl+Shift+L**; no título **Alt+↓** abre o filtro) → marcar só "(Vazias)" → selecionar → **Ctrl+−** → excluir linhas; (2) selecionar as colunas → **F5 > Especial > Em branco** → OK → **Ctrl+−**.
- **Fórmulas da aula:**
  ```
  =ÚNICO(FILTRO(C2:D251;D2:D251="Brasil"))                     → cada produto do Brasil 1 vez
  =ÚNICO(FILTRO(C2:D251;D2:D251="Argentina";"Não localizado")) → se não houver Argentina: "Não localizado"
  =FILTRO(C2:D251;D2:D251="Argentina";"Não localizado")         → se_vazia funciona sem o ÚNICO também
  =FILTRO(A:E;C:C="Cadeira")                                   → tabela inteira, só o produto Cadeira
  =FILTRO(A:E;D:D="Brasil")                                    → tabela inteira, só Brasil
  =FILTRO(A:E;D2:D251="Brasil")                                → #VALOR! (colunas inteiras x intervalo)
  ```
- **Pegadinhas e erros que ele aponta:**
  - Critério que não existe na base (ele apaga todas as linhas da Argentina) → **#CALC!**. Resolva com o `se_vazia`.
  - Linha com produto vazio, mas país "Argentina" → o FILTRO devolve **0** na célula do produto.
  - **#VALOR!**: `matriz` com colunas inteiras (A:E) e `incluir` com intervalo (D2:D251) têm tamanhos diferentes. Regra: trabalhou com coluna, use coluna nos dois; com intervalo, intervalo nos dois. O #CALC! é "nada encontrado"; o #VALOR! é erro de argumento.
  - Datas despejadas chegam como número: formate a coluna do resultado como **Data**.
  - O Excel dele travou e fechou na gravação: salve sempre.
- **No Google Sheets:** `=UNIQUE(FILTER(C2:D;D2:D="Brasil"))`. O FILTER **não tem** `se_vazia`: sem resultado ele devolve #N/A; use `=SEERRO(FILTER(...);"Não localizado")` (IFERROR). O Sheets também reclama de tamanhos diferentes entre intervalo e condição (não citado no curso).

### #F155 — Como filtrar mais de um critério na função FILTRO

- **O que ensina:** vários critérios no mesmo `incluir`: **E** com `*` (colunas diferentes, todas verdadeiras) e **OU** com `+` (qualquer uma verdadeira, ex.: valores diferentes na mesma coluna).
- **Sintaxe / passo a passo:** dentro de `incluir`, cada critério vai **entre parênteses**: `(critério1)*(critério2)`. Não existe "incluir1, incluir2". Depois feche o parêntese do FILTRO normalmente. Por quê: VERDADEIRO = 1 e FALSO = 0; multiplicar só dá 1 quando todos são 1 (E); somar dá ≥1 quando algum é 1 (OU). (Ele indica um vídeo externo para a teoria; explicação resumida aqui.)
- **Fórmulas da aula:**
  ```
  E, 2 critérios: Cadeira E Brasil
  =FILTRO(A:E;(C:C="Cadeira")*(D:D="Brasil"))

  E, 3 critérios: + um vendedor
  =FILTRO(A:E;(C:C="Cadeira")*(D:D="Brasil")*(B:B="Funcionário A"))   → 1 linha

  OU, mesma coluna: Brasil OU México
  =FILTRO(A:E;(D:D="Brasil")+(D:D="México"))
  ```
- **Pegadinhas e erros que ele aponta:**
  - Grafia exata: "Cadeira" escrito errado ou "Mexico" sem acento não encontra nada.
  - No OU, se um dos valores não existe (Argentina tinha sido apagada), não dá erro: traz só o que existe (Brasil).
  - Para editar, clique na 1ª célula do resultado.
  - Formate a coluna de data do resultado (Data abreviada).
- **No Google Sheets:** E também pode ser critérios separados: `=FILTER(A:E;C:C="Cadeira";D:D="Brasil")`; OU continua com `+`: `=FILTER(A:E;(D:D="Brasil")+(D:D="México"))` (não citado no curso).

### #F156 — PROCX: como substitui o PROCV

- **O que ensina:** procurar um valor por uma chave e trazer outra coluna, mais simples que o PROCV (não precisa contar o número da coluna nem a chave ficar à esquerda).
- **Sintaxe / passo a passo:** `PROCX(pesquisa_valor; pesquisa_matriz; matriz_retorno; [se_não_encontrada]; [modo_correspondência]; [modo_pesquisa])`. Ele usa só os 3 primeiros.
  - `pesquisa_valor`: a chave (ID do produto).
  - `pesquisa_matriz`: onde a chave aparece (coluna ID).
  - `matriz_retorno`: o que quer de resposta (coluna Funcionário).
  - Como o PROCV, para na **primeira ocorrência**: use chave que não se repete (ID, não país).
- **Fórmulas da aula:**
  ```
  =PROCX(G2;A:A;B:B)       → nome do funcionário daquele ID; arraste pela alça
  =PROCX(G2;A:A;B2:B251)   → erro: coluna inteira x intervalo
  ```
- **Pegadinhas e erros que ele aponta:**
  - Mesma regra do FILTRO: coluna com coluna, intervalo com intervalo.
  - Formatação diferente no resultado: copie com o **Pincel de Formatação**.
  - "Use com moderação": quem não tem 365 vê erro.
  - Os argumentos opcionais (`se_não_encontrada` etc.) não são explicados na aula.
- **No Google Sheets:** `=XLOOKUP(G2;A:A;B:B)` existe, com os mesmos opcionais (não citado no curso).

## Tabela-resumo

| Função ou recurso | Sintaxe / caminho | Para quê |
| --- | --- | --- |
| Ver versão | Arquivo > Conta | Saber se tem Microsoft 365 |
| ÚNICO | `=ÚNICO(matriz;[por_col];[apenas_uma_vez])` | Lista sem repetidos; `;0;1` = só quem aparece 1 vez |
| CLASSIFICAR | `=CLASSIFICAR(matriz;[índice];[1 ou -1])` | Ordenar por qualquer coluna, crescente/decrescente |
| CLASSIFICAR+ÚNICO | `=CLASSIFICAR(ÚNICO(D2:D51))` | Lista única e ordenada |
| FILTRO | `=FILTRO(matriz;coluna="valor";["se vazio"])` | Trazer só linhas que atendem ao critério |
| ÚNICO+FILTRO | `=ÚNICO(FILTRO(...))` | Filtrar sem repetição |
| FILTRO com E | `(crit1)*(crit2)` dentro do incluir | Todos os critérios ao mesmo tempo |
| FILTRO com OU | `(crit1)+(crit2)` dentro do incluir | Qualquer um dos critérios |
| PROCX | `=PROCX(valor;coluna_busca;coluna_retorno)` | Substituir PROCV / ÍNDICE+CORRESP |
| Remover vazias | F5 > Especial > Em branco, Ctrl+− | Limpar a base antes de filtrar |
| Erros | #CALC! (nada encontrado), #VALOR! (tamanhos diferentes), #DESPEJAR! (área ocupada; não citado no curso) | Diagnóstico |

## Ideias-chave do módulo

- Antes de usar ÚNICO/FILTRO/PROCX, confirme que **quem vai abrir o arquivo tem Microsoft 365**; senão, use PROCV, ÍNDICE+CORRESP ou Remover Duplicatas.
- **Base formatada como Tabela** faz as funções dinâmicas pegarem as linhas novas sozinhas; intervalo fixo fica para trás.
- Aninhe de fora para dentro pelo que você quer no fim: **CLASSIFICAR(ÚNICO(...))**, **ÚNICO(FILTRO(...))**.
- No FILTRO, **`*` é E e `+` é OU**, com cada critério entre parênteses; sempre preencha o `se_vazia` para não mostrar #CALC!.
- **Coluna com coluna, intervalo com intervalo**: misturar dá #VALOR! (FILTRO e PROCX).
- O resultado despejado só se edita/apaga pela **primeira célula**; deixe a área abaixo livre (senão #DESPEJAR!, não citado no curso) e formate datas do resultado.
