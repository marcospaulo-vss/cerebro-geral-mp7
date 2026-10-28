---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "18 - Funções de Texto"
aulas: "#F135 a #F146"
atualizado: 2026-10-28
---
# Módulo 18 — Funções de texto

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

Limpar, medir, achar, cortar, juntar e trocar pedaços de texto: ARRUMAR, NÚM.CARACT, PROCURAR/LOCALIZAR, ESQUERDA/DIREITA/EXT.TEXTO (e a combinação delas para separar "código-nome-UF"), CONCATENAR/&, TEXTO para não perder o formato de data e moeda, FÓRMULATEXTO, MUDAR e SUBSTITUIR.

## Aulas

### #F135 — ARRUMAR (3,6 min)
- **O que ensina:** dados que vêm de outro sistema chegam com espaços sobrando (antes, depois e duplicados no meio) e atrapalham buscas e funções. O ARRUMAR tira todos esses espaços e deixa só um espaço simples entre as palavras.
- **Sintaxe:** `ARRUMAR(texto)`, com um único argumento.
- **Fórmula e fluxo da aula:**
  ```
  =ARRUMAR(C5)    → "   Nome    Sobrenome " vira "Nome Sobrenome"
  ```
  1. Escreva a fórmula numa coluna auxiliar (D) e arraste com duplo clique na alça.
  2. Para trocar o original: selecione o resultado (Ctrl+Shift+↓), Ctrl+C, clique em C5 e cole **como valores** (Alt, C, V, V).
  3. Apague a coluna auxiliar com Ctrl+Espaço e Ctrl+−. O pincel de formatação (Alt, C, I, I) devolve a formatação original.
- **Pegadinhas e erros que ele aponta:** copiar a fórmula com Ctrl+C/Ctrl+V comum só leva a referência relativa e quebra o resultado. Por isso a colagem é em valores.
  - Não citado no curso: o ARRUMAR não remove o espaço "inquebrável" que vem da web (CARACT(160)). Para ele, use `=ARRUMAR(SUBSTITUIR(C5;CARACT(160);" "))`.
- **No Google Sheets:** `ARRUMAR` (TRIM) igual. Também há Dados > Limpeza de dados > Cortar espaços em branco (não citado no curso).

### #F136 — NÚM.CARACT (3,9 min)
- **O que ensina:** contar quantos caracteres há numa célula. Letras, números, espaços, pontos e @ entram na conta. Por isso convém rodar o ARRUMAR antes.
- **Sintaxe:** `NÚM.CARACT(texto)`. É "NÚM" com acento; sem acento a função não aparece.
- **Fórmulas da aula:**
  ```
  =NÚM.CARACT(C5)   → nome de 11 letras + 1 espaço = 12;  com um espaço extra → 13
  =NÚM.CARACT(G5)   → e-mail = 30 (conta o "." e o "@")
  =NÚM.CARACT(I5)   → telefone = 10 (alguns menos)
  ```
- **Pegadinhas:** com a base em **Tabela**, a fórmula escrita numa célula vira coluna calculada e preenche a coluna inteira sozinha. Se o resultado sair em Contábil (formato herdado da coluna vizinha), volte para Geral.
- **Uso prático (não citado no curso):** validar tamanho de CPF ou telefone, com `=NÚM.CARACT(I5)<>11` sinalizando um celular incompleto.
- **No Google Sheets:** `NÚM.CARACT` (LEN) igual (não citado no curso).

### #F137 — PROCURAR (7,3 min)
- **O que ensina:** devolve a **posição** (um número) de um caractere ou trecho dentro de um texto. **Diferencia maiúsculas de minúsculas.**
- **Sintaxe:** `PROCURAR(texto_procurado; no_texto; [núm_inicial])`. O `núm_inicial` diz de qual caractere começar a busca; serve para achar a 2ª ocorrência.
- **Fórmulas da aula** (B5 = um ID do tipo `87…Q…7…`, com dois "7"):
  ```
  =PROCURAR("7";B5)       → 2   (o primeiro 7)
  =PROCURAR("Q";B5)       → 5
  =PROCURAR("7";B5;5)     → posição do 7 que vem depois do Q
  =PROCURAR("@";G5)       → 13 no primeiro e-mail
  =PROCURAR(" ";E5)       → 4 em "São Paulo" (o espaço é um caractere);  com espaço na frente → 1
  =PROCURAR("s";E5)       → #VALOR!  (em "São" o S é maiúsculo);  =PROCURAR("S";E5) → 1
  ```
  Versão automática do 3º caso (não citada no curso): `=PROCURAR("7";B5;PROCURAR("Q";B5)+1)`.
