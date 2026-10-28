---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "09 - Classificação de Dados Personalizada e Filtragem Avançada"
aulas: "#F051 a #F052"
atualizado: 2026-10-28
---
# Módulo 09 — Classificação personalizada e filtro avançado

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

A caixa **Classificar** ordena por vários níveis em ordem de prioridade, e o **Filtro Avançado** usa um pequeno intervalo de critérios (cabeçalho + valor) para copiar o resultado filtrado para outro lugar, sem mexer na base bruta.

## Aulas

### #F051 — Classificação personalizada (4 min)

- **O que ensina:** classificar por vários níveis (1º critério, 2º critério, 3º…) e mudar a prioridade entre eles.
- **Passo a passo:**
  1. Abra a caixa **Classificar** por **Página Inicial > Classificar e Filtrar > Personalizar Classificação…** ou por **Dados > Classificar** (o botão grande).
  2. Em cada nível você escolhe três coisas:
     - **Coluna:** qual coluna (ex.: Localização).
     - **Classificar em:** Valores da Célula / Cor da Célula / Cor da Fonte / Ícone de Formatação Condicional.
     - **Ordem:** A a Z / Z a A / **Lista Personalizada…** (em números: Menor para Maior; em datas: Mais Antigo para Mais Novo).
  3. **Adicionar Nível** cria o critério seguinte. Exemplo da aula:
     - Nível 1: Localização, A a Z
     - Nível 2: Nome do funcionário, Z a A
     - Nível 3: Salário base, do menor para o maior
  4. Os níveis de cima têm prioridade. Para reordenar, selecione o nível e use as **setas Mover para Cima / Mover para Baixo**. No exemplo, o salário tinha entrado no meio, e ele desceu esse nível para o último lugar.
  5. Também testa Data de entrada (Mais Antigo para Mais Novo) como nível.
- **Fórmulas:** nenhuma.
- **Pegadinhas e erros que ele aponta:**
  - O 2º nível só reordena **dentro dos empates do 1º**. Por isso a lista de nomes não sai "intacta" de Z a A: ela respeita primeiro os estados.
  - Em base pequena (21 linhas), o 3º e o 4º nível quase não mudam nada. A diferença aparece em bases grandes.
  - Marque **Meus dados contêm cabeçalhos** na caixa, senão o cabeçalho é ordenado junto. *(não citado no curso)*
  - A **Lista Personalizada** serve para ordens que não são alfabéticas (ex.: Trabalhando → Em processo de contratação → Demitido, ou meses jan, fev, mar…). *(não citado no curso)*
- **No Google Sheets:** **Dados > Classificar intervalo > Opções avançadas de classificação de intervalo**. Marque "Os dados têm linha de cabeçalho" e use **Adicionar outra coluna de classificação** para cada nível. Não há lista personalizada nem classificação por ícone. Para ordem personalizada, use uma coluna auxiliar ou a fórmula `=SORT(A2:H22; MATCH(E2:E22; {"Trabalhando";"Em processo de contratação";"Demitido"}; 0); TRUE)` (o Sheets aceita os nomes em inglês). *(não citado no curso)*

### #F052 — Filtro avançado (13,5 min)

- **O que ensina:** filtrar a base sem mexer nela, copiando o resultado para uma área de análise ao lado, guiado por um intervalo de critérios que você monta na própria planilha.
- **Passo a passo:**
  1. **Monte o intervalo de critérios:** copie os **cabeçalhos exatos** das colunas que quer usar (ele seleciona com Ctrl + clique e cola ao lado, em J2:K2) e, na linha de baixo, escreva os valores:

     ```
           J              K
     2   Localização    Status
     3   Minas Gerais   Em processo de contratação
     ```

  2. Clique em qualquer célula da base e vá em **Dados > Classificar e Filtrar > Avançado**. Abre a caixa **Filtro Avançado**.
  3. Preencha a caixa:
     - **Ação:** marque **Copiar para outro local**. "Filtrar a lista no local" é igual ao AutoFiltro comum e esconde linhas da base.
     - **Intervalo da lista:** a base inteira com cabeçalho (o Excel detecta sozinho, ex.: `$A$2:$H$23`). Ele chama de "conjunto de dados bruto".
     - **Intervalo de critérios:** `$J$2:$K$3` (cabeçalhos + linha de valores).
     - **Copiar para:** a célula onde o resultado começa (ele usa J9, logo abaixo).
     - Marque **Somente registros exclusivos** (ele marca sempre).
  4. **OK**: o resultado traz **todas as colunas** da base, só das linhas que atendem aos critérios. Não traz só as colunas dos critérios, porque o critério é só a referência para filtrar.
  5. **Trocar o critério:** mude o valor da célula (ex.: J3 = "Rio de Janeiro") e **rode o Avançado de novo**. O Excel lembra os intervalos, mas é preciso marcar de novo **Copiar para outro local** e **Somente registros exclusivos**.
     - Rio de Janeiro + Em processo de contratação: resultado **vazio**. Ele confere com o AutoFiltro e de fato não há ninguém.
     - Só "Rio de Janeiro" com Status **em branco**: traz os **5** funcionários do RJ. Critério em branco = sem restrição naquela coluna.
  6. **Adicionar um critério novo:** ele acrescenta o cabeçalho "Salário base" em L2 e o valor 6523 em L3 (e apaga os demais valores). O resultado esperado são 11 pessoas, mas veio a **base inteira (21)**. O motivo é que o intervalo de critérios continuava `J2:K3` e o L ficou de fora. Corrigido para `$J$2:$L$3`, vieram as **11** pessoas que ganham R$ 6.523.
