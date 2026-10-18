# [Vídeo 14 de 31] How To Create a Movie Database in Obsidian

- **Posição na Playlist:** Vídeo 14 de 31
- **Título Original:** How To Create a Movie Database in Obsidian
- **URL do Vídeo:** https://www.youtube.com/watch?v=t-hKCgGhQuk
- **ID do YouTube:** `t-hKCgGhQuk`
- **Idioma da Legenda:** Português (pt / pt-BR)
- **Tempo de Extração:** 4.02s

---

## 📝 Transcrição Completa em Português

Agora que conhecemos o DataView, há muitas coisas legais que podemos fazer com ele, e construir nosso próprio banco de dados de filmes é apenas o primeiro de muitos que virão. Neste vídeo, partirei do princípio de que você já sabe como trabalhar com o DataView. Caso contrário, certifique-se de assistir aos meus dois vídeos anteriores, um sobre YAML e o outro sobre DataView, antes de começarmos. Tudo o que farei é uma ilustração em vídeo de um guia feito

por Stefan. No entanto, adaptei algumas das instruções do guia dele para se adequarem às minhas preferências pessoais. Stefan, caso você ainda não o conheça, é o criador do tema mais popular atualmente no Obsidian, chamado Minimal Theme. Ele é um membro ativo e valioso da comunidade Obsidian. Coloquei o link para o guia dele, onde você pode encontrá-lo, e o link para comprar um café para ele na descrição abaixo. Neste momento, alguns de vocês que estão assistindo podem

estar se perguntando por que se dar ao trabalho. Bem, por três razões: a primeira é que eu anoto os bons filmes que assisto. Muitas vezes, encontro conexões entre filmes e outras partes do meu acervo, especialmente documentários; a segunda A grande vantagem é a maior capacidade de personalização. Se você usa o IMDb, fica preso aos filtros e parâmetros deles, enquanto que, ao criar seu próprio banco de dados, você tem total liberdade para filtrar e categorizar seus filmes

de todas as maneiras imagináveis. Em terceiro lugar, temos a privacidade e a longevidade. Se você depende do IMDb ou de terceiros para manter seu banco de dados, você não é o dono desses dados e depende totalmente desse serviço para manter suas informações seguras. Muito bem, agora vamos falar sobre os requisitos. Há alguns requisitos, mas vou explicar todos eles do começo ao fim, usando o Obsidian Vault, que temos usado ao longo da série. A primeira coisa que

precisamos fazer é ativar o plugin principal de modelos do Obsidian. Então, vamos aqui, Configurações &gt; Plugins principais e vamos procurar por "Templates". O meu já está ativado; expliquei os modelos do Obsidian no vídeo sobre modelos. Basta adicionar uma pasta "templates", então a nossa está aqui. Depois, você vai até a página do plugin de modelos e tudo o que precisa fazer é indicar onde seus modelos estão localizados. O próximo requisito é ter o plugin DataView instalado, que...

Você está assistindo a isso, então presumo que já esteja. Em seguida, precisamos adicionar o plugin Quick Ads. Vamos fazer isso: plugins da comunidade, navegar até Quick Ads, instalar e ativar. Depois, precisamos obter uma chave de API do OMDB. Deixei o link na descrição. Ao clicar, você será redirecionado para este site. Basta clicar em "Gratuito" ou "Patreon" (se quiser contribuir), inserir seu e-mail e nome e clicar em " Enviar". Você receberá um e-mail com sua chave de

API do OMDB. Guarde-a, pois você precisará dela nos próximos passos deste vídeo. Agora, precisamos de um script. Novamente, deixei o link na descrição abaixo, retirado diretamente do site do Stefan. Ao clicar, ele terá esta aparência. Você pode salvá-lo e nomeá-lo como ".gs". Vou colocá-lo no smac como um marcador, mas ele precisa ser movido para dentro da pasta onde o Obsidian está instalado. Por enquanto, vou salvá-lo aqui. Basta trazer minha pasta raiz do Mastering Obsidian e vou

