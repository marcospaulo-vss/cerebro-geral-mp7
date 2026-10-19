---
tipo: nota
curso: mastering-obsidian
modulo: 2 Organização, links, tags e MOCs (vídeos 5, 7, 9, 11, 27, 29)
atualizado: 2026-10-19
---

# Módulo 2: Organização, links, tags e MOCs

Fonte: transcrições traduzidas da playlist Mastering Obsidian. O vídeo 5 tem a tradução muito embaralhada e foi lido pelo sentido. Sintaxe reconstruída a partir da fala: conferir na documentação. Mapa de títulos em [[cerebros_referencias/Especialistas_Obsidian/notas_curso/00-mapa-das-aulas]].

Visão do módulo: como achar e ligar notas sem depender de pastas. MOC (nota-índice) no lugar de pasta, tag como categoria leve, grafo para revisar e retomar, sintaxe de link fino (cabeçalho, bloco, embed), Canvas para pensar antes de ligar e Favoritos para o que está ativo agora. A técnica consolidada está em [[cerebros_referencias/Especialistas_Obsidian/frameworks/01-estrutura-do-vault-e-mocs]] e [[cerebros_referencias/Especialistas_Obsidian/frameworks/02-links-tags-e-yaml]].

### Vídeo 5: Como uso Mapas de Conteúdo (MOCs)

- O que ensina: MOC (termo de Nick Milo) é uma nota que reúne links de um tema (programação, filosofia, canal do YouTube). A analogia: pasta só mostra pai e filho; família tem irmãos, primos e tios, e o link alcança qualquer nota, em qualquer lugar. "Menos organização, mais criação."
- Dois caminhos para nascer um MOC:
  1. De cima para baixo: você traz muitas notas de outro app sobre um tema e monta o MOC de uma vez.
  2. De baixo para cima (o melhor): escrever sem se preocupar; quando o grafo ou as tags mostram muitas notas sobre o mesmo tema, o MOC "se justifica" e nasce.
- Estrutura do MOC do canal dele: link de volta para a página inicial no topo, duas ou três citações que inspiram, lista de tarefas simples (Command + Enter cria caixa de seleção), quadro Kanban dos vídeos, e seções de melhorias, oportunidades e ideias. Notas do tema com prefixo no título (`YT` para YouTube, `PG` para programação): buscar o prefixo mostra só aquele tema.
- Página inicial (Home): é um "MOC macro". Topo com citação, tarefas e "momento marcante do dia" (uma linha: o que quero alcançar hoje). Depois três blocos, Trabalho, Interesses, Projetos paralelos, cada um com MOCs ativos e MOCs inativos. MOC sem uso há meses desce para inativo (arquivo morto, nada é apagado).
- Numerar o título dos MOCs (`00`, `01`) para ficarem no topo do explorador de arquivos. Alternativa: marcar os MOCs com a tag `#moc` e filtrar no grafo.
- Prefixos por tipo de fonte, para a busca rápida (Command + O): `:` para artigos, `$` para tweets, outros símbolos para vídeos, podcasts, livros e pessoas. Escolher símbolos que façam sentido no seu teclado.
- Aviso: não recriar a estrutura de pastas por hábito antigo. "Primeiro crie, organize depois."
- Uso para o Marcos: `Home.md` já é a página inicial e os `CONTEXT.md` de cada área funcionam como MOCs. Falta a divisão ativos e inativos na Home e um MOC por tema que acumula notas (ex.: holding, cursos de marketing). Ver [[Home]] e o framework 01.
- Fonte: vídeo 5.

### Vídeo 7: Como uso tags

- O que ensina: tag agrupa notas num tema comum (status como "Caixa de entrada", "Em andamento", "Concluído"; tipo como MOC, citação, literatura). Link é conexão direta; tag é conexão indireta, uma categoria. Não é obrigatório usar; com menos de 100 notas quase não ajuda.
- Caso 1, camada de pré-MOC: um tema com várias notas mas ainda sem MOC ganha tag aninhada `#premoc/fotografia`, `#premoc/filosofia`. Ligar o painel de tags em Plugins núcleo; recolher a seta da tag pai. No grafo, filtrar por `premoc`.
- Caso 2, duas tags na busca: nota permanente sobre ISO leva `#fotografia` e `#perene`. Busca: `tag:#fotografia tag:#perene` (as duas). Funciona também no filtro do grafo.
- Pré-requisito: marcar quase todas as notas, o que fica fácil com modelo (vídeo 8).
- Sintaxe: `#` seguido do texto, sem espaço (com espaço vira cabeçalho). Tag sem espaço interno.
- Aviso: com tags aninhadas, é fácil recriar pastas e etiquetar demais.
- Uso para o Marcos: tag de status serve à inbox e à fila de processamento (ex.: `#processar`); a ideia de pré-MOC serve a temas que ainda não merecem um `CONTEXT.md`. Ver framework 02.
- Fonte: vídeo 7.

