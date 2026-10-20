---
tipo: framework
curso: mastering-obsidian
tema: estrutura do vault e MOCs
atualizado: 2026-10-19
---

# Estrutura do vault e MOCs

Como organizar um cofre do Obsidian sem árvore de pastas profunda: um cofre só, poucas pastas por tipo de material, MOCs (notas-índice) por tema, uma página inicial que funciona como MOC macro, favoritos para o que está ativo e canvas para pensar antes de ligar. Links, tags e YAML ficam em [[cerebros_referencias/Especialistas_Obsidian/frameworks/02-links-tags-e-yaml]]; modelos em [[cerebros_referencias/Especialistas_Obsidian/frameworks/03-templates-e-templater]]; consultas em [[cerebros_referencias/Especialistas_Obsidian/frameworks/04-dataview-consultas-prontas]].

## Princípio

- "Quando você escreve uma nota, não decide onde colocá-la; decide como quer encontrá-la" (vídeo 1).
- Pasta mostra só pai e filho; link alcança qualquer nota. "Primeiro crie, organize depois" (vídeo 5).
- O MOC nasce de baixo para cima: quando o grafo ou uma tag mostra muitas notas sobre o mesmo tema, ele "se justifica" (vídeos 5 e 7).
- Um cofre só, até haver necessidade real de separar (vídeo 10).

## Como este cérebro já está montado

| Peça do método | Onde está neste cofre |
|---|---|
| Página inicial (MOC macro) | [[Home]] |
| Captura rápida (nota passageira) | [[inbox]] |
| MOC de área | os `CONTEXT.md` de cada pasta (ex.: [[cursos/CONTEXT]]) |
| Pasta por tipo de material, com modelo | `pessoas/` ([[pessoas/_modelo]]), `cursos/` ([[cursos/_modelo-curso]]) |
| Cofre separado | `empresa/`, repositório à parte, com dono e regras próprias |
| Mapa dos cérebros de referência | [[cerebros_referencias/mapa-por-area]] |

O desenho do CLAUDE.md já segue o método: uma pasta por frente, uma porta de leitura por pasta e o resto por link. O que falta são as peças abaixo.

## Passo a passo

### 1. Página inicial com ativos e inativos (vídeo 5)

1. Topo: uma linha "o que quero alcançar hoje" (opcional) e o link para a [[inbox]].
2. Três blocos, adaptados: Trabalho (Comercial, Mensageria, Participa), Estudo (cursos e cérebros de referência), Pessoal.
3. Em cada bloco, duas listas: MOCs ativos e MOCs inativos. Tema parado há meses desce para inativo; nada é apagado.
4. Se quiser painel em colunas, o caminho do vídeo 21 (CSS Dashboard++, Homepage, Banners) está na nota do módulo 3; é opcional e envolve trecho CSS de terceiro.

Modelo de bloco da Home:

```text
## Trabalho
### Ativos
- [[arquivo/comercial/CONTEXT|Comercial]]
- [[mensageria/CONTEXT|Mensageria]]
### Inativos
- (tema parado desce para cá)
```

### 2. MOC de tema (vídeos 5 e 7)

1. Enquanto o tema tem poucas notas, marcar com tag de pré-MOC (`#premoc/holding`); ver o framework 02.
2. Quando o grupo cresce, criar o MOC: uma nota com link de volta para a Home, uma linha do que é o tema, e listas de links agrupadas por subtema.
3. Ligar o MOC na Home, em "ativos".
4. Tirar a tag de pré-MOC das notas que entraram no MOC.

Modelo de MOC:

```text
---
tipo: moc
atualizado: AAAA-MM-DD
---
# Tema
Voltar: [[Home]]

Em uma frase: o que este tema reúne.

## Subtema A
- [[nota 1]]: o que tem nela, em meia linha
## Subtema B
- [[nota 2]]
## Perguntas em aberto
- ...
```

Regra prática deste cérebro (sugestão, não está nos vídeos): se um tema já pede um `CONTEXT.md` (é uma frente com regras próprias), ele é pasta; se só agrupa notas, é MOC.

### 3. Pasta de anexos (vídeo 4)

Configurações > Arquivos e links > "Local padrão para novos anexos" > "Na pasta especificada abaixo". Uma pasta só para imagem, PDF e áudio colados. Configuração do app: fica em `.obsidian/`, que não vai para o git.

### 4. Achar sem pasta (vídeos 5, 12 e 16)

- Busca rápida (Command + O) acha por nome e por alias. Alias com prefixo (estilo "aquela em que...") filtra um tipo de nota.
- Prefixo no título por tipo de fonte (`:` artigo, `$` tweet) é técnica do vídeo 5; aqui o campo `tipo` do YAML faz o mesmo trabalho com consulta, sem sujar o nome do arquivo (o CLAUDE.md pede nome minúsculo e sem acento).

### 5. Favoritos para o que está ativo (vídeo 29)

1. Plugins núcleo > Favoritos (Bookmarks).
2. Um grupo de favoritos por projeto ativo (um curso em estudo, uma proposta, uma campanha), com as notas, o canvas e a busca do projeto.
3. Um grupo permanente "Visões do grafo" com os filtros salvos (passo 6).
4. Projeto terminado: criar uma nota que liga as partes, apagar o grupo de favoritos.

### 6. Grafo útil (vídeo 9)

Filtros salvos como favoritos (sintaxe quase literal):

```text
-path:transcricoes_youtube -path:transcricoes_web -path:historico_sessoes
```

```text
-path:cerebros_referencias -path:cursos
```

- Grupos de cor por área: `path:comercial`, `path:cursos`, `path:cerebros_referencias`, `tag:#moc`.
- Grafo local fixo na lateral, com profundidade 1 ou 2 e "vizinhos" ligados, no lugar do explorador de arquivos.
- Uma vez por mês: ligar "órfãs" e procurar ligações (rotina no framework 05).

### 7. Canvas antes de ligar (vídeo 27)

Para estruturar um assunto novo (roteiro, processo, proposta): cartões soltos no canvas, conexões e grupos; o que firmar vira nota (botão direito > Converter em arquivo) e ganha link. Ligação feita só no canvas não existe no cofre.

## Quando usar

- Ao abrir uma frente nova: decidir se é pasta com `CONTEXT.md` ou MOC.
- Ao perceber que um tema aparece em muitas notas soltas.
- Ao começar um projeto curto: grupo de favoritos, não pasta nova.

## Erros comuns

- Recriar a árvore de pastas do Evernote ou do Notion por hábito (vídeos 5 e 7).
- Criar MOC cedo demais, para tema com duas notas; vira índice vazio (vídeos 5 e 7).
- Vários cofres "para organizar" e depois voltar a um (vídeo 10).
- Gastar dias com tema e plugin de aparência (vídeos 1 e 6).
- Painel com código de terceiro colado sem ler (vídeos 17 e 21).
- Deixar o grafo com transcrições brutas: as notas próprias somem no meio (vídeo 9).

## Origem

Vídeos 1, 4, 5, 6, 7, 9, 10, 21, 27 e 29. Detalhe por vídeo em [[cerebros_referencias/Especialistas_Obsidian/notas_curso/01-fundamentos-e-configuracao]] e [[cerebros_referencias/Especialistas_Obsidian/notas_curso/02-organizacao-links-tags-mocs]].