criar outra pasta chamada " scripts". Vou colocar o arquivo movies.js dentro da pasta "scripts". Por último, embora não seja obrigatório, este fluxo de trabalho funciona melhor com o tema minimalista do Stefan, então vou instalá-lo aqui também. Vou em " Aparência" &gt; " Gerenciar" e, sim, ele está aqui, como o tema mais baixado. Agora precisamos criar um modelo para o script usar. Isso é para que, toda vez que acionarmos o script, ele saiba o que procurar, como

o título do filme, o elenco, a classificação do IMDb, etc. Stefan nos forneceu um modelo de exemplo que você pode encontrar no site dele. Fiz algumas modificações e você pode encontrar as minhas na descrição abaixo. Podemos então copiar e colar na nossa pasta de modelos. Vou criar uma nova nota aqui e intitulá-la "Novo modelo de filme". Agora vou copiar e colar meu modelo do meu cofre principal e vamos analisar as pequenas modificações que fiz em comparação

com o modelo do Stefan em instantes. Ok, então agora... Vou acessar a página do plugin Quick Ads aqui, em Configurações &gt; Adição Rápida, e vou em Gerenciar Macros. Vou dar um nome a ela, vou chamá-la de "Pesquisar Filme", e vou adicionar a macro. Podemos então vir aqui para Configurar. Agora vou aqui em Scripts do Usuário, vou clicar e ele encontrará o script do filme que adicionamos no capítulo de requisitos deste vídeo. Então vou clicar nele e

depois em Adicionar. Agora, ao lado, vemos uma pequena engrenagem. Vou clicar nela e agora ele vai nos pedir minha chave de API do OMDB. Agora podemos inserir a chave de API que obtivemos anteriormente e podemos fechar esta janela. Agora vamos clicar aqui em Modelos e vou clicar na engrenagem ao lado. Vamos fornecer um caminho para o modelo onde nosso novo modelo de filme será salvo. Vou habilitar o formato de nome de arquivo e vou colar isso

aqui. Você pode obter isso na descrição abaixo. Tudo isso significa... O título do filme que você adicionar também será o nome do arquivo. Vou ativar a opção de criação de pasta, pois quero que todos os meus filmes fiquem na mesma pasta. Vou definir o caminho, por exemplo, " filmes", e clicar em "Adicionar". Vou deixar o restante como padrão. Agora, vamos fechar todas essas janelas pop-up, voltar para as configurações de adição rápida e selecionar "Modelo". Vou alterar

para "Macro" e dar um nome. Vou usar " Adicionar Filme", ​​mas você pode escolher o que quiser. Depois, clique em "Adicionar Escolha" e no ícone de engrenagem. Verifique se está escrito "Pesquisar Filme". Se estiver, está tudo certo. Por fim, precisamos ativar o ícone de raio. Ele permite usar a paleta de comandos para executar o script. Vamos tentar: vou pressionar Command + P para abrir a paleta de comandos, selecionar "Adicionar Filme" e adicionar "Duna 2021". Parece que

foi adicionado. Filmes: Vejo que Duna foi adicionado e várias outras coisas foram completadas automaticamente. Então, vamos construir nosso banco de dados. Adicionei cinco dos meus filmes favoritos dos últimos 10 anos à nossa pasta de filmes: Parasita, Prisioneiros, Ilha do Medo, O Pai e O Hóspede Invisível, um filme espanhol muito subestimado. Se você ainda não assistiu, definitivamente deveria. Agora, vamos configurar nossa tabela de visualização de dados. Vou chamá-la de "Filmes Favoritos". Stefan forneceu sua própria tabela de

visualização de dados de exemplo e eu fiz algumas pequenas modificações. Vou deixar ambas as tabelas na descrição abaixo. Vamos usar a minha por enquanto. Ok, então, esta é a aparência da minha consulta de visualização de dados. Há três diferenças entre a minha e a do Stefan: a minha está puxando da pasta de filmes, como você pode ver aqui com as aspas, enquanto a do Stefan está puxando da hashtag "filmes". Fiz isso simplesmente porque não quero marcar

