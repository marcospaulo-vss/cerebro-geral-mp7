# [Vídeo 15 de 31] Building A Book Library In Obsidian

- **Posição na Playlist:** Vídeo 15 de 31
- **Título Original:** Building A Book Library In Obsidian
- **URL do Vídeo:** https://www.youtube.com/watch?v=7PFFJlyiv28
- **ID do YouTube:** `7PFFJlyiv28`
- **Idioma da Legenda:** Português (pt / pt-BR)
- **Tempo de Extração:** 3.30s

---

## 📝 Transcrição Completa em Português

Hoje vamos construir nosso próprio banco de dados de livros no Obsidian. Neste vídeo, partirei do princípio de que você conhece e entende YAML, assim como o DataView. Caso contrário, certifique-se de assistir a estes vídeos antes de assistir a este. Construir um banco de dados de livros é muito mais simples do que no vídeo anterior, onde construímos um banco de dados de filmes. Aqui, tudo o que você realmente precisa é do plugin Book Search e do DataView.

Então, vamos começar. Certo? Aqui estamos no nosso repositório Mastering Obsidian Vault, e isto aqui é o que estávamos fazendo no último vídeo. Se isso lhe parece interessante, não deixe de experimentar. Os requisitos são, como eu disse, o plugin Book Search e o plugin DataView. Eu já tenho o DataView instalado, então vou aqui para a seção de plugins da comunidade, navegar e procurar por Book Search. Vou instalá-lo e habilitá-lo. Este plugin é como um dois em um:

ele executa um script e aplica um modelo, tudo no mesmo plugin. É muito bem desenvolvido. Depois de abri-lo, você precisa indicar ao Book Search onde deseja que ele seja salvo. Então, vou adicionar a pasta "livros" aqui. Vou chamá-la de " livros". Vou voltar, selecionar "livros" e, em seguida, "novo nome de arquivo". Vou digitar "título". Isso significa que o título do livro também será o nome do arquivo. Você pode deixar o resto como está, mas se não

alterar nada, todas as informações padrão serão adicionadas. Vamos testar. Vou sair, pressionar Command + P, ir em " busca de livros" e adicionar "Ego is the Enemy", de Ryan Holiday. Seleciono este livro e, como você pode ver, ele foi adicionado à nossa pasta "livros". Agora, como você pode ver, várias coisas foram adicionadas aqui. Pessoalmente, não me importo com esses dois valores aqui. Também quero ter meus próprios valores como cabeçalhos YAML, então quero minha classificação, quero um

cabeçalho YAML de status para que eu possa atribuir como lido ou concluído e, por último, se for um livro... Eu li que também quero um cabeçalho YAML indicando a data em que terminei o livro, e não se preocupe, tudo isso fará sentido no próximo capítulo deste vídeo. Então, vamos voltar às configurações de busca de livros e, aqui, quando diz "usar o padrão do Matter", vamos desativar. Vou copiar e colar isso do meu arquivo principal, que você

pode encontrar na descrição abaixo. É tudo muito simples: basta definir o título do livro no cabeçalho YAML, o nome do autor no autor, a categoria no nome do autor e aqui embaixo, na parte inferior, temos classificação, data, classificação e status. Todos esses campos estão vazios porque vamos atribuir valores a eles. Vamos tentar novamente. Vou excluir isso aqui e adicionar "ego" como o inimigo. Como você pode ver, já está bem melhor. Não temos mais aqueles dois valores

que não nos interessavam, e temos um cabeçalho de classificação, data, classificação e status. Certo? Agora, vamos construir nosso banco de dados de livros. Podemos chamá-lo de... Vamos chamar de "Livros Favoritos", ok? Agora vou copiar e colar uma consulta do DataView do meu cofre principal e vamos ver o que isso significa. Se parecer complicado e confuso, assista ao meu vídeo sobre DataView. Vamos analisar essa consulta. Tudo o que estou dizendo ao DataView é que quero uma tabela,

que quero "Autor" como cabeçalho e que esteja em maiúsculas. Então, digito " autor" com "A" maiúsculo, como expliquei no vídeo. Aqui está a capa, ok? A capa tem o valor "100". Isso indica o tamanho desejado. Se diminuirmos o tamanho, a imagem da capa ficará menor; se aumentarmos, ficará maior. E queremos que seja "capa", também em maiúsculas. Depois, "categoria de páginas" como "gênero". Isso significa que quero que seja exibido como gênero e não categoria, mesmo sendo exatamente