### Vídeo 9: Como uso a visualização em grafo

- O que ensina: as quatro seções do grafo e três usos.
- Filtros: por `tag:`, `path:` (pasta), `file:`, `line:`, `section:`; chaves para mostrar tags, anexos, "apenas arquivos existentes" (desligar mostra links para notas ainda não escritas) e órfãs (notas sem nenhum link).
- Grupos: dão cor por consulta (ex.: `path:diario` em azul).
- Exibição: setas mostram a direção do link (seta dupla quando as duas notas se citam); espessura, tamanho do nó, esmaecimento do texto.
- Forças: espaçamento, conforme o tamanho da tela.
- Uso 1, cores por área: grupos por nome de arquivo ou MOC (programação, biologia, história, filosofia); sem limite de grupos.
- Uso 1b, esconder: filtro com sinal de menos na frente. Quase literal:

```text
-path:diario -path:livros -tag:#moc
```

  Como o grafo não guarda filtro padrão, ele salvava a "equação de filtro" numa nota favoritada e colava quando precisava (depois substituído pelos Favoritos, vídeo 29).
- Uso 2, retomar de onde parou: lembrete mensal para ligar "órfãs" e procurar conexões; o que não se liga agora costuma se ligar no mês seguinte. Como o grafo não mostra só órfãs, ele marca a nota sem ligação com a tag `#nota-orfa` e filtra por ela. Também desligar "apenas arquivos existentes" para ver links para notas vazias e retomar ideias esquecidas.
- Uso 3, navegação local: grafo local (Command + P > "abrir grafo local") no canto superior direito, com profundidade (1 a 5), links de entrada, de saída e de vizinhos (notas ligadas à sua que se ligam entre si). Para ele, o grafo local substitui o explorador de arquivos do Notion e do Evernote.
- Uso para o Marcos: o filtro negativo tira do grafo `transcricoes_youtube/`, `transcricoes_web/` e `cursos/` brutos, deixando ver só as notas próprias. A revisão mensal de órfãs é um item da rotina do framework 05.
- Fonte: vídeo 9.

### Vídeo 11: Toda sintaxe Markdown útil que uso

- O que ensina: a sintaxe que ele usa de fato. Dica: abrir a mesma nota em duas janelas (edição e leitura) com Command + clique no ícone de visualização.
- Sintaxe (quase literal):

```markdown
# Cabeçalho 1  ... ###### Cabeçalho 6   (com espaço depois do #)
*itálico* ou _itálico_
**negrito**
~~riscado~~
==destaque==
- item  (também * item e + item)
1. item numerado
- [ ] tarefa            (Command/Ctrl + Enter cria e marca)
[[nota histórica 7|notas históricas]]          (alias com barra vertical)
[[Sintaxe Markdown#Listas]]                     (cabeçalho na mesma nota)
[[Home#Trabalho|trabalho]]                       (cabeçalho em outra nota)
[[Home#^id-do-bloco|MOCs em que estou trabalhando]]   (bloco; digitar ^ depois do # lista os blocos)
![[nota]]                                        (incorporar: ponto de exclamação antes do link)
[Obsidian](https://obsidian.md)                  (link externo com nome)
Texto com nota de rodapé[^1]
[^1]: definição da nota de rodapé
Texto com nota em linha^[definição direto no texto]
Nota de rodapé com link^[[[Sintaxe Markdown#Listas|listas]]]   (três colchetes: um da nota, dois do link)
| Cabeçalho 1 | Cabeçalho 2 |
| --- | --- |
| célula 1 | célula 2 |
> citação
>> citação aninhada
```

  Bloco de código: três crases com o nome da linguagem (`python`, `javascript`) colore a sintaxe.
