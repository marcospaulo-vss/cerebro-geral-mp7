---
tipo: nota
curso: mastering-obsidian
modulo: 4 Fluxos de uso: diário, conteúdo, aprendizado, captura e IA (vídeos 16, 20, 23, 24, 26, 28, 30, 31)
atualizado: 2026-10-19
---

# Módulo 4: Fluxos de uso: diário, conteúdo, aprendizado, captura e IA

Fonte: transcrições traduzidas da playlist Mastering Obsidian. Consultas e modelos reconstruídos a partir da fala; blocos marcados como `text` para não rodarem aqui. Partes de patrocínio (Brilliant, Shortform, Rize) ignoradas. Preços de serviços e de API são "como dito na gravação" (2022 e 2023) e mudaram. Nenhuma conta, link ou chave foi usada. Mapa de títulos em [[cerebros_referencias/Especialistas_Obsidian/notas_curso/00-mapa-das-aulas]].

Visão do módulo: os fluxos completos que juntam as peças dos módulos anteriores. Diário e revisão (16, 26), consumo e captura (20, 30), transformação em conhecimento próprio (23, 31), produção de conteúdo (24) e IA sobre as notas (28). A técnica consolidada está em [[cerebros_referencias/Especialistas_Obsidian/frameworks/05-fluxo-de-captura-e-processamento]] e, para IA, em [[cerebros_referencias/Especialistas_Obsidian/frameworks/06-backup-plugins-e-ia]].

### Vídeo 16: Diário: como acompanho minha qualidade de vida

- O que ensina: o problema do diário é não ter visão do ano. Solução: revisão semanal com YAML e uma tabela Dataview, "semanas em cores", que mostra num relance as semanas boas e ruins.
- Requisitos: Templates (pasta `templates`), Dataview, Calendar e Periodic Notes.
- Ritmo dele: semanal "com disciplina religiosa"; diário só quando sente vontade ou algo marcante acontece.
- Modelo de nota semanal (YAML, reconstruído; ele usa um emoji de quadrado colorido no campo de satisfação, aqui trocado por palavra):

```yaml
---
local: casa
tags: [revisoes-semanais]
aliases: [aquela em que meu amigo ficou noivo]
satisfacao: verde
motivo: uma frase explicando a cor
data: 2022-06-30
---
```

- Alias no estilo dos episódios de Friends ("aquela em que..."): na busca rápida, digitar "aquela" lista só as revisões semanais.
- Cores de satisfação: verde, amarelo, laranja, vermelho. O campo `motivo` (ele chama de "y") explica em uma frase por que a semana levou aquela cor, para o eu do futuro.
- Calendar: mostrar número da semana, semana começando na segunda, palavras por ponto (400). Periodic Notes: modelo semanal e pasta `diario/semanal`. Datas com Natural Language Dates ("@hoje").
- Consulta "semanas em cores" (reconstruída):

```text
TABLE aliases AS "Semana", satisfacao AS "Satisfação", motivo AS "Por quê"
FROM "diario/semanal"
SORT file.name ASC
```

  Ideal uma página por ano (52 linhas). Ele tem também "anos em cores" para a revisão anual, sem nota de bom ou ruim. Texto cortado na tabela: no tema Minimal, Minimal Theme Settings > desligar o corte de colunas do Dataview. Plugin Sortable ordena clicando no cabeçalho (ele prefere `SORT`).
- Uso para o Marcos: uma revisão semanal com `satisfacao` e `motivo` vira o termômetro pessoal do ano; o mesmo desenho, com campos de trabalho (foco da semana, o que travou), serve à rotina do Comercial sem dado de lead. Ver framework 05.
- Fonte: vídeo 16.

### Vídeo 20: Como ouço e anoto podcasts dentro do Obsidian

- O que ensina: plugin PodNotes (de Christian, autor do QuickAdd): player de podcast na barra lateral, usando o diretório do iTunes.
- Passo a passo:
  1. Instalar e ligar PodNotes; adicionar podcasts pelo nome nas opções.
  2. "Episódios recentes" junta todos em ordem de lançamento. Playlists padrão "Fila" e "Favoritos"; criar outras (ícone e nome, ex.: "PKM") e adicionar episódios pelo botão direito.
  3. Velocidade padrão e salto (15 segundos) configuráveis.
  4. Caminho da nota: pasta `podcasts/` com nome `{{podcast}} - {{title}}`.
  5. Modelo da nota com YAML (quase literal):

