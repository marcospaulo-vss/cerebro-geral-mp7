---
tipo: moc
cerebro: especialistas-obsidian
atualizado: 2026-10-19
---
# Mapa mental: Especialistas Obsidian
Voltar: [[cerebros_referencias/mapa-por-area]] · Perfil: [[cerebros_referencias/Especialistas_Obsidian/PERFIL_E_FRAMEWORKS]]

Em uma frase: você não decide onde guardar a nota, decide como vai encontrá-la; link antes de pasta, modelo para o que se repete, metadado que a máquina lê e processamento no lugar de arquivo morto.

```mermaid
mindmap
  root((Obsidian))
    Estrutura
      Um cofre só
      Home como MOC macro
      MOC quando o tema cresce
      Favoritos do que está ativo
    Ligação
      Link antes de pasta
      Tag só para estado
      Campo YAML para tipo e data
      Fato num lugar só
      Link vazio vira nota
    Automação
      Modelo para o que se repete
      Templater com modelo por pasta
      Dataview só como painel
    Fluxo de conhecimento
      Inbox esvaziada toda semana
      Referência Literatura Permanente
      Revisão mensal de órfãs
      Aprender aplicando
    Proteção
      Git mais cópia da config
      Poucos plugins e lidos
      Chave fora das notas
      IA lê e o dono revisa
```

## Ramos
### Estrutura
- [[cerebros_referencias/Especialistas_Obsidian/frameworks/01-estrutura-do-vault-e-mocs|Estrutura do vault e MOCs]]: Home com ativos e inativos, MOC de tema, favoritos, grafo e canvas.
- [[cerebros_referencias/Especialistas_Obsidian/notas_curso/01-fundamentos-e-configuracao|Módulo 1, fundamentos]]: cofre, primeira configuração, mídia e quantos cofres ter.
- [[cerebros_referencias/Especialistas_Obsidian/notas_curso/02-organizacao-links-tags-mocs|Módulo 2, organização]]: MOCs, grafo, Canvas e Favoritos vídeo a vídeo.
- [[cerebros_referencias/Especialistas_Obsidian/notas_curso/00-mapa-das-aulas|Mapa das aulas]]: os 31 vídeos com tema e link da transcrição.

### Ligação
- [[cerebros_referencias/Especialistas_Obsidian/frameworks/02-links-tags-e-yaml|Links, tags e YAML]]: formas de link, quando usar tag ou campo, regras do cabeçalho.
- [[cerebros_referencias/Especialistas_Obsidian/notas_curso/02-organizacao-links-tags-mocs|Módulo 2, links e tags]]: sintaxe de link fino e uso de tags.

### Automação
- [[cerebros_referencias/Especialistas_Obsidian/frameworks/03-templates-e-templater|Templates e Templater]]: escolha do plugin, modelo por pasta e modelos prontos.
- [[cerebros_referencias/Especialistas_Obsidian/frameworks/04-dataview-consultas-prontas|Dataview, consultas prontas]]: painéis de pessoas, cursos, filas e manutenção.
- [[cerebros_referencias/Especialistas_Obsidian/notas_curso/03-automacao-templates-dataview-templater|Módulo 3, automação]]: modelo, YAML, Dataview e Templater em cadeia.

### Fluxo de conhecimento
- [[cerebros_referencias/Especialistas_Obsidian/frameworks/05-fluxo-de-captura-e-processamento|Captura e processamento]]: camadas do Zettelkasten, fila e rotina de revisão.
- [[cerebros_referencias/Especialistas_Obsidian/notas_curso/04-fluxos-de-uso-conteudo-diario-ia|Módulo 4, fluxos de uso]]: diário, aprendizado, Readwise e Zettelkasten.
- [[cerebros_referencias/Especialistas_Obsidian/GUIA_METODOLOGIA_OBSIDIAN|Guia da metodologia]]: os cinco pilares em uma página.

### Proteção
- [[cerebros_referencias/Especialistas_Obsidian/frameworks/06-backup-plugins-e-ia|Backup, plugins e IA]]: backup da config, regra de plugin, credenciais e IA no cofre.
- [[cerebros_referencias/Especialistas_Obsidian/notas_curso/01-fundamentos-e-configuracao|Módulo 1, segurança]]: backup de verdade e risco dos plugins da comunidade.
- [[cerebros_referencias/Especialistas_Obsidian/notas_curso/04-fluxos-de-uso-conteudo-diario-ia|Módulo 4, IA]]: o que a IA faz sobre as notas e o que não faz.

