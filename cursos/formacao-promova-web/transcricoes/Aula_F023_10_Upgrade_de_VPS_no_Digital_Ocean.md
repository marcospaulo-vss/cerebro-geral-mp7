---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "2. Digital Ocean"
tag: "#F023"
message_id: 25
tamanho_mb: 54.72
atualizado: 2026-10-19
---

# #F023 10. Upgrade de VPS no Digital Ocean

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `2. Digital Ocean`
- **Tamanho do Arquivo Original:** `54.72 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:13] Pessoal, em algum momento você vai precisar fazer um upgrade da sua máquina, então você com o tempo, inevitavelmente você vai ter que passar por esse processo e o DigitalOcean torna esse processo bem fácil.
[00:13 - 00:27] É importante lembrar pessoal que no DigitalOcean eu também posso fazer um upgrade só de memória e RAM e que vai permitir que eu faça depois um downgrade, caso necessário, durante um lançamento ou num período que eu vou ter um tráfego muito grande no meu site.
[00:28 - 00:35] E também pessoal, se eu fizer um upgrade de disco, eu não consigo fazer um downgrade, é um padrão da indústria também isso daí, tá?
[00:36 - 00:46] Então aqui eu vou acessar aqui uma máquina, vou pegar aqui uma máquina de banco de dados, vou clicar aqui, banco de dados, eu vou ter aqui a opção de resize.
[00:47 - 00:57] Aqui em resize pessoal, olha só que legal né, eu vou ter a opção CPU e RAM only, ou seja, eu vou poder fazer o upgrade e o downgrade, CPU, disco e RAM.
[00:57 - 01:01] Aqui eu não tenho a opção de downgrade, tá? Eu só vou fazer o upgrade.
[01:01 - 01:09] Então aqui pessoal, eu posso vir aqui e escolher diversos tipos de máquina que o DigitalOcean me oferece para poder trocar.
[01:09 - 01:15] Então assim, tem bastante opção aqui para você poder escolher, para você poder fazer o upgrade, tá?
[01:15 - 01:22] Lembrando sempre pessoal, que para você poder efetivar o seu upgrade, você vai ter que vir aqui e desligar a sua máquina.
[01:22 - 01:27] Desliga a sua máquina e você vai poder efetivamente fazer o upgrade dela.
[01:27 - 01:31] Depois você desliga e faz um downgrade caso necessário, tá?
[01:31 - 01:36] Mas sempre pessoal, tem que ficar bem fixo na cabeça de vocês, bem claro para vocês, que não tem como fazer o downgrade,
[01:37 - 01:40] caso vocês façam o upgrade do disco, tá?
[01:41 - 01:46] Então bem simples, bem fácil, pode ver, eu desliguei a máquina, então o botãozinho aqui habilitou para mim, né?
[01:47 - 01:51] Então eu posso vir aqui e escolher uma que mais me atende, vou apertar o resize, ele vai fazer.
[01:51 - 01:54] Pessoal, é uma operação que demora, tá? Assim como na RET, a gente também demora.
[01:55 - 02:01] Então faz isso no horário que você sabe, planejado, que você sabe que você pode ficar fora do ar naquele momento,
[02:01 - 02:04] que não vai ter problema, um final de semana, um dia de noite, um dia de madrugada, não sei.
[02:05 - 02:12] Cada um aí tem uma estratégia de backup, mas entenda, vai ficar fora do ar por um tempo, pelo menos ali, ó, vamos chutar uns 5 minutos.
[02:13 - 02:16] Então esteja preparado para poder ficar fora do ar por 5 minutos, tá pessoal?
[02:16 - 02:21] Então tem que estar isso aí dentro da sua rotina aí, tem que estar muito bem claro para você e para o seu cliente
[02:21 - 02:26] que durante o upgrade ou o downgrade a máquina vai ficar fora, tá?
[02:26 - 02:30] Então fica a seu critério, a melhor maneira de você lidar com isso.
[02:30 - 02:32] Mas é um processo bem simples, tá? Bem simples mesmo.
[02:32 - 02:38] Só tem que ficar claro para vocês que CPU, disco e RAM, o upgrade, né?
[02:38 - 02:42] Você vai fazer o upgrade, mas não tem a opção de voltar ali para o downgrade.

---

## 📄 Transcrição Integral Contínua

Pessoal, em algum momento você vai precisar fazer um upgrade da sua máquina, então você com o tempo, inevitavelmente você vai ter que passar por esse processo e o DigitalOcean torna esse processo bem fácil.
É importante lembrar pessoal que no DigitalOcean eu também posso fazer um upgrade só de memória e RAM e que vai permitir que eu faça depois um downgrade, caso necessário, durante um lançamento ou num período que eu vou ter um tráfego muito grande no meu site.
E também pessoal, se eu fizer um upgrade de disco, eu não consigo fazer um downgrade, é um padrão da indústria também isso daí, tá?
Então aqui eu vou acessar aqui uma máquina, vou pegar aqui uma máquina de banco de dados, vou clicar aqui, banco de dados, eu vou ter aqui a opção de resize.
Aqui em resize pessoal, olha só que legal né, eu vou ter a opção CPU e RAM only, ou seja, eu vou poder fazer o upgrade e o downgrade, CPU, disco e RAM.
Aqui eu não tenho a opção de downgrade, tá? Eu só vou fazer o upgrade.
Então aqui pessoal, eu posso vir aqui e escolher diversos tipos de máquina que o DigitalOcean me oferece para poder trocar.
Então assim, tem bastante opção aqui para você poder escolher, para você poder fazer o upgrade, tá?
Lembrando sempre pessoal, que para você poder efetivar o seu upgrade, você vai ter que vir aqui e desligar a sua máquina.
Desliga a sua máquina e você vai poder efetivamente fazer o upgrade dela.
Depois você desliga e faz um downgrade caso necessário, tá?
Mas sempre pessoal, tem que ficar bem fixo na cabeça de vocês, bem claro para vocês, que não tem como fazer o downgrade,
caso vocês façam o upgrade do disco, tá?
Então bem simples, bem fácil, pode ver, eu desliguei a máquina, então o botãozinho aqui habilitou para mim, né?
Então eu posso vir aqui e escolher uma que mais me atende, vou apertar o resize, ele vai fazer.
Pessoal, é uma operação que demora, tá? Assim como na RET, a gente também demora.
Então faz isso no horário que você sabe, planejado, que você sabe que você pode ficar fora do ar naquele momento,
que não vai ter problema, um final de semana, um dia de noite, um dia de madrugada, não sei.
Cada um aí tem uma estratégia de backup, mas entenda, vai ficar fora do ar por um tempo, pelo menos ali, ó, vamos chutar uns 5 minutos.
Então esteja preparado para poder ficar fora do ar por 5 minutos, tá pessoal?
Então tem que estar isso aí dentro da sua rotina aí, tem que estar muito bem claro para você e para o seu cliente
que durante o upgrade ou o downgrade a máquina vai ficar fora, tá?
Então fica a seu critério, a melhor maneira de você lidar com isso.
Mas é um processo bem simples, tá? Bem simples mesmo.
Só tem que ficar claro para vocês que CPU, disco e RAM, o upgrade, né?
Você vai fazer o upgrade, mas não tem a opção de voltar ali para o downgrade.
