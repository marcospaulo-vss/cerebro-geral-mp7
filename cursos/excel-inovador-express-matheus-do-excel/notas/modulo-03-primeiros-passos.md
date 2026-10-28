---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "03 - Dando os primeiros passos dentro do Excel"
aulas: "#F005 a #F028"
atualizado: 2026-10-28
---
# Módulo 03 — Primeiros passos no Excel (interface, edição, alinhamento e formatação)

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

Este módulo apresenta a interface do Excel e a formatação básica de células: salvar, guias, Caixa de Nome, barra de fórmulas, copiar e recortar, alinhamento, quebra de texto, mesclar, pincel, formatos numéricos, planilhas, barra de acesso rápido e autossalvamento.

> **Aulas duplicadas** (mesma gravação com título com e sem acento, conteúdo conferido como igual): #F006/#F007, #F009/#F010, #F012/#F013, #F014/#F015, #F018/#F019, #F021/#F022, #F023/#F024, #F026/#F027. Cada par está escrito uma vez só. O curso foi gravado no **Excel em português** (atalhos com letra pt-BR, separador `;`).

## Aulas

### #F005 — Criando e salvando seu documento
- **O que ensina:** abrir o Excel e criar uma pasta de trabalho nova. Usar Salvar e Salvar como.
- **Passo a passo:** menu Iniciar → digitar "Excel" → Abrir. **Arquivo → Novo → Pasta de trabalho em branco**. Na mesma tela há modelos e "pesquisas sugeridas" (Negócios, Pessoal, Planejadores e rastreadores, Listas), que exigem internet. **Arquivo → Salvar como** escolhe pasta e nome. **Arquivo → Salvar** grava em silêncio se o arquivo já existe. **F12** abre o Salvar como direto.
- **No Google Sheets:** não há Salvar, porque cada alteração é gravada sozinha no Drive. O equivalente a "Salvar como" é **Arquivo → Fazer uma cópia** ou **Arquivo → Fazer download** (.xlsx, .pdf, .csv). Os modelos ficam em **Arquivo → Novo → Da galeria de modelos**. (não citado no curso)

### #F006 / #F007 — Opções importantes
- **O que ensina:** a tela inicial (backstage) do menu **Arquivo**, as versões e extensões do Excel e o vocabulário certo.
- **Passo a passo:**
  - **Arquivo → Novo → Mais modelos** → pesquisar (ex.: "calendário") → lupa → escolher (setas para navegar entre modelos) → **Criar**. O modelo já abre pronto.
  - **Arquivo → Informações:** proteger pasta de trabalho (fica para um módulo futuro), autor, **tamanho do arquivo** (arquivo muito pesado, como 2 GB, trava) e última modificação.
  - **Salvar como:** escolhe o destino e também o **formato**. Serve para salvar uma cópia ou outra versão. A opção "Salvar como Adobe PDF" só aparece se o Acrobat estiver instalado.
  - **Imprimir**. **Mais → Opções** abre as configurações avançadas.
  - Fechar: pelo **X** ou por **Arquivo → Fechar**.
- **Conceitos:**
  - **.xlsx** é o padrão desde o Excel 2007. Até o 2003 (versões 97, 2000, XP, 2003) era **.xls**. A extensão mudou junto com a reforma da interface (faixa de opções) no 2007.
  - Linha de versões: 97, 2000, XP, 2003, 2007, 2010, 2013, 2016, 2019 e **Office/Microsoft 365**, a assinatura mensal ou anual que sempre traz a versão mais recente. Ele diz que a versão "de caixa" sai a cada ~3 anos.
  - **Vocabulário:** o arquivo inteiro é a **pasta de trabalho**. Cada guia lá embaixo é uma **planilha**, não uma "aba". Quem manda o arquivo por e-mail manda a pasta de trabalho, e não "a planilha".
- **No Google Sheets:** o arquivo é a "planilha" e as guias são "páginas" (sheets). Tamanho e histórico ficam em **Arquivo → Histórico de versões** e **Detalhes**. Não existem versões de software. (não citado no curso)

