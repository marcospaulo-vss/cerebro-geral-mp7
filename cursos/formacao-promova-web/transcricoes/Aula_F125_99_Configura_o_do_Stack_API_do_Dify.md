---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "8. Dify"
tag: "#F125"
message_id: 127
tamanho_mb: 46.78
atualizado: 2026-10-19
---

# #F125 99. Configuração do Stack API do Dify

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `8. Dify`
- **Tamanho do Arquivo Original:** `46.78 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:17] Para poder configurar, pessoal, agora o stack da API é mais fácil ainda, eu vou abrir aqui o web primeiro, lembra que eu configurei tudo no web, então eu fiz aqui as minhas configurações no web, das variáveis de ambiente, agora eu vou abrir o API também.
[00:17 - 00:33] O API, pessoal, ele vai seguir praticamente a mesma regra aqui do web, só que o DeFi tem uma imagem específica para a API, então eu vou ter uma imagem para o web e eu vou ter uma imagem para a API, tá?
[00:33 - 00:48] E é importante, pessoal, que vocês mantenham a versão, ele não vai funcionar se vocês não manterem a versão, então aqui está a 6.15, na API e no Worker tem que estar a 6.15, não tem choro aqui, tá?
[00:49 - 01:00] Então aqui, pessoal, na API, só ficar atento de usar a imagem da API, tá? Configurar a rede, nomear o serviço corretamente, então vai ter um DeFi só, não precisa mexer no nome dele.
[01:01 - 01:07] Luiz, vou pôr 2 DeFi, 3 DeFi, 5 DeFi, cada DeFi API tem que ter o seu nome, tá?
[01:08 - 01:11] E aqui, pessoal, lembra que eu falei para vocês que a primeira variável aqui é a mais importante?
[01:12 - 01:19] Então, tanto na web quanto na API, o mode aqui é a API, então o que você vai fazer no caso que dá a API, tá?
[01:20 - 01:24] Eu vou vir aqui e eu vou copiar tudo que está embaixo dessa variável mode.
[01:24 - 01:30] Então, pessoal, selecionar, copiar e colar, só seleciona com consciência, tá, gente?
[01:31 - 01:35] Copia certo, é embaixo do mode, tá? Não copia o mode, tá?
[01:35 - 01:41] Vamos vir aqui, vamos copiar tudinho que a gente já configurou aqui, para gastar esse tempo uma vez só,
[01:41 - 01:46] então não vai ficar tudo na hora tendo que ver cada parâmetro de um, cada parâmetro do outro, não.
[01:46 - 01:50] Eu copiei tudo, eu vou vir agora aqui, embaixo do mode e eu vou dar um Ctrl V.
[01:52 - 01:56] Pronto, tá pronto, o stack tá pronto, tá? Deixei tudo prontinho para vocês.
[01:57 - 02:02] Só é importante, pessoal, entender que tem que estar alinhado aqui, tá? Alinhado, ó.
[02:03 - 02:04] Estão todos do mesmo nível.
[02:05 - 02:08] Pode ver que o VS Code até põe aqui essa linhazinha aqui branca para a gente poder ver, ó.
[02:08 - 02:11] Tá todo mundo igual aqui, ó. Não pode estar nem para frente nem para trás, tá?
[02:12 - 02:15] Feito isso, pessoal, tem mais uma pequena modificação para fazer.
[02:15 - 02:22] Como esse aqui é o API, então lá embaixo nos meus labels eu vou colocar o meu endereço da API,
[02:22 - 02:25] que no caso aqui, ó, é de API, certo?
[02:25 - 02:26] Ó, vou vir aqui embaixo.
[02:28 - 02:34] Ó, então lá no meu web tá o endereço da web, aqui nesse API tá o endereço da API.
[02:34 - 02:36] É só mudar isso, tá, gente?
[02:36 - 02:37] De novo, faz com atenção.
[02:38 - 02:44] Esse cara aqui, ele é replicado e eu posso ter mais de uma réplica dele caso eu queira, tá, gente?
[02:45 - 02:47] Só que, primeiro, pessoal, vê se precisa.
[02:48 - 02:50] Porque ele vai carregar a aplicação, ele não é leve.
[02:51 - 02:54] Então, assim, eu vejo muita gente errar nisso daí.
[02:54 - 02:56] Já começa um negócio pequeno com réplica.
[02:57 - 02:58] Você tá gastando recurso à toa.
[02:58 - 03:01] Você precisa de replicar quando for grande, quando precisar de réplica.
[03:01 - 03:02] Senão, você só vai gastar recurso à toa.
[03:03 - 03:04] Então, usa um.
[03:04 - 03:08] A hora que você viu que, nossa, Luiz, há tantas chamadas na API aqui, cara, que um não aguenta.
[03:08 - 03:10] Aí você vem aqui e põe dois, tá, gente?
[03:10 - 03:12] No meu caso aqui, eu vou rodar no meu manager.
[03:12 - 03:15] Você pode escolher uma máquina, falei pra vocês, né?
[03:15 - 03:17] Pra poder rodar o seu DeFi.
[03:18 - 03:19] Fica a seu critério.
[03:19 - 03:22] Mas tá pronto também aqui o meu stack da API.
[03:22 - 03:24] Então, recapitulando, pessoal.
[03:24 - 03:26] Manter a versão igual.
[03:27 - 03:29] Lembrando que a imagem é diferente, mas a versão tem que ser a mesma.
[03:30 - 03:31] Manter o modo.
[03:32 - 03:33] Então, nos dois, o modo é a API.
[03:33 - 03:37] E copiar as variáveis de ambiente de um pra outro.
[03:37 - 03:40] Luiz, fiz modificações das variáveis de ambiente.
[03:40 - 03:41] Então, copia de novo.
[03:42 - 03:43] Edita sempre no web.
[03:44 - 03:47] Copia do web e cola no API, tá?
[03:47 - 03:49] Basicamente, pessoal, é isso daqui.
[03:49 - 03:52] Pra vocês configurarem aqui o stack da API.

---

## 📄 Transcrição Integral Contínua

Para poder configurar, pessoal, agora o stack da API é mais fácil ainda, eu vou abrir aqui o web primeiro, lembra que eu configurei tudo no web, então eu fiz aqui as minhas configurações no web, das variáveis de ambiente, agora eu vou abrir o API também.
O API, pessoal, ele vai seguir praticamente a mesma regra aqui do web, só que o DeFi tem uma imagem específica para a API, então eu vou ter uma imagem para o web e eu vou ter uma imagem para a API, tá?
E é importante, pessoal, que vocês mantenham a versão, ele não vai funcionar se vocês não manterem a versão, então aqui está a 6.15, na API e no Worker tem que estar a 6.15, não tem choro aqui, tá?
Então aqui, pessoal, na API, só ficar atento de usar a imagem da API, tá? Configurar a rede, nomear o serviço corretamente, então vai ter um DeFi só, não precisa mexer no nome dele.
Luiz, vou pôr 2 DeFi, 3 DeFi, 5 DeFi, cada DeFi API tem que ter o seu nome, tá?
E aqui, pessoal, lembra que eu falei para vocês que a primeira variável aqui é a mais importante?
Então, tanto na web quanto na API, o mode aqui é a API, então o que você vai fazer no caso que dá a API, tá?
Eu vou vir aqui e eu vou copiar tudo que está embaixo dessa variável mode.
Então, pessoal, selecionar, copiar e colar, só seleciona com consciência, tá, gente?
Copia certo, é embaixo do mode, tá? Não copia o mode, tá?
Vamos vir aqui, vamos copiar tudinho que a gente já configurou aqui, para gastar esse tempo uma vez só,
então não vai ficar tudo na hora tendo que ver cada parâmetro de um, cada parâmetro do outro, não.
Eu copiei tudo, eu vou vir agora aqui, embaixo do mode e eu vou dar um Ctrl V.
Pronto, tá pronto, o stack tá pronto, tá? Deixei tudo prontinho para vocês.
Só é importante, pessoal, entender que tem que estar alinhado aqui, tá? Alinhado, ó.
Estão todos do mesmo nível.
Pode ver que o VS Code até põe aqui essa linhazinha aqui branca para a gente poder ver, ó.
Tá todo mundo igual aqui, ó. Não pode estar nem para frente nem para trás, tá?
Feito isso, pessoal, tem mais uma pequena modificação para fazer.
Como esse aqui é o API, então lá embaixo nos meus labels eu vou colocar o meu endereço da API,
que no caso aqui, ó, é de API, certo?
Ó, vou vir aqui embaixo.
Ó, então lá no meu web tá o endereço da web, aqui nesse API tá o endereço da API.
É só mudar isso, tá, gente?
De novo, faz com atenção.
Esse cara aqui, ele é replicado e eu posso ter mais de uma réplica dele caso eu queira, tá, gente?
Só que, primeiro, pessoal, vê se precisa.
Porque ele vai carregar a aplicação, ele não é leve.
Então, assim, eu vejo muita gente errar nisso daí.
Já começa um negócio pequeno com réplica.
Você tá gastando recurso à toa.
Você precisa de replicar quando for grande, quando precisar de réplica.
Senão, você só vai gastar recurso à toa.
Então, usa um.
A hora que você viu que, nossa, Luiz, há tantas chamadas na API aqui, cara, que um não aguenta.
Aí você vem aqui e põe dois, tá, gente?
No meu caso aqui, eu vou rodar no meu manager.
Você pode escolher uma máquina, falei pra vocês, né?
Pra poder rodar o seu DeFi.
Fica a seu critério.
Mas tá pronto também aqui o meu stack da API.
Então, recapitulando, pessoal.
Manter a versão igual.
Lembrando que a imagem é diferente, mas a versão tem que ser a mesma.
Manter o modo.
Então, nos dois, o modo é a API.
E copiar as variáveis de ambiente de um pra outro.
Luiz, fiz modificações das variáveis de ambiente.
Então, copia de novo.
Edita sempre no web.
Copia do web e cola no API, tá?
Basicamente, pessoal, é isso daqui.
Pra vocês configurarem aqui o stack da API.