- Cabeçalho recolhe o conteúdo até o próximo cabeçalho do mesmo nível. Nota de rodapé: o Obsidian renumera pela ordem em que aparecem. Ele prefere a nota em linha (`^[...]`), para não descer até o fim da página.
- Tabelas: plugin Advanced Tables para quem usa muito.
- Uso para o Marcos: o link a cabeçalho e o alias resolvem "cada fato num lugar só": em vez de copiar, ligar `[[arquivo#seção|nome curto]]`. O embed (`![[...]]`) mostra um trecho sem duplicar o texto. Consolidado no framework 02.
- Fonte: vídeo 11.

### Vídeo 27: Como uso de verdade o Canvas

- O que ensina: Canvas é plugin núcleo (ligar em Plugins núcleo). Criar: botão direito numa pasta > Novo canvas, ou Command + P > "Canvas: criar novo".
- Quatro elementos:
  1. Notas do cofre: botão inferior, arrastar do explorador, botão direito > "Adicionar nota do cofre", ou arrastar uma conexão de um elemento e escolher a nota. A nota é editável dali.
  2. Cartões: existem só no canvas (duplo clique cria). Botão direito > "Converter em arquivo" vira nota. Cartão com embed de um trecho (`![[nota#Cabeçalho]]`) mostra só a parte necessária.
  3. Mídia do cofre ou do computador (arrastar).
  4. Sites: arrastar ou colar URL; navega e até assiste vídeo dentro do canvas.
- Conexões entre elementos com cor e rótulo (duplo clique). Grupos: botão direito > Criar grupo. Navegação: espaço + arrastar move; Command + roda dá zoom; Shift + 1 ajusta a tudo; Shift + 2 foca na seleção.
- Ponto central: a ligação feita no canvas não cria link no cofre.
- Usos dele: (1) diagrama da rede doméstica ligado às notas de cada aparelho; (2) roteiro de vídeo dividido em capítulos (introdução, como usar, como eu uso, conclusão) com um cartão por ponto, reordenando antes de escrever; (3) "caixa de areia" de ideias: pôr tudo no canvas, transformar em nota só o que firmou, então ligar; apagar o canvas depois, se não servir mais.
- Formato `.canvas` é local e aberto (JSON Canvas), mas ainda não é tão à prova de futuro quanto Markdown.
- Uso para o Marcos: roteiro de conteúdo e de aula, e mapa de um processo comercial antes de virar nota. O canvas não substitui o texto: a decisão final vai para a nota.
- Fonte: vídeo 27.

### Vídeo 29: O recurso que você não sabia que precisava (Favoritos)

- O que ensina: Bookmarks (Favoritos), plugin núcleo que substituiu as notas com estrela.
- O que dá para favoritar: nota, visualização do grafo com filtros, busca, canvas, cabeçalho de nota, anexo (imagem, PDF) e "todas as abas abertas" (Command + P > Favoritos > adicionar todas as abas; o título padrão é a data).
- Recursos: título próprio para o favorito, diferente do nome do arquivo (ex.: nota "Ansiedade" favoritada como "efeitos colaterais do trabalho em casa"); reordenar arrastando; grupos (pastas, inclusive aninhadas); "Revelar no navegador de arquivos"; remover o favorito não apaga a nota.
- Filtro de grafo favoritado (quase literal):

```text
-path:diario -path:livros -tag:#moc
```

  com "apenas arquivos existentes" ligado e órfãs desligadas, salvo como "sem diário, sem livros".
- Usos dele: pasta permanente "visualizações de grafo"; uma pasta de favoritos por projeto ativo (três ou quatro ao mesmo tempo), com canvas, roteiro e notas de consulta; metas mensais e anuais sempre à vista. Para trocar de projeto: fechar todas as abas e "abrir em nova aba" a pasta de favoritos do outro.
- Ideia-chave: favorito é descartável. Ao terminar o projeto, criar uma nota que liga as partes, apagar o grupo de favoritos e seguir.
- Uso para o Marcos: uma pasta de favoritos por frente ativa (um curso em estudo, uma proposta, uma campanha) evita criar pasta nova no cofre. O painel de favoritos fica no lugar do explorador.
- Fonte: vídeo 29.