### #F008 — Conhecendo o Excel
- **O que ensina:** um tour pela interface.
- **Passo a passo e elementos:**
  - **Linhas** são números e **colunas** são letras. Cada célula tem um endereço (ex.: `C2`).
  - Canto inferior direito: modos de exibição **Normal** (o usual), **Layout da Página** e **Visualização de Quebra de Página**. Zoom de **10% a 400%**, com 100% como padrão.
  - **Caixa de Nome** (à esquerda da barra de fórmulas): digitar `S300` + Enter leva direto à célula, sem rolar o mouse.
  - **Ctrl + seta para cima** sobe até o início do bloco ou da coluna. Vale para todas as setas.
  - **Barra de fórmulas:** ele recomenda usá-la para fórmulas mais elaboradas, porque é mais fácil de ler do que editar dentro da célula.
  - **Guias da faixa de opções:**
    - **Página Inicial:** fonte, cor de preenchimento e de fonte, alinhamento, Mesclar e Centralizar, formato de número (moeda, %, hora), Formatar como Tabela, Limpar, Classificar e Filtrar.
    - **Inserir:** tabela dinâmica, tabela, gráficos, ilustrações e formas, segmentação de dados, caixa de texto.
    - **Layout da Página:** configuração de impressão.
    - **Fórmulas:** a biblioteca de funções por categoria, para "lembrar a fórmula que esqueceu". Também tem o Gerenciador de Nomes.
    - **Dados:** atualizar, filtrar, classificar A→Z, por cor e do maior para o menor, Remover Duplicatas, Validação de Dados, Texto para Colunas.
    - **Revisão:** ortografia, Proteger Planilha (uma planilha) e Proteger Pasta de Trabalho (o arquivo inteiro).
    - **Exibir:** esconder títulos (letras e números), linhas de grade e barra de fórmulas. Zoom, Congelar Painéis, Macros.
    - **Ajuda**.
  - **Arquivo:** Novo, Informações (ver o tamanho do arquivo), Salvar, Salvar como, Imprimir e **Opções** (usada mais adiante para habilitar uma ferramenta extra na faixa, provavelmente a guia Desenvolvedor; transcrição incerta).
- **Fórmulas** (inserida por **Fórmulas → Data e Hora → AGORA → OK**):
  ```
  =AGORA()
  ```
  Resultado: a data e a hora atuais na célula (ex.: `28/10/2026 14:35`).
