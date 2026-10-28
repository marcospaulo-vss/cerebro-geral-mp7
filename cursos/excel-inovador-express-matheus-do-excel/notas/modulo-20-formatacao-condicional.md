---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "20 - Formatação Condicional"
aulas: "#F157 a #F164"
atualizado: 2026-10-28
---
# Módulo 20 — Formatação Condicional

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

Formatação condicional pinta células sozinha conforme o valor (realce, primeiros/últimos, barras, escalas, ícones ou fórmula própria); a meta deve ficar numa célula referenciada, e tudo se revisa e corrige em **Gerenciar Regras**.

Base dos exemplos: um "fluxo de caixa" com vendedores nas linhas, meses (março a junho) nas colunas, coluna de total por vendedor (G4:G17) e linha de total por mês. Caminho de tudo: **Página Inicial > Formatação Condicional**.

## Aulas

### #F157 — Regras de Realce das Células

- **O que ensina:** pintar automaticamente quem vendeu acima de uma meta, abaixo de um piso e entre os dois, sem pintar linha por linha.
- **Sintaxe / passo a passo:**
  1. Selecione o intervalo (só o total de cada vendedor; **não** a linha de total geral).
  2. **Formatação Condicional > Regras de Realce das Células > É Maior do que...** O Excel sugere um valor (ex.: 141) e o formato "Preenchimento Vermelho Claro e Texto Vermelho Escuro".
  3. No campo do valor, clique na setinha e **referencie a célula da meta** (J2 = 155) em vez de digitar. Formato: **Preenchimento Verde e Texto Verde Escuro** → OK.
  4. Mesmo intervalo, nova regra: **É Menor do que...** → referência J4 (= 100) → vermelho claro com texto vermelho escuro.
  5. **Está Entre...** 100 e 155 → **Formato Personalizado... > Preenchimento** (amarelo; em **Mais Cores** clareie o tom) e fonte preta.
- **Fórmulas da aula:** não há fórmula; as regras ficam assim:
  ```
  Célula > $J$2 (155)            → verde
  Célula < $J$4 (100)            → vermelho
  Célula entre 100 e 155         → amarelo personalizado
  ```
- **Pegadinhas e erros que ele aponta:**
  - Valor digitado dentro da regra fica fixo; com **célula referenciada** basta trocar a meta na célula e as cores se atualizam.
  - Pode empilhar quantas regras quiser no mesmo intervalo.
  - Se o layout vai ganhar linhas, selecione a **coluna inteira** em vez do intervalo, para as linhas novas já entrarem na regra.
  - Não inclua a linha/coluna de **total** no intervalo.
- **No Google Sheets:** **Formatar > Formatação condicional > Cor única > "Maior que" / "Menor que" / "Está entre"**. A regra não aceita referência direta a célula no campo de valor; para meta em célula use **Fórmula personalizada** `=G4>$J$2` (não citado no curso).

### #F158 — Gerenciar Regras

- **O que ensina:** ver, editar, excluir e mudar o alcance de todas as regras.
- **Sintaxe / passo a passo:**
  - **Formatação Condicional > Gerenciar Regras...** Basta clicar numa célula que tem a regra.
  - **Editar Regra** (ou duplo clique) → muda tipo/valor. **Aplicar** mostra o efeito; **OK** salva e fecha.
  - **Excluir Regra**, **Nova Regra** e **Duplicar** ficam no topo da caixa.
  - **Mostrar regras de formatação para:** "Seleção Atual" (vazio se a célula não tem regra) ou **"Esta Planilha"** (todas).
  - **Aplica-se a:** clique no campo para ver onde a regra age; com a setinha, selecione outro intervalo.
  - **Limpar Regras > Limpar Regras das Células Selecionadas / Limpar Regras da Planilha Inteira.**
  - Não sabe onde há regra? Clique no **triângulo do canto** (seleciona a planilha) → Gerenciar Regras → tudo aparece.
- **Pegadinhas e erros que ele aponta:**
  - Ao mudar "Aplica-se a", a regra sai do intervalo antigo (as células amarelas "somem" do lugar original). Cuidado ao mexer.
  - Meta digitada exige reabrir o gerenciador para mudar; meta em célula, não.
