---
tipo: nota
curso: mastering-obsidian
modulo: 3 Automação com templates, YAML, Dataview e Templater (vídeos 8, 12, 13, 14, 15, 17, 19, 21, 22)
atualizado: 2026-10-19
---

# Módulo 3: Automação com templates, YAML, Dataview e Templater

Fonte: transcrições traduzidas da playlist Mastering Obsidian. A legenda não mostra a tela: toda consulta e todo modelo abaixo foi reconstruído a partir da fala e da sintaxe pública do plugin. Conferir na documentação de cada plugin antes de usar. Os blocos de consulta estão marcados como `text` de propósito, para não rodarem dentro desta nota de referência; ao copiar para uma nota de uso, trocar o rótulo do bloco por `dataview` ou `tracker`. Scripts, modelos e repositórios linkados na descrição dos vídeos não foram abertos. Mapa de títulos em [[cerebros_referencias/Especialistas_Obsidian/notas_curso/00-mapa-das-aulas]].

Visão do módulo: a cadeia é modelo (para não esquecer campo), YAML (para o campo ser legível por máquina), Dataview (para consultar os campos e montar listas que se atualizam sozinhas) e Templater (para preencher sozinho data, pasta e título). Os vídeos 14, 15, 19, 21 e 22 são aplicações. A técnica consolidada está em [[cerebros_referencias/Especialistas_Obsidian/frameworks/03-templates-e-templater]] e [[cerebros_referencias/Especialistas_Obsidian/frameworks/04-dataview-consultas-prontas]].

### Vídeo 8: Templates e como eu uso

- O que ensina: "os modelos são a espinha dorsal do meu cofre; quase toda nota nasce de um modelo". Modelo economiza tempo e impede esquecer campos.
- Passo a passo (plugin núcleo Templates):
  1. Um modelo é só uma nota. Criar a nota, escrever o esqueleto.
  2. Trocar a data fixa por variáveis com chaves duplas: `{{date}}` e `{{time}}` (também existe `{{title}}`).
  3. Plugins núcleo > ligar Templates. Em Opções do plugin: "Local da pasta de modelos" = `templates`; formatos de data e hora (ele deixa o padrão).
  4. Aplicar: nova nota, Command + P > "Templates: inserir modelo" > escolher.
  5. Se mover a pasta de modelos, atualizar o local nas opções.
- Modelo de artigo (quase literal):

```markdown
# Título
Data de publicação:
Data da nota: {{date}} {{time}}
Tags:
Relacionado: [[ ]]

## Qual foi o aspecto mais memorável e quais os pontos principais?
## Houve algo de que discordei, e por quê?
## Que pergunta eu faria ao autor?
## O que me interessa agora por causa deste artigo?
```

- Modelo de livro: data de publicação, data da nota, link para os destaques do Kindle, tópicos relacionados; perguntas: principais pontos (o mais conciso possível), do que discordei e por quê, o que aplico na minha vida.
- Diário: método manual (inserir modelo) e automático (Calendar com Periodic Notes, que aplica o modelo ao clicar no dia ou na semana). Em Periodic Notes informa-se o arquivo exato do modelo (não só a pasta) e a pasta de destino (`diario`, `diario semanal`).
- Diário diário dele: data, hora, título descritivo do dia ("o dia em que dormi mal", "o dia em que comprei equipamento") como gatilho de memória; um tópico só: "O que está na minha mente".
- Revisão semanal (todo domingo, 20 a 30 minutos): data, hora, tags, relacionado, título descritivo; seções: o que realizei (lista de tarefas e agenda), o que poderia ter feito melhor, o que me propus e se alcancei (copia da semana anterior), o que quero alcançar esta semana (vai para a próxima), pelo que sou grato.
- Modelo de vídeo do YouTube: título e checklist (adicionar à playlist, inserir vídeos relacionados, descrição), ideias de miniatura, roteiro em tópicos.
- Regra: "se é um tipo de nota que vou escrever mais de uma vez, faço um modelo". Ele também tem modelos de notas de vídeo de terceiros, programação e revisão anual (saúde, finanças, relacionamentos).
- Uso para o Marcos: a regra coincide com o CLAUDE.md ("se faço algo três vezes, vira skill"). Os modelos que já existem (`pessoas/_modelo.md`, `cursos/_modelo-curso.md`) seguem o padrão de cabeçalho `tipo` e `atualizado`; a revisão semanal combina com o esvaziamento semanal da `inbox.md`. Ver framework 03.
- Fonte: vídeo 8.

