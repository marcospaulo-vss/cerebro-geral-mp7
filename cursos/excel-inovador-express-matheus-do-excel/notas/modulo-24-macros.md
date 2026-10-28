---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "24 - Criando um robô que trabalhe para você no Excel usando as Macros"
aulas: "#F175 a #F179"
atualizado: 2026-10-28
---
# Módulo 24 — Macros (gravar, referência absoluta x relativa, cadastro automático e botões)

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

Gravar macros sem escrever código (o Excel gera o VBA), salvar em .xlsm, entender quando a gravação fixa células (absoluta) ou anda a partir da célula ativa (relativa), montar um cadastro automático que joga a linha digitada no fim da tabela e disparar tudo por um botão.

Nenhum código VBA aparece escrito na tela nas aulas; o que se descreve abaixo é o comportamento das macros gravadas.

## Aulas

### #F175 — O que é uma macro (guia Desenvolvedor e formato de arquivo) (6,5 min)
- **O que ensina:** macro = rotina gravada em **VBA (Visual Basic for Applications)** que repete passos sempre que executada; o aviso de segurança; onde ficam as macros; editor VBA; guia Desenvolvedor; formato .xlsm.
- **Passo a passo:**
  1. **Aviso "As macros foram desabilitadas"** (barra amarela ao abrir): com ele você navega e edita a planilha, mas nenhuma macro roda. Para rodar: **Habilitar Conteúdo**.
  2. **Onde ficam:** guia **Exibir > Macros > Exibir Macros** (caixa com o nome e os botões Executar, Depurar/Entrar, Editar, Excluir...).
  3. **Editor VBA:** **Alt+F11** (em notebook pode ser **Alt+Fn+F11**). É onde fica o código gerado pela gravação.
  4. **Ativar a guia Desenvolvedor:** **Arquivo > Opções > Personalizar Faixa de Opções** > na lista da direita marque **Desenvolvedor** > OK. Nela ficam **Macros**, Gravar Macro, Usar Referências Relativas e **Inserir** (a "maletinha" de controles).
  5. Opcional: botão direito em Macros > **Adicionar à Barra de Ferramentas de Acesso Rápido**.
  6. **Salvar com macro:** **Arquivo > Salvar Como** > Tipo: **Pasta de Trabalho Habilitada para Macro do Excel (*.xlsm)**. O comum é .xlsx (Pasta de Trabalho do Excel), que **não guarda macros**.
- **Exemplo da aula e resultado:** arquivo .xlsm com uma macro de teste visível em Exibir Macros e no editor VBA.
- **Pegadinhas e erros que ele aponta:**
  - **Segurança:** VBA é linguagem de programação; um arquivo de origem desconhecida pode trazer código que danifica o computador ao clicar em Habilitar Conteúdo. Só habilite arquivos de fonte conhecida.
  - Salvou como .xlsx, perdeu as macros: use **.xlsm**.
- **No Google Sheets:** não há VBA. O equivalente é **Extensões > Macros > Gravar macro**, que gera **Apps Script** (JavaScript), guardado no próprio arquivo; editor em **Extensões > Apps Script**. Não existe formato especial de arquivo nem barra "Habilitar conteúdo": na primeira execução o Google pede **autorização** da conta (não citado no curso). Macros VBA de um .xlsm **não rodam** no Sheets ao importar.

