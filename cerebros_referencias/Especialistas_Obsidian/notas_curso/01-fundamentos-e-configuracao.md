---
tipo: nota
curso: mastering-obsidian
modulo: 1 Fundamentos e configuração (vídeos 1, 2, 3, 4, 6, 10, 18, 25)
atualizado: 2026-10-19
---

# Módulo 1: Fundamentos e configuração

Fonte: transcrições traduzidas dos vídeos da playlist Mastering Obsidian (autor: Sergio, do canal citado nos vídeos 24 e 31). Os vídeos são de 2022 e 2023; nomes de menu, plugins e preços são "como dito na gravação" e podem ter mudado. Os trechos de sintaxe foram reconstruídos a partir da fala (a legenda não mostra a tela): conferir na documentação antes de usar. Nenhum link, script ou plugin citado foi aberto ou executado. Mapa de títulos em [[cerebros_referencias/Especialistas_Obsidian/notas_curso/00-mapa-das-aulas]].

Visão do módulo: o que é um cofre (vault), por que Markdown local, o mínimo de configuração, que plugins valem o risco, onde guardar mídia, como fazer backup de verdade e quantos cofres ter. A técnica consolidada está em [[cerebros_referencias/Especialistas_Obsidian/frameworks/01-estrutura-do-vault-e-mocs]] e [[cerebros_referencias/Especialistas_Obsidian/frameworks/06-backup-plugins-e-ia]].

### Vídeo 1: Por que você precisa aprender Obsidian

- O que ensina: o problema das notas em hierarquia de pastas (Bear, Apple Notes, Notion, Evernote) é que quase nunca são relidas; a resposta são os links bidirecionais, inspirados no livro "Como Fazer Anotações Inteligentes", de Sönke Ahrens. Frase-chave: "quando você escreve uma nota, não decide onde colocá-la; decide como quer encontrá-la no futuro".
- Quatro razões para o Obsidian: plugins da comunidade (gratuitos), preparação para o futuro (arquivos Markdown, nada de formato proprietário, as notas não ficam no servidor do Obsidian), privacidade (você escolhe onde guardar) e preço (grátis para uso pessoal).
- Quem mais ganha: escritores de não ficção, analistas de pesquisa, criadores de conteúdo, profissionais do conhecimento.
- Passo a passo:
  1. Baixar o app e criar um cofre (vault): é só a pasta onde ficam as notas. Escolher o local já na criação (iCloud, Google Drive, Dropbox ou disco local).
  2. Nova nota: Command + N. A nota vira um arquivo `.md` na pasta do cofre; renomear no app renomeia o arquivo.
  3. Configurações > Arquivos e links: ativar "Atualizar links internos automaticamente". É a única configuração que ele manda mudar.
  4. Plugins: núcleo e da comunidade; os da comunidade exigem desligar o modo restrito (modo de segurança) e podem conter código malicioso. Ficar nos populares.
  5. Link: digitar `[[` e o nome; o termo vira uma nota própria. Command + clique abre.
  6. Grafo: mostra as notas e as ligações. Command + P (paleta de comandos) > "grafo local" e fixar na lateral: mostra as conexões da nota aberta.
- Exemplo: artigo sobre dieta cetogênica e livro sobre meditação, os dois ligando a `[[jejum intermitente]]`; semanas depois, a nota de jejum tem dezenas de ligações e "você nunca começa do zero".
- Markdown básico (quase literal):

```markdown
# Título
## Cabeçalho 2
==destacado==
_itálico_
**negrito**
#tag   (sem espaço depois do # vira tag, não título)
```

- Aviso: não gastar dias escolhendo plugin e tema ("armadilha da personalização").
- Uso para o Marcos: o cérebro já é um cofre em Markdown local, num repositório git; vale conferir no app se "Atualizar links internos automaticamente" está ligado, porque o CLAUDE.md manda transformar em link o fato que aparece em dois lugares. O grafo local na lateral ajuda a navegar entre `comercial/`, `cursos/` e `cerebros_referencias/`.
- Fonte: vídeo 1.