a mesma coisa. E também quero minha avaliação pessoal como cabeçalho. Queremos que seja extraído de "livros", e essas aspas aqui significam que... Quero que seja da pasta de livros, que fica bem aqui. Eu gosto de ter um banco de dados de livros favoritos para os livros que li e gostei, e também gosto de ter uma lista separada para ler. É para isso que serve esta linha aqui. Então, esta linha aqui, onde contém o status "completo", significa

que está procurando por um status "completo". Se eu voltar aqui para a tabela de visualização de dados e entrar no modo de pré-visualização, não teremos nenhum resultado. Mas se eu vier aqui e digitar "completo" e depois voltar e atualizar, veremos que é igual a "The Enemy" de Ryan Holiday. Como eu disse antes, você pode alterar este valor aqui para ser maior ou menor, dependendo do que você quiser. 100 é um bom tamanho para mim, então vou

deixar assim. Agora, vou adicionar rapidamente cinco livros que eu gosto para que esta lista fique um pouco mais completa. Vou colocar todos eles como "completos". Agora temos um banco de dados bem pequeno aqui e a classificação está vazia, mas podemos vir aqui e adicionar classificação. Eu tenho um atalho aqui para o comando cinco para cinco estrelas, que é o que Já vimos isso no vídeo sobre visualização de dados, e vamos adicionar várias estrelas a esses livros.

Você pode personalizar isso como quiser, mas, como eu disse, também quero ter uma lista de leitura. Então, podemos adicionar uma nova página aqui, que podemos chamar de "Lista de Leitura". Tudo o que preciso fazer é copiar e colar esta consulta de "Livros Favoritos" na " Lista de Leitura" e fazer uma pequena alteração: em vez de "Concluído", coloquei "Solicitar Leitura". Sim, não haverá nenhum resultado. Mas se mudarmos algo aqui de "Status: Concluído" para "Solicitar Leitura", o livro

aparecerá na nossa lista de leitura. Agora, digamos que eu acessei minha lista de leitura e li "The Shallows". Posso simplesmente alterar o status para "Concluído", a data de leitura (vamos supor que foi hoje), adicionar minha avaliação e fazer anotações. Você também pode adicionar quaisquer prompts que desejar dentro do plugin de busca de livros. Se você voltar aqui, verá que estávamos explorando apenas o texto para inserir no front matter. Há também uma opção de texto para inserir

no conteúdo. Podemos escolher e inserir nossos modelos aqui. Você tem prompts que normalmente usa para suas resenhas de livros, como " resuma o livro em três frases" e depois outro prompt, outro prompt. Você pode então vir aqui para a busca de livros e adicionar algo aleatório para ver como funciona. Aqui você já vê um livro resumido em três frases e um prompt, depois outro. Então você tem esses prompts aqui esperando por você, e tudo isso é

feito dentro do plugin de busca de livros. Há outra coisa que eu gosto muito de fazer, que é uma página de autor. Então, vamos criar uma. Para isso, você só precisa do plugin Obsidian Score Templates. Vamos até a pasta de templates e adicionar um novo template. Vamos chamá-lo de "novo template de autor". Aqui, no cabeçalho YAML, também terei uma tag para o autor, porque quero que cada autor tenha uma tag de autor. Também adicionarei um cabeçalho

de gênero para saber qual é o gênero principal do autor. Vou fechar isso e criar nossa consulta de visualização de dados. A consulta de visualização de dados será... É muito simples, vai ficar assim. Na verdade, tudo isso é apenas um espaço reservado. Queremos uma tabela para autor, data e classificação, mas o importante é o autor. Depois, temos um espaço em branco. Então, tudo isso é apenas um espaço reservado. Vamos ver, temos um livro do Ryan Holiday

ali. Vamos fingir que estamos criando uma página para o novo autor, Ryan Holiday. Aqui, vou pressionar Command + P, ir em Modelos, Inserir e Novo Modelo de Autor. Agora está aqui, esperando que digitemos " Ryan Holiday". Depois disso, temos os livros dele aqui. A data está vazia porque eu não inseri uma data para este livro específico. E o melhor de tudo é que isso sempre atualiza automaticamente. Então, se adicionarmos um novo livro do Ryan Holiday, como

"The Daily Stoic", e clicarmos nele, voltamos para a página do Ryan Holiday e temos " The Daily Stoic" aqui. Você pode personalizar a página de novo autor, assim como a página de livros favoritos, da maneira que quiser. Essa é a beleza do Obsidian. Certo, pessoal? É isso. Se você gostou deste vídeo, não deixe de assistir a este também, você provavelmente vai gostar. Ou, se você já assistiu ao outro, talvez queira experimentar este.
