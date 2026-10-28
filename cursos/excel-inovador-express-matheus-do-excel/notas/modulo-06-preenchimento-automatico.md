---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "06 - Fazendo o Excel preencher dados de forma automática"
aulas: "#F034 a #F039"
atualizado: 2026-10-28
---
# Módulo 06 — Preenchimento automático

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

A alça de preenchimento, as listas personalizadas e o Preenchimento Relâmpago (`Ctrl+E`) fazem o Excel continuar sequências e padrões sozinho: você dá um ou dois exemplos e ele completa o resto.

## Aulas

### #F034 — Alça de Preenchimento #1

- **O que ensina:** o que é a alça (o quadradinho no canto inferior direito da célula selecionada) e 5 dos 8 exemplos (números, pares, ímpares, texto+número, horas).
- **Como reconhecer a alça:** o cursor tem três formas. Cruz branca grossa = selecionar; seta de 4 pontas preta (sobre a borda) = mover; **cruz preta fina (sinal de +)** sobre o quadradinho = alça de preenchimento. Clique e arraste para baixo, direita ou esquerda. Enquanto arrasta, aparece ao lado o valor que vai ficar na última célula.
- **Passo a passo:**
  1. **Sequência 1 a 14 a partir de um número só:** digite `1`, arraste a alça para baixo. Por padrão ele **copia** (tudo vira 1). Logo ao soltar, clique no botão **Opções de Autopreenchimento** (aparece no canto inferior direito) > **Preencher Série**. As opções do botão: Copiar células (padrão), Preencher série, Preencher formatação somente, Preencher sem formatação, Preenchimento relâmpago.
  2. **Sequência a partir de dois números:** digite `1` e `2`, selecione **as duas** células e arraste: o Excel entende o passo (+1) e continua 3, 4, 5...
  3. **Só pares:** `2` e `4`, seleciona as duas, arrasta → 6, 8, 10...
  4. **Só ímpares:** `1` e `3` → 5, 7... (no exemplo foi até 23). Vale qualquer passo ("de 3 em 3": `1` e `4`).
  5. **Para a direita e para a esquerda** também funciona. Para a esquerda com `2` e `4` ele segue a lógica no sentido contrário. Se selecionar só uma célula, nada acontece: selecione as duas.
  6. **Texto + número** (ex.: `Funcionário 1`): basta **uma** célula; arrastar já gera Funcionário 2, 3, 4... Com dois exemplos (`... 1` e `... 3`) ele faz de 2 em 2.
  7. **Horas:** célula com `10:00` formatada como Hora. Arrastar gera de 1 em 1 hora (11:00, 12:00... até 19:00). Para meia em meia hora: `10:00` e `10:30`, seleciona as duas, arrasta. De 15 em 15 min: `10:00` e `10:15`.
- **Atalho citado:** **`Ctrl+D`** copia a primeira célula da seleção para baixo (selecione a célula e o intervalo com `Shift+seta para baixo`, depois `Ctrl+D`). Para apagar uma coluna de dados: `Ctrl+Shift+seta para baixo` e `Delete`.
- **Fórmulas:** nenhuma.
- **Pegadinhas:** um número sozinho é **copiado**, não incrementado; texto+número sozinho já incrementa. Clique no botão de opções **antes** de clicar em outro lugar, senão ele some.
- **No Google Sheets:** a alça existe e funciona igual com dois exemplos (pares, ímpares, horas). Não há o botão "Opções de Autopreenchimento" (copiar x série). Com um número só, o comportamento varia; o seguro é dar dois exemplos ou segurar `Ctrl` ao arrastar para alternar entre copiar e incrementar (teste na sua conta). Alternativa por fórmula (não citado no curso):

```
=SEQUÊNCIA(14)                       → 1 a 14 em coluna
=SEQUÊNCIA(10;1;2;2)                 → 2, 4, 6 ... 20
=SEQUÊNCIA(10;1;TEMPO(10;0;0);1/48)  → horas de meia em meia (formatar como hora)
```
(No Excel 365 pt-BR o nome é `SEQUÊNCIA`; no Sheets aparece `SEQUENCE` ou o nome localizado, conforme o idioma. Separador `;`.)

### #F035 — Alça de Preenchimento #2

