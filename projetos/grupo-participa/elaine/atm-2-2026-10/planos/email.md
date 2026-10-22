---
tipo: plano
projeto: sem-atm-27-2026-10
canal: e-mail (ActiveCampaign)
status: estrutura pronta; importação e envio esperam o ActiveCampaign voltar (fora do ar desde 22/10 08h18)
atualizado: 2026-10-22
fonte: empresa/projetos/2026-10-atm-elaine-1/concepcao.md (4 e-mails de reativação, um por dia); planilha "Links e UTM's", aba Seminário ATM; empresa/mentores/elaine-montenegro.md; cerebros_referencias/Leandro_Ladeira/frameworks/04-email.md
---

# Estratégia de e-mail · ATM 2 da Dra. Elaine (22 a 27/10)

Voltar: [[projetos/grupo-participa/elaine/atm-2-2026-10/README|ATM 2 Elaine]]. API é outro público e outro arquivo: [[projetos/grupo-participa/elaine/atm-2-2026-10/planos/api|estratégia de API]].

## 1. Em uma tela

| | |
|---|---|
| **Público** | **L1 base fria, 94.344 e-mails** (só e-mail, nunca API). Os e-mails da L2 (1.652) e da L3 (1.751) também podem entrar, com a mesma régua |
| **Ferramenta** | Sempre o **ActiveCampaign**. Remetente: Elaine Montenegro · apoio@advmais.com |
| **Regra de ouro** | Tirar quem já se inscreveu (lista 640) antes de cada envio. Só quem não se inscreveu recebe o link da página |
| **Fases** (modelo do ATM 1) | Reativação (22 a 25, um e-mail por dia, só conteúdo e CTA sutil no fim), By the way (23, só e-mails da L2), 3 ao cubo (26 e 27 de manhã). Sem "falta 1 hora" e sem "ao vivo" |
| **Formato** | HTML no padrão do onboarding: sem foto grande, a Dra. Elaine num canto do cabeçalho, botão laranja grande, botão repetido no fim. Três assuntos por e-mail |
| **Voz** | Primeira pessoa dela, a história do Rafael em capítulos, "Um beijo no coração de cada um de vocês. Fiquem com Deus." |

## 2. Estrutura no ActiveCampaign (montar quando ele voltar)

| O quê | Nome | Situação |
|---|---|---|
| Lista da L1 | `[sem-atm-27-2026-10] L1 BASE FRIA` | a criar. **Conferir antes o limite de contatos**: em 15/10 a conta estava em ~90%, e boa parte da L1 já deve estar no AC pelas listas antigas da Elaine (456, 472, 496, 505, 562) |
| Lista dos e-mails da L2 e da L3 | `[sem-atm-27-2026-10] L2 BASE QUENTE` e `[sem-atm-27-2026-10] L3 MQL` | a criar |
| Supressão | lista 640 (inscritos) como exclusão em toda campanha | já existe |
| Campanhas | `[sem-atm-27-2026-10] E-MAIL · E1 · BASE · v1` até `E6` | a criar |

**A L1 tem 94 mil linhas.** Para importar preciso do CSV no Mac (aba Contatos da planilha da L1), ou a importação é feita pela tela do AC, direto do Google Sheets. Os CSVs da L2 e da L3 já estão em Downloads e servem para as listas de e-mail delas.

## 3. Linha do tempo

Horários de Brasília. No AC, agendar 2h antes (a tela mostra Chicago) e conferir o horário lido de volta.

| Dia | Hora | Fase | E-mail | Para quem | Link (encurtado da planilha) |
|---|---|---|---|---|---|
| qui 22/10 | 18h00 | Reativação | **E1** · Lembra do Rafael? | L1 (+ L2 e L3) | `o.guardioesdolegado.com.br/atm1-rtv-email` |
| sex 23/10 | 08h00 | Reativação | **E2** · O que eu não contei no Seminário | L1 e L3 | `atm1-rtv-email` |
| sex 23/10 | 08h00 | By the way | **E2-BTW** · Um caso real que você precisa ver | e-mails da L2 | `o.guardioesdolegado.com.br/atm1-btw-email` |
| sáb 24/10 | 09h00 | Reativação | **E3** · O relógio | todos | `atm1-rtv-email` |
| dom 25/10 | 17h00 | Reativação | **E4** · As três famílias | todos | `atm1-rtv-email` |
| seg 26/10 | 08h00 | 3 ao cubo | **E5** · Amanhã, às 19h30 | todos | `o.guardioesdolegado.com.br/atm1-3x3-email` |
| ter 27/10 | 08h00 | 3 ao cubo | **E6** · É hoje, às 19h30 | todos | `atm1-3x3-email` |

