---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "13 - Formatar como Tabela"
aulas: "#F070 a #F081"
atualizado: 2026-10-28
---

# Módulo 13 — Formatar como Tabela (mais validação de dados e formato de CPF/celular)

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

Um intervalo só vira "tabela" para o Excel quando você usa **Formatar como Tabela**: aí ele cresce sozinho com linha/coluna nova, leva formato e fórmulas junto, ganha filtro, linha de totais e nome próprio (referência estruturada como `Apoio[Salário Base]`), e combina com validação de dados e formatos personalizados para padronizar o que os outros digitam.

## Aulas

### #F070 — Criando e formatando uma tabela

- **O que ensina:** transformar o cadastro de funcionários (colunas Nome do funcionário, Localização, ..., Salário base, Status) numa Tabela do Excel.
- **Preparação que ele faz antes (limpeza):** `Ctrl + Shift + →` para selecionar e apagar dados antigos; inserir coluna à esquerda e linha de respiro; **Limpar formatos** (borracha) onde herdou formatação do título; tirar linhas de grade (Exibir > desmarcar Linhas de Grade); desfazer **Mesclar e Centralizar**; cabeçalho azul-escuro com fonte branca aplicado com o **pincel de formatação**; tirar bordas com o pincel de "Apagar borda" (duplo clique para sair do modo); **balde > Sem preenchimento** nas linhas.
- **Passo a passo:**
  1. Clique em **qualquer célula** do intervalo (não precisa selecionar tudo).
  2. **Página Inicial > Formatar como Tabela** > escolha um estilo (ele pega o primeiro).
  3. Caixa **"Onde estão os dados da tabela?"** mostra o intervalo, ex.: `=$B$4:$I$25` (os `$` fixam o intervalo; `:` significa "até").
  4. Marque **"Minha tabela tem cabeçalhos"** > OK.
  5. Aparecem **linhas em tiras** (zebrado), **botões de filtro** e a guia contextual **Design** (em versões novas: **Design da Tabela**).
  6. Ajuste de largura: selecione as colunas e arraste a divisa de qualquer uma (todas ficam iguais) ou dê duplo clique para autoajustar.
- **Pegadinhas e erros que ele aponta:** um intervalo bonito com bordas e cores **não** é tabela para o Excel — só depois do Formatar como Tabela. Mesclar células atrapalha a tabela.
- **No Google Sheets:** existe desde 2024 (não citado no curso): **Formatar > Converter em tabela** (`Ctrl + Alt + T`), com cabeçalho, filtro, tipos de coluna e referências tipo `Tabela1[Coluna]`. Para só o zebrado: **Formatar > Cores alternadas**.

### #F071 e #F072 — Adicionando totais e outras opções na tabela

As duas tags são a mesma aula (título com e sem acento; ~82% igual palavra a palavra, só ruído de transcrição).

- **O que ensina:** as caixas da guia **Design > Opções de Estilo de Tabela**.
- **Passo a passo / opções:**
  - **Linha de Cabeçalho:** desmarcar esconde os títulos.
  - **Linha de Totais:** insere uma linha "Total" no fim. Cada célula dessa linha tem uma **setinha** com: Nenhum, Média, Contagem, Contar Números, Máx, Mín, Soma, DesvPad, Var, **Mais funções...**. Exemplo da aula: Soma do Salário base = **175 mil**; Máx = **62 mil**; Contagem = **21** registros (confere com a contagem da barra de status ao selecionar a coluna). Por padrão a última coluna já vem com Contagem.
  - **Linhas em Tiras:** zebrado. Ele recomenda deixar ligado em planilha grande ("muitos dados, como nas grandes empresas") para facilitar a leitura.
  - **Primeira Coluna / Última Coluna:** negrito na coluna.
  - **Colunas em Tiras:** zebrado vertical ("pouco usual").
  - **Botão Filtrar:** liga/desliga as setas de filtro.
  - **Estilos de Tabela:** galeria de cores/bordas.
  - **Nome da Tabela** (canto esquerdo da guia Design): padrão `Tabela1`; renomeie (ex.: `Nomes`).
- **Fórmulas:** a linha de totais grava `SUBTOTAL` com referência estruturada (não citado no curso), ex.:

  ```
  =SUBTOTAL(109;[Salário base])
  ```

  (109 = soma ignorando linhas ocultas/filtradas; por isso o total acompanha o filtro.)
