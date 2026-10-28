---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "25 - Como impressionar no trabalho através da criação de Dashboards"
aulas: "#F180 a #F196"
atualizado: 2026-10-28
---
# Módulo 25 — Dashboards

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

Projeto completo, do zero: base de vendas formatada como tabela → três análises em tabela dinâmica (+ uma mini-tabela de top 3) → gráficos dinâmicos "limpos" colados sobre formas escuras numa aba Dashboard de uma tela só, com segmentação, linha do tempo, gráfico de meta com botão de rotação, caixa de texto ligada a célula, ícones, botões de navegação com hiperlink e uma macro "Atualizar".

## A receita do dashboard em etapas

Para refazer sem o vídeo. Nomes de abas e campos são os do curso.

1. **Antes de começar**, pergunte a quem vai usar quais análises o painel precisa ter. Se o painel é para você, escreva as análises antes de abrir o Excel.
2. **Confira a base:** cada coluna é uma "pergunta" (cabeçalho) e cada linha uma "resposta". Os dados crescem **para baixo**, nunca para a direita (meses em colunas = base não estruturada, não serve). Cada informação em uma coluna só.
3. **Crie 4 abas, nesta ordem:** `Menu`, `Dashboard`, `Tabela Principal`, `Tabela Dinâmica`. Uma aba para cada coisa: nada de pivô na aba da base, nem sobra de conteúdo no painel.
4. **Na Tabela Principal:** cole a base como valores (`Ctrl+Alt+V` → Valores). Autoajuste as colunas com duplo clique entre elas e centralize na horizontal e na vertical. Use `Ctrl++` para abrir uma linha de título ("Cadastro"). **Página Inicial → Formatar como Tabela** (com cabeçalhos). Formate data (Data Abreviada), CPF (personalizado) e Salário/Venda (Moeda). Formate o mínimo: base não leva célula mesclada nem enfeite.
5. **Dê nome à tabela:** guia Design da Tabela → Nome = `base_dados`.
6. **Crie a coluna auxiliar `Mês`:** `=TEXTO([@[Data de entrada]];"mmm")`, que devolve "jan", "fev"…
7. **Na aba Tabela Dinâmica:** Inserir → Tabela Dinâmica com a fonte `base_dados`, em Planilha existente, na célula **B4** (deixa espaço para os títulos).
8. **Análise 1, vendedores:** Linhas = Nome do funcionário; Valores = Soma de Valor de venda. Botão direito → Formatar Número → Moeda. Classifique **decrescente pela soma**.
9. **Análises 2 e 3:** copie a pivô (`Ctrl+T` dentro dela seleciona tudo no Excel em pt-BR, depois `Ctrl+C` e `Ctrl+V` duas colunas ao lado) e troque os campos:
   - Análise 2, produtos: Categoria de venda × Soma de Valor de venda.
   - Análise 3, meses: Mês × Soma de Valor de venda. Tire do layout a "Data de entrada" que o Excel agrupa sozinho.
10. **Mini-tabela do top 3** ao lado da análise 1: `=B5`, arrastada 3 linhas para baixo e 1 coluna para a direita. Formato Contábil, depois Formatar como Tabela. Cabeçalhos: `Nome Funcionário` e `Valor de venda`.
11. **Ponha uma caixa de texto de título em cada análise** (ex.: "TOP 3 VENDEDORES"), para outra pessoa saber o que mexer.
12. **Layout da aba Dashboard:**
    - Exibir → desmarque Linhas de Grade e Títulos.
    - Fundo: retângulo de cantos arredondados do tamanho de **uma tela** com zoom em 100%. Cinza-escuro, sem contorno, Efeitos da Forma → Predefinição 2.
    - Por cima, retângulos menores mais escuros, sem contorno e com transparência de 45–50%, um para cada bloco: título, segmentação, gráfico de colunas, pizza, meta, gráfico de linha e linha do tempo.
13. **Aba Menu:** copie o fundo do Dashboard e tire grade e títulos. Ponha um retângulo cinza translúcido onde vão ficar os botões.
14. **Gráficos:** monte cada um na aba Tabela Dinâmica, "limpe", corte (`Ctrl+X`) e cole no Dashboard. Depois tire o preenchimento e o contorno, ponha o texto em branco e negrito e ligue os rótulos de dados.
    - Colunas = produtos.
    - Pizza = top 3.
    - Linha com marcadores = meses.
    - Meta = colunas + linha tracejada.
15. **Linha do tempo** (campo de data) e **segmentação** (Categoria de venda, 9 colunas): recolore duplicando o estilo.
16. **Conexões de Relatório** da linha do tempo e da segmentação → marque as 3 pivôs.
17. **Gráfico de metas:** botão de rotação (controle de formulário) ligado a uma célula; coluna auxiliar `Meta` = `$E$9`; série "Meta" convertida em linha vermelha tracejada.
18. **Truque da caixa de texto:** caixa com `=` apontando para a célula da meta, borda tracejada vermelha e efeito Brilho no rótulo "META".
19. **Acabamento:**
    - Títulos com caixa de texto e Pincel de Formatação.
    - WordArt "Relatório de Vendas".
    - **Layout da Página → Cores** para trocar a paleta da pasta toda.
    - Alinhar e camadas (Recuar/Avançar).
20. **Ícones e botões:**
    - Ícones PNG (ou Remover Plano de Fundo), recoloridos em Escala de Cinza.
    - Rótulo de cada ícone ("DASHBOARD", "ANALÍTICO"), agrupado ao ícone (`Agrupar`).
    - **Link → Colocar neste documento**: o grupo Dashboard aponta para a aba `Dashboard` e o grupo Analítico para `Tabela Principal`.
    - Botões "MENU", "ANALÍTICO" e "DASHBOARD" (formas com efeito predefinido) em todas as abas visíveis. **Nenhum** aponta para a Tabela Dinâmica.