```text
---
podcast: {{podcast}}
title: {{title}}
date: {{date}}
aliases: []
---
```

  6. Formato do carimbo de tempo: `{{linktime}}` (link que leva ao ponto exato do episódio) em vez de `{{time}}` (só a hora).
  7. Command + P > PodNotes > "Criar nota do podcast"; "Capturar carimbo de tempo" com atalho Command + T.
- Uso para o Marcos: o desenho (nota por episódio, carimbo de tempo clicável, consulta por pasta) serve a qualquer áudio de estudo. Para aulas de curso, o cofre já tem transcrição; o PodNotes não traz ganho.
- Fonte: vídeo 20.

### Vídeo 23: Aprendendo coisas novas com produtividade

- O que ensina: só estudar o que vai aplicar logo. Método dele "ALP": Aquisição (curso, vídeo, livro, professor), Aprendizado (lembrar, com repetição espaçada) e Prática (projetos pequenos, depois maiores). Exemplo: aprender Python fazendo um projeto bem simples, anotar cada conceito novo, transformá-lo em cartão, repetir com o projeto seguinte.
- Repetição espaçada: cartão de memória; o software pergunta se foi fácil, bom ou difícil e espaça a próxima revisão (difícil volta amanhã; fácil duas vezes, semanas depois). Ele usou Anki por 10 anos e passou ao plugin Spaced Repetition (de Stephen).
- Passo a passo:
  1. Instalar Spaced Repetition. Configurar as tags de baralho (padrão `#flashcards`; ele usa a tag do tema, ex.: `#linux`).
  2. Trocar o separador de cartão em linha de `::` para `;;` (preferência dele).
  3. Cartões (quase literal; ele põe "o que faz" na frente e o comando atrás):

```text
Pesquisar linhas por uma entrada específica;;grep
Mostrar as interfaces de rede;;ifconfig
```

  4. Revisar pelo ícone "Revisar flashcards" ou Command + P > "Revisar todos"; marcar difícil, bom ou fácil.
  5. Ligar "mostrar nome do arquivo em vez de 'editar depois'": ao errar, um clique leva à nota onde o cartão mora, com o contexto.
- Por isso ele espalha os cartões nas notas do tema (ex.: `Linux networking` com a tag `#linux`), e não numa nota única de cartões.
- Tipos: em linha, em linha invertido (gera os dois sentidos, evita decorar a pergunta pela forma), de várias linhas (separador `?`), várias linhas invertido, e lacuna (cloze, para contexto, como idiomas). Revisão de nota inteira com a tag `#review`. Ajustes do algoritmo só depois de ler a implementação.
- Ele evita baralho de terceiros: só cartão do que ele mesmo precisou num projeto.
- Uso para o Marcos: para estudo de curso (Claude Code, holding, tráfego), cartões no fim da nota de estudo de `cursos/`, com a pergunta "o que faz" e a resposta "como faz". Ver framework 05.
- Fonte: vídeo 23.

### Vídeo 24: Obsidian para criadores de conteúdo (plugin Projects)

- O que ensina: plugin Projects (de Marcus Olsson) mostra a mesma pasta como tabela, calendário, quadro e galeria; integra com Database Folder.
- Passo a passo (como dito na gravação):
  1. Instalar Projects; atalho Command + Shift + P para "mostrar projetos".
  2. Pasta própria (ex.: `Do Sergio/Videos`); botão direito > "Criar projeto e pasta". Deixar Dataview desligado no projeto (senão as visões ficam só leitura). Modelo padrão: "Novo modelo de vídeo".
  3. O modelo de vídeo já nasce com `status: backlog`, `publicado: false`, `prioridade: 4` (prioridade 1 a 4, como no Todoist).
  4. Tabela: editar campos direto (prazo, tema, patrocinador) e o YAML da nota muda junto. A ordem das colunas segue a ordem do YAML.
  5. Calendário: lê a data do YAML; marcar "publicado" direto; duplo clique num dia cria vídeo novo com prazo.
  6. Quadro: colunas por `status` (as dele: espera, próximo, roteiro, edição, enviado, publicado).
  7. Galeria: campo de imagem com a miniatura.
  8. Visão Database Folder: filtros e tipo "seleção" (tema, música de fundo); "Excluir notas" no projeto para tirar o arquivo de configuração do banco.