### Vídeo 12: YAML no Obsidian, pré-requisito do Dataview

- O que ensina: metadado é "dado sobre dado" (uma foto tem tamanho, data, local). O Dataview cria metadados automáticos (data de criação, tamanho, título, caminho), mas o poder está nos seus campos (nota de estrela, gênero, tags). YAML é o jeito amigável de escrevê-los.
- Regras:
  1. Ligar "Mostrar front matter" (configuração do editor, como dito na gravação).
  2. O bloco começa e termina com três traços `---` e precisa ser a primeira coisa da nota; qualquer letra antes invalida.
  3. Espaço obrigatório depois dos dois pontos.
  4. Vários valores: separados por vírgula entre colchetes, ou em lista com hífen e recuo.
  5. Tag sem espaço.
  6. O Obsidian reconhece nativamente só `tags`, `aliases`, `cssclasses` e `publish`; o resto (ex.: `tipo`) é campo seu, que o Dataview lê.
  7. O modo de leitura avisa quando o YAML é inválido.
- Exemplo (quase literal):

```yaml
---
tags: [evergreen-notes]
aliases: [nossa apresentacao yaml]
tipo: [youtube, gravacao]
---
```

  ou, em lista:

```yaml
---
tipo:
  - youtube
  - gravacao
---
```

- Alias no YAML faz a nota aparecer na busca rápida (Command + O) pelo apelido.
- Ele põe cabeçalho YAML em todos os modelos.
- Uso para o Marcos: o cabeçalho `tipo` e `atualizado` exigido pelo CLAUDE.md é exatamente isto; com ele, o Dataview já consegue listar fichas de pessoas, cursos e perfis. Ver framework 02 (regras) e 04 (consultas).
- Fonte: vídeo 12.

### Vídeo 13: Automatize o cofre com Dataview

- O que ensina: duas peças, anotar a nota com metadados (vídeo 12) e consultar com Dataview. Para quem vem do Notion, é "o elo perdido".
- Passo a passo:
  1. Plugins da comunidade > instalar e ligar Dataview.
  2. Abrir um bloco de código com a palavra `dataview`; tudo dentro é a consulta. Maiúsculas são opcionais.
  3. Três saídas: `LIST`, `TABLE` (com colunas) e `TASK` (caixas de seleção do cofre).
  4. A consulta é dinâmica: nota nova entra sozinha.
- Consultas mostradas (reconstruídas):

```text
LIST
```

```text
TABLE autor AS "Autor", genero AS "Gênero"
```

```text
TASK
```

```text
LIST FROM #moc
```

```text
LIST FROM "journal/weekly"
```

```text
LIST FROM [[MOC historia]]
```

  (links de entrada: notas que apontam para o MOC)

```text
LIST FROM outgoing([[MOC historia]])
```

```text
LIST FROM #evergreen AND #philosophy
```

```text
LIST FROM #evergreen OR #philosophy
```

```text
LIST FROM -#evergreen
```

```text
TABLE autor AS "Autor"
WHERE file.name = "Atomic Habits"
```

```text
LIST FROM #livros
WHERE file.name != "Atomic Habits"
```

```text
TABLE file.size AS "Tamanho"
FROM #weekly-reviews
WHERE file.size > 2000
SORT file.size DESC
```

  (semanas com nota grande costumam ser semanas marcantes; ele usa na revisão anual)

```text
LIST
WHERE contains(autor, "Gillian Flynn")
```

```text
LIST
WHERE length(file.tags) = 0
```

  (manutenção: notas sem nenhuma tag)

- Detalhes: `AS "Nome"` renomeia a coluna sem mudar o campo; campo ausente aparece como hífen; `SORT campo ASC` ou `DESC`.
- Página de autor: modelo "Novo autor" com a consulta `LIST WHERE contains(autor, "")` como espaço reservado; ao criar a página, preencher o nome. Todo livro novo do autor aparece sozinho.
- Livros favoritos com estrelas: estrelas são só símbolos copiados; com Templater, um modelo por nota de estrela e atalho (Command + 1 a 5) insere as estrelas. Plugin Natural Language Dates para datas ("@hoje"), com a opção de inserir data como link desligada.
- Uso para o Marcos: a consulta `WHERE contains(...)` é o padrão de "página de pessoa" ou "página de curso" que se atualiza sozinha; `length(file.tags) = 0` e campos ausentes viram checagem de cabeçalho. Consultas adaptadas ao cofre no framework 04.
- Fonte: vídeo 13.