meus filmes, mas se você quiser fazer isso, fique à vontade para usar o que o Stefan fez. A segunda alteração é que adicionei o gênero aqui e, por último, esta pequena linha onde consta o status "concluído". Isso faz sentido para o meu fluxo de trabalho porque, se você acessar meus modelos e o novo modelo de filme, verá que adicionei uma variável de status aqui. Então, se voltarmos à página de filmes favoritos e entrarmos no modo de

visualização, não encontraremos nenhum resultado, pois ainda não marquei nenhum dos filmes. Nesse caso, esta consulta específica busca o status "concluído". Como já assisti a todos esses filmes, vou marcá-los com "concluído" aqui no status. Conforme faço isso, volto e atualizo a página. Agora, tenho o filme "Parasita" aqui, que já concluí. Vou fazer o mesmo para os outros. Agora, se voltarmos ao banco de dados e o atualizarmos, ele não mostrará todos os filmes. Você pode notar que a

classificação está em branco, pois ainda não atribuímos uma classificação. Esta consulta aqui está buscando dados do IMDb, então podemos acessar cada filme e atribuir uma classificação. Aqui, adicionando um 10, você pode ver que nossa classificação foi refletida aqui. Então, você deve estar se perguntando por que eu tenho uma variável de status no cabeçalho YAMO. É porque eu gosto de ter minha lista de filmes para assistir aqui no Obsidian. Se copiarmos e colarmos esta tabela de visualização

de dados daqui na lista de filmes para assistir e eu simplesmente mudar de "Concluído" para "Para assistir", o sistema não tentará buscar dados de todos os filmes que têm um cabeçalho YAMO "Para assistir". Assim, agora temos um filme que todo mundo já viu, menos eu, que é todo mundo em todos os lugares ao mesmo tempo. Então, eu venho aqui, adiciono e agora ele está aqui na pasta "Filmes". Vou clicar nele e definir o status como "Para

assistir". Agora, quando eu acessar minha lista de filmes para assistir e atualizá-la, terei este filme que todo mundo já viu me esperando. Ok? Então, a maneira como eu uso isso é a seguinte: se eu tiver uma recomendação de filme, seja de um amigo ou se eu vi em algum lugar online, eu posso simplesmente ir ao meu cofre, adicionar o filme e marcá-lo como "Para assistir". E sempre que eu quiser assistir a um filme, posso vir aqui

e navegar por gênero. Ou classificação, ou diretor, e você entendeu. Digamos que eu assisti ao filme e ele já estava na minha lista de filmes assistidos. Então, eu simplesmente clico no filme, mudo o status de "Para assistir" para "Concluído", dou uma classificação e aproveito para fazer anotações. Você também pode adicionar quaisquer prompts que desejar ao seu modelo aqui. Neste caso, em nossos modelos, em um novo modelo de filme, temos apenas alguns cabeçalhos Yemo e um resumo

da trama, mas também podemos adicionar vários prompts aqui. Assim, quando chegar a hora de escrever a resenha, você saberá exatamente o que escrever. E você pode personalizar isso da maneira que quiser. Por exemplo, podemos voltar aqui ao nosso novo modelo de filme e adicionar "Recomendado por". Vou excluir o convidado invisível, adicioná-lo novamente e agora temos uma opção de "Recomendar compra". Você pode dizer que recomendo, sério, por favor, assista, e definimos o status como "Assistindo". Agora, vamos

para a nossa lista de filmes assistidos e adicionamos " Recomendado por", atualizamos e agora temos uma coluna "Recomendado por". Da mesma forma, eu adaptei. Adaptei o fluxo de trabalho do Stefan para algo que se encaixa melhor em mim. Fique à vontade para modificá-lo e adaptá-lo às suas necessidades, ou, se o que eu apresentei aqui funcionar para você, simplesmente use-o. Você sempre pode alterá-lo e adaptá-lo mais tarde, o que é uma das muitas vantagens do software. Mais

uma vez, um enorme agradecimento ao Stefan pelo seu trabalho. Compre um café para ele! O link está na descrição abaixo. É isso por hoje, pessoal. Obrigado por assistir e até o próximo vídeo! Tchau!