- **No Google Sheets:** o painel lateral de **Formatação condicional** lista as regras da seleção (ou da página, com nada selecionado); "Aplicar ao intervalo" é editável; excluir pelo ícone de lixeira (não citado no curso).

### #F159 — Regras de Primeiros/Últimos

- **O que ensina:** destacar os maiores, os menores, uma fatia percentual e quem está acima/abaixo da média.
- **Sintaxe / passo a passo:** **Formatação Condicional > Regras de Primeiros/Últimos >**
  - **10 Primeiros Itens...** (o número é ajustável), **10 Últimos Itens...**
  - **10% Primeiros...**, **10% Últimos...** (percentual ajustável)
  - **Acima da Média...**, **Abaixo da Média...** (o Excel calcula a média sozinho; no exemplo, R$ 269)
  - Para conferir: filtro na coluna > **Classificar do Maior para o Menor** e veja a contagem na barra de status.
- **Pegadinhas e erros que ele aponta:** antes de testar outra regra, limpe a anterior. Ele recomenda limpar **das células selecionadas** em vez da planilha inteira, porque pode haver regras esquecidas em outra parte.
- **No Google Sheets:** não há atalho pronto; use **Fórmula personalizada** (não citado no curso):
  ```
  10 maiores:       =G4>=MAIOR($G$4:$G$17;10)
  10 menores:       =G4<=MENOR($G$4:$G$17;10)
  acima da média:   =G4>MÉDIA($G$4:$G$17)
  ```
  (nomes em inglês também valem: LARGE, SMALL, AVERAGE.)

### #F160 — Barra de Dados

- **O que ensina:** mini-gráfico de barra dentro da célula, proporcional ao valor ou a uma meta.
- **Sintaxe / passo a passo:**
  - **Formatação Condicional > Barras de Dados >** Preenchimento Gradual ou Preenchimento Sólido (só muda o visual e a cor).
  - Padrão "Automático": barra cheia no maior valor do intervalo (ex.: 949), menor barra no menor (84).
  - Barra contra uma meta: **Gerenciar Regras > Editar Regra** → "Formatar todas as células com base em seus respectivos valores" → **Tipo: Número** em Mínimo e Máximo → Mínimo **200** (digitado), Máximo **=$G$7** (célula da meta, 800) → Aplicar → OK.
  - Opções: borda, cor, **Mostrar Somente a Barra** (esconde o número; a soma continua).
- **Pegadinhas e erros que ele aponta:**
  - Valor abaixo do mínimo (200) fica **sem barra**; quem bate ou passa a meta fica **cheio**.
  - Valores muito distantes da meta quase não aparecem (201 contra 800 mal mostra barra); meta absurda (10 bilhões) deixa tudo vazio.
  - Escolher outra cor pelo menu **cria uma segunda regra** por cima; apague a antiga em Gerenciar Regras.
- **No Google Sheets:** **não existe** barra de dados. Alternativas: coluna ao lado com `=SPARKLINE(G4;{"charttype"\"bar";"max"\$G$7})` (no pt-BR a barra invertida separa colunas da matriz) ou `=REPT("█";ARRED(G4/$G$7*10;0))` (não citado no curso).

### #F161 — Escala de Cor

- **O que ensina:** pintar a célula inteira num degradê conforme o valor (parecida com barra de dados, mas preenche tudo).
- **Sintaxe / passo a passo:** **Formatação Condicional > Escalas de Cor >** a mais usada é **Verde-Amarelo-Vermelho** (maior = verde, menor = vermelho). Há variações de 2 cores (ex.: Verde-Branco: menor fica branco). Em **Gerenciar Regras > Editar** muda as cores de mínimo/ponto médio/máximo (ex.: azul).
- **Pegadinhas e erros que ele aponta:** cada clique no menu adiciona uma regra; no gerenciador apareceram duas escalas porque ele testou duas. Limpe as regras das células selecionadas antes de trocar de recurso.
- **No Google Sheets:** existe: **Formatação condicional > Escala de cores**, com mínimo/ponto médio/máximo por valor, número, percentil ou porcentagem (não citado no curso).

### #F162 — Conjuntos de Ícones