### #F176 — Gravando macro em referência absoluta (9 min)
- **O que ensina:** gravar uma macro no modo padrão (absoluto): ela sempre escreve nas mesmas células, em qualquer planilha.
- **Passo a passo:**
  1. **Iniciar:** **Exibir > Macros (setinha) > Gravar Macro**, ou o **botãozinho de gravação na barra de status** (canto inferior esquerdo, perto das abas), ou Desenvolvedor > Gravar Macro.
  2. Caixa **Gravar Macro**:
     - **Nome da macro:** ex. `DiaSemana`. Não pode começar com número nem ter espaço (dá erro); use underline se quiser separar. Acento é aceito, mas ele não recomenda.
     - **Tecla de atalho** (opcional): Ctrl + letra. Letra **maiúscula** vira **Ctrl+Shift+letra** automaticamente. Letra **minúscula** fica só Ctrl+letra e pode **sobrescrever atalhos do Excel** (Ctrl+C, Ctrl+V, Ctrl+N...).
     - **Armazenar macro em:** **Esta pasta de trabalho** (vai junto com o arquivo; quem receber pode usar), **Pasta de trabalho pessoal de macros** (só no seu computador, vale para qualquer arquivo seu; quem recebe por e-mail não tem), **Nova pasta de trabalho**. Ele usa "Esta pasta de trabalho".
     - **Descrição:** só aparece no código VBA (útil para quem for editar).
  3. OK: a gravação começa (o botão da barra de status vira "parar"). Tudo que você clica e digita vira código; rolar a tela não é gravado, clicar em célula é.
  4. Ações gravadas: clicar em **C55**, digitar "segunda-feira", Enter, voltar na C55 e arrastar a **alça de preenchimento** até domingo (C61); opcionalmente formatar; clicar fora (D55).
  5. **Parar:** botão de parar na barra de status (ou Exibir/Desenvolvedor > Parar Gravação).
  6. **Executar:** apague a área > **Exibir > Macros > Exibir Macros** (ou Desenvolvedor > Macros) > selecione `DiaSemana` > **Executar**. Para apagar uma macro de teste: mesma caixa > **Excluir**.
- **Exemplo da aula e resultado:** a macro sempre escreve segunda a domingo em **C55:C61**, não importa em qual célula ou planilha você esteja (funciona em qualquer planilha da pasta).
- **Pegadinhas e erros que ele aponta:**
  - **Macro executada não se desfaz:** depois de rodar uma macro, o **Ctrl+Z e o histórico de desfazer somem**, inclusive de ações anteriores à macro. Ele apagou dados com a borracha, rodou a macro e não conseguiu mais recuperar. Antes de rodar, confira e, melhor, **salve uma cópia do arquivo** (Salvar Como com "cópia" no nome).
  - Cuidado com atalho que já existe no Excel.
- **No Google Sheets:** **Extensões > Macros > Gravar macro** > na barra inferior escolha **Usar referências absolutas** > faça as ações > **Salvar** > dê nome e atalho opcional (**Ctrl+Alt+Shift+número**, de 0 a 9). Executa em Extensões > Macros > nome. No Sheets, a ação da macro **pode ser desfeita com Ctrl+Z** passo a passo na maioria dos casos, e o arquivo tem **Histórico de versões** como rede de segurança (não citado no curso).

### #F177 — Gravando macro em referência relativa (5 min)
- **O que ensina:** com **Usar Referências Relativas** ligado, a macro grava os movimentos em relação à célula ativa, então roda onde você estiver.
- **Passo a passo:**
  1. Clique na célula de partida (ex.: D55).
  2. **Desenvolvedor > Usar Referências Relativas** (fica destacado quando ligado). Também está em Exibir > Macros (setinha).
  3. **Gravar Macro** > nome `Mes` > OK.
  4. Digite "janeiro", arraste a alça de preenchimento para a direita até julho, Página Inicial: preenchimento amarelo, fonte vermelha, **Ctrl+N** (negrito); clique fora.
  5. Parar gravação.
  6. Clique em qualquer célula (ou outra planilha) > Exibir Macros > `Mes` > Executar: a sequência sai **a partir da célula ativa**.
  7. **Depois de usar, desligue** Usar Referências Relativas.
- **Exemplo da aula e resultado:** `Mes` escreve janeiro→julho formatado onde o cursor estiver; `DiaSemana` (absoluta) sempre volta para C55. Rodando `Mes` na última linha da planilha (Ctrl+↓), aparece uma mensagem de erro, mas parte do preenchimento acontece.
- **Pegadinhas e erros que ele aponta:**
  - O botão fica ligado até você desligar: se esquecer, **todas as próximas gravações saem relativas**. A recomendação dele: ligou, gravou, desligou.
  - Executar perto do fim da planilha gera erro por falta de espaço.
