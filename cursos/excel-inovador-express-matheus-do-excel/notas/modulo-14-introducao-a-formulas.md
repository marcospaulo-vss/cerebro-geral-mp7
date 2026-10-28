---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "14 - Introducao a Funcoes e Formulas"
aulas: "#F082 a #F091"
atualizado: 2026-10-28
---

# Módulo 14 — Introdução a funções e fórmulas

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

Fórmula é conta de calculadora (`+ - * / ^`), função é um "pacotinho" pronto do Excel (`SOMA`, `PROCV`...); as duas se misturam na mesma célula, sempre referenciando células (nunca números digitados), respeitando a ordem de cálculo, travando com `$`/`F4` (ou nomeando a célula) e tratando porcentagem como decimal (`10% = 0,1`).

> Separador de argumentos no Excel em português: `;` (ponto e vírgula). Decimal: `,`.

## Aulas

### #F082 — Qual a diferença entre função e fórmula

- **O que ensina:** abertura dos 6 módulos de funções e fórmulas; vocabulário básico.
- **Conceitos:**
  - **Fórmula:** o que se faz numa calculadora — soma, subtração, divisão, potência. Ex.: `=C3+C4+C5+C6`.
  - **Função:** pacote pronto do Excel. Ex.: `SOMA`, `PROCV`, `SE`, `CONT.SE`. Ficam organizadas na guia **Fórmulas** por categoria (Lógica, Texto, Data e Hora, Pesquisa e Referência...).
  - **Escolher × entrar na função:** ao digitar `=SOMA` o Excel lista tudo que começa com SOMA (`SOMA`, `SOMAQUAD`, `SOMARPRODUTO`, `SOMASE`, `SEQUÊNCIA`... — ele cita "soma sequência", transcrição incerta). Para **entrar** na função: `Tab` ou duplo clique no item (abre o parêntese). Também pode digitar o `(`.
  - **Argumentos:** o nome correto é "argumentos" (ele costuma dizer "critérios" no curso). Ex.: `SOMA(núm1; [núm2]; ...)`, `PROCV(valor_procurado; matriz_tabela; núm_índice_coluna; [procurar_intervalo])`.
  - **Argumento entre colchetes `[ ]` = opcional.** A função funciona sem ele.
