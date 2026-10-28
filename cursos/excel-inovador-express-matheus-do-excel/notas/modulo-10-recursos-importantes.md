---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "10 - Recursos importantes do Excel"
aulas: "#F053 a #F061"
atualizado: 2026-10-28
---
# Módulo 10 — Recursos importantes do Excel

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

Seis recursos de uso diário: ocultar e excluir linhas e colunas, congelar painéis, validação de dados (inteiro, decimal, lista, data, hora, comprimento de texto, personalizado), circular dados inválidos, texto para colunas e remover duplicadas.

> Aulas duplicadas no acervo: **#F054 = #F055** (Congelar painéis), **#F056 = #F057** (Validação de dados), **#F058 = #F059** (Circular dados inválidos). São a mesma aula em duas transcrições, que diferem só em pontuação e palavras soltas do Whisper. A #F057 esclareceu as datas do exemplo de validação.

## Aulas

### #F053 — Ocultar e reexibir linhas e colunas (2,7 min)

- **O que ensina:** ocultar, reexibir, e a diferença entre ocultar e excluir. Também os atalhos para excluir e inserir linhas e colunas.
- **Passo a passo:**
  1. **Ocultar:** clique no cabeçalho da coluna (letra) ou da linha (número), clique com o **botão direito > Ocultar**.
     - Várias vizinhas: arraste de B até C e depois botão direito > Ocultar.
     - Não vizinhas: selecione B:C, segure **Ctrl**, clique em F, e depois botão direito > Ocultar.
  2. Onde há coluna ou linha oculta aparece uma **linha dupla** entre os cabeçalhos. Segundo ele, a Microsoft colocou isso a partir do Excel 2013 para lembrar que há algo escondido.
  3. **Reexibir:** selecione as **duas colunas vizinhas** da oculta (para reexibir D, selecione C e E) e vá em **botão direito > Reexibir**.
  4. **Excluir:** selecione a coluna ou linha e aperte **Ctrl + −** (Ctrl + tecla menos). Ela some de verdade e as da direita "andam" para o lugar dela (a de Telefone ocupou o lugar da de CPF). Não fica linha dupla e não há o que reexibir. Só o **Ctrl + Z** traz de volta.
  5. **Inserir:** **Ctrl + +** insere uma coluna **à esquerda** da selecionada (a coluna D vai para E) ou uma linha **acima** da selecionada (acima da linha 6).
- **Fórmulas:** nenhuma.
- **Pegadinhas e erros que ele aponta:**
  - Ocultar ≠ excluir. Coluna excluída não aparece em "Reexibir".
  - Para reexibir, a seleção tem que pegar as duas vizinhas da oculta.
  - Atalhos diretos *(não citado no curso)*: Ctrl + 9 oculta linha, Ctrl + 0 oculta coluna, Ctrl + Shift + 9 reexibe linha. Em teclado sem teclado numérico, o "Ctrl + +" é Ctrl + Shift + =.
- **No Google Sheets:** botão direito no cabeçalho > **Ocultar coluna/linha**. Aparecem setinhas no lugar, e clicar nelas reexibe. Excluir/inserir pelo botão direito, ou pelos atalhos Ctrl + Alt + − e Ctrl + Alt + = (Windows). *(não citado no curso)*

### #F054 / #F055 — Congelar painéis (2,7 min)

- **O que ensina:** manter cabeçalhos e a primeira coluna visíveis ao rolar a planilha.
- **Passo a passo:** **Exibir > Congelar Painéis** tem três opções:
  1. **Congelar Painéis** (a clássica): congela tudo que está **acima e à esquerda da célula ativa**. Exemplo: com a célula em **B3**, ficam fixas as linhas 1–2 (título e cabeçalhos: Localização, Nome do funcionário, CPF…) e a coluna A (nomes). Rolando para baixo os títulos ficam, e rolando para a direita os nomes ficam.
  2. **Congelar Linha Superior:** só a linha 1 (no exemplo, a linha do título "Cadastro").
  3. **Congelar Primeira Coluna:** só a coluna A.
  - Para desfazer: **Exibir > Congelar Painéis > Descongelar Painéis**.