- **Pegadinhas e erros que ele aponta:** texto dentro da função vai **entre aspas**. Um espaço se escreve `" "`. Se não encontra, a função dá `#VALOR!`. A leitura é sempre da esquerda para a direita e para na primeira ocorrência.
- **No Google Sheets:** `PROCURAR` (FIND) igual, também diferenciando maiúsculas (não citado no curso).

### #F138 — LOCALIZAR (1,1 min)
- **O que ensina:** faz o mesmo que o PROCURAR, com os mesmos argumentos, mas **não diferencia maiúsculas de minúsculas**.
- **Sintaxe:** `LOCALIZAR(texto_procurado; no_texto; [núm_inicial])`
- **Fórmula:**
  ```
  =LOCALIZAR("s";E5)    → 1 em "São Paulo"
  ```
- **Não citado no curso:** o LOCALIZAR aceita curingas (`?` e `*`), e o PROCURAR não.
- **No Google Sheets:** `LOCALIZAR` (SEARCH) igual (não citado no curso).

### #F139 — DIREITA (2,6 min)
- **O que ensina:** extrai N caracteres do **fim** do texto.
- **Sintaxe:** `DIREITA(texto; [núm_caract])`. Sem o 2º argumento, devolve 1 caractere.
- **Fórmulas da aula** (C5 = "Nome Sobrenome", com 5 + 1 + 6 caracteres):
  ```
  =DIREITA(C5)                → última letra do sobrenome
  =PROCURAR("Sobrenome";C5)   → 7 (onde o sobrenome começa)
  =DIREITA(C5;7)              → o sobrenome (na prática " Sobrenome", com o espaço na frente)
  ```
- **Pegadinhas e erros que ele aponta:** um número fixo só serve para nomes do mesmo tamanho. Arrastado para baixo, traz pedaços errados de outros nomes. A solução vem com EXT.TEXTO e com a #F142.
  - Correção desta nota: ele usa a **posição inicial (7)** como quantidade, o que só funciona por coincidência. O jeito certo de pegar tudo depois do primeiro espaço é `=DIREITA(C5;NÚM.CARACT(C5)-PROCURAR(" ";C5))`.
- **No Google Sheets:** `DIREITA` (RIGHT) igual (não citado no curso).

### #F140 — ESQUERDA (0,9 min)
- **O que ensina:** extrai N caracteres do **início** do texto.
- **Sintaxe:** `ESQUERDA(texto; [núm_caract])`. Sem o 2º argumento, devolve 1 caractere.
- **Fórmulas:**
  ```
  =ESQUERDA(B5)     → "8"
  =ESQUERDA(B5;3)   → "822"
  ```
- **Pegadinha (não citada no curso):** o resultado é **texto**. Para virar número, use `=VALOR(ESQUERDA(B5;3))` ou `=--ESQUERDA(B5;3)`.
- **No Google Sheets:** `ESQUERDA` (LEFT) igual (não citado no curso).

### #F141 — EXT.TEXTO (3,2 min)
- **O que ensina:** extrai um trecho **do meio** do texto, a partir de uma posição e com um tamanho. ESQUERDA e DIREITA não resolvem esse caso: `ESQUERDA(texto;6)` traria "122" junto com as letras.
- **Sintaxe:** `EXT.TEXTO(texto; núm_inicial; núm_caract)`
- **Fórmula da aula** (códigos de 8 caracteres como `122QUQ…`):
  ```
  =EXT.TEXTO(B63;4;3)   → "QUQ";  nas linhas seguintes "VBV", "EBH"…
  ```
- **No Google Sheets:** `EXT.TEXTO` (MID) igual (não citado no curso).

### #F142 — Extrair partes de um texto com ESQUERDA, PROCURAR, LOCALIZAR, EXT.TEXTO e DIREITA (14,3 min)
- **O que ensina:** separar uma coluna no formato `CÓDIGO-Nome Sobrenome-UF` (ex.: `XXXXXXXRF-Nome Sobrenome-SP`) em três colunas. Os códigos e os nomes têm tamanhos variáveis. O **padrão** que permite separar é o hífen.
- **Por que número fixo falha:** `=ESQUERDA(B5;9)` acerta o código de 9 caracteres, mas num código de 5 traz também o hífen e o começo do nome.
- **Montagem da aula** (B = dado bruto; colunas auxiliares D e F):
  ```
  D5  =PROCURAR("-";B5)                → 10  (posição do 1º hífen)
  C5  =ESQUERDA(B5;D5-1)               → código (o "-1" tira o hífen)
  F5  =LOCALIZAR("-";B5;D5+1)          → 23  (2º hífen: a busca começa 1 depois do 1º)
  E5  =EXT.TEXTO(B5;D5+1;F5-D5-1)      → nome (começa 1 depois do 1º hífen; tamanho = distância entre hífens − 1)
  G5  =DIREITA(B5;2)                   → UF (sempre 2 letras)
  ```
  Duplo clique na alça replica tudo. Cada linha calcula a posição dos próprios hífens.