### Vídeo 2: Os 5 melhores plugins que eu uso

- O que ensina: regra 80/20 nos plugins; poucos plugins dão quase todo o resultado.
- Combinação de diário (substituiu o app pago Day One):
  1. Desligar o modo restrito (aviso: plugins da comunidade acessam arquivos, internet e podem instalar programas).
  2. Instalar Calendar (o mais baixado). Arrastar para o canto inferior direito. Configuração: ligar "mostrar número da semana".
  3. Ligar o plugin núcleo Templates; criar a pasta `templates` e apontá-la em "Local da pasta de templates".
  4. Instalar Periodic Notes (mesmo autor do Calendar): notas diárias, semanais, mensais, trimestrais e anuais, cada uma com seu modelo.
  5. Criar "Modelo de nota diária" com perguntas ("O que eu fiz hoje?", "O que poderia ter feito melhor?", "Pelo que sou grato?") e um modelo semanal.
  6. Em Periodic Notes: ligar diárias e semanais, apontar o arquivo de modelo e a pasta (`diario` e `diario semanal`, separadas).
  7. Clicar numa data do calendário cria a nota do dia com o modelo; clicar no número da semana cria a semanal.
- Pontos no calendário: cada ponto vale 250 palavras (ajustável em "palavras por ponto"); dia com muitos pontos costuma ser dia importante.
- Kindle Highlights: importa e sincroniza os destaques do Kindle (login na Amazon), com link de volta à passagem no livro.
- Kanban: Command + P > criar novo quadro. Colunas do canal: Ideia, Roteiro, Pronto para filmar, Pronto para editar, Pronto para publicar, Publicado; cada cartão é um `[[link]]` para a nota do vídeo. Também usa para compras (pesquisa, decidido, comprado).
- Better Word Count: conta palavras e caracteres da seleção; desligar o contador nativo em Plugins núcleo.
- Recent Files: lista as últimas notas abertas; útil quando não há pastas e você se perde seguindo links.
- Uso para o Marcos: o Kanban serve de esteira de conteúdo (ideia, roteiro, gravação, publicação) para `conteudo/`; Recent Files e Calendar são baixo risco. Kindle Highlights pede login na Amazon dentro do plugin (ver Cuidados no perfil).
- Fonte: vídeo 2.

### Vídeo 3: Como fazer backup do Obsidian

- O que ensina: sincronização em nuvem (iCloud, Dropbox, Google Drive, Obsidian Sync) não é backup. Na sincronização, apagar uma nota num aparelho apaga em todos. Backup é uma cópia independente do cofre de trabalho, que sobrevive se você apagar o cofre inteiro.
- Versionamento (voltar a uma data): só Obsidian Sync e Dropbox oferecem, dos citados.
- Recomendações por ecossistema (como dito na gravação):
  - Tudo Apple: iCloud, mover o cofre para a pasta Obsidian dentro do iCloud Drive; aparece no iPad e iPhone.
  - Windows e Android: a nuvem que já paga; se nenhuma, Google Drive (15 GB grátis). Cofre dele: cerca de 2.000 notas com mídia, perto de 1 GB.
  - Misto: Obsidian Sync, cerca de US$ 8 por mês, limite de cofre de 10 GB.
  - Há um método técnico gratuito com backup e versionamento juntos (não nomeado; o vídeo indica outro canal).
- Backup em si:
  1. Uma vez por semana ou por mês, copiar o cofre inteiro para outro provedor de nuvem (ex.: Google Drive) ou para pen drive ou HD externo.
  2. Mais cauteloso: nuvem para trabalhar e cópia offline guardada em lugar seguro; repetir a cada semana ou mês.
  3. Ele usa um NAS Synology que copia cada alteração em tempo real (diz que é desnecessário para a maioria).