### Vídeo 14: Como criar um banco de dados de filmes

- O que ensina: ilustração do guia de Stefan, criador do tema Minimal (no vídeo 27 citado como CEO do Obsidian), adaptado. Motivos: anotar filmes e ligar ao resto do cofre, filtrar como quiser, dados próprios e duradouros (não depender do IMDb).
- Requisitos e passos (como dito na gravação):
  1. Plugin núcleo Templates com pasta `templates`.
  2. Dataview.
  3. Plugin QuickAdd.
  4. Chave de API gratuita da OMDb, pedida por e-mail.
  5. Script `movies.js` do guia, salvo numa pasta `scripts` do cofre.
  6. Opcional: tema Minimal.
  7. Modelo "Novo modelo de filme" (campos do filme mais `status`).
  8. QuickAdd > Gerenciar macros > "Pesquisar filme" > Scripts do usuário > `movies` > engrenagem > colar a chave da OMDb. Depois, modelo com caminho do arquivo-modelo, formato do nome do arquivo = título, criar na pasta `filmes`.
  9. Escolha do tipo Macro "Adicionar filme" ligada à macro, com o raio aceso (aparece na paleta).
  10. Command + P > "Adicionar filme" > "Duna 2021": cria a nota com os dados.
- Consulta (reconstruída; a dele difere da do Stefan em três pontos: puxa da pasta e não da tag, tem a coluna gênero e filtra por status):

```text
TABLE ("![|100](" + poster + ")") AS "Capa", genero AS "Gênero", diretor AS "Diretor", nota AS "Nota"
FROM "filmes"
WHERE contains(status, "concluido")
SORT nota DESC
```

  Copiando a mesma consulta com `"para assistir"` nasce a lista de filmes a assistir. Campo novo no modelo (ex.: `recomendado_por`) vira coluna nova.
- Uso para o Marcos: o padrão "captura por QuickAdd + modelo + consulta por status" serve para qualquer fila (livros, cursos, ideias de conteúdo). A chave de API fica nas configurações do plugin, dentro de `.obsidian/` (ignorada pelo git): nunca colar chave numa nota. O script é código de terceiro: ler antes, não executar às cegas.
- Fonte: vídeo 14.

### Vídeo 15: Como montar uma biblioteca de livros

- O que ensina: mais simples que filmes; só Book Search e Dataview. O Book Search busca o livro e aplica um modelo no mesmo plugin.
- Passo a passo:
  1. Instalar Book Search; pasta de destino `livros`; formato do nome do arquivo = título.
  2. Command + P > Book Search > "Ego Is the Enemy": cria a nota com os metadados.
  3. Desligar o front matter padrão e colar o próprio (título, autor, categoria, páginas, capa, mais `nota`, `status`, `data_leitura` vazios).
  4. Em "texto para inserir no conteúdo", pôr as perguntas de resenha ("resuma o livro em três frases").
- Consulta de favoritos (reconstruída):

```text
TABLE autor AS "Autor", ("![|100](" + capa + ")") AS "Capa", categoria AS "Gênero", nota AS "Nota"
FROM "livros"
WHERE contains(status, "concluido")
```

  O `100` é a largura da capa. Copiando com `"para ler"` nasce a lista de leitura.
- Página de autor (modelo "Novo autor", plugin núcleo Templates): YAML com tag de autor e gênero principal, e a consulta:

```text
TABLE autor, data_leitura, nota
FROM "livros"
WHERE contains(autor, "Ryan Holiday")
```

- Uso para o Marcos: "status no YAML + duas consultas (concluído e a fazer)" é o modelo de biblioteca de cursos: recebido, em estudo, aplicado. Ver framework 04.
- Fonte: vídeo 15.

### Vídeo 17: Automatize o cofre com Templater

- O que ensina: Templater é a versão robusta do Templates; a diferença é automação (aplicar modelo conforme pasta, dia, atalho). Ele usa as funções internas; funções de usuário e o objeto moment ficam fora.
- Básico:
  1. Instalar e ligar Templater; apontar a pasta de modelos.
  2. Toda função fica entre `<%` e `%>`.
  3. A função só roda ao aplicar o modelo, ou com Command + P > "Templater: substituir modelos no arquivo ativo". Ele pôs atalho Option + R (Configurações > Atalhos > procurar "Replace").
- Sintaxe mostrada (reconstruída):