- **Fórmulas:** nenhuma.
- **Pegadinhas e erros que ele aponta:**
  - **Ctrl + Z não desfaz** o congelamento. Use "Descongelar Painéis".
  - As opções 2 e 3 **não se combinam**. Escolher uma substitui a outra. Para travar linha e coluna juntas, use a opção 1, posicionando a célula logo abaixo e à direita do que quer travar.
  - Na base dele o cabeçalho está na linha 2 (a linha 1 é o título). Por isso "Linha Superior" travaria só o título. Nesse caso use a opção 1 com a célula em A3 ou B3. *(dedução da aula)*
- **No Google Sheets:** **Ver > Congelar > 1 linha / 2 linhas / Até a linha atual** e, separado, **1 coluna / Até a coluna atual**. Aqui linhas e colunas **se combinam** livremente. Também dá para arrastar a barra cinza grossa no canto superior esquerdo. *(não citado no curso)*

### #F056 / #F057 — Validação de dados (7,7 min)

- **O que ensina:** limitar o que pode ser digitado numa célula, por exemplo numa planilha enviada a um cliente para manter o padrão dos estados. Ele chama de "uma das aulas mais importantes".
- **Passo a passo geral:** **selecione primeiro o intervalo**, depois vá em **Dados > Validação de Dados** (setinha > Validação de Dados…). Na aba **Configurações**, o campo **Permitir** define o tipo e o campo **Dados** define a condição (está entre, não está entre, igual a, diferente de, maior do que, menor do que, maior ou igual a, menor ou igual a). O padrão é **Qualquer valor** (sem restrição).
  - Na tela do notebook o botão aparece menor ou só como ícone. Em monitor maior aparece com o nome inteiro.
- **Os 7 tipos mostrados:**

| Permitir | Exemplo da aula | Aceita | Bloqueia |
| -------- | --------------- | ------ | -------- |
| **Número inteiro** | entre 7 e 9 | 7, 8, 9 | 1, 7,1 |
| **Decimal** | entre 7 e 9 | 7; 7,5; 8,6; 8,9; 9 | fora da faixa |
| **Lista** | Fonte = 3 estados (Minas Gerais, Bahia, São Paulo) | escolha na setinha | qualquer outro texto |
| **Data** | entre 01/01/2020 e 13/02/2020 | 01/02/2020 | 30/12/2021 |
| **Hora** | entre 08:00 e 17:00 | 08:01 | 07:55 |
| **Comprimento do texto** | entre 5 e 10 caracteres | "futebol" (7) | "sim" (3), "adolescente" (11) |
| **Personalizado** | fórmula: o valor tem que ser igual a E39 (que contém 5) | 5 | qualquer outro valor |

- **Lista, passo a passo:**
  1. Numa aba auxiliar (ele criou uma chamada "Validação de Dados"), cole os itens permitidos (os 3 estados).
  2. Selecione as células de destino. Ele selecionou **a coluna B inteira** (Localização) da aba "Tabela".
  3. **Dados > Validação de Dados > Permitir: Lista > Fonte:** clique na setinha, vá à aba auxiliar, selecione os 3 estados, setinha de novo e **OK**.
  4. Cada célula ganha uma setinha de **escolha**: mais rápido que digitar e sem erro de acento ou grafia.
- **Fórmulas:**
  - Personalizado, como ele escreveu na aula (intervalo de 3 células F44:F46 tem que ser igual a E39):

    ```
    =F44:F46=E39
    ```

    Forma recomendada *(não citado no curso)*: a fórmula é escrita para a **primeira célula** da seleção, com a referência fixa travada por `$`.

    ```
    =F44=$E$39
    ```

  - Ele sugere que dá para usar "outras fórmulas, por exemplo um PROCV", para validar.
  - Exemplos úteis de Personalizado *(não citado no curso)*:

    ```
    =CONT.SE($A:$A;A2)=1          → impede valor repetido na coluna A (ex.: CPF)
    =E(NÚM.CARACT(C2)=11;ÉNÚM(C2*1))  → só 11 dígitos
    ```

  - Fonte de lista digitada direto, sem aba auxiliar *(não citado no curso)*: `Minas Gerais;Bahia;São Paulo` (no Excel pt-BR o separador é `;`).
