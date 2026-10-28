---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "07 - Construção do Projeto"
aulas: "#F040 a #F044"
atualizado: 2026-10-28
---
# Módulo 07 — Construção do projeto (tabela de cadastro)

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

Monta a tabela de cadastro de funcionários de uma empresa fictícia que será usada nas próximas aulas, praticando mesclar, formato de data e moeda, preenchimento rápido, a caixa Formatar Células (`Ctrl+1`), proteção básica e bordas.

## Aulas

### #F040 — Montando o básico

- **O que ensina:** cria a estrutura da planilha "CADASTRO".
- **Colunas (cabeçalho na linha 2, título na linha 1):** Nome do funcionário, Localização, CPF, Telefone, Status, Data de entrada, Salário base, Cargo (A a H).
- **Passo a passo:**
  - Digite os cabeçalhos sem mouse: **`Tab`** passa para a célula da direita.
  - **Ajustar largura:** clique no **triângulo** do canto superior esquerdo (seleciona a planilha toda) e dê **dois cliques na divisa entre duas letras de coluna** (quando o cursor vira a barra com setas): todas as colunas se ajustam ao conteúdo.
  - **Título centralizado:** selecione A1:H1 (do título até o fim da tabela) > **Página Inicial > Mesclar e Centralizar**. As células viram **uma só**.
  - **Negrito:** `Ctrl+N` (Excel em português) ou botão **N**.
  - Preenchimento: título com uma cor e cabeçalho com tom mais claro da mesma cor (balde de tinta, Página Inicial).
- **No Google Sheets:** `Tab` igual; ajuste automático: selecione as colunas, dê duplo clique na divisa (ou botão direito > Redimensionar > Ajustar aos dados). Mesclar: **Formatar > Mesclar células > Mesclar tudo** (ou ícone na barra) e depois centralizar. Negrito: `Ctrl+B` (no Sheets **não** é `Ctrl+N`). (não citado no curso)

### #F041 — Dicas rápidas

- **O que ensina:** preencher as três últimas colunas (Data de entrada, Salário base, Cargo) rápido.
- **Data rápida:** digite `15-03-2020` (dia, traço, mês, traço, ano) e Enter: o Excel converte para data e mostra `15/03/2020` (padrão brasileiro). Mais rápido que digitar barras.
- **Salário em moeda:** selecione a coluna de salário e clique em **Página Inicial > Número > Formato de Número de Contabilização** (ícone de cédula/R$). Valores digitados depois já saem em moeda.
- **Selecionar até o fim dos dados sem mouse:**
  1. Vá até uma coluna **que já está toda preenchida** (ex.: coluna E) e aperte `Ctrl+seta para baixo`: vai à última linha com dados.
  2. Com as setas, vá para a coluna desejada (G, salário), na mesma linha.
  3. `Ctrl+Shift+seta para cima`: seleciona da última até a primeira linha. Aplique o formato.
- **Repetir o cargo em todas as linhas:** digite "Vendas" na primeira linha, faça a mesma seleção (ir ao fim pela coluna cheia, `Ctrl+Shift+seta para cima`) e aperte **`Ctrl+D`**: replica o valor da primeira célula para todas.
- **Alternativa com mouse:** selecione a célula preenchida e arraste a **alça de preenchimento** (cruz preta) para baixo.
- **Pegadinha:** `Ctrl+seta` numa coluna vazia vai até o fim da planilha; por isso ele usa uma coluna vizinha cheia como "trilho".
- **No Google Sheets:** datas com traço costumam ser reconhecidas conforme a localidade (Arquivo > Configurações > Localidade = Brasil). Moeda: **Formatar > Número > Contábil** ou **Moeda**. `Ctrl+setas`, `Ctrl+Shift+setas` e `Ctrl+D` funcionam igual. (não citado no curso)

### #F042 — Mais funções na Página Inicial

- **Inserir (Página Inicial > Células > Inserir):**
  - **Inserir Células:** pergunta como deslocar: células para a direita, **células para baixo**, linha inteira ou coluna inteira. "Para baixo" empurra **só aquela célula** (ex.: uma célula pintada de amarelo desce uma posição; o resto da linha fica no lugar).
  - **Inserir Linhas na Planilha** e **Inserir Colunas na Planilha:** linha/coluna inteira (a célula amarela vai para a direita ao inserir coluna).
