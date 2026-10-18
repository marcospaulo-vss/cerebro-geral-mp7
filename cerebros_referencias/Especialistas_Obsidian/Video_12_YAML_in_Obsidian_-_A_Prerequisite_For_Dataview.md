# [Vídeo 12 de 31] YAML in Obsidian - A Prerequisite For Dataview

- **Posição na Playlist:** Vídeo 12 de 31
- **Título Original:** YAML in Obsidian - A Prerequisite For Dataview
- **URL do Vídeo:** https://www.youtube.com/watch?v=an8iBB_8ShE
- **ID do YouTube:** `an8iBB_8ShE`
- **Idioma da Legenda:** Português (pt-BR)
- **Tempo de Extração:** 5.35s

---

## 📝 Transcrição Completa em Português

Os próximos dois vídeos serão sobre YAML e DataView. O DataView do Obsidian é indiscutivelmente o plugin mais poderoso do Obsidian, mas pode se tornar complexo rapidamente, e a primeira fonte de frustração geralmente vem da anotação das suas notas. Portanto, este será um vídeo curto totalmente dedicado ao uso de YAML e Obsidian, porque se você quiser aproveitar todo o potencial do DataView, precisa saber como anotar suas notas corretamente para poder consultá-las facilmente usando o DataView. Antes de

falarmos sobre YAML, precisamos falar sobre metadados. Metadados são apenas dados sobre dados. Quase todo arquivo digital tem algum tipo de metadado. Se você tirar uma foto com seu celular ou câmera, ela terá vários metadados: tamanho, resolução em pixels, tipo de arquivo, nome do arquivo, data de criação, profundidade de bits e até mesmo geolocalização, dependendo se você habilitou ou não essa função na sua câmera. Esses são os dados criados automaticamente, mas você também pode criar seus próprios

metadados. Digamos que você esteja digitando uma resenha de livro aqui no Obsidian. Alguns exemplos de metadados seriam sua classificação por estrelas do livro (de 1 a 5), ​​o gênero do livro, algumas tags, etc. Ao habilitar o DataView no Obsidian, ele criará automaticamente uma série de metadados para suas notas, como a data de criação do arquivo, o tamanho, o título, o caminho, etc. Deixarei um link na descrição para todos os campos de metadados criados automaticamente pelo DataView.

Você deve estar se perguntando por que se preocupar em anotar suas próprias notas se o DataView já cria vários metadados para você. Bem, isso acontece porque o DataView permite que você use seus próprios metadados, aqueles que você mesmo criou. Ao anotar suas notas, você pode definir os parâmetros que serão consultados pelo DataView. Mas para aproveitar ao máximo isso, você precisa de YAML. O que é YAML? Dependendo de quem você perguntar, dirão que YAML significa "YAML Ain't

Markup Language" ou "Yet Another Markup Language" (outra linguagem de marcação). Eu prefiro chamar de "Yet Another Markup YAML é simplesmente uma maneira amigável de adicionar metadados às suas notas. É como JSON ou XML, mas muito mais fácil de usar e entender. Vamos ver isso na prática. Muito bem, aqui estamos de volta ao nosso repositório do Obsidian. Antes de abordarmos o YAML, você precisa ir até as configurações, acessar a página do editor e garantir que a opção

"Mostrar front matter" esteja ativada. Feito isso, vamos fechar e adicionar uma anotação YAML. Para adicionar um cabeçalho YAML válido, você precisa digitar três traços, pressionar Enter e, em seguida, mais três traços. O que estiver entre eles será o seu cabeçalho YAML. Por exemplo, você pode digitar `tags:: evergreen notes` ( lembre-se de que não são permitidos espaços em tags). Você pode ver aqui à direita que já foi detectada uma nova tag chamada `evergreen notes`. Podemos também usar

um alias para ` nossa apresentação YAML`. Assim, quando pressionarmos Command + O e pesquisarmos por `nossa apresentação YAML`, ela aparecerá, pois já foi reconhecida como um alias. E podemos usar um tipo, como ` youtube`. Agora, se ativarmos o modo de pré-visualização, o Obsidian saberá que temos um cabeçalho YAML válido. Cabeçalho YAML. Embora o YAML seja fácil de usar, ele é exigente quanto à forma como você o digita. A primeira coisa a observar é que ele precisa

ser o primeiro elemento da sua nota. Se eu voltar aqui, entrar no modo de edição e digitar qualquer coisa aqui, apenas a letra "a", já é um parâmetro inválido, não funciona mais, nem sequer é reconhecido. Outro aspecto crucial é o espaçamento. Se você não tiver esse pequeno espaço aqui entre os dois pontos e o início do seu parâmetro, se você o remover e entrar no modo de visualização, ele mostrará um YAML inválido. Portanto, você sempre precisa

garantir que haja um espaço depois dos dois pontos. Uma grande vantagem do YAML é que ele avisa se seus parâmetros são inválidos caso você cometa algum erro. No modo de visualização, ele avisa se o parâmetro é inválido. Se você quiser ter várias tags ou vários aliases, precisa adicionar uma vírgula após cada um. Então, para o tipo aqui, eu não posso simplesmente adicionar outro tipo depois de " youtube", preciso primeiro colocar uma vírgula e depois adicionar meu

novo tipo. Você não precisa usar colchetes, mas eu prefiro usá-los. Coloquei um colchete de cada lado aqui, simplesmente porque prefiro visualizar os resultados nas minhas tabelas de visualização de dados linha por linha. Não se preocupe, isso fará muito mais sentido no próximo vídeo. Outra maneira válida de exibir o cabeçalho YAML é indentando cada parâmetro no formato de uma lista. Então, se eu vier aqui e remover os colchetes e a vírgula, posso colocar "youtube" e " gravação"

como arquivos separados. No entanto, não posso deixar assim, pois se deixar dessa forma, será um argumento inválido. Para corrigir isso, basta pressionar um espaço antes de cada um. Agora, temos um argumento válido. Você deve estar se perguntando por que alguns parâmetros, como aliases e tags, são exibidos aqui em metadados, enquanto outros, como o tipo, não aparecem. A razão, pelo que entendi, é que o Obsidian suporta nativamente metadados apenas para tags, aliases, classes CSS e publicação. É

por isso que você vê aliases e tags em metadados, enquanto o tipo permanece aqui no cabeçalho YAML. Agora que você sabe... Você pode implementar YAML em seus templates. Se você é novo por aqui ou precisa relembrar o que são templates, eu fiz um vídeo sobre eles e como eu os uso, e vou deixar o link aqui. Todos os meus templates têm um cabeçalho YAML. Isso não só economiza tempo, como também garante que você nunca se esqueça

de parâmetros importantes. Como você pode ver, o YAML tem três grandes vantagens em relação a anotar suas notas aleatoriamente no Obsidian: a primeira é que ele avisa quando algo está errado, mostrando uma munição inválida; a segunda é que ele deixa suas notas muito mais organizadas; e, por último, ele permite que você faça anotações com base em seus próprios parâmetros, que você pode consultar usando o DataView, que é o que vamos abordar no próximo vídeo. Então é

isso para este vídeo curtinho. Este foi um pré-requisito para o próximo vídeo, que será sobre o DataView e como eu o utilizo. Então, não se esqueça de se inscrever e nos vemos lá! Tchau!