- **Pegadinhas e erros que ele aponta:**
  - Sem o `D5+1` no 2º LOCALIZAR, ele encontra o mesmo 1º hífen (10) de novo.
  - Sem o `+1` no início do EXT.TEXTO, o nome vem com o hífen na frente. Sem o `-1` no tamanho, vem com o hífen no fim.
  - A DIREITA com número fixo só funciona porque a UF tem sempre 2 letras.
- **Versão sem colunas auxiliares (não citada no curso):**
  ```
  =EXT.TEXTO(B5;PROCURAR("-";B5)+1;PROCURAR("-";B5;PROCURAR("-";B5)+1)-PROCURAR("-";B5)-1)
  ```
  Alternativas: Dados > Texto para Colunas com o delimitador "-", ou `TEXTODIVIDIR(B5;"-")` no Excel 365.
- **No Google Sheets:** as mesmas fórmulas funcionam, mas `=SPLIT(B5;"-")` separa as três partes de uma vez. Também há Dados > Dividir texto em colunas (não citado no curso).

### #F143 — CONCATENAR e o operador & (10,3 min)
- **O que ensina:** juntar o conteúdo de várias células numa só. O exemplo é um e-mail quebrado em colunas: usuário, "@", provedor, "com". Há duas formas.
- **Sintaxe:** `CONCATENAR(texto1; texto2; …)`, ou o operador `&` (Shift+7).
- **Fórmulas da aula:**
  ```
  =I5&J5&K5&"."&L5                       → usuario@provedor.com  (o "." não existia em nenhuma célula)
  =CONCATENAR(I6;J6;K6;".";L6)           → mesmo resultado
  =CONCATENAR(I5;J5;K5;".";L5;" ";O5)    → e-mail + espaço + cargo ("vendas")
  =I7&" "&"texto livre digitado"         → célula + espaço + frase
  ```
- **Pegadinhas e erros que ele aponta:**
  - Texto fixo, ponto ou espaço vão **entre aspas**. Sem `" "` as palavras ficam grudadas.
  - Para apagar as colunas de origem, **cole antes como valores** (Página Inicial > Colar > Valores). Se não colar, o resultado some junto com elas.
  - Para inserir colunas: botão direito > Inserir. Para apagar: Ctrl+−. A borracha (Limpar tudo) tira a formatação.
- **Não citado no curso:** no Excel novo existem `CONCAT` e `UNIRTEXTO(delimitador; ignorar_vazio; textos…)`, que junta um intervalo inteiro com separador.
- **No Google Sheets:** `CONCATENAR`, `&` e `UNIRTEXTO` (TEXTJOIN) existem. Há também `JOIN` (não citado no curso).

### #F144 — TEXTO (11,2 min)
- **O que ensina:** ao concatenar, datas, moedas e horas **perdem o formato** e aparecem como número cru. A função TEXTO converte o valor em texto já formatado.
- **Por que acontece:** no Excel toda data é um número de série (1 = 01/01/1900). Mudar uma data para Geral mostra esse número; uma data de 1998, por exemplo, vira 36.130. A concatenação usa esse número.
- **Sintaxe:** `TEXTO(valor; formato_texto)`, com o formato entre aspas.
- **Fórmulas da aula:**
  ```
  =CONCATENAR(B4;" ";TEXTO(D4;"dd/mm/aaaa");" ";F4)    → "… 19/01/2020 …"
      "dd/mmm/aaaa" → 19/jan/2020    "dd/mmmm/aaaa" → 19/janeiro/2020    "dd/mm/aa" → 19/01/20
  =B6&" "&TEXTO(D6;"R$ 0,00")&" "&F6                  → "… R$ 1234,50 …"  (0 = dígito; # também serve)
  =B8&" "&TEXTO(D8;"hh:mm:ss")&" "&F8                 → "… 01:00:00 …"   ("hh:mm" sem os segundos)
  ```
  A data do exemplo aparece no áudio como 19 de novembro e também como 19 do mês 1 de 2020 (transcrição incerta). O formato é o que importa.
- **Pegadinhas e erros que ele aponta:**
  - Lembre dos espaços `" "` entre as partes.
  - Atalho para não decorar o código: formate uma célula do jeito que quer, abra Mais formatos de número > **Personalizado**, copie o código que aparece e cole dentro do TEXTO.
  - Não citado no curso: para o separador de milhar, use `"R$ #.##0,00"`.
- **No Google Sheets:** existe `TEXTO` (TEXT), mas os códigos de data costumam ser os do inglês: `"dd/mm/yyyy"`, `"hh:mm:ss"` (não citado no curso; teste na sua planilha).

