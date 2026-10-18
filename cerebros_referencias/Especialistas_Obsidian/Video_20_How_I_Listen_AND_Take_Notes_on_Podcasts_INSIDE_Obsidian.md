# [Vídeo 20 de 31] How I Listen AND Take Notes on Podcasts INSIDE Obsidian

- **Posição na Playlist:** Vídeo 20 de 31
- **Título Original:** How I Listen AND Take Notes on Podcasts INSIDE Obsidian
- **URL do Vídeo:** https://www.youtube.com/watch?v=dR-yj2zxu_E
- **ID do YouTube:** `dR-yj2zxu_E`
- **Idioma da Legenda:** Português (pt / pt-BR)
- **Tempo de Extração:** 5.58s

---

## 📝 Transcrição Completa em Português

Hoje temos mais uma grande novidade para o Obsidian! Vamos explorar como usar o Obsidian como um agregador de podcasts, onde você pode ouvir e fazer anotações sobre diferentes podcasts. Tudo isso é possível graças a um plugin fantástico criado por Christian, chamado Pod Notes. Para quem não conhece, Christian também é o criador do popular plugin Quick Ad. Se você ouve podcasts, este é o vídeo que você estava esperando! Então, aqui estamos de volta ao nosso cofre. Se

você ainda não instalou o plugin Pod Notes, vá em Configurações &gt; Comunidade &gt; Plugins &gt; Procurar &gt; digite Pod Notes, clique em Instalar e depois em Ativar. Agora que você ativou o plugin, terá um player de podcast aqui na sua barra lateral. Agora podemos configurar o plugin Pod Notes. Vamos acessar a página do plugin Pod Notes. Este plugin funciona usando o repositório de podcasts do iTunes, então você pode adicionar qualquer podcast que esteja lá, como o

Wen Show, do pessoal do LTT. Vou adicionar... waveform por MKBHD e vamos adicionar mais um, como o Deep Dive, sem nenhum outro. Agora que adicionamos todos, você pode acessar a pasta de cada podcast e ver uma lista em ordem cronológica com todos os episódios mais recentes. Você pode reproduzi-los e ouvi-los diretamente daqui. Em seguida, você pode clicar em "Episódios recentes" e verá uma lista agregada de todos os podcasts que você segue, em ordem cronológica pela data

de lançamento do episódio. Agora, vamos voltar às configurações do plugin. Por padrão, você já tem essas duas playlists adicionadas: "Cue" e "Favoritos", que são autoexplicativas. Se quiser adicionar playlists, você pode fazer isso aqui. Há um menu suspenso. Escolha um ícone ( posso usar o AirPlay), dê um nome à playlist, como "PKM", clique no ícone de mais (+) e ela estará aqui na barra lateral. Você pode adicionar episódios manualmente a esta lista. Digamos que você queira adicionar

episódios que considerou muito interessantes sobre este assunto específico. Aqui, em " Episódios recentes", basta clicar com o botão direito em um deles e clicar em "Adicionar". Voltando ao PKM, aqui estão os episódios. Então, vamos voltar às configurações. Aqui você encontra as taxas de reprodução padrão, que especificam a velocidade com que você deseja ouvir um podcast. Pessoalmente, eu altero isso conforme a necessidade, então não tenho uma taxa de reprodução padrão. Essa opção já está integrada ao player,

então você pode ajustar de acordo com quem está ouvindo. Voltando às configurações, você também tem a opção de personalizar quantos segundos avançar ou retroceder ao pressionar essas duas setas aqui. Por padrão, são 15 segundos. Ao pressioná-las, a reprodução avança e retrocede 15 segundos. Ok, agora vamos para a próxima seção, que são as configurações de notas. Você precisa configurar isso para poder criar notas automaticamente, porque se eu sair daqui e pressionar Command + P para abrir a

paleta de comandos e digitar "pod nodes", não há opção para criar uma nota, pois ainda não fornecemos nenhum parâmetro ao plugin. Então, vamos voltar às configurações do plugin. Aqui temos três campos. Vamos começar por aqui. Com o caminho do arquivo de criação de notas, a primeira coisa que precisamos fazer é indicar onde cada nova nota será colocada. No meu caso, quero ter uma pasta dedicada para o meu nó de podcast, então vou sair daqui, vou criar

uma nova pasta e vou nomeá-la como " podcasts". Agora vou voltar às configurações do plugin e aqui vou digitar " podcasts" seguido de uma barra (/). Isso está instruindo o plugin a colocar cada nova nota na pasta de podcasts. Mas agora precisamos definir a sintaxe. Se abrirmos a documentação (você encontra o link na descrição abaixo), podemos ir até " Modelos de notas" e, aqui, em "Caminho do arquivo", temos duas opções de sintaxe disponíveis: " title" para