- **No Google Sheets:** fora de tabela use `=SUBTOTAL(109;B2:B100)`; a soma rápida da seleção aparece no canto inferior direito (não citado no curso).

### #F073 e #F074 — Por que usar a opção Formatar como Tabela

As duas tags são a mesma aula (título com e sem acento; ~97% igual).

- **O que ensina:** comparação lado a lado entre um intervalo comum e uma Tabela, com os mesmos dados.
- **Passo a passo da demonstração:**
  1. Copia um pedaço do cadastro e cola **só valores** com `Ctrl + Alt + V` > Valores > OK (para não levar a formatação).
  2. Ajusta formatos (alinhado ao meio, **Data abreviada**, Contábil no salário) e formata um dos blocos como tabela; o outro fica como intervalo comum.
  3. **Digitar nova linha** (ex.: "Funcionário A" com R$ 2.000): na Tabela, ao dar `Enter`, a linha entra na tabela, fica zebrada e o valor já sai em **Contábil**. No intervalo comum: nada disso (o 1.000 digitado fica "cru", sem filtro, sem tira).
  4. **Digitar nova coluna** ao lado (ex.: "Saída"): na Tabela, ela é incorporada com o mesmo formato e altura; no intervalo comum só copia o negrito vizinho.
  5. **Mover intervalo:** selecione, posicione o mouse na **borda verde** até virar cruz de 4 setas, clique e arraste.
  6. **SOMA nos dois blocos** (`=SOMA` + `Tab` para entrar na função): ambos dão **23.159**. Depois acrescenta R$ 50 numa nova linha: a soma da Tabela atualiza sozinha, a do intervalo comum não (o intervalo fixo U15:U20 não "desce").
  7. A soma feita sobre a Tabela não mostra endereço, mostra **referência estruturada**:

     ```
     =SOMA(Tabela2[Salário Base])
     ```

  8. Renomear: clique na tabela > **Design > Nome da Tabela** > `Apoio` (ele digita em maiúsculas) > `Enter`. A fórmula vira:

     ```
     =SOMA(Apoio[Salário Base])
     ```

     Acrescentou R$ 10 numa linha nova: o total vai para **23.219**; no intervalo comum, nada muda.
- **Pegadinhas e erros que ele aponta:** com `Ctrl + V` comum você leva a formatação junto — use colar valores quando quiser dado "cru". Ao inserir coluna perto da tabela, o Excel replica formatação onde você não queria: limpe. O crescimento automático vale para **qualquer função** que aponte para a tabela, não só SOMA. Benefício citado: gráficos e tabelas dinâmicas baseados em Tabela pegam dados novos sozinhos.
- **No Google Sheets:** na tabela convertida o comportamento é parecido (referência `Tabela[Coluna]`). Fora de tabela, o truque é usar intervalo aberto: `=SOMA(B2:B)` (não citado no curso). `Ctrl + Alt + V` não existe; colar valores = `Ctrl + Shift + V`.

### #F075 — Remover formato de tabela

- **O que ensina:** voltar a Tabela para intervalo comum.
- **Passo a passo:**
  1. Clique na tabela > **Design > Converter em Intervalo** > **Sim**.
  2. A tabela deixa de crescer sozinha (testou movendo com `Ctrl + X` e acrescentando dado: não incorpora), mas **cores, tiras e negrito continuam**.
  3. Para tirar o visual: selecione tudo > **borracha > Limpar Formatos** > aplique o formato que quiser com o pincel.
- **Fórmulas:** a referência estruturada é convertida em endereço comum. Na aula, `=SOMA(Apoio[Salário Base])` virou algo como:

  ```
  =SOMA('Formatar como Tabela'!O5:O12)
  ```

  (o nome da aba entrou no lugar do nome da tabela; transcrição incerta quanto ao formato exato).
- **No Google Sheets:** menu da tabela > **Reverter para intervalo** (não citado no curso).

### #F076 e #F077 — Aplicando a validação de dados na tabela

As duas tags são a mesma aula (título com e sem acento; ~93% igual).