- **O que ensina:** exemplos 6 a 8 (meses, datas, dias da semana) e as opções de formatação da alça.
- **Meses:** `janeiro` + arrastar → fevereiro, março... `jan` → fev, mar... Funciona porque meses estão numa **lista personalizada** de fábrica (ver #F037). Só funciona com o nome completo ou a abreviação de 3 letras: `jane` apenas copia.
- **Datas** (data completa por extenso ou abreviada `01/01/2020`): arrastar → dia a dia. Com data, o botão de opções ganha 4 opções exclusivas:
  - **Preencher dias:** dias corridos (igual a Preencher série).
  - **Preencher dias da semana:** só segunda a sexta. Ex.: some 04/01/2020 e 05/01/2020 (sábado e domingo), 11 e 12/01 etc.
  - **Preencher meses:** mesmo dia, mês seguinte (01/01, 01/02, 01/03...; se começar em 02/01, dá 02/02, 02/03...).
  - **Preencher anos:** 02/01/2020, 02/01/2021...
- **Dias da semana por extenso:** `segunda-feira` + arrastar → terça-feira... domingo, e recomeça. Só `segunda` (sem "-feira") **não** funciona, porque não está na lista. `sábado` e `domingo` funcionam (na lista não têm "-feira"). Para a esquerda vem ao contrário (segunda, domingo, sábado...).
- **Opções de formatação da alça:**
  - **Copiar células** (padrão): conteúdo + formato.
  - **Preencher formatação somente:** só o formato (fundo amarelo, negrito, fonte vermelha, %). As células ficam vazias; o que você digitar já sai formatado (ex.: `45` aparece amarelo, negrito, vermelho).
  - **Preencher sem formatação:** conteúdo sem o formato (vem `1` em vez de `100%`, sem cores).
- **Atalho de opções:** arraste a alça com o **botão direito** do mouse; ao soltar, o menu de opções aparece direto (inclui também opções de data e algumas a mais).
- **Pegadinhas:** texto que não está numa lista personalizada não vira série (não aparece "Preencher série").
- **No Google Sheets:** meses e datas continuam ao arrastar (dia a dia). Meses por nome dependem do idioma/localidade da planilha. **Não há** "preencher dias da semana", "meses" ou "anos" no botão; use fórmula (não citado no curso):

```
=DIATRABALHO(A2;1)        → próximo dia útil após A2 (arraste para baixo)
=DATAM(A2;1)              → mesmo dia, mês seguinte
=DATAM(A2;12)             → mesmo dia, ano seguinte
```
Pintar formatação substitui "Preencher formatação somente".

### #F036 — Caso a alça de preenchimento não apareça

- **Problema:** não aparece o quadradinho ou o cursor não vira cruz preta.
- **Passo a passo:** **Arquivo > Opções > Avançado >** marcar **"Habilitar alça de preenchimento e arrastar e soltar célula"** > OK.
- **No Google Sheets:** a alça está sempre ativa; não há essa opção. (não citado no curso)

### #F037 — Criar Listas Personalizáveis

- **O que ensina:** onde ficam as listas que a alça usa e como criar as suas.
- **Onde fica:** **Arquivo > Opções > Avançado >** rolar até o fim, seção "Geral": **"Criar listas para uso em classificações e sequências de preenchimento" > Editar Listas Personalizadas**. As listas de fábrica (dias da semana abreviados e completos, meses abreviados e completos) não podem ser apagadas; as suas, sim.
- **Por que `segunda` não funciona:** a lista de fábrica tem `segunda-feira`. A primeira entrada que você digita precisa bater com um item da lista.
- **Criar lista digitando:**
  1. Na caixa, clique em **NOVA LISTA** (obrigatório; não basta selecionar uma lista).
  2. Em "Entradas da lista", digite os itens separados por **vírgula e espaço** (ex.: `Funcionário A, Funcionário B, Funcionário C`) ou um por linha.
  3. Clique em **Adicionar** (se der OK direto, **não grava**), depois **OK** e **OK**.
  4. Agora digitar `Funcionário A` e arrastar gera A, B, C, A, B, C... (repete ao acabar a lista). Maiúsculas/minúsculas não importam.
- **Criar lista importando células:** digite os itens numa coluna (ex.: `segunda`, `terça`, `quarta`, `quinta`, `sexta`, sem "-feira"). Em Editar Listas Personalizadas, campo **"Importar lista das células"**: clique na setinha, selecione o intervalo (na aula, de CR4 a CR8), volte e clique **Importar** > OK > OK. Agora `segunda` (ou `SEGUNDA`, ou começar por `terça`) arrastado completa a semana sem "-feira".
- **Duração:** a lista fica gravada **no Excel daquele computador**, para todos os arquivos, até você apagá-la (mesma tela > selecionar a lista > **Excluir** > confirmar "A lista será definitivamente excluída" > OK).
- **Uso prático:** dados que você digita sempre na mesma ordem (equipes, unidades, etapas de funil).
- **Pegadinhas:** esquecer **Adicionar**; a lista não viaja com o arquivo para outro computador. (Na aula ele diz apertar um atalho para abrir Arquivo; o caminho seguro é clicar em Arquivo — transcrição incerta.)
- **No Google Sheets:** **não existe** lista personalizada para preenchimento. Alternativas (não citado no curso): manter a lista numa aba e puxar com fórmula, ou usar lista suspensa (Dados > Validação de dados > Lista de itens):

```
=ÍNDICE(Listas!$A$1:$A$3;MOD(LIN()-2;3)+1)   → repete A, B, C ao arrastar (dados começando na linha 2)
```

### #F038 — Preenchimento Relâmpago

- **O que ensina:** completar uma coluna a partir de um exemplo digitado, sem fórmula.
- **Atalho citado no meio:** `Ctrl+Espaço` seleciona a coluna inteira.
- **Três formas de acionar** (exemplo: colunas Nome e Sobrenome; na terceira, Nome completo):
  1. Digite o primeiro exemplo completo (ex.: `Funcionário Souza`). Na célula de baixo, comece a digitar: o Excel mostra a sugestão em cinza para a coluna toda; **Enter** aceita.
  2. Digite o primeiro exemplo e vá em **Dados > Ferramentas de Dados > Preenchimento Relâmpago** (ícone acima de Validação de Dados / ao lado de Remover Duplicatas).
  3. Digite o primeiro exemplo e aperte **`Ctrl+E`**.
- **Botão do relâmpago** (aparece após preencher): Desfazer preenchimento relâmpago, Aceitar sugestões, Selecionar todas as N células alteradas.
- **Exemplos da aula:**
  - **Nome completo:** juntar nome + sobrenome.
  - **Telefone:** coluna com DDD e número colados, sem parênteses nem traço. Digite o primeiro no formato `(DDD) NNNNN-NNNN` e aperte `Ctrl+E`: o resto da coluna sai no mesmo formato.
  - **Separar data de nascimento:** digite só o ano (`1992`) → `Ctrl+E` traz todos os anos. Mesmo para o mês. Para o **dia**, ele perde o zero à esquerda (vem `1` em vez de `01`): digite **`'01`** (apóstrofo antes, vira texto), Enter, depois `Ctrl+E`.
  - **E-mail corporativo:** `nome.sobrenome@empresa.com` a partir de colunas separadas. Ele aplica exatamente o padrão do exemplo (ponto, arroba, ".com"). Se o exemplo não tiver ".com", o resultado também não terá.
- **Pegadinhas e erros que ele aponta:**
  - **Não é fórmula:** é cópia estática. Se mudar o sobrenome na coluna de origem, o nome completo **não** muda.
  - O exemplo tem que ser exatamente o dado da linha (ex.: o ano tem que ser o ano daquela data), senão o padrão sai errado.
  - Ele menciona que daria para fazer o mesmo com fórmulas de texto (fica para outra aula).
- **Fórmulas equivalentes** (não citado no curso, para quando precisar que atualize):

```
=A2&" "&B2                              → Nome completo
=MINÚSCULA(A2&"."&B2&"@empresa.com")    → e-mail
=ANO(C2)   =MÊS(C2)   =TEXTO(C2;"dd")   → ano, mês, dia com zero
```
- **No Google Sheets:** existe o **Preenchimento inteligente (Smart Fill)**: digite um ou dois exemplos, aparece a sugestão; aceite com `Ctrl+Enter` ou o ícone de check. Atalho para forçar: `Ctrl+Shift+Y`. Liga/desliga em **Ferramentas > Preenchimento automático**. Diferença: o Sheets costuma inserir uma **fórmula** (fica dinâmico), não valores fixos. (não citado no curso)

### #F039 — Caso o Preenchimento Relâmpago não funcione

- **Passo a passo:** **Arquivo > Opções > Avançado >** marcar **"Preenchimento Relâmpago Automático"** > OK.
- **No Google Sheets:** **Ferramentas > Preenchimento automático > Ativar preenchimento inteligente** (e "Ativar sugestões de preenchimento automático"). (não citado no curso)

## Atalhos do módulo

| Ação | Excel | Google Sheets (não citado no curso) |
| --- | --- | --- |
| Copiar a célula de cima para a seleção | `Ctrl+D` | `Ctrl+D` |
| Estender seleção | `Shift+setas` / `Ctrl+Shift+setas` | igual |
| Selecionar coluna inteira | `Ctrl+Espaço` | `Ctrl+Espaço` |
| Preenchimento Relâmpago | `Ctrl+E` | `Ctrl+Shift+Y` (Smart Fill) |
| Opções da alça sem clicar no botão | arrastar com botão direito | — |
| Desfazer / Refazer | `Ctrl+Z` / `Ctrl+Y` | igual |
| Texto com zero à esquerda | digitar `'01` | igual |

## Ideias-chave do módulo

- Dê ao Excel **dois exemplos** e selecione os dois antes de arrastar: ele aprende o passo (pares, de 15 em 15 min etc.).
- Com uma célula só, número copia e texto+número incrementa; na dúvida, use o botão de opções > Preencher série.
- Data arrastada pode pular fim de semana, saltar de mês em mês ou de ano em ano pelo botão de opções.
- Algo que você digita sempre na mesma ordem vira **lista personalizada** (Arquivo > Opções > Avançado); lembre de clicar em **Adicionar**.
- `Ctrl+E` resolve junção e separação de texto em segundos, mas o resultado é fixo: se a origem muda, refaça ou use fórmula.
- Se a alça ou o relâmpago "sumirem", a chave está em Arquivo > Opções > Avançado.