```text
<% tp.date.now("YYYY-MM-DD") %>
<% tp.date.now("dddd, D [de] MMMM [de] YYYY") %>
<% tp.date.tomorrow("YYYY-MM-DD") %>
<% tp.date.yesterday("YYYY-MM-DD") %>
<% tp.date.now("YYYY-MM-DD", "P-1M") %>     (mesmo dia, mês passado; P-2M, P+2M)
<% tp.date.now("YYYY-MM-DD", "P-1Y") %>     (mesmo dia, ano passado)
[[<% tp.date.now("YYYY-MM-DD", "P-1Y") %>]] (a data vira link)
<% tp.file.creation_date() %>
<% tp.file.last_modified_date() %>
<% tp.file.folder() %>
<% tp.web.daily_quote() %>
<% tp.web.random_picture() %>
<% tp.date.weekday("YYYY-MM-DD", 0) %>      (segunda desta semana; 1 terça; 7 segunda seguinte)
```

- Diferença para Natural Language Dates: a data do Templater é calculada quando o modelo é aplicado, sempre relativa àquele dia.
- Usos dele:
  1. Linha "Neste dia" na nota diária com link para a mesma data do ano passado. Ligar "Acionar Templater na criação de novo arquivo".
  2. "Migalhas" na nota diária: link para o dia anterior e o seguinte. Reconstruído:

```text
<< [[<% tp.date.now("YYYY-MM-DD", -1, tp.file.title, "YYYY-MM-DD") %>]] | [[<% tp.date.now("YYYY-MM-DD", 1, tp.file.title, "YYYY-MM-DD") %>]] >>
```

  3. Link para a segunda-feira da semana (planejamento semanal) com `tp.date.weekday`.
  4. Modelo por pasta: Configurações do Templater > "Folder templates" > pasta `cursos` usa `modelo de cursos`; pasta `artigos` usa `modelo de artigos`. Toda nota nova na pasta já nasce com o modelo certo.
  5. Atalho por modelo (Template hotkeys): estrelas de avaliação (Command + 5), pessoa (Option + P), reunião (Option + M), para notas que não ficam numa pasta fixa.
  6. Modelo padrão para nota solta (Command + N e em seguida Command + M): pede o título e preenche título, data de criação, última modificação, aliases e tags, e repete o título como cabeçalho. Reconstruído:

```text
<%* let titulo = await tp.system.prompt("Título da nota"); await tp.file.rename(titulo); -%>
---
title: <% titulo %>
created: <% tp.file.creation_date("YYYY-MM-DD") %>
modified: <% tp.file.last_modified_date("YYYY-MM-DD") %>
aliases: []
tags: []
---
# <% titulo %>
```

- Aviso dele: no repositório de exemplos do Templater há muita coisa boa, mas "não copie e cole às cegas o que não entende".
- Uso para o Marcos: modelo por pasta resolve o cabeçalho `tipo` e `atualizado` sem depender de memória: `pessoas/` usa o modelo de pessoa, `cursos/` o de curso, `notas/` o de nota. `tp.date.now("YYYY-MM-DD")` preenche `atualizado` com a data do dia. Ver framework 03.
- Fonte: vídeo 17.

### Vídeo 19: Bancos de dados do Notion no Obsidian

- O que ensina: plugin Database Folder (de Raphael), que usa o motor do Dataview e mostra uma pasta como tabela editável estilo Notion.
- Passo a passo:
  1. Instalar Database Folder e Dataview.
  2. Botão direito numa pasta > "Nova pasta de banco de dados".
  3. Sinal de mais > "selecionar coluna existente": as colunas vêm dos campos YAML das notas (nota, autor, páginas).
  4. Coluna nova (ex.: "recomendado por") escrita na tabela grava o campo no YAML da nota.
  5. Filtros combináveis (páginas > 300 e autor = Stephen King), tipos de propriedade (seleção: sim, não, talvez), barra de busca.
  6. A origem pode ser a pasta atual ou uma tag (vários bancos dentro de uma pasta só).
- Vantagem sobre tabela Dataview: edita direto na tabela.
- Uso para o Marcos: como dito na gravação. O plugin é de terceiro e intrusivo; o Obsidian atual tem recurso nativo de bases (Bases, desde 2025) que cobre o mesmo uso: conferir antes de instalar qualquer um. Edição em tabela de `pessoas/` só depois de as fichas terem campos YAML.
- Fonte: vídeo 19.

### Vídeo 21: Montando um painel útil