- **O que ensina:** ícones (setas, faróis/semáforos, bolinhas, barras de sinal, estrelas) por faixa de valor, com faixas definidas por você.
- **Sintaxe / passo a passo:**
  1. **Formatação Condicional > Conjuntos de Ícones >** escolha (ex.: 3 bolinhas; setas têm versão com 5 itens).
  2. O padrão é **percentual**: verde ≥ 67%, amarelo ≥ 33% e < 67%, vermelho < 33%.
  3. **Gerenciar Regras > Editar** → em cada linha, **primeiro troque Tipo para Número**, depois o valor:
     - verde: **>= 800**; amarelo: **>= 200** (e < 800); vermelho: < 200 (sobra).
  4. Aplicar → OK. Para trocar o desenho, mude o **Estilo do Ícone** (ex.: farol) e aplique.
  5. Exemplo com 5 setas: > 800 seta verde para cima; ≥ 500; ≥ 300 (seta para o lado); ≥ 200; < 200 seta vermelha para baixo.
- **Pegadinhas e erros que ele aponta:**
  - Se digitar o valor e só depois trocar Percentual → Número, o campo **volta a 0**. Sempre Tipo antes do valor (ele erra duas vezes na gravação).
  - Pode referenciar uma célula (`=$J$2`) ou digitar. Ele acabou digitando, e aí mudar a célula de referência **não altera mais nada**.
  - Meta 0 → tudo verde; meta 1.000 → ninguém verde.
- **No Google Sheets:** **não existe** conjunto de ícones. Alternativa: coluna auxiliar com `=SE(G4>=800;"🟢";SE(G4>=200;"🟡";"🔴"))` ou setas com `CARACT`/emoji, ou cor de fonte por regra de cor única (não citado no curso).

### #F163 — Explorando Regras Predefinidas (Nova Regra)

- **O que ensina:** a caixa **Formatação Condicional > Nova Regra...** (também em Gerenciar Regras > Nova Regra) e seus 6 tipos, que são o "por trás" dos menus.
- **Sintaxe / passo a passo:**
  1. **Formatar todas as células com base em seus respectivos valores**: barras, escalas e ícones (tipo automático, número, percentual etc.).
  2. **Formatar apenas células que contenham**: valor da célula (entre, maior que, diferente de...), texto específico etc. Exemplo: Valor da Célula **maior do que 1000** → **Formatar...** (abas Número, Fonte, Borda, Preenchimento) → preenchimento verde. Nada pinta até digitar 2.000.
  3. **Formatar apenas os primeiros ou últimos valores**: N primeiros/últimos, em número ou **% do intervalo selecionado** (ex.: 10 primeiros em verde).
  4. **Formatar apenas valores acima ou abaixo da média**.
  5. **Formatar apenas valores exclusivos ou duplicados**: duplicados em vermelho forte (vale para texto também: digitar "A" duas vezes pinta); exclusivos (aparecem uma vez só) em amarelo.
  6. **Usar uma fórmula para determinar quais células devem ser formatadas** (próxima aula).
- **Pegadinhas e erros que ele aponta:** se abrir Nova Regra sem selecionar o intervalo, a regra fica na célula errada; corrija em "Aplica-se a" (setinha → selecione tudo → setinha → OK).
- **No Google Sheets:** "Formatar células se..." tem maior/menor/entre/texto contém/data; **duplicados** via fórmula `=CONT.SE($C$4:$F$17;C4)>1` (COUNTIF), **exclusivos** com `=1` (não citado no curso).

### #F164 — Montando Sua Própria Regra do Zero (fórmula)

- **O que ensina:** criar faixas de cor com fórmula (incluindo a função **E** para "entre").
- **Sintaxe / passo a passo:**
  1. Clique na **primeira célula** do conjunto (C4).
  2. **Formatação Condicional > Nova Regra > Usar uma fórmula para determinar quais células devem ser formatadas** ("Formatar valores em que esta fórmula é verdadeira").
  3. Escreva a fórmula sem `$` (referência relativa) → **Formatar... > Preenchimento** → OK.
  4. Repita para cada faixa (3 regras).
  5. Leve as regras para o resto: com C4 selecionada, **Página Inicial > Pincel de Formatação** e arraste por todo o intervalo (ele inclui os totais).