- **No Google Sheets:** no gravador, escolha **Usar referências relativas** na barra inferior antes de gravar; a escolha vale só para aquela gravação, não fica "presa" como no Excel (não citado no curso).

### #F178 — Construindo um cadastro automático (13 min)
- **O que ensina:** um formulário de uma linha acima da tabela: digita os dados, roda a macro e a linha vai para o fim da tabela, e o formulário é limpo. Também prova na prática por que tem que ser relativa.
- **Passo a passo (preparação):**
  1. Insira linhas acima do cabeçalho da tabela (**Ctrl + +**) para separar a área de cadastro da tabela.
  2. Copie o cabeçalho da tabela (Ctrl+Shift+→, Ctrl+C) e cole na **linha 4** (B4 em diante). A **linha 5** é onde se digitam os dados novos. Deixe **uma linha vazia** entre a área de cadastro e o cabeçalho da tabela.
  3. Digite um nome de teste em B5.
- **Passo a passo (gravação, tudo com teclado):**
  1. Clique em **B4** (célula de partida, cabeçalho do formulário).
  2. **Desenvolvedor > Usar Referências Relativas** (ligado) > Gravar Macro > nome `Cadastro` > OK.
  3. **↓** (vai para B5) > **Shift+→** várias vezes até a última coluna > **Ctrl+C**.
  4. **Ctrl+↓** (pula a linha vazia e cai no cabeçalho da tabela) > **Ctrl+↓** de novo (vai ao último registro). Não aperte Ctrl+↓ uma terceira vez, senão vai para a última linha do Excel.
  5. **↓** uma vez (primeira linha vazia abaixo da tabela) > **Ctrl+V**.
  6. **Esc** (tira o tracejado de cópia, para a macro não terminar com seleção ativa).
  7. Volte: **↑**, **Ctrl+↑** (cabeçalho da tabela), **Ctrl+↑** (linha 5 do formulário), **↑** (B4).
  8. Limpe o formulário: **↓** > **Shift+→** até o fim > **Delete** > **↑** (de volta a B4).
  9. **Parar gravação.**
- **Passo a passo (uso):** digite o novo registro na linha 5 > clique em **B4** > Exibir Macros > `Cadastro` > Executar. A linha aparece no fim da tabela e herda a formatação da tabela (ex.: máscara de CPF), mesmo em campos que você não preencheu.
- **O que a macro gravada faz (descrição do VBA gerado, não exibido na aula):** a partir da célula ativa, desce uma linha, seleciona a faixa à direita, copia; usa o "fim do bloco" para baixo duas vezes, desce uma, cola; sai do modo de cópia; sobe pelos mesmos saltos; desce, seleciona a faixa e apaga; volta para a célula inicial. Com referência relativa, os deslocamentos são do tipo "uma linha abaixo da célula ativa", por isso a colagem cai sempre na próxima linha vazia.
- **A prova absoluta x relativa:** ele grava a mesma sequência como `Cadastro2` **sem** referência relativa. Executando, o novo nome **sobrescreve** sempre a mesma linha (a que era a primeira vazia no momento da gravação), apagando o registro anterior a cada uso. A versão relativa sempre pula o que já existe e cola na linha seguinte.
- **Exemplo da aula e resultado:** três cadastros seguidos entram um embaixo do outro no fim da tabela com a macro relativa; com a absoluta, cada novo substitui o anterior.
- **Pegadinhas e erros que ele aponta:**
  - **Tem que rodar com o cursor em B4.** Em outra célula (ex.: B6), a macro relativa copia a linha errada ou dá erro.
  - Se a área de cadastro estiver colada no cabeçalho (sem a linha vazia), os saltos Ctrl+↓ mudam e a macro quebra (inferência pela lógica da aula).
  - Cores copiadas junto no cabeçalho do formulário: tire o preenchimento (balde > Sem Preenchimento) para não confundir.
  - Salve antes de testar uma macro nova (Ctrl+Z não salva você).
  - Ele recomenda refazer do zero em casa, sempre com atalhos de teclado.
