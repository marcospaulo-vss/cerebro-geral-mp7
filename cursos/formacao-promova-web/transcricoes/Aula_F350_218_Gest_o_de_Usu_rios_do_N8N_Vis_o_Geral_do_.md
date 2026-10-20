---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "17 Gestão de Usuários do N8N"
tag: "#F350"
message_id: 352
tamanho_mb: 19.64
atualizado: 2026-10-19
---

# #F350 218. Gestão de Usuários do N8N - Visão Geral do Gerenciamento de Usuários do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `17 Gestão de Usuários do N8N`
- **Tamanho do Arquivo Original:** `19.64 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:20] Olá, nesse curso eu vou mostrar para vocês como configurar o N8N no modo multi-usuário, mas é importante pessoal entender algumas coisas em relação ao multi-usuário do N8N.
[00:20 - 00:42] O primeiro ponto aqui pessoal é que você vai ter um multi-usuário onde cada usuário vai estar dentro de um silo, ou seja, não é um sistema de compartilhamento dos workflows e credenciais entre os usuários, cada usuário só vai ver os seus próprios workflows e os seus próprios credenciais, tá bom?
[00:42 - 00:53] Isso aqui é muito importante dizer pessoal, porque para quem usa o Maltic, para quem usa outros sistemas, o Chatwoot, onde você tem lá uma questão de compartilhamento no N8N não é assim.
[00:53 - 01:09] Se você pensa em oferecer o N8N para os seus clientes e os seus clientes precisam de múltiplos usuários, tem que ficar bem claro para eles isso daí, cada usuário é independente, não tem como compartilhar um workflow, uma credencial ali na versão open source.
[01:09 - 01:26] O N8N oferece uma versão paga onde você vai adquirir uma licença e vai colocar na sua instalação e aí sim vai permitir que você use esses recursos que eles chamam de Enterprise, que é para você poder gerenciar usuários, gerenciar tipos de conta, etc.
[01:26 - 01:34] Compartilhar workflow, compartilhar credencial, mas na versão gratuita, na versão open source que a gente usa, não tem esse recurso, tá?
[01:34 - 01:40] Então é muito bom ficar bem claro isso daí, tá pessoal? Não tem essa questão de gerenciamento de usuário.
[01:40 - 01:49] Outro ponto importante pessoal, quando você for criar um usuário, o N8N vai enviar um convite para ele, ele vai precisar aceitar esse convite.
[01:49 - 01:56] E aí está um problema, tá gente? Você tem que ter obrigatoriamente um SMTP configurado no seu N8N.
[01:57 - 02:02] E qual que é o problema disso? É que geralmente os provedores bloqueiam SMTP, tá?
[02:03 - 02:10] Então pessoal, a dica que eu dou para vocês é, se você usa DigitalOcean ou se você usa Hedstner ou qualquer outro provedor,
[02:10 - 02:20] o provedor que é mais aceito por padrão ali nos provedores de hospedagem é o SendGrid, que é o que eu vou usar aqui com vocês nesse curso, tá?
[02:20 - 02:24] Então eu recomendo que vocês criem uma conta no SendGrid, tá?
[02:24 - 02:28] Para que vocês possam fazer bom uso aí, tá?
[02:28 - 02:33] Eu vou deixar um vídeo para vocês aqui de como criar a sua conta no SendGrid.
[02:33 - 02:38] A dica é, pessoal, não usa um e-mail Gmail para criar a sua conta.
[02:39 - 02:44] Usa mesmo lá o seu domínio profissional aí para poder criar a conta no SendGrid, tá?
[02:44 - 02:53] Ele permite que você envie em torno de 100 mensagens gratuitas por dia, mais que o suficiente para poder enviar os logins do seu usuário.
[02:53 - 02:55] E o SendGrid é uma entrega muito boa, pessoal.
[02:55 - 03:01] Então, como é um e-mail que tem que chegar, eu recomendo que vocês usem esses provedores de ponta, tá bom?
[03:01 - 03:14] Então, no plano free mesmo, você consegue usar muito bem ali o SendGrid aí para a sua agência, para os seus clientes, para poder enviar os e-mails aí de login, os e-mails de convite do NHN.

---

## 📄 Transcrição Integral Contínua

Olá, nesse curso eu vou mostrar para vocês como configurar o N8N no modo multi-usuário, mas é importante pessoal entender algumas coisas em relação ao multi-usuário do N8N.
O primeiro ponto aqui pessoal é que você vai ter um multi-usuário onde cada usuário vai estar dentro de um silo, ou seja, não é um sistema de compartilhamento dos workflows e credenciais entre os usuários, cada usuário só vai ver os seus próprios workflows e os seus próprios credenciais, tá bom?
Isso aqui é muito importante dizer pessoal, porque para quem usa o Maltic, para quem usa outros sistemas, o Chatwoot, onde você tem lá uma questão de compartilhamento no N8N não é assim.
Se você pensa em oferecer o N8N para os seus clientes e os seus clientes precisam de múltiplos usuários, tem que ficar bem claro para eles isso daí, cada usuário é independente, não tem como compartilhar um workflow, uma credencial ali na versão open source.
O N8N oferece uma versão paga onde você vai adquirir uma licença e vai colocar na sua instalação e aí sim vai permitir que você use esses recursos que eles chamam de Enterprise, que é para você poder gerenciar usuários, gerenciar tipos de conta, etc.
Compartilhar workflow, compartilhar credencial, mas na versão gratuita, na versão open source que a gente usa, não tem esse recurso, tá?
Então é muito bom ficar bem claro isso daí, tá pessoal? Não tem essa questão de gerenciamento de usuário.
Outro ponto importante pessoal, quando você for criar um usuário, o N8N vai enviar um convite para ele, ele vai precisar aceitar esse convite.
E aí está um problema, tá gente? Você tem que ter obrigatoriamente um SMTP configurado no seu N8N.
E qual que é o problema disso? É que geralmente os provedores bloqueiam SMTP, tá?
Então pessoal, a dica que eu dou para vocês é, se você usa DigitalOcean ou se você usa Hedstner ou qualquer outro provedor,
o provedor que é mais aceito por padrão ali nos provedores de hospedagem é o SendGrid, que é o que eu vou usar aqui com vocês nesse curso, tá?
Então eu recomendo que vocês criem uma conta no SendGrid, tá?
Para que vocês possam fazer bom uso aí, tá?
Eu vou deixar um vídeo para vocês aqui de como criar a sua conta no SendGrid.
A dica é, pessoal, não usa um e-mail Gmail para criar a sua conta.
Usa mesmo lá o seu domínio profissional aí para poder criar a conta no SendGrid, tá?
Ele permite que você envie em torno de 100 mensagens gratuitas por dia, mais que o suficiente para poder enviar os logins do seu usuário.
E o SendGrid é uma entrega muito boa, pessoal.
Então, como é um e-mail que tem que chegar, eu recomendo que vocês usem esses provedores de ponta, tá bom?
Então, no plano free mesmo, você consegue usar muito bem ali o SendGrid aí para a sua agência, para os seus clientes, para poder enviar os e-mails aí de login, os e-mails de convite do NHN.
