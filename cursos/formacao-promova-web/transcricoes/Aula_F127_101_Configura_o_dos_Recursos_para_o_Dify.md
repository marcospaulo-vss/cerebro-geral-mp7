---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "8. Dify"
tag: "#F127"
message_id: 129
tamanho_mb: 19.45
atualizado: 2026-10-19
---

# #F127 101. Configuração dos Recursos para o Dify

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `8. Dify`
- **Tamanho do Arquivo Original:** `19.45 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:12] Pessoal, um ponto importante aqui, tá? Pra que vocês levem em consideração também, nos três stacks, é você definir um limite de consumo de recursos pra cada um aí das ferramentas, né?
[00:12 - 00:24] Então, tanto no web quanto no API, eu acho, pessoal, que definir uma CPU e 2 GB de memória, tá bom. Lembrar sempre, tá, gente, que isso aqui é um limite, tá? Isso aqui não é um alocamento.
[00:24 - 00:33] Então, não estou alocando memória pra poder, alocação, né? Não estou alocando memória pra poder, ele tem que ter esses 2 GB lá.
[00:33 - 00:41] Não, é que no máximo vai chegar a 2 GB, tá? 2 GB em 1, ele não aceita, tá bom? Então, tanto no web quanto no API.
[00:41 - 00:48] E no worker, pessoal, também, mas o worker, ele tende a precisar um pouco mais. Então, você começa a observar isso daí.
[00:48 - 00:57] Se você aumenta a CPU, se você aumenta a memória, é só lá no Portainer, lá naquela parte de stats do Portainer, já mostrei pra vocês aqui ao longo dos cursos, né?
[00:57 - 01:05] Como é que funciona aquilo ali. Então, chegou a 100% de memória, chegou a 100% de CPU, é a hora de vir aqui e fazer um update.
[01:05 - 01:15] Geralmente, o worker, ele vai abrir o bico primeiro. Então, você pode colocar mais recursos aqui pro worker de início do que até pelo API e pelo web.
[01:16 - 01:22] Mas é importante ter um limite, tá, gente? Limitar o sistema pra que ele não consuma tudo e trave tudo.
[01:22 - 01:26] O pior seria acontecer isso daí. O pior seria ele travar tudo, né?
[01:26 - 01:35] Então, a gente põe esse teto pra que ele não ultrapasse esse teto e não derrube a máquina como um todo e também não ultrapalhe outros serviços que estão rodando aqui na sua VPS.
[01:35 - 01:40] Então, é bom deixar aqui esse valor aqui, pessoal. Eu sempre falo, tá? É um valor inicial.
[01:40 - 01:43] É um ponto de partida só pra você poder medir.
[01:43 - 01:47] Então, Luiz, coloquei uma CPU e 2 GB. Cara, tá rodando normal aqui.
[01:47 - 01:57] Beleza, pessoal. Assim que você começar a montar mais fluxos, mais base de conhecimento, mais chamado de API, você vai nos serviços e vai alocando mais recursos pra ele, tá?
[01:57 - 02:04] Mas vamos partir de um ponto inicial pra ficar até mais fácil pra vocês tomarem as decisões aí de quando aumentar, do que aumentar.
[02:04 - 02:09] E tem a comunidade também pra que vocês possam perguntar ali e tirar as suas dúvidas.

---

## 📄 Transcrição Integral Contínua

Pessoal, um ponto importante aqui, tá? Pra que vocês levem em consideração também, nos três stacks, é você definir um limite de consumo de recursos pra cada um aí das ferramentas, né?
Então, tanto no web quanto no API, eu acho, pessoal, que definir uma CPU e 2 GB de memória, tá bom. Lembrar sempre, tá, gente, que isso aqui é um limite, tá? Isso aqui não é um alocamento.
Então, não estou alocando memória pra poder, alocação, né? Não estou alocando memória pra poder, ele tem que ter esses 2 GB lá.
Não, é que no máximo vai chegar a 2 GB, tá? 2 GB em 1, ele não aceita, tá bom? Então, tanto no web quanto no API.
E no worker, pessoal, também, mas o worker, ele tende a precisar um pouco mais. Então, você começa a observar isso daí.
Se você aumenta a CPU, se você aumenta a memória, é só lá no Portainer, lá naquela parte de stats do Portainer, já mostrei pra vocês aqui ao longo dos cursos, né?
Como é que funciona aquilo ali. Então, chegou a 100% de memória, chegou a 100% de CPU, é a hora de vir aqui e fazer um update.
Geralmente, o worker, ele vai abrir o bico primeiro. Então, você pode colocar mais recursos aqui pro worker de início do que até pelo API e pelo web.
Mas é importante ter um limite, tá, gente? Limitar o sistema pra que ele não consuma tudo e trave tudo.
O pior seria acontecer isso daí. O pior seria ele travar tudo, né?
Então, a gente põe esse teto pra que ele não ultrapasse esse teto e não derrube a máquina como um todo e também não ultrapalhe outros serviços que estão rodando aqui na sua VPS.
Então, é bom deixar aqui esse valor aqui, pessoal. Eu sempre falo, tá? É um valor inicial.
É um ponto de partida só pra você poder medir.
Então, Luiz, coloquei uma CPU e 2 GB. Cara, tá rodando normal aqui.
Beleza, pessoal. Assim que você começar a montar mais fluxos, mais base de conhecimento, mais chamado de API, você vai nos serviços e vai alocando mais recursos pra ele, tá?
Mas vamos partir de um ponto inicial pra ficar até mais fácil pra vocês tomarem as decisões aí de quando aumentar, do que aumentar.
E tem a comunidade também pra que vocês possam perguntar ali e tirar as suas dúvidas.