- **Pegadinhas e erros que ele aponta:**
  - **Aplicar a validação não muda nada visualmente.** Ela só age na próxima digitação. O que já estava na célula fica, e para achar esses valores existe o Circular Dados Inválidos (aula seguinte).
  - Mensagem padrão de bloqueio: *"Este valor não corresponde às restrições de validação de dados definidas para esta célula."* Botões **Repetir** (corrigir) ou **Cancelar**.
  - **Decimal aceita inteiro**, mas **Número inteiro recusa decimal** (7,1).
  - Selecione o intervalo **antes** de abrir a validação.
  - Colar (Ctrl + V) por cima de uma célula validada **apaga a validação**. *(não citado no curso)*
  - Abas **Mensagem de entrada** e **Alerta de erro** permitem dar instrução ao usuário e trocar o bloqueio (Parar) por só um Aviso. *(não citado no curso)*
- **No Google Sheets:** **Dados > Validação de dados > Adicionar regra**. Critérios disponíveis: Menu suspenso, Menu suspenso (de um intervalo), Número entre, Data, Texto contém, É um e-mail/URL, Caixa de seleção, **A fórmula personalizada é**. **Não há "Comprimento do texto" nem "Hora" prontos.** Use fórmula personalizada, por exemplo `=E(NÚM.CARACT(A2)>=5;NÚM.CARACT(A2)<=10)`. Em "Avançado" escolha **Mostrar aviso** ou **Rejeitar a entrada**. *(não citado no curso)*

### #F058 / #F059 — Circular dados inválidos (3,7 min)

- **O que ensina:** marcar com um círculo vermelho os valores que já estavam na planilha antes da regra e não obedecem à validação.
- **Passo a passo:**
  1. Selecione o intervalo (Salário base: Ctrl + Shift + Seta para baixo).
  2. **Dados > setinha de Validação de Dados > Validação de Dados…** com **Permitir: Decimal**, condição de mínimo **R$ 5.000** ("maior do que, no mínimo 5.000"; não ficou claro se é *maior do que* ou *maior ou igual a*). OK. Nada acontece com os salários já existentes abaixo de 5.000.
  3. **Dados > setinha de Validação de Dados > Circular Dados Inválidos:** o Excel circula todos os valores abaixo de 5.000.
  4. **Dados > setinha de Validação de Dados > Limpar Círculos de Validação:** remove os círculos.
  5. **Estender a regra para baixo:** ele seleciona o intervalo validado **mais algumas células vazias** (Ctrl + Shift + Seta para baixo e depois Shift + Seta para baixo algumas vezes) e abre a Validação de Dados. O Excel pergunta *"A seleção contém algumas células sem Validação de Dados. Deseja estender a Validação de Dados a essas células?"* **Sim**, depois **OK**.
  6. Teste: digitar 6.000 é aceito e digitar 4.000 é bloqueado (só sai com Cancelar).
- **Fórmulas:** nenhuma.
- **Pegadinhas e erros que ele aponta:**
  - A validação **não age sobre dados antigos**. Eles só aparecem com "Circular Dados Inválidos".
  - Os círculos são só visuais e temporários: não imprimem e somem ao salvar e reabrir. *(não citado no curso)*
- **No Google Sheets:** não há "circular". Com a regra em **Mostrar aviso**, as células inválidas (inclusive as antigas) ganham automaticamente um **triângulo vermelho** no canto, com a explicação ao passar o mouse. *(não citado no curso)*

### #F060 — Texto para colunas (14,4 min)

- **O que ensina:** quebrar texto colado ou importado (ex.: arquivo .txt separado por `;`) em várias colunas, de duas formas: **Delimitado** ou **Largura fixa**.
- **Parte 1, abrir um .txt** (o assistente abre sozinho):
  1. **Arquivo > Abrir** (ou **Ctrl + A** no Excel pt-BR) e escolha o .txt. Abre o **Assistente de Importação de Texto**.
  2. **Etapa 1:** escolha **Delimitado** (automático, o recomendado) ou **Largura fixa** (manual). Embaixo há a prévia do arquivo. No exemplo: ID com hífen, campos separados por `;`, datas e salários.
  3. **Etapa 2, Delimitadores:** Tabulação / Ponto e vírgula / Vírgula / Espaço / **Outros:** [caractere]. A prévia mostra as quebras com linhas pretas. Testes da aula:
     - **Ponto e vírgula**: correto, separa ID, Nome, Sobrenome, Estado…
     - **Vírgula**: errado, separa os centavos do salário.
     - **Espaço**: errado, quebra os títulos.
     - **Outros = `a`**: quebra em toda letra "a".
     - **Outros = `/`**: separa dia, mês e ano das datas.
     - **Outros = `-`**: separa as letras do número no ID.
     - Botões **Voltar** e **Avançar** navegam entre as etapas.
  4. **Etapa 3, Formato dos dados da coluna:** clique na coluna da prévia (fica preta) e escolha **Geral / Texto / Data** (DMA, MDA, AMD… para datas de outros países) ou **Não importar coluna (ignorar)**. O cabeçalho da prévia mostra o formato escolhido.
  5. **Avançado…** define o separador decimal (vírgula) e o de milhar (ponto) do arquivo. **Redefinir** volta ao padrão.
  6. **Concluir.** Depois ajuste a largura arrastando a divisa entre as colunas.
