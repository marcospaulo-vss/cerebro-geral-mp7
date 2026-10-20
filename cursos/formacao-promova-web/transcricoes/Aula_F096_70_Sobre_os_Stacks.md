---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "6. Chatwoot"
tag: "#F096"
message_id: 98
tamanho_mb: 16.49
atualizado: 2026-10-19
---

# #F096 70. Sobre os Stacks

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `6. Chatwoot`
- **Tamanho do Arquivo Original:** `16.49 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:11] Pessoal, então agora que você já lançou o seu DNS e esperou propagar o DNS, aqui nessa aula tem um download para vocês do stack do Chatwooch.
[00:11 - 00:18] Então pessoal, para recapitular com vocês, são dois stacks, são dois serviços, eu vou ter o admin, que é a interface web dele,
[00:18 - 00:23] e eu também vou ter o sidekick, que é o trabalho em segundo plano dele.
[00:24 - 00:32] O Chatwooch, pessoal, também precisa do Minio para poder armazenar algum anexo que você recebeu nas suas mensagens.
[00:32 - 00:40] Então, por exemplo, receber um áudio da Evolution, tem que estar configurado o Minio para poder salvar o áudio lá para você.
[00:40 - 00:49] Então, os anexos, fotos, vídeos, áudios, não ficam no Chatwooch, eles vão ficar no Minio, o mesmo que a gente fez com o Typebot, tá?
[00:50 - 00:51] Isso aqui é um padrão, tá gente?
[00:52 - 00:53] E também precisa de um SMTP.
[00:54 - 00:59] O SMTP, pessoal, ele é opcional, mas eu recomendo que você coloque.
[00:59 - 01:07] Eu vou deixar para vocês o conteúdo extra aqui, de como configurar o SendGrid, para que você possa vir aqui e configurar o SendGrid, tá?
[01:07 - 01:14] Mas, eu vou recomendar para vocês utilizar o SMTP de HTTP, também vou deixar para vocês aqui o stack dele, tá?
[01:14 - 01:20] Daqui a pouquinho eu explico mais sobre ele para vocês, caso você não tenha aí um SMTP configurado,
[01:20 - 01:29] para que você possa utilizar ele e aí você vai eliminar aqui aquele problema dos provedores bloquearem o envio de e-mail, tá bom?
[01:30 - 01:39] Então, olha só, dois stacks, admin e o sidekick, que faz o trabalho de segundo plano, o Minio e o SMTP de HTTP.

---

## 📄 Transcrição Integral Contínua

Pessoal, então agora que você já lançou o seu DNS e esperou propagar o DNS, aqui nessa aula tem um download para vocês do stack do Chatwooch.
Então pessoal, para recapitular com vocês, são dois stacks, são dois serviços, eu vou ter o admin, que é a interface web dele,
e eu também vou ter o sidekick, que é o trabalho em segundo plano dele.
O Chatwooch, pessoal, também precisa do Minio para poder armazenar algum anexo que você recebeu nas suas mensagens.
Então, por exemplo, receber um áudio da Evolution, tem que estar configurado o Minio para poder salvar o áudio lá para você.
Então, os anexos, fotos, vídeos, áudios, não ficam no Chatwooch, eles vão ficar no Minio, o mesmo que a gente fez com o Typebot, tá?
Isso aqui é um padrão, tá gente?
E também precisa de um SMTP.
O SMTP, pessoal, ele é opcional, mas eu recomendo que você coloque.
Eu vou deixar para vocês o conteúdo extra aqui, de como configurar o SendGrid, para que você possa vir aqui e configurar o SendGrid, tá?
Mas, eu vou recomendar para vocês utilizar o SMTP de HTTP, também vou deixar para vocês aqui o stack dele, tá?
Daqui a pouquinho eu explico mais sobre ele para vocês, caso você não tenha aí um SMTP configurado,
para que você possa utilizar ele e aí você vai eliminar aqui aquele problema dos provedores bloquearem o envio de e-mail, tá bom?
Então, olha só, dois stacks, admin e o sidekick, que faz o trabalho de segundo plano, o Minio e o SMTP de HTTP.