O Ladeira recomenda até ~5 convites para a lista toda. Aqui são 6 envios, mas os 4 primeiros são capítulos de conteúdo, com o convite só no fim. Se a taxa de descadastro passar de 0,5% num envio, corta um.

## 4. Textos

Botão de todos: **QUERO PARTICIPAR DA REUNIÃO →** (no E2-BTW, **ASSISTIR O CASO →**, que leva ao vídeo, e o convite com a página no fim).

### E1 · qui 22/10, 18h · Capítulo 1

- Assuntos: A "Lembra do Rafael?" · B "%FIRSTNAME%, lembra de mim?" · C "A história que eu conto no Seminário"
- Pré-cabeçalho: Terça, 27/10, às 19h30, eu faço uma reunião fechada. Antes, quero te lembrar de uma história.

> %FIRSTNAME%, aqui é a Dra. Elaine Montenegro.
>
> Talvez você se lembre de mim do Seminário de Estruturação Patrimonial da Família. Talvez não lembre de tudo. Mas eu aposto que você lembra do Rafael.
>
> O Rafael herdou dos pais um apartamento na Barra da Tijuca. Um imóvel quitado, construído com uma vida inteira de trabalho. Quando os pais faleceram, começou o inventário: imposto, cartório, advogado, certidões, demora. E uma conta que ninguém tinha feito: para pagar tudo isso, a família precisou de um dinheiro que não tinha.
>
> No fim, o Rafael perdeu quase metade do que os pais construíram. Não por briga, não por erro dele. Por falta de organização.
>
> Eu sempre digo: o patrimônio não destrói as famílias. O que destrói é a falta de organização.
>
> Na terça-feira, 27/10, às 19h30 (horário de Brasília), eu faço uma reunião fechada pelo Zoom com os Guardiões do Legado, para mostrar uma nova oportunidade de proteger o patrimônio da sua família.
>
> **[QUERO PARTICIPAR DA REUNIÃO →]**
>
> É gratuita e é uma noite só. Amanhã eu te conto uma coisa que eu não contei no Seminário.
>
> Um beijo no coração de cada um de vocês. Fiquem com Deus.
> Dra. Elaine Montenegro

### E2 · sex 23/10, 8h · Capítulo 2

- Assuntos: A "O que eu não contei no Seminário" · B "%FIRSTNAME%, isso não é sorte" · C "Por que os bilionários não fazem inventário"
- Pré-cabeçalho: E não é privilégio de quem tem muito.

> %FIRSTNAME%, ontem eu te lembrei do Rafael. Hoje eu quero te contar o que eu não contei no Seminário.
>
> Odebrecht. Antônio Ermírio de Moraes. Roberto Marinho. Samuel Klein. Essas famílias têm uma coisa em comum: os herdeiros não passaram por inventário.
>
> Não foi sorte. As grandes famílias não transferem o patrimônio. Elas transferem o acesso ao patrimônio, e organizam isso em vida, com a chave na mão de quem construiu.
>
> E aqui está o ponto: isso não é privilégio de quem tem muito. Quem tem pouco é justamente quem não pode perder nada.
>
> Na terça-feira, 27/10, às 19h30 (horário de Brasília), na minha reunião fechada pelo Zoom, eu mostro, sem juridiquês, uma nova oportunidade para fazer isso pela sua família.
>
> **[QUERO PARTICIPAR DA REUNIÃO →]**
>
> Amanhã eu te conto por que isso ficou urgente agora.
>
> Um beijo no coração. Fiquem com Deus.
> Dra. Elaine Montenegro

### E2-BTW · sex 23/10, 8h · By the way (só e-mails da L2)

- Assuntos: A "Um caso real que você precisa ver" · B "%FIRSTNAME%, gravei isso para você" · C "Ele perdeu quase metade do que já era dele"
- Pré-cabeçalho: São poucos minutos. E na terça eu mostro como evitar.

> %FIRSTNAME%, aqui é a Dra. Elaine Montenegro.
>
> Gravei um caso real que eu preciso que você veja: um jovem, filho único, que deveria herdar sozinho o apartamento que os pais garantiram que seria só dele. E mesmo assim perdeu quase metade do valor só para conseguir ficar com o que já era dele. Não por falta de patrimônio, mas por falta de estrutura.
>
> **[ASSISTIR O CASO →]** (`https://s.guardioesdolegado.com.br/youtube`)
>
> Na terça-feira, 27/10, às 19h30 (horário de Brasília), eu mostro ao vivo, pelo Zoom, como impedir que isso aconteça com a sua família.
>
> **[QUERO PARTICIPAR DA REUNIÃO →]** (`atm1-btw-email`)
>
> Um beijo no coração. Fiquem com Deus.
> Dra. Elaine Montenegro

### E3 · sáb 24/10, 9h · Capítulo 3

