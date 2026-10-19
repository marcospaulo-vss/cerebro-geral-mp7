---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "2. Digital Ocean"
tag: "#F021"
message_id: 23
tamanho_mb: 38.25
atualizado: 2026-10-19
---

# #F021 08. Configurando Snapshots na Digital Ocean

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `2. Digital Ocean`
- **Tamanho do Arquivo Original:** `38.25 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:15] Um recurso também que é bem poderoso aqui na DigitalOcean é o Snapshot e a mesma ideia do Snapshot da Hetzner, é um padrão de mercado a ideia de ter esse instantâneo, ter esse Snapshot aqui disponível
[00:15 - 00:24] Então eu vou vir aqui pessoal no meu sistema, eu vou abrir aqui o meu Manager e eu vou clicar aqui em Snapshots, deixa eu voltar aqui um pouquinho o zoom
[00:24 - 00:40] Então eu falo que eles recomendam que você desligue a sua máquina para poder fazer o Snapshot, então diferente do backup que é feito a quente, o backup faz com a máquina rodando o Snapshot, de preferência você desliga a máquina
[00:40 - 00:47] E você vem aqui e você vai dar um nome para ele e você vai apertar o botão Take Snapshot para poder fazer o Snapshot dele agora
[00:47 - 00:56] Então ele vai criar um backup automático para mim, ele vai criar uma cópia inteira do disco para mim, para poder servir aqui de ponto de restauração
[00:56 - 01:04] Pessoal, a ideia do Snapshot é você criar ele antes de você fazer um upgrade, antes de você fazer algum tipo de modificação
[01:04 - 01:11] Para caso algo der errado você poder voltar ele, enquanto que o backup ele vai acontecer lá entre 1 e 4 da manhã
[01:11 - 01:16] Então vamos supor que eu vou fazer isso aqui 8 horas da noite, então eu posso perder o dia inteiro de informação
[01:16 - 01:23] Então o ideal pessoal é assim, o backup está ali para a sua segurança, para a sua garantia, ele tem uma janela de um dia
[01:23 - 01:31] Agora o Snapshot eu posso vir agora, criar ele agora e deu errado eu já volto ele agora, não perdi praticamente nada
[01:31 - 01:33] Perdi só no máximo uns 10 minutinhos ali
[01:33 - 01:38] Então olha lá pessoal, está pronto aqui o meu Snapshot
[01:38 - 01:47] Então é importante entender pessoal que olha só, ele vai custar 0.06 centavos, 6 centavos de dólar por giga por mês
[01:47 - 01:54] Então vai ter um custo, o backup é um custo fixo, no caso do DigitalOcean 30% do valor da VPS
[01:54 - 01:57] No Snapshot você vai ter esse custo aí
[01:57 - 02:00] Geralmente pessoal, o Snapshot vai ser um item temporário
[02:00 - 02:05] Você faz ele, aplica alguma modificação, você viu que deu tudo certo, você vai lá e apaga ele
[02:05 - 02:09] Geralmente você vai manter o seu Snapshot por pouco tempo vivo
[02:09 - 02:11] Você vai pagar talvez, nem pague nada por ele
[02:11 - 02:14] Dependendo do tempo que você for utilizar ele
[02:14 - 02:18] Mas é um recurso bem útil de você ter na sua VPS

---

## 📄 Transcrição Integral Contínua

Um recurso também que é bem poderoso aqui na DigitalOcean é o Snapshot e a mesma ideia do Snapshot da Hetzner, é um padrão de mercado a ideia de ter esse instantâneo, ter esse Snapshot aqui disponível
Então eu vou vir aqui pessoal no meu sistema, eu vou abrir aqui o meu Manager e eu vou clicar aqui em Snapshots, deixa eu voltar aqui um pouquinho o zoom
Então eu falo que eles recomendam que você desligue a sua máquina para poder fazer o Snapshot, então diferente do backup que é feito a quente, o backup faz com a máquina rodando o Snapshot, de preferência você desliga a máquina
E você vem aqui e você vai dar um nome para ele e você vai apertar o botão Take Snapshot para poder fazer o Snapshot dele agora
Então ele vai criar um backup automático para mim, ele vai criar uma cópia inteira do disco para mim, para poder servir aqui de ponto de restauração
Pessoal, a ideia do Snapshot é você criar ele antes de você fazer um upgrade, antes de você fazer algum tipo de modificação
Para caso algo der errado você poder voltar ele, enquanto que o backup ele vai acontecer lá entre 1 e 4 da manhã
Então vamos supor que eu vou fazer isso aqui 8 horas da noite, então eu posso perder o dia inteiro de informação
Então o ideal pessoal é assim, o backup está ali para a sua segurança, para a sua garantia, ele tem uma janela de um dia
Agora o Snapshot eu posso vir agora, criar ele agora e deu errado eu já volto ele agora, não perdi praticamente nada
Perdi só no máximo uns 10 minutinhos ali
Então olha lá pessoal, está pronto aqui o meu Snapshot
Então é importante entender pessoal que olha só, ele vai custar 0.06 centavos, 6 centavos de dólar por giga por mês
Então vai ter um custo, o backup é um custo fixo, no caso do DigitalOcean 30% do valor da VPS
No Snapshot você vai ter esse custo aí
Geralmente pessoal, o Snapshot vai ser um item temporário
Você faz ele, aplica alguma modificação, você viu que deu tudo certo, você vai lá e apaga ele
Geralmente você vai manter o seu Snapshot por pouco tempo vivo
Você vai pagar talvez, nem pague nada por ele
Dependendo do tempo que você for utilizar ele
Mas é um recurso bem útil de você ter na sua VPS