- **No Google Sheets:** dá para gravar o mesmo com o gravador em **referência relativa**, mas o Sheets grava Ctrl+setas de forma pouco confiável. O jeito robusto é um Apps Script curto que lê a linha 5 (`getRange`), usa `appendRow` na aba da tabela e limpa o formulário (`clearContent`); funciona de qualquer célula e não depende de onde está o cursor (não citado no curso).

### #F179 — Aplicando a macro em formas e construindo botões (9 min)
- **O que ensina:** executar a macro com um clique, por **Botão (Controle de Formulário)** ou por **Forma** (mais personalizável, a preferida dele).
- **Passo a passo — botão de controle de formulário:**
  1. **Desenvolvedor > Inserir** (maletinha) > **Controles de Formulário** (fileira de cima; os Controles ActiveX de baixo ele não usa) > **Botão**.
  2. Clique e arraste para desenhar (Shift mantém proporção). Ao soltar abre **Atribuir Macro**; pode escolher ali ou cancelar.
  3. Depois: botão direito no botão > **Atribuir Macro** > `Cadastro` > OK.
  4. **Editar texto/tamanho sem disparar a macro:** **Ctrl+clique** no botão para selecioná-lo; clique no texto, troque para "Cadastrar", pode pôr negrito. Não dá para mudar cor de fundo nem cor do texto.
- **Passo a passo — forma como botão:**
  1. **Inserir > Ilustrações > Formas > Retângulo de Cantos Arredondados**; clique e arraste.
  2. A **bolinha laranja** ajusta o arredondamento dos cantos.
  3. Personalize: preenchimento (ex.: preto), digite o texto direto na forma ("Cadastro"), Página Inicial > alinhar ao meio e centralizar, tamanho da fonte, negrito.
  4. Clique na **borda** (cursor de quatro setas) > botão direito > **Atribuir Macro** > `Cadastro` > OK.
  5. Clique fora; ao passar o mouse, aparece a **mãozinha** = clicável.
- **Exemplo da aula e resultado:** digita o nome na linha 5, clica em B4, clica em "Cadastro" e o registro vai para o fim da tabela.
- **Pegadinhas e erros que ele aponta:**
  - **Não posicione o botão sobre a linha copiada pela macro.** O primeiro botão estava em cima da linha 5; ao copiar/colar a linha, o Excel copiou o **próprio botão** junto e colou outro "Botão 1" lá embaixo. Mova o botão para fora da faixa (ex.: ao lado ou acima). Para apagar a cópia: Ctrl+clique e Delete.
  - Continue clicando em **B4** antes do botão (a macro é relativa).
  - Botão de formulário tem visual limitado; forma permite cor, cantos, fonte (ele vai customizar mais adiante no curso).
- **No Google Sheets:** **Inserir > Desenho** (forma) ou **Inserir > Imagem**; depois no ⋮ do desenho > **Atribuir script** > nome da função Apps Script (sem parênteses). Não há botão de controle de formulário. Para ajustar um desenho com script atribuído, clique com o botão direito (o clique esquerdo executa) (não citado no curso).

## Ideias-chave do módulo

- Macro é gravação: ligue, faça os passos **pelo teclado** (Ctrl+setas, Shift+setas), pare. O Excel escreve o VBA por você.
- **Absoluta** (padrão) repete nas mesmas células: boa para rotina sempre no mesmo lugar. **Relativa** anda a partir da célula ativa: obrigatória para "colar no fim da lista". Ligou relativa, **desligue depois**.
- Arquivo com macro = **.xlsm**. Só **Habilite Conteúdo** de arquivo de origem conhecida.
- **Macro não tem Ctrl+Z**: salve uma cópia antes de testar.
- Nomes sem espaço e sem começar com número; atalhos com letra maiúscula (Ctrl+Shift) para não sobrescrever os do Excel.
- Dê um **botão** (de preferência uma forma) para a macro, longe das células que ela copia.
- No Google Sheets, o caminho é o gravador de macros (Apps Script) e "Atribuir script" num desenho (não citado no curso).