- **Pegadinhas:** no notebook dele alguns botões aparecem menores ou agrupados. A faixa muda conforme a largura da tela, mas tudo funciona a partir do Excel 2007. Ele diz que **Ctrl + A** abre o menu Arquivo. No Excel pt-BR, Ctrl+A é **Abrir**, que de fato cai na tela do Arquivo (backstage).
- **No Google Sheets:** `=AGORA()` funciona igual. A Caixa de Nome existe (à esquerda da barra de fórmulas) e Ctrl+seta funciona. Não há faixa de opções, e sim menus (Arquivo, Editar, Ver, Inserir, Formatar, Dados, Ferramentas, Extensões). Para achar qualquer comando, use **Alt + /** (pesquisar nos menus). Para ver a lista de funções: **Inserir → Função**. (não citado no curso)

### #F009 / #F010 — Adicionar e editar dados nas células
- **O que ensina:** duas formas de digitar: direto na célula ou pela **barra de fórmulas**. Para editar um dado existente: duplo clique na célula ou clicar na barra de fórmulas.
- **Recomendação dele:** pegue o hábito de **editar pela barra de fórmulas**, porque em dashboards e fórmulas grandes editar dentro da célula fica difícil.
- **Navegação sem mouse:** **Tab** vai para a direita e **Enter** vai para baixo.
- **No Google Sheets:** igual (Tab, Enter, duplo clique ou F2 para editar). (não citado no curso)

### #F011 — Usando o Ctrl para automatizar o trabalho (copiar, recortar, colar)
- **O que ensina:** **Ctrl+C** copia (o original fica), **Ctrl+X** recorta (o original sai) e **Ctrl+V** cola. Exemplo: tabela Estado × Habitantes. O estado foi copiado de `B3` e depois recortado de `B3` para `E6`.
- **Passo a passo:** selecionar a célula → Ctrl+C (aparece a **borda tracejada animada**, sinal de que há uma ação de copiar ou recortar pendente) → clicar no destino → Ctrl+V. **Delete** apaga o conteúdo. Pelo mouse: botão direito → Copiar ou Recortar → botão direito no destino → **Opções de Colagem** (o primeiro ícone é o colar normal; o Colar Especial fica para o módulo 04).
- **Pegadinhas:** **recortar e colar sobre uma área mesclada** mostra o aviso "Esta operação fará com que algumas células mescladas deixem de ser mescladas". Com OK, a mesclagem do destino se desfaz. Para enxergar a mesclagem: **Exibir → Linhas de Grade**.
- **No Google Sheets:** os mesmos atalhos (Ctrl+C/X/V). Colar sobre área mesclada costuma desfazer ou bloquear a operação, com mensagem diferente. Para colar só os valores: **Ctrl+Shift+V**. (não citado no curso)

### #F012 / #F013 — Alinhando os dados da célula
- **O que ensina:** o padrão do Excel é **texto à esquerda e número à direita**. Os botões ficam em **Página Inicial → grupo Alinhamento**.
- **Passo a passo:**
  - Linha de baixo: alinhamento horizontal (**Alinhar à Esquerda / Centralizar / Alinhar à Direita**).
  - Linha de cima: alinhamento vertical (**Alinhar em Cima / Alinhar no Meio / Alinhar Embaixo**). A diferença só aparece com a linha mais alta.
  - Altura da linha: arrastar a divisa entre os números das linhas. **Duplo clique na divisa** volta ao ajuste automático.
  - Preferência dele: **meio + centralizado** em tabelas.
  - Atalhos de teclas de acesso (Alt) citados: **Alt, C, A, C** centraliza e **Alt, C, L…** alinha à direita (transcrição incerta: as letras dependem da versão. Aperte Alt e leia as letras que aparecem na faixa. O assunto volta no módulo 12, "Alt – O Assistente do Excel").
- **No Google Sheets:** **Formatar → Alinhamento** ou os ícones da barra. Atalhos: **Ctrl+Shift+L** (esquerda), **Ctrl+Shift+E** (centro), **Ctrl+Shift+R** (direita). O alinhamento vertical fica no ícone ao lado. (não citado no curso)

### #F014 / #F015 — Rotacionando os dados das células
- **O que ensina:** o botão **Orientação** ("ab" inclinado) em **Página Inicial → Alinhamento**, com as opções Girar Texto para Cima, Girar Texto para Baixo, **Texto Vertical**, ângulo anti-horário e horário.
- **Passo a passo:** **Formatar Alinhamento da Célula** (no menu do botão) ou **Ctrl+1** abre **Formatar Células → guia Alinhamento**. Lá a **Orientação** é regulada em graus (arrastando o ponteiro ou pelas setas). Também dá para escolher **Horizontal** (Esquerda, Centro…) e **Vertical** (Superior, Centro, Inferior). Horizontal equivale aos três botões de baixo e Vertical aos três de cima.
- **No Google Sheets:** **Formatar → Rotação** (inclinar para cima ou para baixo, vertical, ângulo personalizado). Não existe a caixa Formatar Células: cada opção fica no menu Formatar. (não citado no curso)

### #F016 — Quebra de texto
- **O que ensina:** um texto longo transborda para a célula vizinha enquanto você digita, mas fica cortado se a vizinha estiver ocupada. Ele mostra três saídas.
- **Passo a passo:**
  1. **Duplo clique na divisa entre colunas** (ex.: entre D e E) ajusta a largura automaticamente.
  2. **Quebra manual:** entrar na célula (duplo clique), pôr o cursor antes da palavra e apertar **Alt + Enter**. A linha fica mais alta e o texto cabe sem mexer na coluna.
  3. **Página Inicial → Alinhamento → Quebrar Texto Automaticamente:** o Excel decide onde quebrar.
- **Exemplo da aula:** frase "Funcionário A mora no Rio de Janeiro há cerca de 5 anos", com quebra antes de "Janeiro".
- **No Google Sheets:** **Formatar → Ajuste de texto → Quebrar**. A quebra manual dentro da célula é **Ctrl + Enter** (ou Alt + Enter). (não citado no curso)

### #F017 — Reduzir para caber
- **O que ensina:** em vez de alargar a coluna ou quebrar o texto, **diminuir o tamanho da fonte** até o conteúdo caber na célula.
- **Passo a passo:** selecionar a célula → **Ctrl+1** → guia **Alinhamento** → marcar **Reduzir para caber** → OK. O tamanho acompanha a largura: estreitou, a letra diminui. Alargou, a letra volta ao normal.
- **Pegadinha:** ele compara duas células com o mesmo texto, uma com e outra sem a opção. A sem a opção continua cortada.
- **No Google Sheets:** **não existe** "reduzir para caber". Use Formatar → Ajuste de texto (Quebrar ou Cortar) ou mude o tamanho da fonte à mão. (não citado no curso)

### #F018 / #F019 — Mesclar células (de diferentes maneiras)
- **O que ensina:** o botão **Mesclar e Centralizar** e as variações dele, e por que evitar mesclar.
- **Passo a passo:** selecionar as células → **Página Inicial → Alinhamento → Mesclar e Centralizar**. Pela seta do botão: **Mesclar Células** (junta sem centralizar), **Mesclar através** (por linha, não citado na aula) e **Desfazer Mesclagem de Células**.
- **Pegadinhas:** célula mesclada vira um bloco só. Ao selecionar uma coluna com **Shift + seta para baixo**, a seleção "engole" as colunas vizinhas da mesclagem. Isso atrapalha seleção, análise, recorte e colagem (ver #F011) e, mais adiante, filtros e classificação.
- **A alternativa recomendada, Centralizar Seleção:** selecionar as células → **Ctrl+1 → Alinhamento → Horizontal: Centralizar seleção** → OK. Visualmente é igual a mesclar, mas cada célula continua independente e a seleção por coluna funciona.
- **No Google Sheets:** **Formatar → Mesclar células** (Mesclar tudo, horizontalmente, verticalmente, Desfazer). **Não existe "Centralizar seleção"**. A saída é deixar o texto na primeira célula sem mesclar ou aceitar a mesclagem. (não citado no curso)

### #F020 — Aumentar e diminuir recuo
- **O que ensina:** para afastar o texto da borda esquerda (efeito de parágrafo), use **Página Inicial → Alinhamento → Aumentar Recuo / Diminuir Recuo**, um clique por nível.
- **Pegadinha:** **não use espaços** para empurrar o texto. O Excel conta o espaço como caractere, e isso estraga comparações, buscas e fórmulas depois. O Horizontal de Ctrl+1 (Justificar etc.) também não resolve.
- **No Google Sheets:** **não existe botão de recuo**. A alternativa é um formato numérico personalizado com espaços à esquerda, ex.: `"   "@` em **Formatar → Número → Formato numérico personalizado** (não citado no curso).

### #F021 / #F022 — Pincel de formatação
- **O que ensina:** copiar **só a formatação** de uma célula para outras.
- **Passo a passo:** formatar a célula de origem (no exemplo: fundo amarelo, fonte azul-escuro, negrito) → selecionar a origem → **Página Inicial → Área de Transferência → Pincel de Formatação** (o cursor vira uma cruz branca com pincel) → clicar ou arrastar sobre o destino.
- **Funciona** entre planilhas e entre pastas de trabalho. Exemplo: **Ctrl+O** (no pt-BR, nova pasta de trabalho) e depois **Alt+Tab** para trocar de janela com o pincel ativo.
- **Pegadinhas:**
  - O pincel **não copia altura de linha nem largura de coluna**: isso se ajusta à mão.
  - Ao **digitar algo**, o pincel se desativa. É preciso clicar nele de novo.
  - **Padrão repetido:** com 4 células de origem (amarelo, azul, vermelho, verde) aplicadas em 5 ou 8 de destino, o Excel repete o ciclo (a 5ª fica amarela, a 8ª fica verde).
  - Dica extra (não citada nesta aula): **duplo clique** no pincel o mantém ativo para várias aplicações. **Esc** desliga.
- **No Google Sheets:** ícone **Pintar formatação** (rolo de tinta) na barra. Funciona por clique simples e não copia entre arquivos diferentes. Alternativa: **Ctrl+C** e depois **Ctrl+Alt+V** (colar só a formatação). (não citado no curso)

### #F023 / #F024 — Formatos numéricos (Página Inicial → Número)
- **O que ensina:** o Excel trata texto e número de formas diferentes (texto à esquerda, número à direita). A caixa **Geral** em **Página Inicial → Número** muda o formato.
- **Formatos mostrados:**
  - **Número:** acrescenta **2 casas decimais** (`12` → `12,00`). Digitar `12,3` ou `12,36` mantém o formato "Geral".
  - **Moeda:** `R$ 12,36`. Pela seta do botão **$ (Formato de Número de Contabilização)** dá para trocar para dólar (Inglês – Estados Unidos) ou euro.
  - **Contábil:** mesmo valor que Moeda, mas o **R$ fica encostado à esquerda** da célula e o número à direita. Em Moeda, o R$ fica colado no número.
  - **Data abreviada** (`01/01/2020`) × **Data completa** (`quarta-feira, 1 de janeiro de 2020`). Digitar algo com barra faz o Excel reconhecer como data.
  - **Hora:** digitar com dois-pontos (`9:45`) já vira um formato personalizado de hora. Escolhendo **Hora** fica `09:45:00` (h:m:s). Há variações com AM/PM e com ou sem segundos.
- **Regra dele:** **formate a célula primeiro e depois digite o número.** Não digite "R$" à mão: o valor fica como texto ou "Geral" e outras formatações deixam de fazer sentido (ex.: tentar transformar em data mostra `R$ 12,36`).
- **Pegadinha:** o separador decimal pode aparecer como `.` em vez de `,`. Depende do idioma e da região do Windows ou do Excel, e não é erro.
- **No Google Sheets:** **Formatar → Número** (Número, Moeda, Contábil, Data, Hora, Data e hora, **Formato numérico personalizado**). Atalhos: **Ctrl+Shift+4** moeda, **Ctrl+Shift+1** número, **Ctrl+Shift+3** data. A região (vírgula ou ponto, R$) depende de **Arquivo → Configurações → Localidade**. (não citado no curso)

### #F025 — Trabalhando com as planilhas do Excel
- **O que ensina:** gerenciar as planilhas (guias) da pasta de trabalho, o que agiliza a montagem de dashboards.
- **Passo a passo:**
  - **Nova planilha:** botão **+**, ou botão direito → **Inserir** → Planilha (o diálogo também permite inserir uma "planilha de gráfico", que é um gráfico ocupando a guia inteira).
  - **Renomear:** duplo clique no nome, ou botão direito → **Renomear**. Exemplo: "Menu".
  - **Reordenar:** arrastar a guia (ex.: pôr "Menu" antes da Planilha1).
  - **Cor da guia:** botão direito → **Cor da Guia** (ex.: verde para destacar o menu).
  - **Excluir:** botão direito → **Excluir**. **Não dá para desfazer** (nem Ctrl+Z nem Desfazer), por isso o Excel avisa antes.
  - **Ver todas as guias:** setas de rolagem à esquerda das guias. **Botão direito nas setas** abre a lista de todas as planilhas para pular direto. **Ctrl + clique na seta** vai até a última ou a primeira (transcrição incerta). Para trocar de planilha pelo teclado: **Ctrl+Page Down / Page Up** (não citado no curso).
  - **Ocultar:** botão direito → **Ocultar**. **Reexibir:** botão direito em qualquer guia → **Reexibir** → escolher → OK.
  - **Duplicar:** arrastar a guia com **Ctrl pressionado** e soltar. Cria "Menu (2)".
  - **Mover ou Copiar:** botão direito → **Mover ou Copiar** → escolher "antes da planilha" → marcar **Criar uma cópia** (para duplicar). Em **Para pasta**, dá para mandar para **(nova pasta)** ou para outro arquivo aberto.
- **Pegadinhas:** **dois nomes iguais não são permitidos** ("Este nome já está sendo usado"). Por isso a cópia ganha "(2)".
- **No Google Sheets:** + para nova página. Clicar na seta da guia dá Renomear, Duplicar, **Copiar para** (outra planilha), Mudar cor, Ocultar, Excluir. A lista de todas as páginas fica no ícone ☰ no canto inferior esquerdo. **Excluir página pode ser desfeito com Ctrl+Z.** Atalho de troca: **Ctrl+Shift+Page Down/Up**. (não citado no curso)

### #F026 / #F027 — Barra de Ferramentas de Acesso Rápido
- **O que ensina:** juntar no topo da janela os comandos mais usados de várias guias (ex.: Bordas e Moeda da Página Inicial, Filtro da guia Dados), para não ficar trocando de guia. O padrão vem com Salvar, Desfazer e Refazer.
- **Três formas de adicionar:**
  1. Botão direito em qualquer comando da faixa → **Adicionar à Barra de Ferramentas de Acesso Rápido**.
  2. Seta no fim da barra → **Mais Comandos** → **Opções do Excel → Barra de Ferramentas de Acesso Rápido** → escolher "Escolher comandos em: **Todos os comandos**" → **Adicionar** → OK (exemplo: Colar).
  3. **Arquivo → Opções → Barra de Ferramentas de Acesso Rápido** (ele diz que Ctrl+A leva lá. No pt-BR, Ctrl+A abre a tela Abrir do Arquivo, e de lá se vai em Opções).
- **Remover:** botão direito no ícone → **Remover da Barra de Ferramentas de Acesso Rápido**.
- **Posição:** botão direito → **Mostrar Barra de Ferramentas de Acesso Rápido Abaixo da Faixa de Opções** (ou Acima, para voltar).
- **Demonstração:** com Bordas, Moeda e Filtro na barra, formatar a tabela inteira leva poucos cliques.
- **No Google Sheets:** **não existe** barra de acesso rápido personalizável. Os substitutos são **Alt + /** (busca de comando nos menus) e os atalhos de teclado (**Ctrl + /** mostra a lista). (não citado no curso)

### #F028 — Salvando seu Excel a cada 1 minuto
- **O que ensina:** reduzir o intervalo de **AutoRecuperação** para não perder trabalho se o Excel fechar.
- **Passo a passo:** **Arquivo → Opções → Salvar →** "Salvar informações de AutoRecuperação a cada **X** minutos". Trocar de 10 para **1** (o mínimo). Logo abaixo fica o **local do arquivo de AutoRecuperação**. Depois, OK.
- **Pegadinha (não citada no curso):** AutoRecuperação não é o mesmo que salvar. Ela guarda uma cópia de recuperação para quando o Excel trava. O arquivo precisa ter sido salvo pelo menos uma vez (Ctrl+B no pt-BR). Com o arquivo no OneDrive ou SharePoint, há também o **Salvamento Automático** (chave no topo), que grava continuamente.
- **No Google Sheets:** desnecessário, porque salva sozinho a cada alteração. Para voltar atrás: **Arquivo → Histórico de versões** (Ctrl+Alt+Shift+H). (não citado no curso)

## Atalhos do módulo

| Atalho (Excel pt-BR) | O que faz | Aula | Google Sheets |
| -------------------- | --------- | ---- | ------------- |
| F12 | Salvar como | #F005 | Não tem (Arquivo → Fazer uma cópia) |
| Ctrl + A | Abrir (tela do Arquivo/backstage) | #F008, #F026 | Ctrl+O abre arquivo |
| Ctrl + O | Nova pasta de trabalho | #F021 | Não tem atalho (sheets.new no navegador) |
| Ctrl + seta | Pula para o fim ou início do bloco de dados | #F008 | Igual |
| Caixa de Nome + Enter | Vai direto para a célula (ex.: S300) | #F008 | Igual |
| Tab / Enter | Próxima célula à direita / abaixo | #F009 | Igual |
| Ctrl + C / X / V | Copiar / recortar / colar | #F011 | Igual |
| Delete | Apaga o conteúdo da célula | #F011 | Igual |
| Ctrl + Z | Desfazer | #F016, #F021 | Igual |
| Ctrl + 1 | Abre Formatar Células | #F014, #F017, #F018 | Não existe (menu Formatar) |
| Alt + Enter | Quebra de linha dentro da célula | #F016 | Ctrl + Enter (ou Alt + Enter) |
| Shift + seta | Estende a seleção | #F018 | Igual |
| Alt + Tab | Troca de janela (Windows) | #F021 | — |
| Alt, C, … | Teclas de acesso da Página Inicial (ex.: centralizar) | #F012 | Alt + / (busca de menu) |
| Ctrl + arrastar guia | Duplica a planilha | #F025 | Botão direito → Duplicar |
| Duplo clique na divisa | Autoajuste de largura ou altura | #F012, #F016 | Igual (ou botão direito → Redimensionar → Ajustar aos dados) |

## Ideias-chave do módulo

- Use os nomes certos: o arquivo é a **pasta de trabalho** e cada guia é uma **planilha**. O padrão moderno é `.xlsx`.
- Formate a célula **antes** de digitar e nunca digite "R$" ou espaços à mão. Use Moeda ou Contábil para dinheiro e Aumentar Recuo para afastar o texto.
- **Não mescle células** em bases de dados: use **Ctrl+1 → Centralizar seleção**, que tem o mesmo visual e não quebra seleção, recorte, filtro nem classificação.
- Texto que não cabe tem quatro saídas: autoajustar a coluna (duplo clique na divisa), **Alt+Enter**, **Quebrar Texto Automaticamente** ou **Reduzir para caber**.
- Navegue e edite pelo teclado (Caixa de Nome, Ctrl+seta, Tab/Enter, barra de fórmulas) e ponha os comandos mais usados na **Barra de Acesso Rápido**.
- Configure a AutoRecuperação para **1 minuto** logo no início e lembre que excluir planilha no Excel **não tem volta**.