- **O que ensina:** padronizar a coluna **Status** com lista suspensa, para que quem preenche não escreva "dem" em vez de "Demitido" nem esqueça acento/cedilha. Três valores: **Em processo de contratação**, **Demitido**, **Trabalhando**.
- **Truque da tabela:** a **alça azul** no canto inferior direito da tabela (cursor vira seta dupla) arrasta para cima/baixo e redimensiona a tabela (tira linhas vazias).
- **Passo a passo — lista apontando para células:**
  1. Digite os três valores numa área auxiliar (na aula K4:K6).
  2. Selecione a coluna Status (`Ctrl + Shift + ↓`).
  3. **Dados > Validação de Dados** (setinha > Validação de Dados) > **Permitir: Lista** > **Fonte:** selecione as células:

     ```
     =$K$4:$K$6
     ```

  4. OK: cada célula ganha a setinha com as opções. Copiar e colar uma célula validada leva a validação junto.
  - **Efeito colateral:** se alguém mudar o texto de K4:K6 (ex.: troca "Trabalhando" por "Vendas") ou apagar, a lista muda junto.
- **Passo a passo — lista digitada dentro da caixa (ninguém altera sem abrir a validação):**
  1. Selecione a coluna > Validação de Dados > Lista > na **Fonte** digite os itens separados por `;`, **sem aspas e sem `=`**:

     ```
     Em processo de contratação;Demitido;Trabalhando
     ```

  2. A ordem digitada é a ordem que aparece no menu.
  3. Depois pode apagar a área auxiliar.
- **Pegadinhas e erros que ele aponta:** ele digitou `=` no começo da fonte e deu errado — não use `=` na lista digitada. Fonte em **outra aba**: "em alguns Excel" não funciona; se acontecer, ponha a lista na mesma aba e **oculte** a coluna (no Excel atual funciona, e o mais robusto é usar um nome de intervalo — não citado no curso).
- **No Google Sheets:** **Dados > Validação de dados > Adicionar regra > Critérios: Menu suspenso** (itens um a um) ou **Menu suspenso (de um intervalo)**, inclusive de outra aba. Os itens não são separados por `;` numa caixa só (não citado no curso).

### #F078 e #F079 — Customizando sua validação de dados

As duas tags são a mesma aula (título com e sem acento; ~89% igual).

- **O que ensina:** as abas **Mensagem de Entrada** e **Alerta de Erro** e as caixas "Ignorar em branco" e "Menu suspenso na célula".
- **Passo a passo:**
  - **Mensagem de Entrada:** Dados > Validação de Dados > aba Mensagem de Entrada > **Título:** "Atenção" > **Mensagem:** "Nesse intervalo só é aceito: Em processo de contratação, Demitido e Trabalhando." Aparece como balão ao clicar na célula.
  - **Mensagem padrão de erro:** sem customizar, o Excel diz que "o valor não corresponde às restrições de validação de dados"; botões **Repetir** (tenta de novo) e **Cancelar** (descarta e sai).
  - **Alerta de Erro customizado:** aba Alerta de Erro > **Estilo** + **Título** ("Eu te disse") + **Mensagem** ("Aqui só são aceitos os três dados informados.").
  - **Os três estilos:**
    - **Parar** (X vermelho): bloqueia; não grava valor fora da lista.
    - **Aviso** (triângulo amarelo com !): pergunta "Deseja continuar?" — **Sim grava** o valor errado.
    - **Informações** (i azul): só informa; OK grava.
  - Se o título for preenchido e a mensagem ficar em branco, o Excel usa o **texto padrão** no corpo; com qualquer texto (ele testa com "A"), mostra esse texto.
  - Ao reabrir a validação de um intervalo com regras diferentes, o Excel avisa "contém mais de um tipo de validação, deseja apagar as configurações atuais e continuar?" > Sim limpa tudo.
  - **Ignorar em branco** (vem marcado): com fonte maior que a lista (ex.: `=$K$4:$K$9` com só 3 preenchidas), desmarcado faz as linhas vazias aparecerem no menu.
  - **Menu suspenso na célula:** desmarcado, some a setinha; a regra continua valendo, mas a pessoa tem que "adivinhar" o valor.
- **Pegadinhas e erros que ele aponta:** "Aviso" e "Informações" **não impedem** dado errado, só avisam — use "Parar" quando o dado tem que ser padronizado. Pratique: "Excel só se pega na prática".
- **No Google Sheets:** **Opções avançadas** da regra: "Se os dados forem inválidos: **Mostrar um aviso** / **Rejeitar a entrada**" e "**Mostrar texto de ajuda**" (equivale à mensagem de entrada). Não há o estilo "Informações" separado (não citado no curso).

### #F080 e #F081 — Inserindo formatos de CPF e de celular no automático

As duas tags são a mesma aula (título com e sem acento; ~94% igual).