- **Parte 2, largura fixa:** na etapa 2 você **clica na régua** da prévia para criar uma linha de quebra, **arrasta** para mover e **clica duas vezes** para apagar. Ele mostra que em arquivo com campos de tamanhos diferentes o resultado "vem todo errado". **Recomenda sempre Delimitado**, e largura fixa só quando o arquivo vem alinhado (ex.: ID com sempre 2 letras + hífen + número).
- **Parte 3, dados já na planilha** (ex.: tirar as 2 letras e o hífen do ID e ficar só com o número):
  1. Selecione a coluna (Ctrl + Shift + Seta para baixo).
  2. **Dados > Texto para Colunas**. Ele cita também o atalho de teclas "Alt, S, C" *(transcrição incerta; no Excel pt-BR as teclas de acesso variam por versão, então confira apertando Alt)*.
  3. Delimitado > Outros: `-`, ou largura fixa com a quebra depois do hífen.
  4. **Etapa 3:** selecione a coluna das letras e marque **Não importar coluna (ignorar)**. Assim só o número fica na coluna original e nada transborda.
  5. Se a prévia já está como você quer, pode clicar **Concluir** direto, sem Avançar.
- **Fórmulas:** nenhuma no curso. Equivalentes por fórmula *(não citado no curso)*:

  ```
  =TEXTODEPOIS(A2;"-")          → Excel 365: "SC-123" vira "123"
  =DIVIDIRTEXTO(A2;";")         → Excel 365: espalha pelas colunas
  =EXT.TEXTO(A2;LOCALIZAR("-";A2)+1;50)   → qualquer versão
  ```

- **Pegadinhas e erros que ele aponta:**
  - **"Já existem dados aqui. Deseja substituí-los?"**: o resultado vai para as colunas à direita e **sobrescreve** o que estiver lá. No exemplo apagou a coluna de Nomes. "A gente sai clicando OK sem ler." **Leia o aviso.** Evite com "Não importar coluna" ou mudando o campo **Destino** da etapa 3 para uma coluna vazia *(Destino: não citado no curso)*.
  - Se não souber como o arquivo foi separado, comece com Tabulação e vá testando os delimitadores olhando a prévia.
  - Coluna com zeros à esquerda (CPF, CEP, código): marque **Texto** na etapa 3, senão os zeros somem. *(não citado no curso)*
  - O Excel pode travar ao abrir o arquivo. Ele precisou fechar e abrir de novo, e diz que "é normal".
- **No Google Sheets:** **Dados > Dividir texto em colunas**. Aparece um seletor de separador (Detectar automaticamente, Vírgula, Ponto e vírgula, Ponto, Espaço, Personalizado). **Não existe largura fixa** nem escolha de formato por coluna, e ele também sobrescreve à direita. Importar .txt/.csv: **Arquivo > Importar > Upload > Tipo de separador**. Por fórmula: `=SPLIT(A2;"-")`, ou `=ÍNDICE(SPLIT(A2;"-");2)` para pegar só o número. *(não citado no curso)*

### #F061 — Remover duplicadas (5,8 min)