- **Excluir (Página Inicial > Células > Excluir):** espelho do Inserir. **Excluir Células > Deslocar células para a esquerda** puxa a célula da direita (ex.: coluna K) para o lugar da apagada. Diferente da borracha, que só limpa e deixa o buraco.
- **Alinhamento do título mesclado:** o título ficou "baixo" na célula; use os botões de alinhamento vertical (Alinhar em Cima / **Alinhar no Meio** / Alinhar Embaixo) e horizontal (Centralizar). Passe o mouse para ver o nome de cada botão.
- **Caixa Formatar Células:** clique na **setinha no canto do grupo** (Fonte, Alinhamento ou Número) ou aperte **`Ctrl+1`**. Guias:
  - **Número:** categorias (Número, Moeda, Data, Hora, Porcentagem...) e, à direita, os **tipos** de cada uma (ex.: Data por extenso, só dia/mês, dia/mês/ano).
  - **Alinhamento:** **Orientação**: arraste o ponteiro "Texto" até **90 graus** para escrever na vertical (ex.: mesclar várias células numa coluna, escrever "Excel", `Ctrl+1` > Alinhamento > 90°). Depois aumente a fonte (botão "A" maior) e centralize.
  - **Fonte:** tudo que há na faixa e mais: estilo **Negrito Itálico** de uma vez; cor; efeitos **Tachado**, **Sobrescrito** (sobe na célula) e **Subscrito** (desce).
  - **Borda:** ver #F043 e #F044.
  - **Preenchimento:** cor de fundo da célula (o mesmo que o balde de tinta).
  - **Proteção:** caixas **Bloqueadas** (marcada por padrão em todas as células) e **Ocultas**. Só têm efeito com a planilha protegida.
- **Proteger planilha (prévia; a aula completa vem depois):** **Revisão > Proteger Planilha > OK**. Qualquer edição mostra aviso de célula protegida. Para liberar uma célula para digitação: **antes** de proteger, selecione-a, `Ctrl+1` > Proteção > **desmarque Bloqueadas** > OK; depois proteja. Só ela fica editável (na aula, H4). Dá para pôr senha na aba ou na pasta de trabalho (aula futura). Para mexer de novo: Revisão > **Desproteger Planilha**.
- **Estilos de Célula (Página Inicial > Estilos > Estilos de Célula):** formatos prontos (cor de fundo, fonte, cor) de um clique, sem configurar à mão.
- **No Google Sheets:** (não citado no curso)
  - Inserir/excluir células com deslocamento: botão direito > **Inserir células > Deslocar para baixo/direita**; **Excluir células > Deslocar para cima/esquerda**. Linhas/colunas: botão direito > Inserir 1 linha acima etc.
  - **Não há caixa `Ctrl+1`.** Formato de número: Formatar > Número (inclui personalizado). Rotação: ícone **Girar texto** na barra (inclui "Girar para cima"/vertical). Tachado: `Alt+Shift+5`. Sobrescrito/subscrito: não há formatação nativa (só com caracteres Unicode ou fórmula).
  - Proteção: **Dados > Proteger páginas e intervalos**; para deixar só algumas células editáveis, proteja a página com **"Exceto certas células"**. Não há caixa "Bloqueadas" por célula.
  - Estilos de célula não existem; o mais próximo é **Formatar > Cores alternadas** ou **Converter em tabela**.

### #F043 — Inserindo bordas

- **Selecionar a tabela inteira pelo teclado:** a partir de A2, `Ctrl+Shift+seta para direita` e `Ctrl+Shift+seta para baixo` (e ajustar para incluir o título).
- **Menu Bordas (Página Inicial > Fonte > ícone de borda, seta):** Borda Inferior, Superior, Esquerda, Direita, **Todas as Bordas** (grade preta em todas as células da seleção), Bordas Externas etc. Ele recomenda testar cada uma.
- **Mais Bordas** (no fim do menu) ou **`Ctrl+1` > Borda:** escolhe cor, estilo e onde a borda vai. Exemplo: selecionar só as linhas **internas** (vertical e horizontal do meio) em vermelho: a borda aparece dentro da tabela, mas não no contorno (não há linha vermelha entre as colunas H e I). No desenho de pré-visualização, imagine 4 células e 2 colunas: as linhas que você marca ali são aplicadas a toda a seleção. Marcar contorno + internas = mesmo resultado de "Todas as Bordas".
- **No Google Sheets:** ícone **Bordas** na barra: todas, internas, horizontais, verticais, externas, esquerda, superior, direita, inferior, limpar; mais **cor** e **estilo** da borda no mesmo painel. (não citado no curso)