- **Fórmulas da aula:**

  ```
  =C3+C4+C5+C6+C7+C8
  =SOMA(C3:C8)
  ```

  Fórmula + função na mesma célula (quanto o cartão de crédito representa do total de formas de pagamento → **15%** na aula):

  ```
  =C5/SOMA(C3:C8)
  ```

  (endereços ilustrativos; transcrição incerta quanto às células exatas). Para arrastar para baixo precisa travar o intervalo da SOMA (aula #F085).
- **Pegadinhas e erros que ele aponta:**
  - Fechar o parêntese: numa função simples, `Enter` sem fechar funciona; em função dentro de função o Excel pode oferecer a correção (aceite com **Sim**) ou dar erro — aí você caça o parêntese faltando.
  - **`Alt + =` (AutoSoma) só pega números acima ou à esquerda** da célula. Números à direita não são reconhecidos.
- **No Google Sheets:** igual: lista de sugestões ao digitar, `Tab` aceita a sugestão, colchetes = opcional na ajuda da função. Separador `;` com localidade Brasil (`,` em localidade EUA) (não citado no curso).

### #F083 — Funções que fazem referência a outras células (e cálculos básicos)

- **O que ensina:** os 5 operadores e por que referenciar células em vez de digitar números.
- **Operadores:**

  | Operação | Símbolo | Exemplo da aula | Resultado |
  | -------- | ------- | --------------- | --------- |
  | Adição | `+` | `=20+5` | 25 |
  | Subtração | `-` | `=20-5` | 15 |
  | Multiplicação | `*` (asterisco) | `=20*5` | 100 |
  | Divisão | `/` (barra) | `=20/5` | 4 |
  | Potência | `^` (acento circunflexo) | `=2^2` / `=2^3` / `=20^5` | 4 / 8 / 3.200.000 |

- **Versão com referência** (vendas: Funcionário A = 20 em C6, Funcionário B = 5 em C7):

  ```
  =C6+C7
  =C6-C7
  =C6*C7
  =C6/C7
  =C6^C7
  ```

  Ao mudar C6 de 20 para 25, todas as fórmulas com referência atualizam (soma vira 30); as digitadas (`=20+5`) continuam 25.
- **Dicas:** ao clicar nas células durante a fórmula, o Excel **colore cada referência** (C6 azul, C7 vermelho) para você conferir. `F2` entra na célula para editar.
- **Pegadinhas e erros que ele aponta:** digitar o operador `^` duas vezes (acento) gera erro; número digitado dentro da fórmula não acompanha mudança de dado.
- **No Google Sheets:** idêntico (não citado no curso).

### #F084 — A ordem exata dos cálculos

- **O que ensina:** precedência dos operadores (a mesma da escola): **1º parênteses → 2º potência → 3º multiplicação e divisão → 4º adição e subtração**.
- **Exemplos da aula** (B5 = 10, C5 = 5, E5 = 2):

  ```
  =B5+C5*E5       → 20   (5*2=10; 10+10)
  =(B5+C5)*E5     → 30   (10+5=15; 15*2)
  =B5-C5*E5       → 0    (5*2=10; 10-10)
  =(B5-C5)*E5     → 10   (10-5=5; 5*2)
  =2^2+4          → 8    (2²=4; 4+4)
  =2^(2+4)        → 64   (2+4=6; 2⁶)
  =10/5^2         → 0,4  (5²=25; 10/25)
  =(10/5)^2       → 4    (10/5=2; 2²)
  ```

  (Nos dois últimos blocos ele usa células; os números são os que estavam nelas.)
- **Pegadinhas e erros que ele aponta:** ler a fórmula da esquerda para a direita engana (`10+5*2` não é 30). Na dúvida, ponha parênteses — eles mandam em tudo. A planilha da aula está para download na plataforma.
- **No Google Sheets:** mesma precedência (não citado no curso).

### #F085 — Trancamento de células (referências relativas, mistas e absolutas)

- **O que ensina:** o `$` e o `F4`. Cenário: vendas de março, abril e maio por funcionário e uma comissão única de **2% em F3**.
- **Passo a passo:**
  1. Primeira célula: `=C3*F3` → R$ 30 × 2% = **R$ 0,60**.
  2. Arrastando para a direita ou para baixo, o resultado vem zerado: a referência F3 também "anda" (vira G3, F4...). Isso é **referência relativa**.
  3. Corrigir: travar F3.
- **Os quatro tipos:**

  ```
  =C3*F3      relativa: anda para os lados e para baixo
  =C3*$F3     mista: coluna travada (pode arrastar para a direita; para baixo ainda anda)
  =C3*F$3     mista: linha travada (pode arrastar para baixo; para a direita ainda anda)
  =C3*$F$3    absoluta: não anda para lugar nenhum
  ```

  `$` antes da **letra** trava a coluna; `$` antes do **número** trava a linha.
- **Atalho `F4`:** com o cursor na referência (antes do `Enter`), cada `F4` alterna: `$F$3` → `F$3` → `$F3` → `F3` → volta a `$F$3`.
- **Pegadinhas e erros que ele aponta:** travar só a coluna resolve o arrasto para o lado mas não para baixo; a solução para arrastar nas duas direções é a absoluta. Ele deixou na planilha um "colinha" com os 4 casos.
- **No Google Sheets:** igual, `F4` também alterna (no Mac `Fn + F4` conforme o teclado) (não citado no curso).

### #F086 — Cálculos com porcentagem (6 exemplos)

- **Base:** no Excel, **10% e 0,1 são o mesmo número**; % é só formato.
- **Três jeitos de mostrar como %:** botão **%** (Página Inicial > Número); caixa **Geral > Porcentagem** (vem com 2 casas: 20,00%); **`Ctrl + Shift + %`** (= `Ctrl + Shift + 5`). Botões **Aumentar/Diminuir casas decimais** ao lado ajustam as casas.
- **Exemplos** (celular de R$ 5.000; os valores de 5.000 nos exemplos são `=D3`, ligados à célula do topo, então mudar o preço lá atualiza tudo):

  1. **Qual % de desconto é R$ 1.000 sobre R$ 5.000?** desconto ÷ total:

     ```
     =1000/5000      → 0,2 → 20%
     ```

     Na planilha: `=valor_desconto/valor_total`.
  2. **Quanto em R$ são 10% de desconto?** total × %:

     ```
     =C8*D8          → 500     (C8 = 5.000; D8 = 10%)
     ```

     `=C8*0,1` ou `=C8*10%` também dão 500, mas não acompanham mudança no %. Prefira referenciar a célula do %.
  3. **Variação % entre dois preços** (2019: 5.000 em C10; 2020: 6.700 em E10):

     ```
     =E10/C10-1      → 34%
     ```

     Sem o `-1` dá 134% (o valor antigo é o 100%; o `-1` tira esse 100% e deixa só a variação). Prova: `=C10*134%` = 6.700.
  4. **Preço com acréscimo de 13%** (em duas etapas: `=C8*D8` = 650 e `=C8+650` = 5.650; ou numa célula só):

     ```
     =C8+C8*D8       → 5.650
     ```

     Pode reforçar com parênteses `=C8+(C8*D8)`, mas não precisa (multiplicação vem antes da soma). Equivalente (não citado no curso): `=C8*(1+D8)`.
  5. **Preço com desconto de 12%** (12% de 5.000 = 600):

     ```
     =C8-C8*D8       → 4.400
     ```

     Equivalente (não citado no curso): `=C8*(1-D8)`.
  6. **Participação de cada funcionário no total de vendas** (total R$ 722 em C16 = 100%; Funcionário A vendeu R$ 30 em C4):

     ```
     =C4/$C$16                → 0,0415... → 4%
     =C4/SOMA($C$4:$C$15)     → mesmo resultado, sem precisar da célula de total
     ```

     (intervalo da SOMA ilustrativo; transcrição incerta). Sem travar, ao arrastar o divisor desce para células vazias e dá **`#DIV/0!`** (divisão por zero). Trave com `F4`.
- **Pegadinhas e erros que ele aponta:** resultado 0,2 "estranho" é só formato — aplique %. Esquecer o `-1` na variação dá 134% em vez de 34%. A transcrição diz "0,4155" no exemplo 6; o certo é 0,04155 (30/722).
  - Atenção à regra dele "sempre o valor maior em cima" no exemplo 3: o correto é **valor novo ÷ valor antigo − 1** (numa queda, o novo é menor e o resultado sai negativo, o que está certo). A regra "valor maior" só vale para o caso de aumento — duvidoso como regra geral.
- **No Google Sheets:** as seis fórmulas funcionam iguais; `Ctrl + Shift + 5` formata como % (não citado no curso).

### #F087 — Nomes de intervalos

- **O que ensina:** em vez de travar com `$`, dar um **nome** à célula da comissão e usá-lo nas fórmulas.
- **Passo a passo:**
  1. Clique em F3 (2% de comissão).
  2. Jeito 1: **Fórmulas > Definir Nome**. Jeito 2 (mais comum): clique na **Caixa de Nome** (à esquerda da barra de fórmulas, onde aparece "F3"), digite `ComissãoPadrão` e **`Enter`**.
  3. Limpe os resultados antigos (Página Inicial > Limpar > Limpar Conteúdo) e refaça: `=C3*Comiss` → escolha **ComissãoPadrão** na lista > `Tab` > `Enter`:

     ```
     =C3*ComissãoPadrão
     ```

  4. Arraste para a direita e para baixo sem medo: o nome sempre aponta para F3 (ex.: D14 vira `=D5*ComissãoPadrão`).
- **Regras do nome:** **sem espaço** (use maiúscula em cada palavra ou `_`, ex. `Comissao_Padrao`); acento é aceito. Ao selecionar o nome na fórmula, a célula nomeada fica destacada.
- **No Google Sheets:** **Dados > Intervalos nomeados** (ou digitar o nome na caixa de nome, à esquerda da barra de fórmulas) (não citado no curso). Nomes não aceitam espaço; acento pode dar problema — prefira sem acento.

### #F088 — Utilizando o Gerenciador de Nomes

- **Passo a passo:**
  - **Fórmulas > Gerenciador de Nomes** abre a lista de nomes com Valor e **Refere-se a**, ex.:

    ```
    ='Trancamento de Células'!$F$3
    ```

  - **Excluir:** selecione um ou vários (`Ctrl` + clique) > **Excluir** > OK.
  - **Mudar a célula do nome:** duplo clique (ou **Editar**) > setinha em "Refere-se a" > clique em outra célula (na aula E3) > OK. **Todas as fórmulas que usam o nome passam a usar a nova célula na hora** (os valores de todos os funcionários mudaram).
  - **Renomear:** mesma caixa Editar (ele acrescenta um `_` no nome); as fórmulas continuam funcionando.
  - **Novo:** botão **Novo** > nome `ComissãoPadrão2` > Refere-se a F4 > OK. Aparece sem valor até você digitar algo em F4 (4%). Fórmula: `=C3*ComissãoPadrão2`; arrastar; mudar F4 para 41% recalcula tudo.
- **Pegadinhas e erros que ele aponta:** "dica de ouro" — **não encha o arquivo de nomes**: você esquece o que cada um significa. Use para valores fixos importantes (comissão, taxa, meta).
- **No Google Sheets:** painel **Dados > Intervalos nomeados** (editar, mudar intervalo, excluir) (não citado no curso).

### #F089 — Explorando a biblioteca de funções

- **O que ensina:** onde achar funções quando você esquece o nome ou os argumentos.
- **Guia Fórmulas > Biblioteca de Funções:**
  - **Usadas Recentemente** (PROCV, AGORA, SOMA, MÉDIA...).
  - Categorias: **Financeira, Lógica, Texto, Data e Hora, Pesquisa e Referência, Matemática e Trigonometria** (ex.: `SOMASE` fica em Matemática e Trigonometria). Passar o mouse mostra o que a função faz.
  - **AutoSoma** (setinha): Soma, Média, Contar Números, Máx, Mín, Mais Funções.
  - **Inserir Função (fx):** caixa "Procure por uma função" — digite `PROCV` > **Ir** > lê a descrição > duplo clique abre os argumentos com explicação de cada um. Também filtra por categoria.
- **No Google Sheets:** **Inserir > Função** (por categoria) e a ajuda que aparece ao digitar `=FUNÇÃO(` (não citado no curso).

### #F090 — A próxima etapa

- Vídeo curto (0,6 min, sem marcação de tempo na transcrição, mas legível): daqui em diante o curso passa por cada função. Ele diz que o Excel tem "por volta de **420 funções**" e que vai ensinar só as principais do dia a dia — número **duvidoso** (as versões atuais têm bem mais de 450; não verificado no curso).

### #F091 — Funções ALEATÓRIO e ALEATÓRIOENTRE

- **O que ensina:** gerar dados de teste (vendas de abril e maio) sem digitar um por um.
- **Fórmulas:**

  ```
  =ALEATÓRIO()              → número entre 0 e 1 (sem argumentos)
  =ALEATÓRIOENTRE(20;70)    → inteiro entre 20 (inferior) e 70 (superior)
  ```

- **Passo a passo:** `=ALEATÓRIO` + `Tab` + `)` + `Enter`. Para faixa: `=ALEATÓRIOENTRE` + `Tab` + `20;70` + `Enter`; a célula estava em Contábil, então sai como moeda. Arraste a alça para baixo; ou selecione o bloco e arraste de novo para preencher as outras colunas.
- **Recalcular:** `F9` sorteia de novo (notebook: `Fn + F9`).
- **Pegadinhas e erros que ele aponta:** é uma função sem argumento — os parênteses vazios são obrigatórios. Também (não citado no curso): ela **muda a cada edição** na planilha; para fixar os números, copie e cole como valores (`Alt, C, V, V`).
- **No Google Sheets:** `=ALEATÓRIO()` e `=ALEATÓRIOENTRE(20;70)` existem iguais; não há `F9` — recalcula a cada edição ou pelo intervalo em **Arquivo > Configurações > Cálculo** (não citado no curso).

## Atalhos do módulo

| Atalho | O que faz |
| ------ | --------- |
| `Tab` (na lista de sugestões) | Entra na função escolhida (abre o parêntese) |
| Duplo clique no item da lista | Mesmo efeito do `Tab` |
| `Alt + =` | AutoSoma (só números acima ou à esquerda) |
| `F2` | Editar a célula |
| `F4` | Alterna `$F$3` → `F$3` → `$F3` → `F3` |
| `Ctrl + Shift + %` | Formato porcentagem |
| Caixa de Nome + `Enter` | Nomear célula/intervalo |
| Fórmulas > Gerenciador de Nomes | Editar, mudar referência, excluir nomes |
| Fórmulas > Inserir Função (fx) | Procurar função e ver argumentos |
| `F9` / `Fn + F9` | Recalcular (sorteia de novo ALEATÓRIO) |
| `Esc` | Sai da célula sem gravar |

## Ideias-chave do módulo

- Nunca digite número dentro da fórmula: referencie a célula, para o resultado acompanhar a mudança.
- Parênteses primeiro, depois potência, depois `* /`, depois `+ -`; na dúvida, ponha parênteses.
- Vai arrastar a fórmula? Pense no que deve ficar parado e trave com `F4` — ou dê nome à célula fixa (taxa, comissão, meta).
- Porcentagem é decimal: aumento = `valor*(1+%)`, desconto = `valor*(1-%)`, variação = `novo/antigo-1`, participação = `parte/total` com o total travado.
- Argumento entre colchetes é opcional; `Inserir Função` mostra o que cada argumento pede.
- `ALEATÓRIOENTRE` gera massa de teste rápida; cole como valores para congelar.