o título do episódio e "podcasts" para o nome do podcast. Eu prefiro colocar o nome do podcast primeiro, seguido do título. Então, vou voltar ao Obsidian e adicionar "podcast" entre chaves duplas ( hífen) e "title" também entre colchetes duplos (aspas). Como você pode ver, o plugin nos mostra exatamente como o título deve ser, bem aqui. Ainda não podemos ver isso em ação porque ainda não definimos nenhum modelo. Para isso, precisamos acessar "Nenhum modelo de criação" e

definir o modelo que queremos para todos os nossos nós de podcast. Para isso, vamos consultar a documentação novamente. Aqui, em "Modelo de nó", Christian deixou instruções rápidas sobre a sintaxe disponível para o nosso modelo. Podemos adicionar todos esses parâmetros aqui. Então, vamos voltar ao Obsidian. Pessoalmente, tudo o que eu quero é o título do podcast e a data de término. Experimente as diferentes sintaxes e veja quais você deseja adicionar. Para mim, essas três opções fazem mais

sentido. Agora, vamos ver se o que fizemos até agora funcionou. Vamos tentar criar uma nota. Vou sair daqui, pressionar Command + P para abrir a paleta de comandos e digitar "pod nodes". Como você pode ver, agora temos a opção "Criar nota de podcast". Se eu clicar nela e for até a pasta do podcast, você verá que foi lá que a nota foi criada. Como você pode ver, a sintaxe funcionou e os parâmetros foram adicionados aqui. Mas,

obviamente, Não é o ideal, então vou voltar aqui para as configurações do plugin e transformar isso em um cabeçalho YAML, adicionando três traços acima e abaixo. Também vou adicionar cabeçalhos para cada sintaxe, então aqui vou colocar " podcast" seguido de dois pontos e o mesmo para os outros dois. Por fim, vou adicionar uma opção de alias para que eu possa encontrá-lo facilmente usando o Aries. Se você quiser saber mais sobre aliases e Markdown em geral, fique

à vontade para assistir ao meu vídeo sobre Markdown, cujo link vou colocar aqui na tela. Se eu recriar essa nota acessando " Comandos", "Paletas", "Parte Notas" e depois "Criar nota de podcast", você verá que está tudo lá. Temos um último parâmetro para configurar, que é o timestamp. Então, vou voltar aqui para a página de configurações do plugin e configurar o formato do timestamp de captura. Vou abrir a documentação mais uma vez e aqui, em "Notas", há

uma opção de timestamps. Como você pode ver, temos duas opções: "time" e "timestamp". A principal diferença, como o nome indica, é que o link de tempo leva diretamente ao segmento exato do podcast onde a anotação foi feita. Se eu copiar e colar isso e voltar ao Obsidian, e colocar aqui, você verá que temos este pequeno ícone que leva você a esse momento exato no podcast, ao contrário da opção anterior, que mostrava apenas a hora. Pessoalmente, prefiro

o link de tempo. Vamos ver isso em ação. Vou reproduzir o podcast mais recente do Audio e vamos supor que estamos na metade e vemos algo que queremos anotar. Digamos que estamos por aqui e queremos fazer uma anotação. Vamos aqui: Paleta de Comandos &gt; Pod &gt; Nós &gt; Capturar Timestamp. Agora temos nosso timestamp com o hiperlink. Se clicarmos aqui, ele nos levará exatamente para aquele momento. Uma maneira de agilizar o processo é atribuir uma tecla de

atalho para capturar o timestamp. Para isso, vamos aqui: Configurações &gt; Atalhos &gt; Pesquisar Para capturar um timestamp, vamos usar o comando T, que é o que eu pessoalmente uso, T para timestamp. Então, vamos lá, vamos para algum lugar. Sempre que você quiser fazer uma anotação, basta pressionar Command + T. Digamos que eu fiz algumas anotações em diferentes momentos do podcast. Aqui temos uma no 13, talvez outra no 4 e outra aqui. Quando eu estiver revisando minhas

anotações, posso simplesmente vir aqui e alternar entre os diferentes timestamps, e isso me levará àquela parte do podcast, como você pode ver ali no player. Agora que você configurou isso, pode criar notas agregadas para visualizar todos os podcasts com base em diferentes parâmetros. Fiz dois vídeos mostrando exatamente como faço isso com livros e outras mídias, e você também pode aplicar isso a podcasts. Deixei o link na descrição para o repositório deste plugin, bem como um link

para a minha pergunta sobre café. Obrigado, Christian, por todo o seu trabalho, e obrigado a todos vocês por assistirem. Tenham um ótimo dia! Tchau!
