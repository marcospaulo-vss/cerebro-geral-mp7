---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "3. Wordpress"
tag: "#F067"
message_id: 69
tamanho_mb: 31.9
atualizado: 2026-10-19
---

# #F067 28. Sobre a Imagem do Wordpress

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `3. Wordpress`
- **Tamanho do Arquivo Original:** `31.9 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] Pessoal, deixei para vocês aqui o stack do WordPress então, ele é um stack bem simples, o WordPress ele é um sistema bem simples, mas eu tenho que falar para vocês uma coisa também em relação ao stack do WordPress, se eu vir aqui o Docker Hub, o WordPress, vocês vão ver que ele tem a imagem oficial aqui, inclusive o WordPress também é uma imagem oficial do Docker,
[00:28 - 00:57] então, um ponto interessante, no caso de imagem oficial do Docker, é a própria equipe do Docker que mantém para vocês essa imagem funcionando, então, ponto positivo, é mantido pela própria empresa, pode ver pessoal, tem mais de um bilhão de downloads, bilhão, então realmente é um sistema muito popular, só que tem um porém pessoal, a imagem do WordPress, ela é feita para ser uma base, ela não é uma imagem feita, vamos dizer assim, para você utilizar diretamente,
[00:57 - 01:10] porque ela não tem nenhum grau de otimização, nenhum, zero, é um Apache por trás ali, zerado, normal, sem nada, é um PHP sem nenhuma biblioteca, por que pessoal?
[01:10 - 01:22] Porque você vai querer construir o seu WordPress, e um dos pontos positivos que pegam no WordPress, na questão assim, de você usar ele self-hosted, é que você pode fazer, se você souber fazer, né, o ajuste mais fino possível nele.
[01:23 - 01:32] Luiz, não manjo de otimizar servidor web, não tem essa noção, eu prefiro que você use, então, alguma hospedagem de WordPress.
[01:33 - 01:41] Luiz, já uso há muito tempo, eu quero ir para um próximo nível, de eu poder fazer o ajuste fino de cache, disso, daquilo de memória, de PHP,
[01:42 - 01:45] para poder elevar o meu WordPress para um segundo nível.
[01:46 - 01:51] Aí sim, aí é legal, pessoal, vocês darem uma atenção aí para o WordPress.
[01:52 - 01:56] Então, o que acontece, pessoal, nesse curso aqui, eu vou usar uma imagem que eu fiz do WordPress.
[01:57 - 02:07] É uma imagem aqui, uma imagem, um trabalho pessoal meu, tá, que é o Dockerpress Apache, aqui, olha, ele está disponível no GitHub, eu vou deixar o link na aula para vocês,
[02:07 - 02:10] desse repositório aqui, para vocês poderem acessar, tá bom?
[02:10 - 02:15] Nada mais é, pessoal, do que o WordPress original, com algumas pequenas modificações, tá?
[02:16 - 02:22] Mais para frente no curso, a gente vai entrar mais na parte do WordPress, eu vou explicar mais para vocês sobre essas modificações,
[02:22 - 02:28] mas, por isso que eu não vou usar a imagem original, em todo o restante do curso, é sempre a imagem original,
[02:28 - 02:32] mas no caso do WordPress, pessoal, a imagem original não convém, tá?
[02:33 - 02:40] Por ela não ter nenhum grau de otimização, por ela não ter nenhum grau ali de customização por parte do próprio WordPress também,
[02:40 - 02:43] porque, de novo, pessoal, como ele é um sistema que ele vai exigir um cuidado,
[02:44 - 02:50] eles não vão sugerir nada para vocês, eles vão dar o mínimo possível para que você faça a sua customização.
[02:50 - 02:57] Aquele do WordPress Apache ali meu, ele é justamente isso, é um Apache, eu faço alguns ajustes nele de cache,
[02:57 - 02:59] de memória, pouca coisa, né?
[03:00 - 03:02] Mas é o suficiente para poder dar uma otimização no WordPress,
[03:03 - 03:07] eu coloquei também algumas bibliotecas de imagem, para você poder gerar um thumbnail,
[03:07 - 03:09] que nem isso não tem na imagem base aqui, né?
[03:09 - 03:13] Pode ver que é uma imagem minúscula, que a gente está falando de 80 MB, né?
[03:13 - 03:18] Uma imagem, o servidor aqui, então ele tem realmente só o básico.
[03:18 - 03:23] Então, é o único curso que vai ter uma imagem diferente da original, né?
[03:23 - 03:24] E tem esse motivo, pessoal.
[03:24 - 03:28] E você, eu acho que é importante que caso você trabalhe com o WordPress,
[03:28 - 03:32] queira se especializar em um WordPress, e a gente vai ter esse conteúdo para o meu voo também,
[03:32 - 03:35] também, é interessante entender que parte desde o servidor.
[03:36 - 03:40] Então, não é só você saber fazer site, é você também otimizar o servidor.
[03:40 - 03:45] E aí, conta como ponto positivo para o WordPress self-hosted, né?
[03:45 - 03:49] Porque você vai conseguir elevar muito o nível dele, o nível de desempenho dele,
[03:50 - 03:52] controle de cache, a nível desse servidor.
[03:52 - 03:55] Isso aí é um bait diferencial para você, para você poder alavancar.
[03:55 - 03:57] Então, só fica essa ressalva, tá?
[03:57 - 04:02] Se você quiser utilizar essa imagem original, você pode utilizar sem problema nenhum, tá?
[04:02 - 04:03] Não tem problema nenhum.
[04:03 - 04:07] Esse meu aqui, ele tem alguns ajustes que vão ajudar você no dia a dia aí.

---

## 📄 Transcrição Integral Contínua

Pessoal, deixei para vocês aqui o stack do WordPress então, ele é um stack bem simples, o WordPress ele é um sistema bem simples, mas eu tenho que falar para vocês uma coisa também em relação ao stack do WordPress, se eu vir aqui o Docker Hub, o WordPress, vocês vão ver que ele tem a imagem oficial aqui, inclusive o WordPress também é uma imagem oficial do Docker,
então, um ponto interessante, no caso de imagem oficial do Docker, é a própria equipe do Docker que mantém para vocês essa imagem funcionando, então, ponto positivo, é mantido pela própria empresa, pode ver pessoal, tem mais de um bilhão de downloads, bilhão, então realmente é um sistema muito popular, só que tem um porém pessoal, a imagem do WordPress, ela é feita para ser uma base, ela não é uma imagem feita, vamos dizer assim, para você utilizar diretamente,
porque ela não tem nenhum grau de otimização, nenhum, zero, é um Apache por trás ali, zerado, normal, sem nada, é um PHP sem nenhuma biblioteca, por que pessoal?
Porque você vai querer construir o seu WordPress, e um dos pontos positivos que pegam no WordPress, na questão assim, de você usar ele self-hosted, é que você pode fazer, se você souber fazer, né, o ajuste mais fino possível nele.
Luiz, não manjo de otimizar servidor web, não tem essa noção, eu prefiro que você use, então, alguma hospedagem de WordPress.
Luiz, já uso há muito tempo, eu quero ir para um próximo nível, de eu poder fazer o ajuste fino de cache, disso, daquilo de memória, de PHP,
para poder elevar o meu WordPress para um segundo nível.
Aí sim, aí é legal, pessoal, vocês darem uma atenção aí para o WordPress.
Então, o que acontece, pessoal, nesse curso aqui, eu vou usar uma imagem que eu fiz do WordPress.
É uma imagem aqui, uma imagem, um trabalho pessoal meu, tá, que é o Dockerpress Apache, aqui, olha, ele está disponível no GitHub, eu vou deixar o link na aula para vocês,
desse repositório aqui, para vocês poderem acessar, tá bom?
Nada mais é, pessoal, do que o WordPress original, com algumas pequenas modificações, tá?
Mais para frente no curso, a gente vai entrar mais na parte do WordPress, eu vou explicar mais para vocês sobre essas modificações,
mas, por isso que eu não vou usar a imagem original, em todo o restante do curso, é sempre a imagem original,
mas no caso do WordPress, pessoal, a imagem original não convém, tá?
Por ela não ter nenhum grau de otimização, por ela não ter nenhum grau ali de customização por parte do próprio WordPress também,
porque, de novo, pessoal, como ele é um sistema que ele vai exigir um cuidado,
eles não vão sugerir nada para vocês, eles vão dar o mínimo possível para que você faça a sua customização.
Aquele do WordPress Apache ali meu, ele é justamente isso, é um Apache, eu faço alguns ajustes nele de cache,
de memória, pouca coisa, né?
Mas é o suficiente para poder dar uma otimização no WordPress,
eu coloquei também algumas bibliotecas de imagem, para você poder gerar um thumbnail,
que nem isso não tem na imagem base aqui, né?
Pode ver que é uma imagem minúscula, que a gente está falando de 80 MB, né?
Uma imagem, o servidor aqui, então ele tem realmente só o básico.
Então, é o único curso que vai ter uma imagem diferente da original, né?
E tem esse motivo, pessoal.
E você, eu acho que é importante que caso você trabalhe com o WordPress,
queira se especializar em um WordPress, e a gente vai ter esse conteúdo para o meu voo também,
também, é interessante entender que parte desde o servidor.
Então, não é só você saber fazer site, é você também otimizar o servidor.
E aí, conta como ponto positivo para o WordPress self-hosted, né?
Porque você vai conseguir elevar muito o nível dele, o nível de desempenho dele,
controle de cache, a nível desse servidor.
Isso aí é um bait diferencial para você, para você poder alavancar.
Então, só fica essa ressalva, tá?
Se você quiser utilizar essa imagem original, você pode utilizar sem problema nenhum, tá?
Não tem problema nenhum.
Esse meu aqui, ele tem alguns ajustes que vão ajudar você no dia a dia aí.