- Frase final: "a sincronização na nuvem não é um backup".
- Uso para o Marcos: este cofre já tem o git como versionamento; com o repositório remoto, isso cumpre o papel de backup independente das notas. A pasta `.obsidian/` (configurações e plugins) está no `.gitignore`, então não vai para o git: vale uma cópia periódica dela, fora do repositório. Detalhe em [[cerebros_referencias/Especialistas_Obsidian/frameworks/06-backup-plugins-e-ia]].
- Fonte: vídeo 3.

### Vídeo 4: O melhor jeito de pôr mídia no cofre

- O que ensina: mídia arrastada para a nota vira arquivo dentro do cofre; sem configuração, bagunça a lateral.
- Passo a passo:
  1. Criar a pasta `Anexos`.
  2. Configurações > Arquivos e links > "Local padrão para novos anexos" > "Na pasta especificada abaixo" > `Anexos`.
  3. Ele põe a pasta de anexos dentro de outra pasta (o diário) para nem vê-la.
  4. Vídeo e áudio: mesmo processo, arrastar e soltar.
  5. Vídeo do YouTube: Compartilhar > Incorporar, copiar o código e colar na nota.
  6. Anotar vídeo com tempo: extensão de navegador Memex (WorldBrain), Option + Q abre a barra lateral; as notas ganham marcação de tempo clicável; copiar e colar abaixo do vídeo no Obsidian.
  7. Tweet único: código de incorporação (ou TwitFrame, trocando a URL). Fio longo: captura de tela com rolagem (app CleanShot X, pago, cerca de US$ 29, ou via Setapp).
  8. Poupar espaço: plugin Imgur, upload autenticado; a imagem vai para a conta no Imgur e a nota guarda só o link.
- Uso para o Marcos: definir uma pasta de anexos única evita imagem solta pela raiz. O Imgur tira a imagem do controle local: não usar para print com dado de lead, de cliente ou da empresa (a imagem passa a morar num serviço de terceiro).
- Fonte: vídeo 4.

### Vídeo 6: Os 5 melhores temas

- O que ensina: critérios dele para tema: cores diferentes por nível de cabeçalho, funcionar com os plugins sem mexer em CSS, ser bonito.
- Como instalar: Configurações > Aparência > Gerenciar; a lista vem ordenada por downloads.
- Avaliações (como dito): Dark Moss (subestimado, bom contraste de código; itálico e negrito pouco visíveis), Blue Topaz (segundo favorito; imagem de fundo, destaca o parágrafo em edição), Dracula (cores vivas), Gruvbox (popular com programadores), Cybertron (o que ele usa; inspirado em Cyberpunk 2077). Menções: Discordian, Obsidian Ice, 80s Neon.
- Grafo: Configurações do grafo > Grupos > novo grupo (ex.: tag em vermelho).
- Conselho: escolher dois ou três temas, alternar a cada duas semanas e ficar com um; "temas são só temas".
- Uso para o Marcos: nenhum ganho de trabalho; só evitar perder tempo. Tema é configuração de `.obsidian/`, fora do git.
- Fonte: vídeo 6.

### Vídeo 10: Um ou dois cofres: quantos ter

- O que ensina: prós e contras de um cofre ou vários.
- A favor de um só: "um cérebro, um cofre"; links entre qualquer nota; não alternar cofres; plugins e CSS num lugar só.
- Truque: "Abrir pasta como cofre" abre uma subpasta como cofre próprio (foco, grafo limpo, cofre grande fica mais leve).
- Entre cofres não há link; contorno citado: escrever `[[cofre/nome da nota]]` e abrir o outro cofre à mão.
- A favor de separar: Zettelkasten que não se liga ao resto, programação, cofre acima de 10 GB lento, disciplinas sem continuidade, cofre compartilhado com equipe, ficção longa.
- Os dele: principal (diário, web, MOCs), Zettelkasten e programação; planeja um compartilhado. Pasta compartilhada pela nuvem resolve o compartilhamento sem novo cofre.
- Recomendação: começar com um e só criar outro diante de uma necessidade real; muita gente vai a cinco e volta a um.
- Uso para o Marcos: o CLAUDE.md já decide "um cérebro só", com `empresa/` como repositório à parte. O vídeo confirma: separar só o que não se liga ao resto e tem dono diferente (caso de `empresa/`, que é outro repositório).
- Fonte: vídeo 10.

