---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "5. Typebot"
tag: "#F093"
message_id: 95
tamanho_mb: 63.82
atualizado: 2026-10-19
---

# #F093 66. Atualizando o Typebot

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `5. Typebot`
- **Tamanho do Arquivo Original:** `63.82 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:17] Pessoal, em algum momento você vai querer fazer um update do Typebot, e tanto faz se é uma mudança de versão, um upgrade de versão, ou um update ali de recurso, mais memória, mais CPU, ou alguma configuração de variável de ambiente que você fez, tá gente?
[00:17 - 00:41] Então você vai ter que vir aqui ó, e abrir o seu stack, caso você esteja mudando a versão dele, então você vai seguir pessoal, essa página que eu deixei aqui pra vocês ó, no caso do Builder, pra poder acompanhar aqui qual que é a versão do Builder, no caso do Viewer, eu também deixei pra vocês ali, o link do Docker Hub dele, pra você poder vir aqui e acompanhar as versões.
[00:41 - 00:51] Lembrando pessoal, não posso rodar Typebot com versão diferente, mudou a versão no Builder, logo em seguida vai lá e muda no Viewer também, tá?
[00:51 - 01:09] Outro recurso né, você pode mudar alguma configuração, como por exemplo SMTP ou Minion, e você pode vir aqui também e mudar limite né, dá mais memória, mais CPU, enfim, o que você fizer aqui, então por exemplo, eu posso vir aqui e falar ó, eu quero 2048, 2 GB de memória,
[01:09 - 01:34] e 2 CPUs aqui, né, então, tô montando aqui um SAS, meu Typebot vai ser bem carregado, pessoal, fez isso, é só você vir aqui e copiar o stack, você vai vir aqui no Portainer, no meu caso eu alterei o Builder né, eu vou acessar aqui o stack do Builder, editar, eu vou apagar o stack que tá lá, e eu vou colar essa nova versão no lugar.
[01:34 - 01:44] Fez isso pessoal, eu vou marcar aqui a opção Prune Services, e eu vou dar um update, então ele vai limpar o que tá rodando lá agora, e vai fazer esse update pra mim, tá?
[01:44 - 02:00] Então, no caso pessoal, como não modifiquei nada demais né, ele não fez o update, eu não modifiquei nada demais no meu stack, mas você vai ver que ele vai matar aqui ó, vai ficar como hesitated, tá vendo aqui ó, significa que o próprio Docker foi lá e pediu pro Typebot
[02:00 - 02:18] Desligar, ele desligou, e já lançou logo em seguida mais um ali, tá? Então, é bem simples pessoal, bem simples mesmo, de você poder vir aqui e atualizar o Typebot, tá gente? Lembrando sempre né, mudou a versão, mantendo os dois stacks a mesma versão, tá?
[02:18 - 02:28] Luiz, no meu caso aqui não é versão, beleza, é recurso, então vai lá e faz um recurso lá, muda lá a memória, CPU, é só você ir e alterar o seu stack

---

## 📄 Transcrição Integral Contínua

Pessoal, em algum momento você vai querer fazer um update do Typebot, e tanto faz se é uma mudança de versão, um upgrade de versão, ou um update ali de recurso, mais memória, mais CPU, ou alguma configuração de variável de ambiente que você fez, tá gente?
Então você vai ter que vir aqui ó, e abrir o seu stack, caso você esteja mudando a versão dele, então você vai seguir pessoal, essa página que eu deixei aqui pra vocês ó, no caso do Builder, pra poder acompanhar aqui qual que é a versão do Builder, no caso do Viewer, eu também deixei pra vocês ali, o link do Docker Hub dele, pra você poder vir aqui e acompanhar as versões.
Lembrando pessoal, não posso rodar Typebot com versão diferente, mudou a versão no Builder, logo em seguida vai lá e muda no Viewer também, tá?
Outro recurso né, você pode mudar alguma configuração, como por exemplo SMTP ou Minion, e você pode vir aqui também e mudar limite né, dá mais memória, mais CPU, enfim, o que você fizer aqui, então por exemplo, eu posso vir aqui e falar ó, eu quero 2048, 2 GB de memória,
e 2 CPUs aqui, né, então, tô montando aqui um SAS, meu Typebot vai ser bem carregado, pessoal, fez isso, é só você vir aqui e copiar o stack, você vai vir aqui no Portainer, no meu caso eu alterei o Builder né, eu vou acessar aqui o stack do Builder, editar, eu vou apagar o stack que tá lá, e eu vou colar essa nova versão no lugar.
Fez isso pessoal, eu vou marcar aqui a opção Prune Services, e eu vou dar um update, então ele vai limpar o que tá rodando lá agora, e vai fazer esse update pra mim, tá?
Então, no caso pessoal, como não modifiquei nada demais né, ele não fez o update, eu não modifiquei nada demais no meu stack, mas você vai ver que ele vai matar aqui ó, vai ficar como hesitated, tá vendo aqui ó, significa que o próprio Docker foi lá e pediu pro Typebot
Desligar, ele desligou, e já lançou logo em seguida mais um ali, tá? Então, é bem simples pessoal, bem simples mesmo, de você poder vir aqui e atualizar o Typebot, tá gente? Lembrando sempre né, mudou a versão, mantendo os dois stacks a mesma versão, tá?
Luiz, no meu caso aqui não é versão, beleza, é recurso, então vai lá e faz um recurso lá, muda lá a memória, CPU, é só você ir e alterar o seu stack