- O que ensina: painel na página inicial com o CSS Dashboard++ (de TfTHacker). Não precisa saber CSS, só um editor de texto. Tradução muito embaralhada; lido pelo sentido.
- Passo a passo (como dito na gravação):
  1. Configurações > Aparência > Trechos CSS > ícone de pasta: abre `.obsidian/snippets` (no Mac, Command + Shift + ponto mostra pastas ocultas).
  2. Copiar o `dashboard.css` do repositório para um arquivo novo no editor (VS Code, TextEdit, Bloco de notas) e salvar na pasta de snippets. Ligar o trecho em Aparência.
  3. Criar a nota `home` com YAML de classe CSS:

```yaml
---
cssclasses: dashboard
---
```

  4. "Comprimento de linha legível" ligado estreita o painel; em vez de desligar para todas as páginas, usar o segundo trecho do mesmo autor (`dashboard-readable-length.css`, nome aproximado).
  5. O painel é feito de cabeçalhos com listas e sublistas, que viram colunas.
  6. Consultas prontas do autor (DataviewJS): arquivos recentes (limite ajustável, de 4 para 10), recentes de uma pasta (`filmes`), últimas notas de uma tag (revisão semanal), favoritos por tag, contagens de páginas por pasta. Exigem ligar "JavaScript queries" e "inline queries" do Dataview.
  7. Banner: plugin Banners; imagem do Unsplash (sem direitos autorais); Command + P > "Banners: adicionar banner com imagem local"; altura do banner nas opções (ele usa 500).
  8. Plugin Homepage: abre `home` ao iniciar, em modo leitura; atalho Command + H.
- Uso para o Marcos: `Home.md` pode virar o painel sem trocar de arquivo; DataviewJS executa código, então só usar trecho lido e entendido. Ver framework 01.
- Fonte: vídeo 21.

### Vídeo 22: Montando um rastreador de hábitos útil

- O que ensina: plugin Tracker substituindo app pago; mesmo princípio do Dataview: anotar (YAML na nota diária) e consultar (bloco `tracker`). Consulta em três partes: coleta, alvo e saída.
- Hábito sim ou não (meditação): campo `meditacao: 1` (fez) ou `0` no modelo da nota diária. Consulta (reconstruída; o emoji da anotação foi trocado por um símbolo):

```text
searchType: frontmatter
searchTarget: meditacao
folder: diario/diario
datasetName: Meditação
fixedScale: 1.3
month:
    startWeekOn: 'Mon'
    color: steelblue
    mode: annotation
    annotation: 'M'
```

  Segunda consulta com resumo (ele diz que deveria ser obrigatória):

```text
searchType: frontmatter
searchTarget: meditacao
folder: diario/diario
summary:
    template: "Dias registrados: {{numDays()}}\nMaior sequência: {{maxStreak()}}\nSequência atual: {{currentStreak()}}"
```

- Peso (gráfico de linha, com datas):

```text
searchType: frontmatter
searchTarget: peso
folder: diario/diario
startDate: 2022-01-01
endDate: 2022-12-31
line:
    title: Registro de peso
    xAxisLabel: Tempo
    yAxisLabel: Peso
    yAxisUnit: kg
    lineColor: yellow
```

  Resumo com mínimo, máximo, média e mediana (`{{min()}}`, `{{max()}}`, `{{average()}}`, `{{median()}}`); a média é o número que importa no peso.
- Pomodoros: igual ao peso, `searchTarget: pomodoros`; `bar` em vez de `line` dá barras.
- Palavras escritas (automático, sem campo):

```text
searchType: fileMeta
searchTarget: numWords
folder: diario/diario
line:
    title: Palavras
    lineColor: red
```

- Humor (1 a 5) e dois valores no mesmo gráfico:

```text
searchType: frontmatter
searchTarget: pomodoros, humor
folder: diario/diario
line:
    title: Pomodoros e humor
    lineColor: yellow, red
    yAxisLocation: left, right
    showLegend: true
```

- Hábito: ele mira 66 dias seguidos (média citada de "Hábitos Atômicos") e depois para de rastrear. Rastreadores podem ir para o painel com `fixedScale` menor (0,5 a 0,7). Patrocínio do vídeo (Shortform) ignorado.
- Uso para o Marcos: o mesmo padrão rastreia rotina de trabalho no diário (blocos de foco, follow-ups feitos) sem dado de lead. Contagem de clientes ou vendas não entra: isso mora no CRM.
- Fonte: vídeo 22.