- **Fórmulas e lógica do intervalo de critérios:**
  - O cabeçalho do critério tem que ser **idêntico** ao da base (por isso ele copia e cola, em vez de digitar).
  - **Mesma linha = E** (todas as condições juntas). Exemplo da aula: Minas Gerais **e** Em processo de contratação.
  - **Linhas diferentes = OU** *(não citado no curso)*:

    ```
    Localização     Status
    Minas Gerais    Em processo de contratação   ← MG E em contratação
    Rio de Janeiro                               ← OU qualquer um do RJ
    ```

  - Operadores e curingas nas células de valor funcionam *(não citado no curso)*: `>3000` no Salário base, `>=01/04/2020` na Data de entrada, `M*` no Nome. Para "salário entre 3 e 6 mil", repita o cabeçalho em duas colunas (`Salário base | Salário base` → `>=3000 | <=6000`).
  - Linha de valores **toda em branco** dentro do intervalo de critérios = traz tudo (cuidado ao selecionar uma linha a mais).
  - No Excel 365 o mesmo resultado sai, sempre atualizado, com a fórmula FILTRO *(não citado no curso)*:

    ```
    =FILTRO(A3:H23; (B3:B23="Minas Gerais") * (E3:E23="Em processo de contratação"); "Nenhum resultado")
    ```

    `*` = E; `+` = OU, ex.: `((B3:B23="Minas Gerais") + (B3:B23="Rio de Janeiro"))`.
- **Pegadinhas e erros que ele aponta:**
  - **Mudou o critério de tamanho, refaça o intervalo de critérios.** Se acrescentar uma coluna de critério e não reselecionar, o Excel ignora a coluna nova e traz todo mundo (o erro que ele cometeu ao vivo).
  - Se mudar a base de lugar ou de tamanho, reselecione o **Intervalo da lista**. Se quiser outro destino, mude o **Copiar para**.
  - O resultado **não se atualiza sozinho**. A cada mudança é preciso rodar Dados > Avançado de novo (Copiar para outro local + Somente registros exclusivos + OK).
  - "Somente registros exclusivos" também elimina linhas 100% repetidas da saída. Em base com duplicados verdadeiros, a contagem cai. *(não citado no curso)*
  - Uso que ele indica: área de análise ou apresentação "expressa" sem bagunçar a base.
- **No Google Sheets:** **não existe** Filtro Avançado. Use a função FILTER, que atualiza sozinha *(não citado no curso)*:

  ```
  =FILTER(A3:H23; B3:B23=J3; E3:E23=K3)
  ```

  Cada condição separada por `;` é um E. Para OU, some as condições: `=FILTER(A3:H23; (B3:B23="Minas Gerais")+(B3:B23="Rio de Janeiro"))`. Para critério "em branco = tudo": `=FILTER(A3:H23; (J3="")+(B3:B23=J3); (K3="")+(E3:E23=K3))`. A alternativa com SQL é `=QUERY(A2:H23; "select * where B = 'Minas Gerais' and E = 'Em processo de contratação'"; 1)`.

## Atalhos do módulo

| Atalho / caminho | O que faz |
| ---------------- | --------- |
| Dados > Classificar | Abre a caixa de classificação por níveis |
| Página Inicial > Classificar e Filtrar > Personalizar Classificação | Mesma caixa |
| Dados > Classificar e Filtrar > Avançado | Abre o Filtro Avançado |
| Ctrl + clique | Seleciona cabeçalhos não vizinhos para copiar como critério |
| Ctrl + Shift + L | AutoFiltro comum, usado para conferir o resultado do avançado |

## Ideias-chave do módulo

- Classificação por níveis: o 1º nível manda e os seguintes só desempatam. Ordene os níveis com as setas.
- O Filtro Avançado é "base bruta + critérios + destino". Marque sempre Copiar para outro local para não mexer na base.
- Os cabeçalhos dos critérios são copiados da base e nunca digitados. Na mesma linha valem como E, em linhas diferentes como OU, e célula em branco não filtra nada.
- Mexeu no tamanho dos critérios ou da base, reselecione os intervalos. Se veio "todo mundo", o intervalo de critérios está errado.
- O resultado é uma cópia estática. Quando precisar de algo que se atualiza sozinho, use FILTRO no Excel 365 ou FILTER/QUERY no Sheets.