- Recurso nativo citado: abas empilhadas (Stack tabs).
- Uso para o Marcos: o desenho de esteira (status, prioridade, prazo, publicado) é o de `conteudo/`. O plugin Projects foi descontinuado depois do vídeo e o Obsidian ganhou Bases nativo (2025): conferir antes de escolher; o mesmo YAML serve a qualquer um. Ver framework 05.
- Fonte: vídeo 24.

### Vídeo 26: Planejando o ano com o Obsidian

- O que ensina: três mudanças que fizeram ele cumprir as metas:
  1. Hábito por média, não por sequência (meta de média de 10 mil passos por dia, aceitando dias de 4 mil e de 13 mil). Sequência quebrada desanima; trajetória longa sustenta.
  2. Meta sobre o que você controla (frequência de publicação, qualidade, miniaturas), não sobre o que não controla (inscritos, visualizações, promoção).
  3. Revisar as resoluções do ano todo mês: cada nota mensal tem a seção de metas do ano.
- Modelo de revisão anual (Periodic Notes com notas anuais em `diario/anual`; Command + P > "Periodic Notes: abrir nota anual"). Duas partes: Reflexão (livre) e Resolução (curta, vai para as notas mensais).
  - O que aconteceu que vale lembrar: links pré-feitos para os doze meses (dá para gerar com Templater) e escolha manual do que importa no ano.
  - Favoritos do ano (conteúdo, hardware, software), vindos da lista mensal de favoritos.
  - O que aprendi (pasta `Cursos`).
  - Hábitos: os que me incomodam (anotados ao longo do ano), como fui nos atuais (consultas do Tracker com `startDate` e `endDate` do ano e resumo), novos hábitos.
  - Relacionamentos: ele usa o Monica CRM, auto-hospedado, para lembrar de quem não fala há tempo.
  - Trabalho: carreira, relações, sucessos e fracassos.
  - Resoluções: no máximo três grandes por ano; "prometer menos e entregar mais".
- Uso para o Marcos: revisão anual com links para as revisões mensais e semanais; metas do Comercial escritas sobre o que ele controla (cadência de follow-up, propostas enviadas), não sobre o resultado do mês. Ver framework 05.
- Fonte: vídeo 26.

### Vídeo 28: Como uso IA com o meu cofre

- O que ensina: o ChatGPT não usa o seu conhecimento; o plugin Text Generator (de Noureddine) usa a API da OpenAI dentro do Obsidian e pode usar as notas ligadas como contexto.
- Configuração (como dito na gravação, março de 2023):
  1. Instalar Text Generator; criar a chave secreta na OpenAI e colar nas opções do plugin. A API é paga por token (1.000 tokens, cerca de 750 palavras); havia US$ 18 de crédito inicial; o GPT-3.5 Turbo custava 10% do modelo anterior.
  2. Modelo: GPT-3.5 Turbo. Mostrar erros no editor: ligado. Máximo de tokens: por atalho. Temperatura 0,7 (aleatoriedade, de 0 a 2). Penalidade de frequência 0,5. Status na barra: ligado.
  3. Contexto considerado: o texto selecionado; ou só a linha do cursor (se não estiver vazia); ou tudo antes do cursor (se a linha estiver vazia).
  4. Gerar texto: Command + P > "Gerar texto" (atalho Command + J). Versão "usar metadados" usa os campos YAML (título, palavras-chave) como pedido.
  5. Modelos de prompt: Command + P > "Gerenciador de pacotes" > instalar o pacote padrão; cria a pasta `textgenerator` com os prompts em notas editáveis. Comando "Gerar e inserir modelo" com atalho Option + T.
  6. "Incluir filhos no contexto dos modelos": o modelo de brainstorming usa também as notas linkadas na nota atual.
