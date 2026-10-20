---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "16 Upgrade e Manutenção do N8N  (Devops)"
tag: "#F348"
message_id: 350
tamanho_mb: 15.26
atualizado: 2026-10-19
---

# #F348 216. Reset da Gestão de Usuários do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `16 Upgrade e Manutenção do N8N  (Devops)`
- **Tamanho do Arquivo Original:** `15.26 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:27] Pessoal, um outro comando que salva a gente direto é a questão do seu usuário esquecer a senha, você criou lá um usuário para ele, ele perdeu lá o usuário, perdeu a senha e não tem um SMTP configurado, ele não consegue resetar a senha dele, é comum demais acontecer isso daí, pessoal.
[00:27 - 00:42] Então tem aqui ó, esse comandinho, N8N user-management.reset, esse cara pessoal vai apagar todos os usuários que tem no seu N8N, tá?
[00:42 - 00:55] Então se você tem o N8N configurado com SMTP, você não precisa usar esse comando aqui, porque você consegue utilizar ou recuperar a senha para o usuário seu poder criar uma senha nova.
[00:55 - 01:02] E por que você não pode usar esse daqui, pessoal? Porque ele vai apagar todos os usuários e aí bagunça tudinho o seu N8N.
[01:02 - 01:08] Caso você tenha o N8N, que eu acho que é a maioria, né? Com um usuário só, aí beleza.
[01:09 - 01:12] O que vai acontecer, pessoal? Deixa eu limpar aqui para vocês verem.
[01:12 - 01:38] A hora que eu rodar esse cara, vamos rodar aqui ó, N8N user-management.reset, a hora que eu for abrir o meu N8N, ele vai voltar para mim, quer ver ó, ele vai voltar para mim no estado, que é o user-management.reset, para você poder recriar os usuários lá.
[01:38 - 01:45] Tá, gente? Então esse cara aqui ajuda bastante, porque você vai poder recriar o seu usuário através da telinha.
[01:45 - 01:48] Ele passa de novo pelo processo de setup, tá bom?
[01:48 - 01:54] Então, lembrando, pessoal, se você tem mais usuários, não usa de jeito nenhum isso daqui.
[01:55 - 02:08] Se você tem o SMTP, você consegue configurar o SMTP para ele poder resetar a senha, mas se não der para usar o SMTP, ou se está na correria, o cara está te enchendo ali, tem essa situação que é um pouco mais drástica,
[02:08 - 02:19] que é ele resetar ali o usuário e você conseguir acessar a interface do N8N de novo aí com esse usuário, recriar o usuário para poder acessar a interface do N8N, tá?
[02:20 - 02:24] Então, é uma dica de ouro também, pessoal, já me livrou de muitos problemas isso daqui, tá?

---

## 📄 Transcrição Integral Contínua

Pessoal, um outro comando que salva a gente direto é a questão do seu usuário esquecer a senha, você criou lá um usuário para ele, ele perdeu lá o usuário, perdeu a senha e não tem um SMTP configurado, ele não consegue resetar a senha dele, é comum demais acontecer isso daí, pessoal.
Então tem aqui ó, esse comandinho, N8N user-management.reset, esse cara pessoal vai apagar todos os usuários que tem no seu N8N, tá?
Então se você tem o N8N configurado com SMTP, você não precisa usar esse comando aqui, porque você consegue utilizar ou recuperar a senha para o usuário seu poder criar uma senha nova.
E por que você não pode usar esse daqui, pessoal? Porque ele vai apagar todos os usuários e aí bagunça tudinho o seu N8N.
Caso você tenha o N8N, que eu acho que é a maioria, né? Com um usuário só, aí beleza.
O que vai acontecer, pessoal? Deixa eu limpar aqui para vocês verem.
A hora que eu rodar esse cara, vamos rodar aqui ó, N8N user-management.reset, a hora que eu for abrir o meu N8N, ele vai voltar para mim, quer ver ó, ele vai voltar para mim no estado, que é o user-management.reset, para você poder recriar os usuários lá.
Tá, gente? Então esse cara aqui ajuda bastante, porque você vai poder recriar o seu usuário através da telinha.
Ele passa de novo pelo processo de setup, tá bom?
Então, lembrando, pessoal, se você tem mais usuários, não usa de jeito nenhum isso daqui.
Se você tem o SMTP, você consegue configurar o SMTP para ele poder resetar a senha, mas se não der para usar o SMTP, ou se está na correria, o cara está te enchendo ali, tem essa situação que é um pouco mais drástica,
que é ele resetar ali o usuário e você conseguir acessar a interface do N8N de novo aí com esse usuário, recriar o usuário para poder acessar a interface do N8N, tá?
Então, é uma dica de ouro também, pessoal, já me livrou de muitos problemas isso daqui, tá?