- **O que ensina:** apagar linhas repetidas de uma vez, e a diferença entre considerar a linha inteira ou só uma coluna.
- **Passo a passo:**
  1. Problema: o mesmo funcionário aparece várias vezes, com a linha **idêntica** (estado, CPF, telefone, status, data). Um caso aparece 4 vezes, um deles com dados diferentes, ou seja, outra pessoa de mesmo nome. O filtro não resolve, porque mostraria todas as cópias.
  2. Clique na base e vá em **Dados > Remover Duplicadas** (fica ao lado de Validação de Dados).
  3. Na caixa: **Meus dados contêm cabeçalhos** marcado, e a lista de colunas com **Selecionar Tudo / Desmarcar Tudo** ou marcando uma a uma.
  4. Com **todas as colunas marcadas > OK**, o Excel avisa quantos valores duplicados removeu (**8**, no exemplo) e quantos únicos ficaram. Fica uma ocorrência de cada. A homônima com dados diferentes **permanece**, porque não é duplicada na linha inteira.
  5. **Selecionando só uma coluna** (ex.: A, Nome) antes de clicar, o Excel pergunta:
     - **Expandir a seleção**: considera a tabela toda e remove a linha inteira. É o certo.
     - **Continuar com a seleção atual**: remove duplicadas **só daquela coluna** e as outras colunas ficam como estavam, o que **desalinha** nomes e dados. "Não tem muito sentido."
  6. Exemplo na coluna Status com "Continuar com a seleção atual": sobram só os 3 valores únicos (Em processo de contratação, Demitido, Trabalhando).
- **Fórmulas:** nenhuma no curso. Alternativas que não destroem a base *(não citado no curso)*:

  ```
  =ÚNICO(A3:H23)                → Excel 365: lista sem linhas repetidas
  =CONT.SE($C$3:C3;C3)>1        → coluna auxiliar: VERDADEIRO = repetição do CPF
  ```

- **Pegadinhas e erros que ele aponta:**
  - **Tire o Mesclar e Centralizar** do título acima do cabeçalho antes. Pode dar erro, e o Excel chegou a ler "Cadastro" (o título mesclado) como nome da coluna A.
  - "Continuar com a seleção atual" quebra a correspondência entre colunas. Use só quando a coluna for uma lista isolada.
  - Remover duplicadas **apaga de verdade** (só o Ctrl + Z volta). Faça numa cópia, ou primeiro destaque com Formatação Condicional > Realçar Regras > Valores Duplicados. *(não citado no curso)*
  - O Excel mantém a **primeira** ocorrência e apaga as de baixo. *(não citado no curso)*
- **No Google Sheets:** **Dados > Limpeza de dados > Remover cópias**, com "Os dados têm linha de cabeçalho" e a escolha das colunas a analisar. Por fórmula: `=UNIQUE(A3:H23)`. *(não citado no curso)*

## Atalhos do módulo

| Atalho / caminho | O que faz |
| ---------------- | --------- |
| Botão direito no cabeçalho > Ocultar / Reexibir | Oculta ou reexibe colunas e linhas (para reexibir, selecione as vizinhas) |
| Ctrl + clique no cabeçalho | Seleciona colunas ou linhas não vizinhas |
| **Ctrl + −** | Exclui a linha ou coluna selecionada |
| **Ctrl + +** | Insere coluna à esquerda ou linha acima |
| Ctrl + 9 / Ctrl + 0 | Oculta linha / coluna *(não citado no curso)* |
| Exibir > Congelar Painéis | Congelar / Linha Superior / Primeira Coluna / Descongelar |
| Dados > Validação de Dados | Validação, Circular Dados Inválidos, Limpar Círculos |
| Ctrl + A (pt-BR) | Abrir arquivo, usado para abrir o .txt |
| Dados > Texto para Colunas (teclas citadas: "Alt S C", incerto) | Assistente de conversão |
| Dados > Remover Duplicadas | Remove linhas repetidas |
| Ctrl + Shift + Seta para baixo | Seleciona a coluna de dados até o fim |

## Ideias-chave do módulo

- Ocultar não é excluir. A linha dupla avisa que há algo escondido. Ctrl + − apaga de verdade e só o Ctrl + Z volta.
- Para travar cabeçalho e primeira coluna juntos, clique na célula logo abaixo e à direita deles e use Congelar Painéis (a opção 1), porque as outras duas não se combinam.
- Validação de dados é o padrão para planilha que outra pessoa vai preencher. Use lista para campos de categoria. A validação só vale dali para frente, então rode Circular Dados Inválidos para auditar o que já existia.
- Texto para Colunas: prefira Delimitado, confira na prévia, use "Não importar coluna" para descartar partes e leia o aviso "Deseja substituir?" antes de clicar OK.
- Remover Duplicadas sempre com Expandir a seleção, com todas as colunas que definem "o mesmo registro" marcadas, sem célula mesclada e de preferência numa cópia.
