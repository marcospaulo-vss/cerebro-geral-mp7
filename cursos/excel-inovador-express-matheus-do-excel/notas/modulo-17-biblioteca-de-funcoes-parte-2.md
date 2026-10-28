---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "17 - Biblioteca de funções (parte 2)"
aulas: "#F122 a #F134"
atualizado: 2026-10-28
---
# Módulo 17 — Biblioteca de funções, parte 2 (procura e referência)

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]]. A parte 1 do módulo (aulas até #F121) fica em [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-17-biblioteca-de-funcoes-parte-1|parte 1]].

## Em uma frase

As funções de busca e referência: PROCV (exato e aproximado), PROCH, CORRESP, ÍNDICE, a dupla ÍNDICE+CORRESP para buscar à esquerda, INDIRETO (texto vira referência, base da lista suspensa dependente) e DESLOC com CONT.VALORES para uma validação de dados que cresce sozinha.

## Aulas

### #F122 — PROCV: correspondência exata (10,9 min)
- **O que ensina:** o nome vem de PROCurar na Vertical, ou seja, procura descendo uma coluna. A planilha de exemplo tem ID do vendedor, tipo (A, B ou C), estado, nome do funcionário e vendas. Você digita um ID numa célula (I2) e o PROCV traz tipo, estado e nome desse ID. Para funcionar, as duas pontas precisam ter um **dado em comum**: o ID digitado tem de existir igual na base.
- **Sintaxe:** `PROCV(valor_procurado; matriz_tabela; núm_índice_coluna; [procurar_intervalo])`
  - `valor_procurado`: a célula com o que se procura (o ID).
  - `matriz_tabela`: a tabela onde procurar, **selecionada a partir do primeiro dado, sem o título** (atalho: clique no primeiro dado, Ctrl+Shift+↓ e depois Ctrl+Shift+→).
  - `núm_índice_coluna`: o número da coluna de resposta, contando da esquerda da matriz (1 = coluna do ID, 2 = tipo, 3 = estado, 4 = nome, 5 = vendas).
  - `procurar_intervalo`: `0` ou `FALSO` para exata; `1` ou `VERDADEIRO` para aproximada.
- **Fórmulas da aula** (base em B3:F54, ID digitado em I2):
  ```
  =PROCV(I2;B3:F54;2;0)   → tipo   (ID 1 → "A"; ID 2 → "C")
  =PROCV(I2;B3:F54;3;0)   → estado (ID 10 → "Rio de Janeiro")
  =PROCV(I2;B3:F54;4;0)   → nome   (ID 10 → "Funcionário J")
  =PROCV(I2;B3:F54;5;0)   → vendas (tarefa de casa)
  ```
  Trocar o ID em I2 (ex.: para 12) atualiza as três células de uma vez.
- **Pegadinhas e erros que ele aponta:**
  - `#N/D` aparece quando I2 está vazia ou quando o valor não existe exatamente (ex.: 1,5).
  - A coluna procurada (ID) **tem de ser a primeira à esquerda** da matriz. O PROCV não busca à esquerda (a solução está em #F129).
  - Não comece a matriz pelo título.
  - Digitar `0` é o atalho para FALSO. Feche você mesmo o parêntese, mesmo sabendo que o Excel fecha sozinho.
  - Ele lê a dica da função ("a tabela deve estar em ordem crescente"), mas isso só vale para a busca **aproximada**. Na exata não é preciso ordenar (correção desta nota).
- **No Google Sheets:** igual, `PROCV(chave; intervalo; índice; [classificado])` com `FALSO`/`0` para exata. Hoje existe também `PROCX` (XLOOKUP), que busca para qualquer lado (não citado no curso).

### #F123 — PROCV: correspondência aproximada (7,1 min)
- **O que ensina:** usar o PROCV para enquadrar um valor numa **faixa**. É o caso de uma tabela de comissão: o valor de venda quase nunca aparece igual na tabela, então o Excel pega a faixa em que ele cai.
- **Tabela de faixas da aula** (I3:J6, primeira coluna em **ordem crescente**):

  | Venda a partir de | Comissão | Vale para |
  |---|---|---|
  | 0 | 0% | 0 a 29 |
  | 30 | 20% | 30 a 59 |
  | 60 | 40% | 60 a 69 |
  | 70 | 60% | 70 ou mais |
- **Fórmula da aula** (venda em F3):
  ```
  =PROCV(F3;$I$3:$J$6;2;1)
  ```
  Resultados: venda 29 → 0%; 64 → 40%; 63 → 40%; 30 → 20%.
- **Pegadinhas e erros que ele aponta:**
  - "Aproximado" **não quer dizer o mais próximo**. O Excel pega o **maior limite que seja menor ou igual** ao valor. Por isso 29 dá 0%, mesmo estando mais perto de 30.
  - Antes de arrastar, trave a matriz com F4 (`$I$3:$J$6`). A célula da venda (F3) fica sem trava porque precisa descer junto.
  - Ele usou Congelar Painéis para manter a tabela de faixas visível enquanto rola a planilha.
- **No Google Sheets:** igual (`PROCV(F3;$I$3:$J$6;2;VERDADEIRO)`), também com a primeira coluna em ordem crescente (não citado no curso).

### #F124 — PROCV e porcentagem juntos (3,2 min)
- **O que ensina:** calcular o valor final da comissão numa fórmula só, sem uma coluna auxiliar só para a %. Antes ele aplica o formato Contábil à coluna de resultado: Ctrl+↓ até o fim, uma célula para a direita, Ctrl+Shift+↑ duas vezes e Shift+↓ para tirar o título da seleção.
- **Fórmula da aula** (reconstruída: o áudio diz "essa célula multiplicada pelo PROCV", mas o resultado mostrado para a venda de R$ 29 com 0% é R$ 29, então a fórmula soma a venda com a comissão):
  ```
  =F3+F3*PROCV(F3;$I$3:$J$6;2;1)
  ```
  Exemplo: venda R$ 64 → comissão de 40% = R$ 25,60. Só a comissão sai com `=F3*PROCV(F3;$I$3:$J$6;2;1)`.
- **Pegadinhas:** trave a matriz com F4 antes do duplo clique na alça de preenchimento.
- **No Google Sheets:** igual (não citado no curso).

### #F125 — PROCV com nomes de intervalo (1,7 min)
- **O que ensina:** dar um nome à tabela de faixas para não precisar selecioná-la nem travá-la. Selecione I3:J6, digite `matriz` na **Caixa de Nomes** (à esquerda da barra de fórmulas) e aperte Enter.
- **Fórmula:**
  ```
  =PROCV(F3;matriz;2;1)
  ```
  Formate como porcentagem e arraste. O nome já é uma referência fixa, então dispensa `$`. Na lista de autocompletar, o ícone de um nome é diferente do ícone de uma função.
- **No Google Sheets:** Dados > Intervalos nomeados. Depois é só usar o nome na fórmula (não citado no curso).

### #F126 — PROCH (2,9 min)
- **O que ensina:** PROCurar na Horizontal. A lógica é a mesma do PROCV, mas a tabela de busca está **em linhas**: a 1ª linha tem os valores procurados e as de baixo têm as respostas. Para virar a tabela de faixas, ele copia, vai em Página Inicial > Colar > **Transpor** e depois apaga as colunas antigas (Ctrl+Espaço e Delete).
- **Sintaxe:** `PROCH(valor_procurado; matriz_tabela; núm_índice_lin; [procurar_intervalo])`. O terceiro argumento é o número da **linha**.
- **Fórmulas** (faixas transpostas num intervalo de 2 linhas; o endereço exato não é dito no áudio):
  ```
  =PROCH(F3;$I$10:$L$11;2;1)     → linha 2 = % de comissão
  =PROCH(F3;MATRIZH;2;1)         → com o intervalo nomeado "MATRIZH"
  ```
- **Pegadinhas:** trave a matriz ou use um nome. Com o nome, não há o que travar.
- **No Google Sheets:** `PROCH` existe igual, e Colar especial > Transpor também (não citado no curso).

### #F127 — CORRESP (7,2 min)
- **O que ensina:** o CORRESP devolve a **posição** (um número) de um valor dentro de um intervalo. Sozinho é pouco útil; ele prepara a dupla ÍNDICE+CORRESP. Antes, ele mostra como **colar como valores** (Colar > Valores) para manter os resultados do PROCH depois de apagar a tabela de origem, já que sem a origem as fórmulas dariam erro.
- **Sintaxe:** `CORRESP(valor_procurado; matriz_procurada; [tipo_correspondência])`. O tipo `0` é exato; `1` procura o maior valor menor ou igual (lista em ordem crescente); `-1` procura o menor valor maior ou igual (lista em ordem decrescente).
- **Fórmulas da aula** (ID digitado em I3):
  ```
  =CORRESP(I3;B:B;0)       → ID 1567 → 4   (conta a partir da linha 1 da planilha)
  =CORRESP(I3;B3:B54;0)    → ID 1567 → 2;  ID 1571 → 6
  ```
- **Pegadinhas e erros que ele aponta:**
  - A posição é contada **a partir do início do intervalo selecionado**. Coluna inteira e intervalo dão números diferentes.
  - Com valores repetidos (dois funcionários com o mesmo nome), o CORRESP para no **primeiro**. Procure sempre por uma chave **única** (ID, "como um CPF").
  - Sem dado em I3, ele devolve `#N/D`.
- **No Google Sheets:** igual (`CORRESP`/MATCH) (não citado no curso).

### #F128 — ÍNDICE (2,1 min)
- **O que ensina:** o caminho inverso do CORRESP. Você informa a posição e o ÍNDICE devolve o valor que está nela.
- **Sintaxe:** `ÍNDICE(matriz; núm_linha; [núm_coluna])`
- **Fórmulas:**
  ```
  =ÍNDICE(B3:B54;6)   → 1571
  =ÍNDICE(B3:B54;2)   → 1567
  ```
- **Pegadinha:** escreva ÍNDICE com acento.
- **No Google Sheets:** igual (`ÍNDICE`/INDEX) (não citado no curso).

### #F129 — ÍNDICE + CORRESP, quando o PROCV não funciona (10 min)
- **O que ensina:** buscar uma resposta que está **à esquerda** da coluna de busca. No exemplo, o nome está na coluna A e o ID na coluna D.
- **Por que o PROCV falha:** a matriz precisa começar na coluna do valor procurado, e o índice de coluna não pode ser negativo. `=PROCV(I3;D3:A54;-3;0)` dá erro. Ele fala em `#N/D`, mas com índice negativo o Excel costuma devolver `#VALOR!` (correção desta nota). O remendo seria copiar a coluna do nome para a direita do ID, o que nem sempre é possível.
- **Receita (sempre comece pelo ÍNDICE):**
  1. `ÍNDICE(` e selecione a **coluna de resposta** (pense "matriz de resposta"): os nomes.
  2. No lugar do número da linha, coloque um `CORRESP(valor_procurado; coluna_de_busca; 0)`.
  ```
  =ÍNDICE(A3:A54;CORRESP(I3;D3:D54;0))    → ID 1566 → nome do Funcionário A; 1529 e 1516 trazem outros
  =ÍNDICE(A:A;CORRESP(I3;D:D;0))          → também funciona (as duas pontas com coluna inteira)
  ```
- **Pegadinhas e erros que ele aponta:**
  - **As duas referências precisam ter o mesmo formato.** Se uma é intervalo e a outra é coluna inteira (`ÍNDICE(A3:A54;CORRESP(I3;D:D;0))`), a contagem desalinha e a fórmula traz **outra pessoa, sem dar erro**. Ou as duas são intervalo, ou as duas são coluna inteira.
  - `ÍNDICE(A:A;1)` devolve a célula A1, que está vazia ou tem o título, e não o primeiro registro.
  - Coloque sempre `;0` no CORRESP. Sem ele, o Excel pode trazer uma aproximação.
  - Ele cita o PROCX como alternativa "só no Office 365". Hoje o PROCX também existe no Excel 2021 em diante e no Excel para a web (correção desta nota).
- **No Google Sheets:** ÍNDICE+CORRESP funciona igual. O `PROCX` também existe e resolve a busca à esquerda numa função só: `=PROCX(I3;D3:D54;A3:A54)` (não citado no curso).

### #F130 — INDIRETO (8,2 min)
- **O que ensina:** o INDIRETO "pega um **texto** e transforma em **referência** de célula". Se H3 contém o texto `B3`, `=INDIRETO(H3)` devolve o conteúdo de B3 ("desodorante"), e não o texto "B3".
- **Sintaxe:** `INDIRETO(texto_ref; [a1])`. Com `a1` omitido ou `VERDADEIRO`, vale o estilo A1 (B3, C4). Com `0` ou `FALSO`, vale o estilo L1C1 (linha e coluna em número).
- **Fórmulas da aula:**
  ```
  =INDIRETO(H3)            → H3 = "B3" → desodorante;  "B4" → alicate;  "B5" → almofada;  "C4" → R$ 45
  =INDIRETO("B3")          → desodorante (fixo: só muda editando a fórmula)
  =INDIRETO(B3)            → sem aspas, a referência é lida como célula, não como texto → #REF! no exemplo
  =INDIRETO(H10;0)         → H10 = "L3C2" (linha 3, coluna 2 = B3) → desodorante;  "L4C2" → alicate
  ```
- **Pegadinhas:** um texto escrito direto na fórmula precisa estar entre aspas. Argumento entre colchetes é opcional. O estilo L1C1 também pode ser ligado na planilha inteira em Arquivo > Opções > Fórmulas > "Estilo de referência L1C1". Ele recomenda deixar desligado.
- **No Google Sheets:** `INDIRETO` existe. No modo R1C1 o Sheets usa a notação em inglês: `=INDIRETO("R3C2";FALSO)` (não citado no curso; confira na sua conta).

### #F131 — INDIRETO com validação de dados (5,7 min)
- **O que ensina:** escolher numa célula o nome de uma coluna (preço, unidades, valor final) e receber o total dela. O truque é **dar nomes às células de total**.
- **Passo a passo:**
  1. Clique em C17 (total de preço), digite `preço` na Caixa de Nomes e aperte **Enter**.
  2. D17 → `unidades`. E17 → `valor_final`. Nome não aceita espaço; use underline.
  3. Na célula de escolha (G3, mesclada com H3; a célula mesclada leva o endereço da primeira), digite o nome. Em outra célula:
     ```
     =INDIRETO(G3)   → "preço" → 2.750,78;  "unidades" → 48;  "valor_final" → 5.663
     ```
  4. Para não digitar: Dados > Validação de Dados > Lista, com a fonte `preço;unidades;valor_final` (ou o intervalo com os títulos).
- **Pegadinhas:** o texto escolhido precisa ser **idêntico** ao nome definido. Um texto que não é nome de nada dá `#REF!`. Sem Enter depois de digitar na Caixa de Nomes, o nome não é criado. O resultado herda um formato só (unidades em Contábil), então ajuste para Geral se precisar.
- **No Google Sheets:** funciona com intervalos nomeados + INDIRETO. Nomes no Sheets também não aceitam espaço (não citado no curso).

### #F132 — INDIRETO + validação + nomes de intervalo: lista suspensa dependente (6,7 min)
- **O que ensina:** a 2ª lista mostra só os funcionários do estado escolhido na 1ª. Depois, um SOMASES traz as vendas desse funcionário naquele estado.
- **Passo a passo completo:**
  1. **Lista de estados:** numa célula (J3), Dados > Validação de Dados > Lista, com a fonte `SP;RJ;MG` (sem aspas, separada por `;`).
  2. **Listas auxiliares:** numa área à parte, uma coluna por estado com os funcionários dele, cada uma com o cabeçalho SP, RJ ou MG.
  3. **Nomeie cada lista** (só os nomes, sem o cabeçalho): selecione, digite `SP` na Caixa de Nomes e **Enter**. Repita com `RJ` e `MG`. O nome precisa ser **exatamente** o texto da 1ª lista. Sigla de um lado e "São Paulo" do outro não conversam.
  4. Teste fora da validação: `=INDIRETO(J3)` traz um único nome (o primeiro da lista), o que prova que a ligação funciona.
  5. Recorte essa fórmula da barra de fórmulas (Ctrl+X), clique na célula do funcionário (J4) e abra Validação de Dados > Lista, com a **fonte**:
     ```
     =INDIRETO(J3)
     ```
     Agora J4 lista só os funcionários do estado de J3. Trocar SP por RJ ou MG troca a lista.
  6. **Vendas do escolhido:**
     ```
     =SOMASES(F:F;coluna_nome;J4;coluna_estado;J3)
     ```
     Exemplo: um funcionário de MG → R$ 62, conferido com Filtro (nome + MG). Outro de SP → R$ 59.
- **Pegadinhas:** nome de intervalo não aceita espaço nem pode parecer endereço de célula. Por isso as siglas funcionam bem. Lembre do Enter na Caixa de Nomes.
- **No Google Sheets:** a fonte da lista suspensa não aceita fórmula. O jeito é criar uma área auxiliar com `=INDIRETO(J3)` (ou `=FILTRO(nomes;estados=J3)`), que se espalha pelas células, e usar "Menu suspenso de um intervalo" apontando para ela (não citado no curso).

### #F133 — DESLOC (7,6 min)
- **O que ensina:** o DESLOC funciona "como um GPS": parte de uma célula de referência, anda X linhas e Y colunas e devolve o que estiver lá. Também pode devolver um bloco com altura e largura. Sozinho tem pouco uso; é a base da técnica de #F134.
- **Sintaxe:** `DESLOC(ref; lins; cols; [altura]; [largura])`. Linhas positivas descem e negativas sobem. Colunas positivas vão para a direita e negativas para a esquerda. Altura e largura são opcionais e dão o tamanho do bloco devolvido.
- **Fórmulas da aula** (A2 = título "Nome do funcionário", E2 = título "Vendas"):
  ```
  =DESLOC(A2;4;0)       → 4º nome da lista
  =DESLOC(A2;1;2)       → C3 = "São Paulo"   (com 3 colunas caiu na coluna errada)
  =DESLOC(A2;4;4)       → E6 = 74
  =DESLOC(E2;1;-4)      → A3 = 1º nome (anda para a esquerda)
  =DESLOC(E2;-1;0)      → E1 (a célula acima do título)
  =DESLOC(A2;1;0;4)     → bloco de 4 nomes (no 365 se espalha pelas células)
  =DESLOC(A2;1;0;4;2)   → 4 linhas x 2 colunas (nome + tipo);  largura 5 → as 5 colunas
  ```
- **Pegadinhas:** ele usa sempre o título como ponto de partida. Fora do 365, um bloco digitado numa célula só mostra um valor (ele não tinha certeza). Use o bloco dentro de outra função ou da validação.
- **No Google Sheets:** `DESLOC` existe igual e o bloco se espalha automaticamente. Dentro da validação de dados não dá para usar (não citado no curso).

### #F134 — Técnica avançada: validação de dados que cresce sozinha (9,4 min)
- **O que ensina:** fazer a lista suspensa de IDs (que alimenta um ÍNDICE+CORRESP do nome) incluir **sozinha** os IDs novos digitados embaixo da base. Uma lista feita com intervalo fixo não pega o ID 11000 digitado depois.
- **Forma 1, convencional: Formatar como Tabela.** Página Inicial > Formatar como Tabela, ou Inserir > Tabela, marcando "minha tabela tem cabeçalhos". Com a base em Tabela, a validação passa a incluir as linhas novas. Para saber se está em Tabela, procure a guia "Design da Tabela". Para desfazer: Design da Tabela > Converter em Intervalo.
- **Forma 2, avançada: DESLOC + CONT.VALORES** (para quando a base não pode ser Tabela):
  - A altura do DESLOC vira a quantidade de IDs preenchidos, que o CONT.VALORES conta:
    ```
    =DESLOC($B$2;1;0;CONT.VALORES($B$3:$B$7000))
    ```
    B2 é o título "ID vendedor". A fórmula desce 1 linha, não anda coluna, e a altura é o número de IDs. Coloque uma folga no fim do intervalo (7.000, 50.000, o tamanho máximo que a base pode ter).
  - Teste primeiro numa célula (no 365 o resultado se espalha). Depois **copie a fórmula inteira, com o `=`**, aperte Esc, abra Dados > Validação de Dados > Lista e cole na **Fonte**.
  - Resultado: ao digitar o ID 50 ou o ID 25 com o nome do funcionário embaixo da base (Ctrl+D replica as fórmulas), o ID aparece na lista e o ÍNDICE+CORRESP traz o nome.
- **Pegadinhas e erros que ele aponta:**
  - O CONT.VALORES conta células preenchidas. **Uma linha em branco no meio quebra a lista** e corta o último item. Para apagar um registro, apague a **linha inteira** (selecione e Ctrl+−), e não só o conteúdo.
  - Um ID apagado e ainda selecionado na célula dá `#N/D` até você escolher outro.
  - Pré-requisito: o módulo de Formatar como Tabela.
- **No Google Sheets:** o problema nem existe. Na lista suspensa, use "Menu suspenso de um intervalo" com um intervalo aberto (`B3:B`), que já inclui as linhas novas e ignora as vazias. A validação do Sheets não aceita fórmula como fonte (não citado no curso).

## Tabela-resumo das funções do módulo (parte 2)

| Função | Sintaxe | Para quê |
|---|---|---|
| PROCV | `PROCV(valor; matriz; nº_coluna; 0 ou 1)` | Buscar na vertical. 0 = exato (ID → dado); 1 = faixa (comissão) |
| PROCH | `PROCH(valor; matriz; nº_linha; 0 ou 1)` | Mesma busca, com a tabela deitada em linhas |
| CORRESP | `CORRESP(valor; intervalo; 0)` | Posição de um valor no intervalo |
| ÍNDICE | `ÍNDICE(intervalo; nº_linha; [nº_coluna])` | Valor que está numa posição |
| ÍNDICE+CORRESP | `ÍNDICE(col_resposta; CORRESP(valor; col_busca; 0))` | Busca para qualquer lado, inclusive à esquerda |
| INDIRETO | `INDIRETO(texto_ref; [a1])` | Texto vira referência. Base da lista dependente |
| DESLOC | `DESLOC(ref; lins; cols; [altura]; [largura])` | Referência deslocada, ou um bloco de tamanho variável |
| CONT.VALORES (apoio) | `CONT.VALORES(intervalo)` | Conta preenchidas. Vira a altura do DESLOC |
| SOMASES (apoio) | `SOMASES(soma; crit_int1; crit1; crit_int2; crit2)` | Total por funcionário e estado na #F132 |

## Ideias-chave do módulo

- Busque sempre por uma **chave única** (ID), nunca por nome: PROCV e CORRESP param na primeira ocorrência.
- PROCV exato leva `0`. PROCV de faixa leva `1` e exige a primeira coluna em ordem crescente, e "aproximado" quer dizer "último limite menor ou igual", não o mais próximo.
- Antes de arrastar, trave a matriz com F4 ou dê um nome a ela. O nome dispensa o `$` e deixa a fórmula legível.
- Quando a resposta está à esquerda, use ÍNDICE+CORRESP (ou PROCX), com os dois intervalos no **mesmo formato**: os dois intervalo ou os dois coluna inteira.
- Lista dependente = listas nomeadas exatamente como as opções da 1ª lista + `=INDIRETO(célula_da_1ª_lista)` na fonte da validação.
- Para a lista acompanhar a base: Tabela primeiro. Sem Tabela, `DESLOC(título;1;0;CONT.VALORES(coluna))`, sem linhas em branco.