- **O que ensina:** Formato Personalizado de número para o número **digitado só com dígitos** aparecer com máscara de telefone e CPF (o valor continua número).
- **Passo a passo:**
  1. Selecione a coluna (`Ctrl + Shift + ↓`).
  2. **Página Inicial > grupo Número > caixa "Geral" > Mais Formatos de Número** (ou `Ctrl + 1`) > categoria **Personalizado**.
  3. No campo **Tipo**, digite o código > OK.
  4. O código criado fica salvo na lista do Personalizado (na próxima vez já aparece no fim da lista para reaproveitar/editar).
- **Códigos de formato** (ele monta ao vivo; os dígitos não são lidos em voz alta, então os códigos abaixo são a reconstrução do que aparece — transcrição incerta quanto a `0` ou `#`):

  Celular, primeira versão (sem espaço depois do DDD) e versão final (com espaço):

  ```
  (00)00000-0000
  (00) 00000-0000
  ```

  Resultado: 11 dígitos digitados juntos aparecem como `(DD) NNNNN-NNNN`.

  CPF — a primeira tentativa dele foi a sequência "óbvia" (três zeros, ponto, três zeros, ponto, três zeros, traço, dois zeros, **com os pontos sem aspas**) e **não funciona** no Excel em português. A versão correta coloca cada ponto **entre aspas duplas**:

  ```
  000"."000"."000-00
  ```

  Resultado: 11 dígitos aparecem como `NNN.NNN.NNN-NN`. Com `0` como marcador, CPF que começa com zero mostra o zero da frente (não citado no curso).
- **Pegadinhas e erros que ele aponta:**
  - Parênteses, hífen e espaço entram **sem aspas**; o **ponto não**: no Excel pt-BR o ponto é separador de milhar, então o Excel "interpreta como outra coisa" e acrescenta casas que você não quer. Ponto entre aspas = "trate como texto literal".
  - Os dados de exemplo eram aleatórios (CPF com 7 dígitos, DDD com 4) — a máscara não corrige quantidade de dígitos errada.
  - Na fala final ele diz "três, **barra**, dois números" — é **traço** (`-`).
- **No Google Sheets:** **Formatar > Número > Formato de número personalizado**; os mesmos códigos funcionam, e o ponto entre aspas também resolve com localidade Brasil (não citado no curso). Telefone fixo (10 dígitos) e celular (11) na mesma coluna pede formato condicional: `[<=9999999999](00) 0000-0000;(00) 00000-0000` (não citado no curso; vale no Excel também).

## Atalhos do módulo

| Atalho / caminho | O que faz |
| ---------------- | --------- |
| Página Inicial > Formatar como Tabela | Cria a Tabela (atalho de teclado varia por versão/idioma — não citado no curso) |
| Design (Design da Tabela) > Opções de Estilo | Cabeçalho, Totais, Tiras, Primeira/Última coluna, Filtro |
| Design > Nome da Tabela | Renomear a tabela |
| Design > Converter em Intervalo | Desfaz a Tabela (mantém o visual) |
| Dados > Validação de Dados | Lista suspensa, mensagem de entrada, alerta de erro |
| `Ctrl + 1` > Número > Personalizado | Formato de CPF/celular |
| `Ctrl + Alt + V` | Colar especial (escolher Valores) |
| `Ctrl + Shift + ↓` / `Ctrl + Shift + →` | Selecionar até o fim dos dados |
| `Ctrl + X` | Recortar (mover) |
| `Tab` | Entrar na função sugerida (ex.: `=SOMA` + `Tab`) |
| Alça azul no canto da tabela | Redimensionar a tabela arrastando |

## Ideias-chave do módulo

- Base de dados que vai crescer = **Formatar como Tabela** sempre; fórmulas, gráficos e dinâmicas acompanham sozinhos.
- Dê **nome** às tabelas (Design > Nome da Tabela): `=SOMA(Vendas[Valor])` se lê e não quebra quando a tabela cresce.
- Coluna que outra pessoa preenche ganha **validação com estilo Parar** e lista digitada na própria regra (ninguém mexe na fonte por engano).
- "Aviso" e "Informações" só alertam: dado errado entra.
- CPF/telefone: guarde só dígitos e mostre com formato personalizado; ponto no código vai entre aspas (`000"."000"."000-00`).
- Quer tirar a tabela? Converter em Intervalo + Limpar Formatos.