## Decisões
- **Se** for marcar estado, tipo ou relação de uma nota **então** estado vira tag, tipo e data viram campo YAML e relação vira link · fonte: [[cerebros_referencias/Especialistas_Obsidian/frameworks/02-links-tags-e-yaml#Quando usar tag e quando usar campo|tag x campo x link]]
- **Se** um tema tem poucas notas **então** marque com tag de pré-MOC e só crie o MOC, ligado na Home, quando o grupo crescer · fonte: [[cerebros_referencias/Especialistas_Obsidian/frameworks/01-estrutura-do-vault-e-mocs#2. MOC de tema (vídeos 5 e 7)|MOC de tema]]
- **Se** a área ou pasta tem menos de cem notas **então** não crie sistema de tags; poucas tags de significado fixo bastam · fonte: [[cerebros_referencias/Especialistas_Obsidian/frameworks/02-links-tags-e-yaml#Regras (vídeos 1, 7 e 12)|regras de tags]]
- **Se** um link vazio já recebe várias notas apontando **então** escreva a nota permanente; fora das notas de estudo, link tem de abrir · fonte: [[cerebros_referencias/Especialistas_Obsidian/frameworks/02-links-tags-e-yaml#Link vazio de propósito (vídeos 9 e 31)|link vazio]]
- **Se** a revisão mensal mostra nota órfã sem ligação natural **então** não force o link; espere o mês seguinte · fonte: [[cerebros_referencias/Especialistas_Obsidian/frameworks/05-fluxo-de-captura-e-processamento#Erros comuns|erros do fluxo]]
- **Se** surgir vontade de instalar um plugin **então** confira valor real, popularidade, se é intrusivo, se o nativo já faz e copie a `.obsidian/` antes · fonte: [[cerebros_referencias/Especialistas_Obsidian/frameworks/06-backup-plugins-e-ia#Regra de escolha (vídeos 2, 18 e 25)|regra de plugin]]
- **Se** o modelo só precisa de data e esqueleto **então** use Templates do núcleo; modelo por pasta, data relativa ou renomear pedem Templater · fonte: [[cerebros_referencias/Especialistas_Obsidian/frameworks/03-templates-e-templater#Templates (núcleo) ou Templater|Templates x Templater]]
- **Se** uma consulta Dataview volta vazia **então** confira nome e caixa do campo, pasta entre aspas no FROM e se o tipo é data ou texto · fonte: [[cerebros_referencias/Especialistas_Obsidian/frameworks/04-dataview-consultas-prontas#Erros comuns|erros do Dataview]]
- **Se** chega a revisão semanal **então** esvazie a inbox e use o checklist do modelo semanal; no mês, órfãs e ativos para inativos na Home · fonte: [[cerebros_referencias/Especialistas_Obsidian/frameworks/05-fluxo-de-captura-e-processamento#5. Rotina de revisão|rotina de revisão]]
- **Se** um plugin ou automação pede chave de API **então** a chave fica na config do plugin ou no `.env`, nunca em nota nem em modelo · fonte: [[cerebros_referencias/Especialistas_Obsidian/frameworks/06-backup-plugins-e-ia#Credenciais|credenciais]]

## Modos
- Home e MOCs: [[Home]] é o MOC macro e os `CONTEXT.md` são MOCs de área; ver [[cerebros_referencias/Especialistas_Obsidian/frameworks/01-estrutura-do-vault-e-mocs#1. Página inicial com ativos e inativos (vídeo 5)|Home com ativos e inativos]].
- Captura: uma linha na [[inbox]], processada na semana; ver [[cerebros_referencias/Especialistas_Obsidian/frameworks/05-fluxo-de-captura-e-processamento#1. Capturar (vídeos 4, 20, 30 e 31)|capturar]].
- Canvas: rascunho visual antes de ligar; o que firma vira nota; ver [[cerebros_referencias/Especialistas_Obsidian/frameworks/01-estrutura-do-vault-e-mocs#7. Canvas antes de ligar (vídeo 27)|Canvas]].
- Grafo: filtros salvos sem transcrições e grafo local na lateral; ver [[cerebros_referencias/Especialistas_Obsidian/frameworks/01-estrutura-do-vault-e-mocs#6. Grafo útil (vídeo 9)|grafo útil]].
- Favoritos: um grupo por projeto ativo; ver [[cerebros_referencias/Especialistas_Obsidian/frameworks/01-estrutura-do-vault-e-mocs#5. Favoritos para o que está ativo (vídeo 29)|favoritos]].
- Painel: listas que se atualizam sozinhas sobre o YAML; ver [[cerebros_referencias/Especialistas_Obsidian/frameworks/04-dataview-consultas-prontas#Consultas prontas para este cofre|consultas prontas]].

## Ligações com outros cérebros
- Bruno Bracaioli, configurações: CLAUDE.md enxuto como mapa do cofre para a IA; ver [[cerebros_referencias/Bruno_Bracaioli/frameworks/02-configuracoes-e-settings|configurações e settings]].
- Bruno Bracaioli, contexto: IA lendo o vault só pelo link certo, sem pasta inteira; ver [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo|sessão, contexto e custo]].
- Todos os cérebros de referência: transcrição, notas_curso e frameworks são o Zettelkasten aplicado, e cada MAPA_MENTAL é um MOC; ver [[cerebros_referencias/mapa-por-area|mapa por área]].

## Perguntas em aberto
- A pasta `.obsidian/` fica fora do git: quem faz a cópia periódica dela, e onde?
- Dataview ainda não está instalado: os painéis do framework 04 valem o plugin intrusivo ou o Bases nativo resolve?
- Fichas em `pessoas/` guardam dados em tabela, que o Dataview não lê: migrar para campos YAML?
- O campo `estado` dos cursos é texto livre: qual vocabulário fixo adotar?
- Onde moram os modelos do Templater, e eles convivem com `pessoas/_modelo.md` e `cursos/_modelo-curso.md`?