- Modelos que ele mais usa: simplificar, resumir (resumo no topo dos artigos do Readwise), reescrever (versões formal, séria, dramática), brainstorm com notas filhas, títulos de blog. Não usa "escrever parágrafo" porque quer o cofre escrito por ele.
- Plano dele: treinar um modelo só com o cofre, sem mandar dados para a OpenAI (citado no vídeo 29 como projeto em curso).
- Uso para o Marcos: o equivalente aqui é o Claude Code lendo o repositório, já guiado pelo CLAUDE.md, sem chave de API dentro do Obsidian. As lições que valem: dar contexto por link ("notas filhas"), guardar prompts como notas editáveis e manter o texto do cérebro escrito por ele. Detalhe e cuidados no framework 06.
- Fonte: vídeo 28.

### Vídeo 30: Como capturo e processo com Readwise e Obsidian

- O que ensina: Readwise é a ponte entre os destaques (web, Kindle, Reader) e o Obsidian; Readwise Reader é a caixa de entrada de leitura (newsletters, RSS, fios do Twitter, artigos, vídeos do YouTube com transcrição). Destaque e anotação no Reader vão para o Obsidian.
- Configuração (como dito na gravação):
  1. Plugin oficial Readwise no Obsidian; ressincronizar a cada hora; conectar a conta.
  2. Em readwise.io > Exportar > Obsidian: pasta `Readwise` com subpastas por tipo (livros, artigos, tweets).
  3. Formatação personalizada: no YAML, tags `readwise-inbox` e `readwise`, mais data de criação e de modificação; bloco de destaques reformatado (configuração de terceira, Eleanor).
  4. Reader: e-mail próprio do Readwise para newsletters; fios do Twitter só no Reader (não exportados), tweet único exportado; extensão de navegador para vídeos; Kindle ligado ao Readwise.
- Processamento ("sem esta etapa você só arquiva"):
  1. Toda importação nasce com a tag `readwise-inbox`.
  2. Nota "Caixa de entrada Readwise" com a consulta (reconstruída):

```text
LIST FROM #readwise-inbox
```

  3. Para cada item: ou vira nota própria (reflexão), ou complementa o que já existe; em ambos os casos, ligar ao cofre e tirar a tag.
  4. Achar de novo pelo grafo local (profundidade, vizinhos): abrir qualquer nota vizinha leva a destaques de anos atrás.
- Uso para o Marcos: o desenho "tudo entra com uma tag de caixa de entrada e uma página Dataview lista o que falta processar" vale para `inbox.md`, transcrições novas e material de curso. Readwise é pago e liga contas: opcional. Ver framework 05.
- Fonte: vídeo 30.

### Vídeo 31: Meu fluxo Zettelkasten completo em 10 minutos

- O que ensina: anotações inteligentes (Zettelkasten, dos anos 1950, com ferramenta moderna). Três tipos de nota:
  1. Passageiras (fleeting): captura rápida, para apagar; ele trata como lista de tarefas.
  2. De referência: só citações e destaques de outra pessoa (pasta `Readwise`). Alternativa gratuita: Zotero.
  3. De literatura: com as suas palavras, o que você tirou da fonte. Tags `#literatura` e `#midia`. Cabeçalhos fixos "Resumo" e "Principais conclusões", e a lista de capítulos (vários ficam vazios de propósito). Cada ponto liga ao destaque exato (`[[nota de referência#^bloco]]`). Abrir a referência de um lado e a de literatura do outro. Manter curta: "dizer o máximo com o mínimo".
  4. Permanentes: conceitos independentes do contexto original. Exemplo: o "mito da multitarefa" (custo de troca) aparece em três livros ("Deep Work", "Hábitos Atômicos", "Flow"); ele cria o link vazio enquanto lê e só escreve a permanente quando vários links apontam para ela; "metade já está escrita".
- Regras da nota permanente: atômica (uma ideia, cabe na tela sem rolar); compreensível para quem não leu as fontes; pelo menos um link.
- Etapa final opcional: juntar permanentes num trabalho publicado (artigo, livro). Ganhos mesmo sem publicar: ideias que se acumulam, pensar e falar melhor.
- Uso para o Marcos: o caminho "transcrição de curso (referência), nota de estudo (literatura), framework (permanente)" é exatamente o padrão destes cérebros de referência; as permanentes que servem à Participa viram notas próprias em `notas/` ou `conteudo/`. Ver framework 05.
- Fonte: vídeo 31.
