---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "6. Chatwoot"
tag: "#F102"
message_id: 104
tamanho_mb: 20.36
atualizado: 2026-10-19
---

# #F102 76. Testando a Configuração com Minio

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `6. Chatwoot`
- **Tamanho do Arquivo Original:** `20.36 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:08] Pessoal, agora que já entrei aqui no painel do Chatwoot, eu vou fazer um teste, eu vou testar a integração com o Minio
[00:08 - 00:15] Então para poder validar aqui a sua instalação, eu vou fazer o seguinte, eu vou vir aqui no meu perfil, Profile Settings
[00:15 - 00:21] Aqui ó, Profile Settings, eu vou subir uma foto aqui, eu vou pôr o logo da promovo web aqui ó
[00:21 - 00:26] Essa foto aqui é para aparecer lá no Minio, tá? Então eu vou vir aqui ó, vou dar um update
[00:26 - 00:29] Deu uma mensagem ó, o perfil foi atualizado com sucesso, tá?
[00:30 - 00:35] Inclusive, deixa eu aproveitar aqui essa parte aqui ó, você pode vir aqui e colocar ele para português, tá?
[00:35 - 00:40] Então, por exemplo, vocês não precisariam fazer isso aqui lá nessa instalação, mas está aqui ó, PTBR, tá?
[00:40 - 00:48] Então, vim aqui ó, e efetivamente troquei a minha foto, essa minha foto, ela é para aparecer lá no Minio agora
[00:48 - 00:52] Eu vou abrir aqui o meu Minio, eu vou recarregar aqui o meu Minio, estava aberto já
[00:52 - 00:55] Vem aqui ó, Object Browser do seu Minio
[00:55 - 01:05] Pessoal, caso você não goste do Minio em Dark Mode, é só você vir aqui ó, Light Mode aqui ó, você vai poder deixar o seu Minio branco, tá?
[01:05 - 01:08] Pessoal, pode ver que eu salvei lá, mas ele não enviou para cá ainda ó
[01:08 - 01:12] Quem faz todo o processamento é o Sidekick
[01:12 - 01:20] Então, eu enviei a imagem para o ChatWoot, essa imagem, tá lá no volume, lembra que a gente criou um volume nele aqui?
[01:22 - 01:23] Temporariamente, é um cache ali
[01:23 - 01:30] Ou o Sidekick vai pegar essa imagem, vai processar essa imagem e vai efetivamente salvar ela aqui no Minio
[01:30 - 01:33] E aí ele troca a URL dela no ChatWoot pra mim
[01:33 - 01:37] Por isso que pode ver ó, que demora aí até um minuto pra acontecer essa troca aí ó
[01:37 - 01:40] Agora apareceu ó, agora apareceu aqui ó, dois objetos ó
[01:40 - 01:43] Então agora tá aqui, se eu vir aqui no Object Browser, ChatWoot
[01:43 - 01:52] Tá lá a pastinha ó, com certeza um desses dois arquivos aqui é a imagem que eu coloquei lá, o logo da Promovweb
[01:52 - 01:58] Então super simples, super fácil de configurar né, e tá funcionando
[01:58 - 02:04] Então qualquer MIDI agora que eu receber no ChatWoot vai ser automaticamente salva ali no Minio
[02:04 - 02:10] Lembrando né pessoal, que ele vai receber, vai pôr no volume, vai processar e vai enviar pra lá
[02:10 - 02:12] Não é em tempo real, tá bom?
[02:12 - 02:16] O ChatWoot trabalha com um Sidekick pra não ser em tempo real
[02:16 - 02:19] Então, integração do Minio tá funcionando certinho

---

## 📄 Transcrição Integral Contínua

Pessoal, agora que já entrei aqui no painel do Chatwoot, eu vou fazer um teste, eu vou testar a integração com o Minio
Então para poder validar aqui a sua instalação, eu vou fazer o seguinte, eu vou vir aqui no meu perfil, Profile Settings
Aqui ó, Profile Settings, eu vou subir uma foto aqui, eu vou pôr o logo da promovo web aqui ó
Essa foto aqui é para aparecer lá no Minio, tá? Então eu vou vir aqui ó, vou dar um update
Deu uma mensagem ó, o perfil foi atualizado com sucesso, tá?
Inclusive, deixa eu aproveitar aqui essa parte aqui ó, você pode vir aqui e colocar ele para português, tá?
Então, por exemplo, vocês não precisariam fazer isso aqui lá nessa instalação, mas está aqui ó, PTBR, tá?
Então, vim aqui ó, e efetivamente troquei a minha foto, essa minha foto, ela é para aparecer lá no Minio agora
Eu vou abrir aqui o meu Minio, eu vou recarregar aqui o meu Minio, estava aberto já
Vem aqui ó, Object Browser do seu Minio
Pessoal, caso você não goste do Minio em Dark Mode, é só você vir aqui ó, Light Mode aqui ó, você vai poder deixar o seu Minio branco, tá?
Pessoal, pode ver que eu salvei lá, mas ele não enviou para cá ainda ó
Quem faz todo o processamento é o Sidekick
Então, eu enviei a imagem para o ChatWoot, essa imagem, tá lá no volume, lembra que a gente criou um volume nele aqui?
Temporariamente, é um cache ali
Ou o Sidekick vai pegar essa imagem, vai processar essa imagem e vai efetivamente salvar ela aqui no Minio
E aí ele troca a URL dela no ChatWoot pra mim
Por isso que pode ver ó, que demora aí até um minuto pra acontecer essa troca aí ó
Agora apareceu ó, agora apareceu aqui ó, dois objetos ó
Então agora tá aqui, se eu vir aqui no Object Browser, ChatWoot
Tá lá a pastinha ó, com certeza um desses dois arquivos aqui é a imagem que eu coloquei lá, o logo da Promovweb
Então super simples, super fácil de configurar né, e tá funcionando
Então qualquer MIDI agora que eu receber no ChatWoot vai ser automaticamente salva ali no Minio
Lembrando né pessoal, que ele vai receber, vai pôr no volume, vai processar e vai enviar pra lá
Não é em tempo real, tá bom?
O ChatWoot trabalha com um Sidekick pra não ser em tempo real
Então, integração do Minio tá funcionando certinho