### #F044 — Mais opções de bordas

- **Apagar bordas:** a borracha **Limpar** não tem opção só de borda. Use **Bordas (seta) > Apagar Borda**: o cursor vira uma borracha; clique e arraste sobre as bordas a remover. Alternativa: selecione e escolha **Sem Borda**. (`Esc` sai do modo borracha, não citado no curso)
- **Bordas somam:** aplicar Borda Inferior e depois Borda Superior na mesma célula deixa as duas.
- **Borda Inferior Dupla:** linha dupla embaixo (uso típico: linha de total).
- **Desenhar bordas (seção "Desenhar Bordas" do menu):**
  - **Desenhar Borda:** clique e arraste: desenha só o **contorno** da área percorrida, sem linhas internas.
  - **Desenhar Grade de Borda:** clique e arraste: desenha **todas** as linhas (contorno e internas), como se pintasse as linhas de grade.
  - **Cor da Linha** e **Estilo da Linha:** definem a cor e o tipo (tracejado, pontilhado, grossa, dupla) do que você desenhar a seguir.
- **Mais Bordas / `Ctrl+1` > Borda, em detalhe:** escolha **Estilo** e **Cor** primeiro; depois use as predefinições **Nenhuma / Contorno / Interna** ou clique nas linhas da pré-visualização (acima, meio, abaixo, esquerda, direita, diagonais).
- **Pegadinha que ele aponta:** trocar a cor ou o estilo **não** muda as bordas já aplicadas. Depois de escolher a nova cor/estilo, **clique de novo em cada linha** da pré-visualização (ou em Contorno/Interna) para aplicar. Pode pintar linha por linha (ex.: contorno vermelho e uma linha interna azul).
- **Material:** ele diz que a planilha da aula fica disponível abaixo do vídeo (link na plataforma do curso; não incluído aqui).
- **No Google Sheets:** não há borracha de borda nem modo "desenhar borda"; selecione o intervalo e use **Bordas > Limpar bordas** ou aplique o tipo desejado. Linha dupla existe em Estilo da borda. A regra "escolha cor/estilo antes e reaplique" vale igual. (não citado no curso)

## Atalhos do módulo

| Ação | Excel | Google Sheets (não citado no curso) |
| --- | --- | --- |
| Ir para a célula da direita | `Tab` | `Tab` |
| Negrito | `Ctrl+N` (pt-BR) | `Ctrl+B` |
| Formatar Células | `Ctrl+1` | — (menu Formatar) |
| Ir ao fim dos dados | `Ctrl+seta` | igual |
| Selecionar até o fim dos dados | `Ctrl+Shift+seta` | igual |
| Replicar primeira célula para baixo | `Ctrl+D` | igual |
| Desfazer | `Ctrl+Z` | igual |
| Data rápida | digitar `dd-mm-aaaa` | igual, se a localidade for Brasil |

## Ideias-chave do módulo

- Monte a base sem mouse: `Tab` para andar, `Ctrl+Shift+seta` para selecionar até o fim, `Ctrl+D` para repetir.
- Formate a coluna inteira (data, contábil) antes ou logo depois de digitar: o que entrar depois já sai certo.
- `Ctrl+1` é o painel completo de formatação: número, alinhamento (texto a 90°), fonte, borda, preenchimento e proteção.
- Para deixar só algumas células editáveis: desmarque **Bloqueadas** nelas e **depois** proteja a planilha.
- Inserir/Excluir **desloca** células; a borracha só **esvazia**. Escolha conforme quer ou não manter o espaço.
- Em bordas, escolha cor e estilo primeiro e só então clique nas linhas; mudar a cor depois não repinta o que já existe.