### Vídeo 18: Segurança e futuro dos plugins da comunidade

- O que ensina: a documentação do Obsidian diz que plugins da comunidade podem acessar arquivos, conectar-se à internet e instalar programas, e que a equipe não revisa cada versão. O Obsidian não é de código aberto; os plugins são públicos e qualquer um pode ler o código.
- Não há "risco zero", como em extensões de navegador (que se atualizam sozinhas, ainda piores) e em Word ou Excel.
- Como reduzir o risco:
  1. Poucos plugins, só os que agregam valor real.
  2. Preferir os populares (Calendar, Dataview, Kanban): mais gente olhando o código.
  3. Monitor de rede ou firewall que avisa conexões de saída (Little Snitch no Mac, Glasswire no Windows); liberar só os servidores do Obsidian. Os plugins dele só falam com o GitHub para checar atualização.
  4. Backup de verdade (vídeo 3).
- Futuro: plugin intrusivo é o que deixa a nota ilegível fora do Obsidian (Dataview: fora do app aparece só o código da consulta); não intrusivo é o que deixa texto comum (Templater: depois de executado, sobra o resultado). Teste: abrir a nota no editor de texto e ver se lê.
- Regras dele: só plugin que agrega muito; se for intrusivo, precisa agregar ainda mais.
- Se o Obsidian acabar, a versão instalada continua e as notas ficam intactas; no Notion, acabou.
- Uso para o Marcos: é a regra para escolher plugin aqui. Este cofre é lido também pelo Claude Code e pelo GitHub, onde consulta Dataview aparece crua; por isso fato fica em texto e consulta só monta visão. Consolidado em [[cerebros_referencias/Especialistas_Obsidian/frameworks/06-backup-plugins-e-ia]].
- Fonte: vídeo 18.

### Vídeo 25: Os plugins mais úteis que eu de fato uso

- O que ensina: a lista dele depois de dois anos, em dez grupos (como dito na gravação).
  - Essenciais: Settings Search (busca nas configurações), Commander (comandos na faixa lateral e menus, macros), Recent Files, Paste URL into Selection (seleciona texto, cola URL, vira link).
  - Diário: Calendar, Periodic Notes, Tracker.
  - Superplugins: Templater, Dataview.
  - Consumo: Book Search, QuickAdd (filmes), PodNotes.
  - Criação: Projects com Database Folder, Reading Time, Better Word Count.
  - IA: Text Generator.
  - Integrações: Kindle Highlights, Readwise oficial, Obsidian to Anki (ele prefere Spaced Repetition).
  - Manutenção: Plugin Update Tracker (avisa atualizações com notas de versão e espera dias antes de pedir para atualizar; ele usa 3), Note Refactor (divide nota por cabeçalhos ou seleção, primeira linha vira nome), sumário (Table of Contents), e um plugin de limpeza que acha órfãs, notas grandes e vazias (a legenda diz "Gender"; provável Janitor).
  - Personalização: Homepage, Banners, Style Settings, Minimal Theme Settings.
  - Simples: Natural Language Dates ("@hoje"), Emoji Shortcodes, Editor Syntax Highlight. Testando: Workspaces, Map View, Strange New Worlds.
- Uso para o Marcos: lista de referência, não de instalação. Para este cofre, o núcleo mais útil é Templater, Dataview, Calendar com Periodic Notes, Recent Files e um plugin de manutenção (órfãs). O Update Tracker com espera de dias é uma boa defesa contra versão com defeito.
- Fonte: vídeo 25.