21. **Salve como `.xlsm`.** Grave a macro `Atualizar` (Atualizar Tudo na pivô e volta ao Dashboard) e atribua a um botão de **cor diferente**.
22. **Teste:** mude uma venda na base, clique em Atualizar e confira se os rótulos mantiveram o formato. **Oculte as guias** (arraste os três pontinhos da barra de rolagem horizontal) e salve.

## Aulas

### #F180 — Apresentação do projeto (o que é um dashboard)
- **O que ensina:** mostra o painel pronto que será refeito no módulo:
  - Gráfico de colunas com os **9 produtos** (categorias de venda).
  - Gráfico de vendedores com a **meta da empresa** (exemplo: R$ 21 mil, linha vermelha).
  - Vendas por mês, filtrável por **linha do tempo**.
  - **Top 3 vendedores** em pizza.
  - Navegação por botões: Menu → Dashboard ou Analítico.
- **Ideia central:** base (tabela) → tabela dinâmica → pequenas análises → gráficos. Se a base mudar (ex.: outro vendedor entra no top 3), o painel acompanha. Na versão final, depois da macro de atualizar (#F196).
- **Navegação:** as abas de baixo ficam **ocultas**. Quem vê o painel só tem acesso a Menu, Dashboard e "Analítico" (a tabela principal). Não vê a aba da tabela dinâmica, onde poderia "estragar a apresentação".
- **Diferenças na base:** ela é a mesma do curso, com duas mudanças: outra paleta de cores, aplicada pelo Layout da Página e não pelo balde de tinta, e a nova coluna **Mês**.
- **No Google Sheets:** a ideia é a mesma. Abas ocultas: botão direito na aba → Ocultar página. Proteja a aba de pivô em Dados → Proteger páginas e intervalos. (Não citado no curso.)

### #F181 — Os cuidados antes de construir um dashboard
- **O que ensina:** o painel depende da base.
- **Regras:**
  - Cabeçalho = pergunta, linhas = respostas.
  - Os dados crescem **para baixo**. Ele mostra um "mini modelo não estruturado" com meses crescendo para a direita: "totalmente vai dar errado" na pivô.
  - Formatar como tabela, para que um funcionário cadastrado depois entre sozinho no intervalo.
  - Manter o layout das colunas (não pôr nome de funcionário em outra coluna).
  - **Uma planilha para cada informação**: Tabela Principal só tem a base, Dashboard só o painel (nada para a direita nem para baixo), Menu só o menu, Tabela Dinâmica só as pivôs.
- **Pegadinhas:** base mal estruturada faz o painel demorar muito mais. "Por ser apresentação avançada não quer dizer que tem que demorar."
- **No Google Sheets:** valem as mesmas regras. Sheets não tem "Formatar como tabela" clássico. Use **Formatar → Converter em tabela** (versões recentes) ou aponte a pivô para colunas inteiras (`A:Z`) para pegar linhas novas. (Não citado no curso.)

### #F182 — Organizando o banco de dados (e criando as planilhas Menu, Dashboard, Tabela Principal, Tabela Dinâmica)
- **O que ensina:** criar a estrutura de abas e preparar a base.
- **Passo a passo:**
  1. Renomeie Planilha1 para `Menu` e crie `Dashboard`, `Tabela Principal` e `Tabela Dinâmica`, nessa ordem, que ele acha mais intuitiva.
  2. **Ocultar as guias:** na barra de rolagem horizontal há três pontinhos. Quando o cursor muda, clique e arraste para o lado até esconder as abas. Durante a construção, deixe visíveis.
  3. Na base antiga, selecione tudo (`Ctrl+T`; no Excel pt-BR é "selecionar tudo") → `Ctrl+C`. No arquivo novo: `Ctrl+Alt+V` → **Valores** → OK.
  4. Selecione as colunas → duplo clique na divisa para autoajustar. Alinhe ao centro na horizontal e na vertical.
  5. `Ctrl++` para inserir uma linha acima e escrever o título "Cadastro".
  6. Página Inicial → **Formatar como Tabela** (primeiro estilo), "Minha tabela tem cabeçalhos" marcado.
  7. Data de entrada: `Ctrl+Shift+↓` → Data Abreviada.
  8. CPF: Mais Formatos de Número → Personalizado, refazendo o formato do módulo de formatar como tabela (ex.: `000"."000"."000-00`; transcrição incerta quanto ao código exato).
  9. Salário base e Vendas: **Moeda**. O telefone ele deixa como está.
- **Pegadinhas:** na base, "formate o menos possível". Não mescle células, porque o foco visual é o dashboard. Os dados são fictícios e alguns CPFs são inválidos, sem impacto.
- **No Google Sheets:** colar só valores com `Ctrl+Shift+V`. Inserir linha pelo botão direito → Inserir 1 linha acima. Formatos em Formatar → Número → Formato personalizado. (Não citado no curso.)

### #F183 — Construindo as análises para o dashboard usando a tabela dinâmica
- **O que ensina:** montar as 3 análises dinâmicas e a mini-tabela do top 3.
- **Passo a passo:**
  1. Clique na base → guia **Design da Tabela** → Nome da tabela = `base_dados` → Enter.
  2. Aba Tabela Dinâmica, célula **B4** → Inserir → Tabela Dinâmica → Tabela/Intervalo `base_dados` → Planilha existente → OK.
  3. Crie a coluna **Mês** na Tabela Principal (fórmula abaixo) e renomeie o cabeçalho para "Mês". As 3 letras são "curtas, precisas e entendidas de bater o olho".
  4. **Análise "Top 3 vendedores":** Nome do funcionário em Linhas, Vendas em Valores (Soma; poderia ser média/máx/mín, mas aqui é soma). Botão direito num valor → Formatar Número → Moeda.
  5. **Título em cada análise:** Inserir → Caixa de Texto, clique e arraste, escreva "TOP 3 VENDEDORES" (negrito ou cor, a gosto). Assim outra pessoa da empresa sabe o que mexer "sem precisar te ligar".
  6. **Duplicar a pivô em vez de criar outra:** dentro da pivô, `Ctrl+T` (seleciona a pivô inteira) → `Ctrl+C` → clique uma coluna ao lado (deixe uma de separação) → `Ctrl+V`. Depois troque os campos.
  7. **Análise de produtos:** Categoria de venda em Linhas, Soma de Valor de venda em Valores, formato Moeda.
  8. **Análise de meses:** mesma cópia. Tire Categoria e Valor e ponha Data de entrada; o Excel traz "Meses" e "Data de entrada", então arraste Data de entrada para fora. Valor de venda em Valores, Moeda. A análise é de vendas por mês do ano; a data de entrada só serviu para extrair o mês.
  9. Reorganize com `Ctrl+X` para dar espaço. As análises de vendedores e de meta saem da primeira pivô.
  10. **Classificar os vendedores do maior para o menor:** setinha de Rótulos de Linha → Mais Opções de Classificação → **Decrescente (Z a A) por: Soma de Valor de venda**, e não pelo nome.
  11. **Mini-tabela do top 3** ao lado: `=B5` (primeira linha de dados da pivô), puxe 3 linhas para baixo e depois para a direita, levando nome e valor. Formate como Contábil e Formatar como Tabela. Cabeçalhos: "Nome Funcionário" e "Valor de venda".
  12. Para ajustar várias colunas não contíguas de uma vez: selecione com `Ctrl` segurado e arraste a largura de uma delas.
- **Fórmulas:**
  - Mês: `=TEXTO([@[Data de entrada]];"mmm")`. Ele clica na célula da data; com a tabela formatada sai a referência estruturada. "3 emes" = 3 letras.
  - Top 3: `=B5`, `=C5`, arrastadas até a linha 7 (posição fixa dentro da pivô classificada).
- **Pegadinhas e erros que ele aponta:**
  - A análise de **meta não precisa de pivô própria**: ela deriva da pivô de vendedores.
  - Classifique pelo **valor**, senão o top 3 sai em ordem alfabética.
  - Se a pivô crescer ou mudar de lugar, as referências `=B5` continuam lendo a posição. Por isso a pivô fica parada em B4.
  - (Não citado no curso) Se ao clicar na célula da pivô o Excel gerar `INFODADOSTABELADINÂMICA(...)` em vez de `=B5`, desligue em Analisar → Opções (seta) → Gerar GetPivotData, ou digite a referência à mão.
- **No Google Sheets:** (não citado no curso)
  - Mês: `=TEXTO(B2;"mmm")`. Em pt-BR pode sair "jan." com ponto; `=MAIÚSCULA(ESQUERDA(TEXTO(B2;"mmmm");3))` dá "JAN".
  - Pivô: Inserir → Tabela dinâmica. Para copiar uma pivô, copie e cole o bloco: vira outra pivô editável.
  - Classificar: no editor, Linhas → Classificar por → Soma de Valor de venda, Decrescente.
  - Top 3 sem depender de posição: `=SORTN(base!C2:D;3;0;2;FALSO)` sobre os dados agregados, ou `=CONSULTA("select A, sum(B) group by A order by sum(B) desc limit 3")`, mais robusto que `=B5`.

### #F184 — Organizando o layout
- **O que ensina:** desenhar o "esqueleto" do Dashboard e do Menu com formas.
- **Passo a passo:**
  1. Aba Dashboard: **Exibir → desmarque Linhas de Grade**.
  2. Inserir → Ilustrações → **Formas → Retângulo de Cantos Arredondados**. Clique e arraste para cobrir **exatamente uma tela**, sem rolagem. Trabalhe sempre no mesmo zoom; ele usa 100%. Pode diminuir o zoom para ajustar e voltar.
  3. A **bolinha laranja** da forma ajusta o raio das bordas: "nem tão redonda, nem tão quadrada".
  4. Formatar Forma → Preenchimento: **cinza bem escuro/preto mais claro**. Contorno: **Sem Contorno**, porque existe um contorno fino quase invisível que fica feio.
  5. Formatar → **Efeitos de Forma → Predefinição → a 2ª opção**, para dar relevo.
  6. **Exibir → desmarque Títulos** (cabeçalhos de linha e coluna) e estique a forma até o fim da área.
  7. Blocos internos: Formas → Retângulo, cor mais escura, sem contorno. Preenchimento da Forma → **Mais Cores de Preenchimento → Transparência 45% a 50%**, mais suave que o preto chapado.
  8. Duplique com **`Ctrl+D`**, sempre com a forma selecionada. Redimensione pelas alças, ou com **`Shift`** para manter a proporção.
  9. Distribua os blocos:
     - Título no topo.
     - Faixa da segmentação de produtos.
     - Gráfico de colunas (produtos).
     - Gráfico de pizza.
     - Bloco de top 3 / meta, com título próprio.
     - Bloco inferior com gráfico de linha e linha do tempo.
  10. **Menu:** selecione o fundo do Dashboard → `Ctrl+D` → `Ctrl+X` → aba Menu → `Ctrl+V` → redimensione. Exibir → tire Linhas de Grade e Títulos. Insira um quadrado cinza, sem contorno e com transparência de 45–50%, para os botões "Dashboard" e "Analítico".
- **Pegadinhas:**
  - A guia **Formatar** só aparece com a forma selecionada; clicar numa célula some com ela.
  - É comum arrastar sem querer a forma do fundo: `Ctrl+Z` resolve.
  - A forma nova vem azul e com contorno azul, e "não combina": sempre tire o contorno.
  - Alinhamento fino só depois que os gráficos entrarem.
- **No Google Sheets:** (não citado no curso)
  - Formas só via Inserir → Desenho. Viram imagem flutuante, sem transparência por porcentagem nem efeito 3D.
  - O mais prático é pintar **células** de fundo escuro, mesclar blocos e ocultar as linhas de grade (Ver → Mostrar → Linhas de grade).
  - Gráficos ficam por cima e aceitam cor de fundo e borda arredondada no editor (Personalizar → Estilo do gráfico).

### #F185 — Construindo os gráficos do dashboard
- **O que ensina:** criar, limpar e estilizar os gráficos de colunas, pizza e linha, e a linha do tempo.
- **Passo a passo, gráfico de colunas (produtos):**
  1. Selecione a pivô de produtos → Inserir → **Colunas Agrupadas** (o 1º). Por vir de pivô, vira **gráfico dinâmico**, com 3 guias.
  2. Guia **Analisar → Botões de Campo → Ocultar Tudo**.
  3. Clique numa linha de grade → **Delete**. Clique nos números do eixo vertical → Delete (os valores vão em rótulos).
  4. Botão **"+"** do gráfico → desmarque **Tabela de Dados** (se aparecer) e **Legenda** (o "Total"; ou clique nele e Delete).
  5. **`Ctrl+X`** → aba Dashboard → **`Ctrl+V`** sobre o bloco correspondente. Ajuste mais largo e mais baixo.
  6. Formatar → **Preenchimento da Forma → Sem Preenchimento** (fica transparente sobre o bloco). Clique na borda → **Contorno da Forma → Sem Contorno**.
  7. Com a **área inteira do gráfico** selecionada: Página Inicial → cor da fonte **branca** + **Negrito (N)**.
  8. "+" → **Rótulos de Dados**.
- **Passo a passo, pizza (top 3):**
  1. Selecione a mini-tabela do top 3 → Inserir → **Pizza** (1ª) → `Ctrl+X`/`Ctrl+V` no Dashboard (`Esc` tira a seleção).
  2. Sem preenchimento, texto branco e negrito, sem contorno, redimensione.
  3. Separar fatias: clique e arraste a pizza para afastar todas. Para uma só, um clique seleciona a série e o segundo clique seleciona a fatia, depois arraste.
  4. Arraste a legenda para a esquerda.
  5. "+" → Rótulos de Dados. Um clique num rótulo seleciona os 3 (dois cliques, só um); **balde de tinta** dá fundo colorido.
  6. **Porcentagem em vez de R$:** botão direito → Formatar… → clique num rótulo → **Opções de Rótulo → desmarque Valor, marque Porcentagem**.
  7. As cores ficam para depois, com Layout da Página (#F191). Design → Estilos não interessa por causa do fundo.
- **Passo a passo, linha do tempo:**
  1. Clique na pivô de meses → **Analisar → Inserir Linha do Tempo → campo de data** (Data de entrada) → OK → `Ctrl+X`/`Ctrl+V` no Dashboard.
  2. Arraste a faixa para mostrar todos os meses; vem só jun–dez.
  3. **Opções da linha do tempo:** desmarque **Cabeçalho, Rótulo de Seleção, Nível de Tempo e Barra de Rolagem**.
  4. Estilo: botão direito no estilo atual → **Duplicar** → Formatar → **Linha do Tempo Inteira** → Preenchimento cinza; Mais Cores para escurecer até casar com o bloco. **Borda → Nenhuma** (vinha azul). OK, OK, e aplique o estilo duplicado.
  5. Ajuste as formas de fundo para o tamanho da linha do tempo. Os dois blocos lado a lado devem ter **a mesma altura**.
- **Passo a passo, gráfico de linha (meses):**
  1. Clique na pivô de meses → Inserir → **Linha com Marcadores**.
  2. Ocultar botões de campo; Delete nos valores do eixo, nas linhas de grade e na legenda. Clique **exatamente** na linha de grade, quando aparecem bolinhas azuis; senão apaga outra coisa.
  3. `Ctrl+X` → Dashboard → `Ctrl+V`, achatado, **acima da linha do tempo**. Sem preenchimento, sem contorno.
  4. "+" → desmarque **Eixos**: os meses já aparecem na linha do tempo embaixo. Posicione o gráfico para que **cada ponto fique em cima do seu mês** na linha do tempo.
  5. "+" → Rótulos de Dados, branco e negrito.
  6. Valores grandes demais: selecione o intervalo de valores **na pivô** → Página Inicial → Número → Mais Formatos → **Personalizado** → o código abaixo. 45.000 vira "R$ 45 mil".
  7. Ao voltar ao Dashboard, os rótulos perderam branco e negrito: reaplique.
- **Fórmulas / formatos:** número personalizado `R$ 00. "mil"`. No Excel pt-BR, o **ponto depois dos zeros** divide por mil. Ele deixa um espaço antes de "mil".
- **Pegadinhas e erros que ele aponta:**
  - Para pintar todos os textos, selecione a **área do gráfico inteira**, não só o título ou a legenda.
  - Segmentação e linha do tempo só podem ser editadas num **estilo duplicado** (o padrão é travado).
  - Se o gráfico precisar ficar mais largo que a linha do tempo, volte os eixos.
  - Os rótulos herdam o formato da pivô, mas podem perder a formatação; ver #F196.
- **No Google Sheets:** (não citado no curso)
  - Gráfico a partir de pivô funciona e atualiza sozinho. No editor: Personalizar → Linhas de grade (remova), Legenda: Nenhuma, Séries → Rótulos de dados, Estilo do gráfico → cor de fundo/borda.
  - Pizza: "Fatia de pizza" permite **destacar fatia** (distância do centro) e rótulo em Porcentagem/Valor.
  - **Não existe linha do tempo.** O substituto é um **controle de filtros** (Dados → Adicionar controle de filtros) na coluna de data ou de Mês.
  - Formato "mil": Formatar → Número → Personalizado `"R$ "0," mil"`. No Sheets a **vírgula** final divide por mil (padrão en-US do código); teste no seu locale.

### #F186 — Pequenos ajustes nas formas
- **O que ensina:** alinhar blocos e gráficos depois que o conteúdo entrou.
- **Passo a passo:**
  - Encoste as formas pelas bordas e deixe as de cima e as de baixo **da mesma largura**. A separação uniforme entre blocos é "o que dá destaque" ao painel.
  - Forma escondida atrás de um gráfico: arraste o gráfico para o lado, ajuste a forma e volte com ele.
  - **Alinhar sem o mouse:** selecione uma forma, `Ctrl+clique` na outra → **Formatar → Alinhar → Alinhar ao Meio**. Também há Alinhar à Esquerda, ao Topo etc.
- **Pegadinhas:** "dashboard é chato de fazer, mas você faz uma vez só". Depois é só atualizar os dados.
- **No Google Sheets:** gráficos e desenhos não têm "Alinhar" em lote. Ajuste no olho ou ancore em células. Gráfico → três pontos → mover para a própria página é outra opção. (Não citado no curso.)

### #F187 — Construindo o gráfico de metas
- **O que ensina:** gráfico de colunas dos 3 vendedores com uma **linha de meta ajustável por botão**.
- **Passo a passo:**
  1. Selecione a mini-tabela do top 3 → Inserir → **Colunas Agrupadas**.
  2. **Botão de rotação:**
     - Fica na "maleta" **Inserir Controles**, guia **Desenvolvedor** (ativada no módulo de macros).
     - Para pôr na barra de acesso rápido: **Arquivo → Opções → Barra de Ferramentas de Acesso Rápido → "Escolher comandos em: Guia Desenvolvedor" → Inserir Controles → Adicionar → OK**. Ou botão direito na maleta → Adicionar à Barra de Ferramentas de Acesso Rápido.
     - Escolha o **Botão de Rotação** (4º controle de formulário), clique e arraste.
  3. Botão direito → **Formatar Controle**:
     - Valor atual: o que aparece.
     - Valor mínimo **0**, máximo **30000**.
     - Alteração incremental **1000** (de mil em mil).
     - **Vínculo da célula: E9** (aba Tabela Dinâmica).
  4. **Coluna auxiliar `Meta`** na mini-tabela: em cada uma das 3 linhas, `=$E$9` (F4 para travar). Apague o valor que vazar para uma 4ª linha. Formato Geral.
  5. Botão direito no gráfico → **Selecionar Dados**:
     - Em Rótulos do Eixo Horizontal → Editar → selecione só os 3 nomes.
     - **Adicionar** série: Nome = "Meta", Valores = as **3 células** da coluna Meta. Se apontar só para E9, a meta fica só no 1º vendedor.
  6. Clique na série Meta (colunas laranja) → **Inserir → Gráfico de Linha** (1ª opção). Só essa série vira linha, num gráfico combinado.
  7. Clique só na linha → **Formatar → Contorno da Forma → Vermelho**. Não use Preenchimento, que não colore linha. Depois **Contorno → Traços → "Ponto Quadrado"** (3ª opção).
  8. Apague linhas de grade e eixo de valores. `Ctrl+X` → Dashboard → `Ctrl+V`. Sem preenchimento, texto branco e negrito, sem contorno.
  9. **Levar o botão para o Dashboard:** `Ctrl+clique` no controle (clique simples aciona o botão) → `Ctrl+X` → cole no Dashboard.
  10. Se ele parar de funcionar, Formatar Controle → **refaça o Vínculo da Célula** clicando de novo em E9 na aba Tabela Dinâmica.
  11. "+" → Rótulos de Dados. Clique nos 3 rótulos **da meta** → Delete. Ficam só os das vendas; a linha continua.
- **Fórmulas:** `=$E$9` em cada linha da coluna Meta. E9 é a célula vinculada ao botão de rotação.
- **Pegadinhas e erros que ele aponta:**
  - Ao criar o gráfico, a célula E9 pode entrar como rótulo horizontal: edite os rótulos.
  - Apague a referência que o gráfico puxava da pivô (ex.: C8) para "não correr esse risco".
  - O controle perde o vínculo quando é recortado para outra aba.
- **No Google Sheets:** (não citado no curso)
  - **Não há botão de rotação.** Use uma célula de entrada da meta com Validação de dados (lista 0, 1000 … 30000 ou número entre 0 e 30000), ou dois botões-desenho com Apps Script +1000/−1000.
  - Coluna Meta `=$E$9`. Gráfico **Combinado**: série Meta como Linha.
  - Em Séries → Meta → Tipo de linha: **tracejada** e cor vermelha.

### #F188 — O truque da caixa de texto
- **O que ensina:** mostrar no painel um valor de célula que muda sozinho (a meta), usando uma **caixa de texto ligada a célula**. Ele diz que foi o segredo que mais o impressionou.
- **Passo a passo:**
  1. Inserir → Caixa de Texto (1ª opção) e desenhe no bloco da meta.
  2. Clique **bem na borda** da caixa (ela tem que estar selecionada como objeto, não com o cursor de texto dentro) → clique na **barra de fórmulas** → digite `=` → vá à aba Tabela Dinâmica → clique **E9** → **Enter**.
  3. Formatar → Preenchimento: **Sem Preenchimento**. Contorno: **Traços** (3ª opção), cor **vermelha**, **Espessura** ajustada (nem grossa nem fina).
  4. Para arredondar: Formatar → **Editar Forma → Alterar Forma → Retângulo de Cantos Arredondados** (2ª), com a bolinha laranja para o raio.
  5. Texto **branco, negrito, centralizado**. Alinhamento vertical **Inferior**, para afastar do rótulo.
  6. Segunda caixa de texto com a palavra **"META"**: sem preenchimento, sem contorno, alinhada ao meio, posicionada em cima da caixa do valor, branca e negrito.
  7. "Pulo do gato": selecione "META" → Formatar → **Efeitos de Texto (o "A")** → **Brilho** → última opção, para destacar.
  8. Formate **E9** com o mesmo personalizado `R$ 00. "mil"`, que já fica salvo na lista. A caixa mostra "R$ 20 mil" e acompanha o botão.
- **Fórmulas:** na barra de fórmulas da caixa de texto, `='Tabela Dinâmica'!E9`. Ele clica na célula; o Excel monta a referência.
- **Pegadinhas:** tem que clicar na **borda**. Com o cursor dentro do texto, a fórmula vira texto digitado. A caixa mostra o valor **formatado** da célula; por isso o formato fica em E9.
- **No Google Sheets:** (não citado no curso)
  - Desenhos e caixas de texto **não aceitam fórmula**.
  - Alternativa 1: uma **célula** do painel com `='Tabela Dinâmica'!E9`, fonte grande, borda tracejada (Formatar → Bordas → estilo tracejado).
  - Alternativa 2: um gráfico **Scorecard (Visão geral)** apontando para E9, que vira cartão de KPI e atualiza sozinho.

### #F189 — Inserindo a segmentação de dados no dashboard
- **O que ensina:** filtro de produtos por botões, em uma faixa horizontal.
- **Passo a passo:**
  1. Clique em **qualquer** pivô → Analisar → **Inserir Segmentação de Dados** → **Categoria de venda** → OK. Todas as pivôs vêm da mesma base, então todos os campos aparecem. `Ctrl+X`/`Ctrl+V` no Dashboard.
  2. Com a segmentação selecionada → Opções → **Colunas = 9**, uma por produto. Conte os itens selecionando-os; a barra de status mostra 9.
  3. Botão direito → **Configurações da Segmentação de Dados → desmarque Exibir Cabeçalho** → OK.
  4. Estilo: Opções → botão direito no estilo → **Duplicar** (o padrão não edita). **Segmentação de Dados Inteira → Formatar → Fonte → Tamanho 8**. Pode digitar 6, mas fica pequeno demais; ele volta para 8.
  5. No mesmo estilo duplicado: Preenchimento (2ª cor de baixo para cima → Mais Cores → mais escuro, casando com o bloco) e **Borda → Nenhuma**. Aplique o estilo.
  6. Reorganize: diminua a altura dos blocos de pizza e de colunas (selecione os dois com `Ctrl` e redimensione juntos), abra espaço para a faixa da segmentação e encaixe.
  7. Uso: clique para filtrar, `Ctrl`/arrastar para vários itens.
- **Pegadinhas:** sem diminuir a fonte, a segmentação de 9 colunas não cabe na largura do gráfico. Até aqui a segmentação só filtra a pivô de onde foi criada; ver #F190.
- **No Google Sheets:** **Dados → Adicionar controle de filtros** (slicer) na coluna Categoria. Ele filtra **todos os gráficos e pivôs que usam o mesmo intervalo de dados**, sem "conexões". Mas é um botão-dropdown, não uma grade de 9 botões. Cores em Personalizar. (Não citado no curso.)

### #F190 — Conectando as análises e colocando o seu dashboard para funcionar
- **O que ensina:** fazer a linha do tempo e a segmentação filtrarem **todas** as análises.
- **Passo a passo:**
  - Selecione a linha do tempo → **Opções → Conexões de Relatório** → marque as **3 tabelas dinâmicas** → OK.
  - Faça o mesmo na segmentação.
  - Resultado: escolher "jan–fev" muda também produtos e top 3. Escolher "Imóveis" mostra o top 3 de imóveis.
- **Pegadinhas:** sem isso, a linha do tempo só mexe no gráfico de linha. A mini-tabela do top 3 lê a pivô de vendedores, então também acompanha os filtros.
- **No Google Sheets:** não há "conexões". O controle de filtros vale para tudo que usa o **mesmo intervalo de origem**, por isso aponte todas as pivôs para o mesmo intervalo. (Não citado no curso.)

### #F191 — Alterando a cor e ajustando detalhes
- **O que ensina:** títulos, limpeza fina, troca de paleta e título principal.
- **Passo a passo:**
  1. Título "Top 3 Vendedores": caixa de texto → selecione uma caixa já formatada → **Página Inicial → Pincel de Formatação** → clique na nova. Formatar → Contorno → Sem Contorno (o pincel copiou o tracejado vermelho). Aumente a fonte.
  2. Rótulo intruso na legenda (um "24 mil" que apareceu): clique na legenda, clique só no item → Delete.
  3. Clique na **área de plotagem** para redimensionar só o desenho do gráfico.
  4. **Linhas de chamada** na pizza: arraste um rótulo para longe da fatia e o Excel cria a linha. Aumente a fonte dos 3 rótulos.
  5. Apague o título interno do gráfico (o bloco já tem título).
  6. **Layout da Página → Cores** → paleta **laranja/amarelo** (o preview muda ao passar o mouse). Muda **a pasta inteira**: gráficos, estilos de tabela e pivô.
  7. Título principal: Inserir → **WordArt** (2º estilo). É como a caixa de texto, mas já vem com fonte/estilo. Clique na borda para mover; diminua a fonte para caber. Escreva **"Relatório de Vendas"**, `Ctrl+A` → efeito **Brilho**.
- **Pegadinhas:** como a paleta é da pasta toda, as pivôs e a base também mudam de cor. Clicar no texto em vez da borda do WordArt pega outro objeto.
- **No Google Sheets:** **Formatar → Tema** troca a paleta e as fontes de gráficos e pivôs da planilha toda. Não há WordArt; use uma célula grande ou um desenho de texto. Pincel = "Pintar formatação" (só para células). (Não citado no curso.)

### #F192 — Recuando e avançando objetos entre camadas
- **O que ensina:** controlar a ordem de sobreposição.
- **Passo a passo:**
  - Selecione a forma → **Formatar → Recuar** (uma camada por clique) / **Avançar**.
  - Pela seta: **Enviar para Trás** (vai atrás de tudo, inclusive da forma de fundo, e some) e **Trazer para a Frente**.
  - Exemplo: um retângulo decorativo atrás do título, recuado clique a clique até ficar atrás do texto e na frente do fundo.
- **Pegadinhas:** "Enviar para trás" esconde o objeto atrás do fundo do painel. Prefira recuar camada a camada.
- **No Google Sheets:** ordem de desenhos/gráficos é limitada. Dentro do editor de Desenho existe Organizar → Ordem; entre gráficos não. (Não citado no curso.)

### #F193 — Trabalhando com imagens
- **O que ensina:** ícones para os botões do Menu.
- **Passo a passo:**
  1. No Google Imagens, busque "ícone de venda" + **"icons"** (em inglês traz mais opções) e **"PNG"** (fundo transparente). Tabuleiro xadrez cinza ao abrir = transparente de verdade. Ou Ferramentas → **Cor → Transparente**.
  2. Botão direito → **Copiar imagem** → `Ctrl+V` no Excel, mais rápido. Ou Salvar imagem como → **Inserir → Ilustrações → Imagens → Este Dispositivo**.
  3. Fundo branco: **Formatar Imagem → Remover Plano de Fundo**.
     - **Marcar Áreas para Manter** / **Marcar Áreas para Remover**: clique ou arraste com o lápis. Rosa/magenta = vai sair.
     - Depois **Manter Alterações** ou Descartar.
  4. Sobra de borda: **Formatar → Cortar** e arraste as alças pretas.
  5. Redimensione várias imagens juntas com `Ctrl` (iguale primeiro uma, depois redimensione as duas).
  6. **Padronize a cor:** Formatar → **Cor → Escala de Cinza**. Um ícone era vermelho e o outro cinza: "seguir o padrão".
  7. Rótulos: caixa de texto em MAIÚSCULAS **"DASHBOARD"**, sem preenchimento, sem contorno, centralizada, maior, negrito, cor clara. `Ctrl+D` para duplicar e reescrever como **"ANALÍTICO"**.
  8. Depois de trocar o tema (Layout da Página), a paleta do seletor de cor muda para as cores do tema.
- **Pegadinhas:** imagem "PNG" do Google às vezes não é transparente; teste colando. Remover Plano de Fundo é "no olho", com `Ctrl+Z` à vontade.
- **No Google Sheets:** (não citado no curso)
  - Inserir → Imagem → **Imagem sobre as células**.
  - Não há remover fundo nem escala de cinza: trate a imagem antes, ou use ícones já monocromáticos/transparentes.
  - Atenção a direitos de uso de imagens da web.

### #F194 — Agrupando objetos
- **O que ensina:** juntar ícone + texto num único objeto, para o link valer para a área toda.
- **Passo a passo:** selecione a imagem e, com `Ctrl`, a caixa de texto → **Formatar → Agrupar → Agrupar**. Clicar de novo seleciona um item dentro do grupo. Clicar na **borda externa** pega o grupo todo.
- **Pegadinhas:** não selecione sem querer a forma de fundo junto, senão "agrupa tudo e dá bug".
- **No Google Sheets:** só dentro de um mesmo Desenho (Organizar → Agrupar). Monte ícone + texto num único desenho. (Não citado no curso.)

### #F195 — Hiperlink (inserindo botões de navegação)
- **O que ensina:** navegar só por botões e esconder as abas.
- **Passo a passo:**
  1. No Menu, clique na **borda externa do grupo** "ícone + DASHBOARD"; no item de dentro, o link só vale para ele. Botão direito → **Link** (ou "Hiperlink", conforme a versão) → **Colocar neste Documento** → aba **Dashboard** → OK.
  2. A mãozinha aparece na área toda do grupo.
  3. Grupo "ANALÍTICO" → Link → **Tabela Principal**.
  4. Outras opções da caixa (não usadas): Página da Web/Arquivo existente (URL do Google/YouTube), Criar Novo Documento, Endereço de E-mail.
  5. **Botões de volta**, para não deixar a pessoa num "buraco negro":
     - Inserir → Formas → **Retângulo de Cantos Arredondados**, que já vem na cor do tema. Digite "MENU", centralize.
     - **Formatar → Efeitos de Forma → Predefinição** (qualquer uma com cara de botão).
     - Botão direito → Link → aba **Menu**.
     - `Ctrl+D` → renomeie "ANALÍTICO" → botão direito → **Editar Link** → Tabela Principal. Trocar o texto não troca o link.
  6. Selecione os botões com `Ctrl` → `Ctrl+D` → `Ctrl+X` → cole na aba **Tabela Principal**. Lá, troque "ANALÍTICO" por "DASHBOARD" (texto + Editar Link → Dashboard).
  7. **Não crie botão para a Tabela Dinâmica**: ninguém deve mexer nela.
  8. Acabamento do "Analítico": Exibir → tire Linhas de Grade e Títulos, pinte a linha de título, mude o **Estilo de Tabela** para um próximo do tema (ex.: marrom). O cliente vai ver essa aba, então ela também precisa ficar bonita.
  9. Por fim, oculte as guias arrastando os três pontinhos.
- **Pegadinhas:** o botão de formulário da aula de macros é "fora do padrão"; prefira **forma** com efeito. Duplicar o botão duplica o link: sempre edite.
- **No Google Sheets:** (não citado no curso)
  - Link para aba: selecione a célula → Inserir → Link → **Páginas nesta planilha** (ou cole `#gid=<id>`). Funciona em **células** (texto/botão desenhado com células).
  - Desenhos não recebem link, só "Atribuir script".
  - Ocultar páginas: botão direito na aba → Ocultar página. Quem tem edição consegue reexibir; para leitores, compartilhe como "Leitor".

### #F196 — Atualizando os dados do seu dashboard (utilizando macro)
- **O que ensina:** a tabela dinâmica **não atualiza sozinha**. Um botão "ATUALIZAR" com macro gravada faz isso.
- **Passo a passo:**
  1. **Arquivo → Salvar Como → "Pasta de Trabalho Habilitada para Macro do Excel" (.xlsm)**, nome "Dashboard". Salve antes, porque **macro apaga o histórico do Desfazer**.
  2. Teste manual: mude a venda de um vendedor para 99.000 na base. O painel não muda até clicar na pivô → **Analisar → Atualizar → Atualizar Tudo** (a seta; a "folha" atualiza só a atual).
  3. Botão: copie um botão existente (`Ctrl+C`/`Ctrl+V`), afaste dos outros, **pinte de outra cor** ("é outra categoria de ação") e escreva "ATUALIZAR".
  4. Guia **Desenvolvedor**: confira que **Usar Referências Relativas está desligado** (macro absoluta) → **Gravar Macro** → Nome `Atualizar` → Armazenar em **Esta pasta de trabalho** → sem tecla de atalho → OK.
  5. Durante a gravação, **não clique no Dashboard**:
     - Clique na aba **Tabela Dinâmica**.
     - Clique numa célula dentro da pivô (ele cita C6), mesmo que já estivesse lá, para o Excel registrar o caminho.
     - **Analisar → Atualizar Tudo**.
     - Volte à aba **Dashboard** sem clicar em mais nada.
     - **Parar Gravação** (botão na barra de status).
  6. No botão: botão direito → **Remover Link** (veio da cópia) → botão direito → **Atribuir Macro → Atualizar** → OK.
  7. Teste: altere vendas na base → clique ATUALIZAR. A tela "pisca" porque a macro vai à pivô e volta em menos de 1 segundo. Ele considera normal.
- **O que a macro gravada faz** (VBA, só descrição; nada foi executado): seleciona a planilha "Tabela Dinâmica", seleciona uma célula da pivô, executa `ActiveWorkbook.RefreshAll` (Atualizar Tudo) e seleciona de novo a planilha "Dashboard".
- **Bug que apareceu e a correção:** depois de atualizar pela macro, os rótulos do gráfico de linha e do "Total" perderam o formato `R$ 00. "mil"` e mostraram caracteres estranhos. Correção:
  - Botão direito **em cima de um número** do gráfico → **Formatar Rótulos de Dados**. Clicando só no gráfico, aparece "Formatar Forma"; clique então num rótulo.
  - **Opções de Rótulo → Número → Categoria: Personalizado** → código `R$ 00. "mil"` → **Adicionar**.
  - Repita em cada gráfico afetado. Com o formato **no rótulo**, ele não muda mais ao atualizar.
- **Fórmulas / formatos:** `R$ 00. "mil"`, só quando os valores estão **na casa dos milhares**. Se puder haver centenas ou milhões, deixe **Geral**.
- **Pegadinhas e erros que ele aponta:**
  - Sem `.xlsm` a macro se perde.
  - Clicar no painel durante a gravação grava ações indesejadas.
  - O link herdado da cópia precisa ser removido antes de atribuir a macro.
  - A macro não pode ser desfeita.
  - (Não citado no curso) Alternativa sem macro: Opções da Tabela Dinâmica → Dados → **Atualizar dados ao abrir o arquivo**; ou o atalho `Ctrl+Alt+F5` (Atualizar Tudo).
- **Fecho:** oculte as guias. Filtros por período e produto, botões de navegação e atualização num clique deixam o trabalho "mais profissional". "Poucas pessoas sabem fazer isso hoje" (duvidoso, opinião sem fonte).
- **No Google Sheets:** **não precisa de macro**: pivôs, gráficos e controles de filtro recalculam sozinhos quando a base muda. Se quiser um botão, use um desenho → Atribuir script com Apps Script (ex.: navegar de aba com `SpreadsheetApp.getActive().getSheetByName('Dashboard').activate()`). (Não citado no curso.)

## Princípios de design do dashboard segundo ele

- **Uma tela só:** o fundo cobre exatamente a área visível em 100% de zoom. Dashboard não é para rolar.
- **Fundo escuro + blocos translúcidos:** fundo cinza-escuro com relevo (predefinição de efeito) e blocos internos mais escuros com **45–50% de transparência**. O **espaçamento igual** entre blocos cria hierarquia e destaque.
- **Gráficos "limpos" e transparentes:**
  - Sem botões de campo, linhas de grade, eixo de valores, legenda redundante, título interno ou contorno.
  - Sem preenchimento, para "flutuar" sobre o bloco.
  - Texto **branco e negrito**, valores em **rótulos de dados**.
- **Sem contorno nas formas:** o contorno azul padrão "não combina".
- **Números curtos:** "R$ 45 mil" em vez de "R$ 45.000,00"; mês com 3 letras.
- **Uma paleta só:** troque as cores pelo **Layout da Página → Cores** (tema). Linha do tempo e segmentação recoloridas para casar com o fundo. Ícones todos na mesma cor (escala de cinza).
- **Destaque só no que importa:** meta em vermelho tracejado, rótulo "META" com brilho.
- **Ação diferente, cor diferente:** o botão ATUALIZAR tem outra cor que os de navegação.
- **O que mostrar:** o que o "dono" do painel pediu. No exemplo:
  - Vendas por produto (colunas + segmentação).
  - Participação do top 3 (pizza em %).
  - Top 3 contra a meta (colunas + linha).
  - Evolução mensal (linha + linha do tempo).
- **Proteja o motor:** abas de pivô e cálculo ficam ocultas e sem botão. Quem vê o painel navega só por Menu → Dashboard / Analítico.

## Ideias-chave

- Defina as análises com quem vai usar **antes** de abrir o Excel. Base com dados crescendo para baixo, formatada como tabela e nomeada.
- Um motor só: **uma pivô duplicada** gera todas as análises. Linha do tempo e segmentação ligadas a todas por **Conexões de Relatório**.
- Monte o gráfico na aba de pivô, limpe tudo, recorte para o Dashboard e deixe sem fundo, sem contorno, com texto branco, negrito e rótulos.
- Para mostrar um número vivo fora das células, use uma **caixa de texto com `=célula`** na barra de fórmulas. Para meta interativa, **botão de rotação → célula → série em linha**.
- Formato personalizado `R$ 00. "mil"` resume valores. Se a atualização bagunçar, aplique o formato **no rótulo** do gráfico.
- Pivô não se atualiza sozinha no Excel: grave uma macro de Atualizar Tudo num botão de outra cor, salve em `.xlsm` e só então oculte as guias.