- Assuntos: A "O relógio que começou a correr" · B "%FIRSTNAME%, a regra mudou" · C "A briga desperta. O imposto marca a hora."
- Pré-cabeçalho: Terça, às 19h30, eu mostro o que dá para fazer agora.

> %FIRSTNAME%, eu prometi te contar por que isso ficou urgente.
>
> A reforma tributária mudou a regra do imposto sobre a herança. O ITCMD vai deixar de ser fixo e passar a ser progressivo, e a alíquota máxima pode sair de 8% para até 21%.
>
> Política muda, governo muda, mas existe uma coisa que não muda: a necessidade de arrecadação. E a herança virou o lugar onde essa conta vai ser cobrada.
>
> A briga da família desperta. O imposto marca a hora.
>
> Na terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom, eu mostro o que dá para fazer agora, enquanto a regra antiga ainda vale.
>
> **[QUERO PARTICIPAR DA REUNIÃO →]**
>
> Um beijo no coração. Fiquem com Deus.
> Dra. Elaine Montenegro

### E4 · dom 25/10, 17h · Capítulo 4

- Assuntos: A "As três famílias" · B "%FIRSTNAME%, \"depois eu vejo\"" · C "Você vai apenas saber, ou vai fazer?"
- Pré-cabeçalho: Terça, às 19h30, eu mostro o caminho de quem resolve.

> %FIRSTNAME%, em todos esses anos eu conheci três tipos de família.
>
> As que ignoram: não sabem o que acontece no inventário. As que adiam: sabem, concordam, reconhecem o risco, e dizem "depois eu vejo, ano que vem, quando aposentar". E as que resolvem.
>
> O grupo que mais me preocupa é o das que adiam. Porque o tempo, os impostos e a reforma não esperam.
>
> Na terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom, eu mostro o caminho de quem resolve. Você vai apenas saber o que precisa ser feito, ou vai fazer?
>
> **[QUERO PARTICIPAR DA REUNIÃO →]**
>
> Um beijo no coração. Fiquem com Deus.
> Dra. Elaine Montenegro

### E5 · seg 26/10, 8h · Amanhã (3 ao cubo)

- Assuntos: A "Amanhã, às 19h30" · B "%FIRSTNAME%, é amanhã" · C "Uma noite só"
- Pré-cabeçalho: A minha reunião fechada com os Guardiões do Legado é amanhã, pelo Zoom.

> %FIRSTNAME%, é amanhã. Terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom, eu abro a minha reunião fechada com os Guardiões do Legado.
>
> Nesses últimos dias eu te contei a história do Rafael, o que as grandes famílias fazem e por que a reforma mudou a hora de agir. Amanhã eu junto tudo e te mostro, sem juridiquês, uma nova oportunidade para proteger o patrimônio da sua família.
>
> **[QUERO PARTICIPAR DA REUNIÃO →]**
>
> O link chega só para quem se inscreve.
>
> Dra. Elaine Montenegro

### E6 · ter 27/10, 8h · É hoje (3 ao cubo)

- Assuntos: A "É hoje, às 19h30" · B "%FIRSTNAME%, hoje à noite" · C "Você faria uma cirurgia sem diagnóstico?"
- Pré-cabeçalho: A reunião fechada com os Guardiões do Legado é hoje, pelo Zoom.

> %FIRSTNAME%, é hoje. Às 19h30 (horário de Brasília), pelo Zoom.
>
> Você faria uma cirurgia sem diagnóstico? Então não organize o patrimônio da sua família sem antes entender o que está em jogo. É isso que eu vou te mostrar hoje.
>
> **[QUERO PARTICIPAR DA REUNIÃO →]**
>
> Um beijo no coração. Fiquem com Deus.
> Dra. Elaine Montenegro

## 5. Projeção e medida

- Referência do ATM de julho: reativação de quinta a domingo com 4% de abertura. Setembro: 4% a 5% de abertura e 0,05% de clique, com até 3.000 falhas por envio. **Não contar com o e-mail para encher a reunião**: ele sustenta a lembrança da Elaine e pega quem não está na API.
- Medir por envio: abertura por assunto (A, B e C), cliques, descadastros e inscrições com `utm_source=ActiveCampaign` nas 3 horas seguintes.
- Registrar cada envio na aba E-MAIL da planilha e no `notas.md`.

## 6. O que falta

1. O ActiveCampaign voltar (está fora do ar, erro 522, desde 22/10 08h18).
2. Conferir o limite de contatos e importar a L1 (CSV no Mac ou importação pela tela do AC).
3. Aprovar os textos. Depois eu gero o HTML dos 7 e-mails (mesmo gerador do onboarding) e agendo.
4. Se o E1 não sair na quinta por causa do AC, a régua anda um dia: E1 na sexta, e o E2 junta com o E3 no sábado.