### #F145 — FÓRMULATEXTO (1,8 min)
- **O que ensina:** mostra, como texto, a fórmula que está em outra célula, e não o resultado. A exibição se atualiza quando a fórmula é editada. Serve para estudar e documentar as próprias fórmulas.
- **Sintaxe:** `FÓRMULATEXTO(referência)`
- **Fórmula:**
  ```
  =FÓRMULATEXTO(G4)   → "=CONCATENAR(B4;" ";TEXTO(D4;"dd/mm/aaaa");" ";F4)"
  ```
- **No Google Sheets:** existe (FORMULATEXT) (não citado no curso).

### #F146 — MUDAR e SUBSTITUIR (7,1 min)
- **O que ensina:** duas formas de trocar parte de um texto. O **MUDAR** troca **por posição**. O **SUBSTITUIR** troca **pelo conteúdo** e permite escolher qual ocorrência. O exemplo usa a palavra "DEMITIDO" (coluna filtrada por ela) e e-mails com "@" no lugar do ponto.
- **Sintaxes:**
  - `MUDAR(texto_antigo; núm_inicial; núm_caract; novo_texto)`
  - `SUBSTITUIR(texto; texto_antigo; novo_texto; [núm_da_ocorrência])`
- **Fórmulas da aula** (I5 = "DEMITIDO"):
  ```
  =MUDAR(I5;4;1;"#")          → DEM#TIDO
  =MUDAR(I5;4;3;"#")          → DEM#DO
  =MUDAR(I5;4;5;"#")          → DEM#
  =SUBSTITUIR(I5;"I";"#";2)   → DEMIT#DO  (só o 2º I)
  =SUBSTITUIR(I5;"I";"#";1)   → DEM#TIDO  (só o 1º I)
  =SUBSTITUIR(B5;"@";".";2)   → "usuario@provedor@com" vira "usuario@provedor.com"
  ```
- **Pegadinhas e erros que ele aponta:**
  - No e-mail ele explica certo: sem o 4º argumento troca **todos** os "@"; com 1 troca o primeiro (errado); com 2 troca só o segundo.
  - Correção desta nota: no exemplo `=SUBSTITUIR(I5;"D";"#")` ele diz que troca só o primeiro D. Sem o 4º argumento, porém, o SUBSTITUIR troca **todas** as ocorrências: "DEMITIDO" vira "#EMITI#O".
  - Não citado no curso: o SUBSTITUIR diferencia maiúsculas de minúsculas.
- **No Google Sheets:** `MUDAR` (REPLACE) e `SUBSTITUIR` (SUBSTITUTE) iguais. Há também `REGEXREPLACE` para trocas por padrão (não citado no curso).

## Tabela-resumo das funções do módulo

| Função | Sintaxe | Para quê |
|---|---|---|
| ARRUMAR | `ARRUMAR(texto)` | Tirar espaços sobrando |
| NÚM.CARACT | `NÚM.CARACT(texto)` | Contar caracteres, espaços incluídos |
| PROCURAR | `PROCURAR(procurado; texto; [início])` | Posição de um trecho, diferenciando maiúsculas |
| LOCALIZAR | `LOCALIZAR(procurado; texto; [início])` | Igual, sem diferenciar maiúsculas |
| ESQUERDA | `ESQUERDA(texto; [n])` | N caracteres do começo |
| DIREITA | `DIREITA(texto; [n])` | N caracteres do fim |
| EXT.TEXTO | `EXT.TEXTO(texto; início; n)` | N caracteres do meio |
| CONCATENAR / & | `CONCATENAR(a; b; …)` / `a&b` | Juntar células e textos |
| TEXTO | `TEXTO(valor; "formato")` | Número, data ou hora como texto formatado |
| FÓRMULATEXTO | `FÓRMULATEXTO(ref)` | Mostrar a fórmula de uma célula |
| MUDAR | `MUDAR(texto; início; n; novo)` | Trocar por posição |
| SUBSTITUIR | `SUBSTITUIR(texto; antigo; novo; [ocorrência])` | Trocar por conteúdo; sem a ocorrência, troca todas |

## Ideias-chave do módulo

- Primeiro **limpe** (ARRUMAR), depois meça e corte. Espaço é caractere e quebra contagens e buscas.
- Nunca corte texto com número fixo quando o tamanho varia. Ache o **separador** com PROCURAR/LOCALIZAR e use a posição dele ±1 em ESQUERDA, EXT.TEXTO e DIREITA.
- Para achar a 2ª ocorrência de algo, comece a busca em "posição da 1ª + 1".
- Ao juntar texto com data, moeda ou hora, embrulhe o número em `TEXTO(valor;"formato")`. Pegue o código em Formatar > Personalizado.
- Depois de transformar com fórmula, **cole como valores** antes de apagar as colunas de origem.
- SUBSTITUIR sem o 4º argumento troca todas as ocorrências. Para trocar uma só, informe qual.