- **Fórmulas da aula:**
  ```
  Verde:    =C4>120
  Amarelo:  =E(C4>=70;C4<=119)      (ele começou com C4<119 e corrigiu, ver abaixo)
  Vermelho: =C4<69
  ```
- **Pegadinhas e erros que ele aponta:**
  - `C4<119` **não inclui o 119**: a célula com 119 ficou sem amarelo. Corrigido para `<=119`.
  - Uma **regra antiga esquecida** (`=C4>80`, feita antes da gravação) passou por cima e pintou 119 de verde. Abra Gerenciar Regras, ache a regra intrusa e exclua.
  - Faltou um sinal `=` na fórmula, e uma célula (C15) não obedeceu; ao colocar o `=` funcionou.
  - Faixas com "buraco": do jeito da aula, **120, entre 119 e 120, e 69** (e qualquer valor entre 69 e 70) ficam sem cor. Escreva faixas encadeadas: `=C4>=120`, `=E(C4>=70;C4<120)`, `=C4<70` (correção desta nota, não citada no curso).
- **Complemento (não citado no curso):** em vez do pincel, selecione o intervalo todo **começando por C4** e escreva a fórmula relativa à célula ativa; a regra já nasce aplicada a tudo. Para pintar a **linha inteira** pelo valor de uma coluna, selecione A4:G17 e trave a coluna: `=$G4>120`.
- **No Google Sheets:** **Formatação condicional > Formatar células se... > A fórmula personalizada é** → `=C4>=120` com "Aplicar ao intervalo" C4:F17; a fórmula é relativa à célula do canto superior esquerdo, sem pincel. `E` = `E()`/`AND()`. Ali vale **a primeira regra da lista que bater**, então a ordem das regras importa (não citado no curso).

## Tabela-resumo

| Recurso | Caminho / sintaxe | Para quê |
| --- | --- | --- |
| Realce | Formatação Condicional > Regras de Realce das Células > Maior/Menor/Entre | Meta e piso por cor |
| Meta em célula | Campo do valor → setinha → clicar na célula | Mudar a meta sem editar a regra |
| Gerenciar | Formatação Condicional > Gerenciar Regras ("Esta Planilha", "Aplica-se a") | Ver, editar, excluir, mudar alcance |
| Limpar | Formatação Condicional > Limpar Regras > Selecionadas / Planilha Inteira | Remover regras |
| Primeiros/Últimos | Regras de Primeiros/Últimos > 10 itens, 10%, acima/abaixo da média | Ranking e média |
| Barra de dados | Barras de Dados; Editar > Tipo Número, Mín 200, Máx =$G$7 | Barra proporcional à meta |
| Escala de cor | Escalas de Cor > Verde-Amarelo-Vermelho | Mapa de calor |
| Ícones | Conjuntos de Ícones; Editar > Tipo Número antes do valor | Farol/setas por faixa |
| Nova Regra | Formatação Condicional > Nova Regra (6 tipos) | Duplicados, exclusivos, fórmula |
| Por fórmula | `=C4>120`, `=E(C4>=70;C4<120)`, `=$G4>120` (linha) | Regra livre |
| Copiar regra | Pincel de Formatação a partir da célula com regra | Estender para o intervalo |

## Ideias-chave do módulo

- **Meta numa célula, nunca digitada na regra**: muda a célula, mudam as cores.
- **Cada clique num menu cria uma regra nova**; antes de culpar a fórmula, abra **Gerenciar Regras > Esta Planilha** e procure regras esquecidas ou duplicadas.
- Faixas de cor precisam ser **contínuas e sem sobreposição** (`>=120`, `>=70 e <120`, `<70`); cuidado com `<` versus `<=`.
- Em barras e ícones, **troque o Tipo para Número antes de digitar o valor**, senão volta a zero.
- Não inclua a linha de **total** no intervalo; para base que cresce, aplique a regra à coluna inteira.
- No Google Sheets, barra de dados e ícones **não existem**: use SPARKLINE/REPT ou emoji numa coluna auxiliar; o resto se faz com **fórmula personalizada**.
