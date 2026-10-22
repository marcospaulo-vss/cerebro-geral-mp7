---
tipo: copy
projeto: sem-atm-27-2026-10
canal: api (Unnichat), e-mail (ActiveCampaign), grupo (WhatsApp)
status: aprovado pelo Marcos Paulo em 22/10/2026 (artes e e-mail v3 clean); boas-vindas do grupo em rascunho
atualizado: 2026-10-22
---

# Onboarding do inscrito · ATM 2 da Dra. Elaine

Voltar: [[projetos/grupo-participa/elaine/atm-2-2026-10/README|ATM 2 Elaine]]. Tudo o que o lead recebe logo depois de se inscrever, nos três canais, num lugar só. Fotos e identidade: [[projetos/grupo-participa/elaine/referencias/README|referências da Dra. Elaine]].

**Evento:** Reunião com os Guardiões do Legado · terça-feira, 27/10/2026 · 19h30 (horário de Brasília) · Zoom.
**Grupo:** `https://sndflw.com/i/sematmout2`. **Página:** `atm.guardioesdolegado.com.br/ak1` (ainda diz 19h: corrigir).
**Tag padrão:** `sem-atm-27-2026-10`.

## A jornada

| Quando | Canal | O que sai | Objetivo |
|---|---|---|---|
| Na hora da inscrição | API (Unnichat) | Template "Prazer, eu sou a Dra. Elaine" com os botões **Confirmar participação** e **Sair** | Lembrar quem ela é e abrir a conversa |
| Clicou em Confirmar | API | Mensagem 1: presença confirmada + agenda + biografia | Pré-agendamento |
| Logo depois | API | Mensagem 2: "98% concluída, falta 1 passo" + botão do grupo | Levar para o grupo |
| Na hora da inscrição | E-mail (ActiveCampaign) | E-mail "Falta só 1 passo: entre no grupo", botão em teste A, B e C | Levar para o grupo |
| Entrou no grupo | Grupo | Mensagem de boas-vindas **fixada** | Regras, data e hora, segurança |

## Nomes para copiar (sempre com a tag `sem-atm-27-2026-10`)

O Unnichat e a Meta só aceitam letras minúsculas, números e underscore no nome do template: a tag entra como `sem_atm_27_2026_10`.

| Onde | O quê | Nome |
|---|---|---|
| Unnichat | Template de inscrição v1 (com a arte) | `sem_atm_27_2026_10_insc_v1` |
| Unnichat | Template de inscrição v2 (com a arte) | `sem_atm_27_2026_10_insc_v2` |
| Unnichat | Template de inscrição v3 (sem arte, reserva) | `sem_atm_27_2026_10_insc_v3` |
| Unnichat | Fluxo do onboarding | `[sem-atm-27-2026-10] ONBOARDING API` |
| ActiveCampaign | Automação | `[sem-atm-27-2026-10] ONBOARDING` (id 630) |
| ActiveCampaign | E-mail A | `[sem-atm-27-2026-10] E-MAIL · ONBOARDING · A` |
| ActiveCampaign | E-mail B | `[sem-atm-27-2026-10] E-MAIL · ONBOARDING · B` |
| ActiveCampaign | E-mail C | `[sem-atm-27-2026-10] E-MAIL · ONBOARDING · C` |
| ActiveCampaign | Lista e tag | `[sem-atm-27-2026-10] LEADS` (640) · `[sem-atm-27-2026-10] LEAD` (912) |
| Artes | Template / Mensagem 2 | `sem_atm_27_insc.jpg` · `sem_atm_27_grupo.jpg` |

**Voz:** tudo na **primeira pessoa da Dra. Elaine** ("eu", "minha reunião", "eu envio o link"), pedido do Marcos Paulo em 22/10. Atenção: no ATM Marcio a 1ª pessoa foi um dos motivos de template virar Marketing (`prof-marcio/atm-2026-10/pecas/README.md`). Por isso a v3 continua a mais neutra.

Regras de todas as peças (README §3): sem holding, blindagem, aula, professor, aluno, replay e travessão; sempre dia, hora e onde; biografia só com fatos validados; o vocativo é "guardião e guardiã do legado".

---

## 1. API (Unnichat)

**Número:** WABA do Unnichat, final 7957 (completo na aba CONFIG da planilha). **Nome dos templates:** `sem_atm_27_2026_10_insc_v1`, `_v2`, `_v3`.

### Arte do template: "Prazer, eu sou a Dra. Elaine"

![[projetos/grupo-participa/elaine/atm-2-2026-10/pecas/artes/sem_atm_27_insc.jpg]]

Na identidade da capa do grupo (v4, 22/10): ela no círculo laranja, "Prazer, eu sou a Dra. Elaine Montenegro" e a biografia embaixo, na primeira pessoa ("Sou advogada há quase 20 anos...", "Sou vice-presidente... da OAB Barra", "Apresento o Seminário de Estruturação Patrimonial da Família"). Arquivo: `pecas/artes/sem_atm_27_insc.jpg`.

### Template de inscrição (submeter os três, usar o primeiro que voltar Utilidade)

Todos: categoria **Utilidade** (o formulário do Unnichat abre em Marketing: conferir), rodapé `Para parar de receber mensagens, toque em Sair.`, botões de resposta rápida **Confirmar participação** e **Sair**.

**v1 · `sem_atm_27_2026_10_insc_v1`** (com a arte, molde "Aviso" que passou em 14 e 15/10)

> Aviso: a sua inscrição na minha Reunião com os Guardiões do Legado está registrada para terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom.
>
> Eu envio o link de acesso somente no grupo oficial do WhatsApp.
>
> Toque em Confirmar participação para receber o link do grupo.
>
> Dra. Elaine Montenegro

**v2 · `sem_atm_27_2026_10_insc_v2`** (com a arte, molde "Olá! Este é um aviso")

> Olá! Aqui é a Dra. Elaine Montenegro, do Seminário de Estruturação Patrimonial da Família. Este é um aviso referente à sua inscrição na minha Reunião com os Guardiões do Legado.
>
> 📅 Terça-feira, 27/10
> ⏰ 19h30 (horário de Brasília)
> 📍 Zoom, com o link que eu envio no grupo oficial do WhatsApp
>
> Toque em Confirmar participação para receber o link do grupo.

**v3 · `sem_atm_27_2026_10_insc_v3`** (sem arte, a reserva mais segura)

> Inscrição registrada na minha Reunião com os Guardiões do Legado: terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom.
>
> Confira mais informações abaixo.
>
> Dra. Elaine Montenegro

No texto do template entra só o nome dela, sem currículo: currículo no corpo puxa a Meta para Marketing (~4x mais caro). A biografia completa está na arte e na Mensagem 1, que é livre.

### Mensagem 1 (depois do "Confirmar participação")

> Presença confirmada. ✅
>
> Anote na sua agenda:
> *Terça-feira, 27 de outubro, às 19h30 (horário de Brasília), pelo Zoom.*
>
> Nessa reunião fechada, eu vou mostrar uma nova oportunidade para proteger o patrimônio da sua família, para que os seus filhos não passem por anos de inventário e desentendimento.
>
> Se você não se lembra de mim: sou advogada há quase 20 anos, especialista em estruturação patrimonial da família, vice-presidente da Comissão de Estruturação de Ativos e Negócios da OAB Barra, sócia do escritório Carvalho de Sá & Montenegro e apresento o Seminário de Estruturação Patrimonial da Família. E eu sempre digo: o patrimônio não destrói as famílias. O que destrói é a falta de organização.
>
> Falta um passo para você receber o link de acesso. Vou te mandar agora.
>
> Dra. Elaine Montenegro

### Mensagem 2 (logo depois, com a arte e o botão do grupo)

![[projetos/grupo-participa/elaine/atm-2-2026-10/pecas/artes/sem_atm_27_grupo.jpg]]

Na identidade da capa do grupo: barra "98% concluída" (Érico), "Falta só 1 passo: entre no grupo" e um pedido só, "Toque em Entrar no grupo" (Ladeira). Arquivo: `pecas/artes/sem_atm_27_grupo.jpg`. **Botão de link:** "Entrar no grupo" → `https://sndflw.com/i/sematmout2`.

> Sua inscrição está 98% concluída. ✅
>
> *Falta só 1 passo: entre no grupo oficial da minha reunião.*
>
> 👉 https://sndflw.com/i/sematmout2
>
> O link da Reunião com os Guardiões do Legado (terça-feira, 27/10, às 19h30, horário de Brasília, pelo Zoom) eu envio *somente no grupo*. Quem não entra, não recebe.
>
> Só eu e a minha equipe falamos por lá. Não é grupo de conversa.
>
> Toque no botão abaixo para entrar. Leva menos de 30 segundos.

### Botão Sair

> Pronto. Você não vai mais receber as minhas mensagens sobre este encontro.

---

## 2. E-mail (ActiveCampaign)

**Automação:** 630 `[sem-atm-27-2026-10] ONBOARDING`. Gatilho: entrou na lista 640 → tag 912 → teste dividido em 3 caminhos iguais, um e-mail por versão do botão. Inativa até ser ligada no construtor (a API não ativa). Divisão em A, B e C pendente: o ActiveCampaign ficou fora do ar em 22/10 de manhã.
**HTML:** `pecas/emails/onboarding_a.html`, `_b.html`, `_c.html` (gerados por `pecas/fonte/gera-email.js`).
**Remetente:** Elaine Montenegro · apoio@advmais.com.
**Assunto:** Inscrição confirmada: terça, 27/10, às 19h30.
**Pré-cabeçalho:** Sou eu, a Dra. Elaine, do Seminário de Estruturação Patrimonial da Família. Falta um passo para terça, 27/10.

![[projetos/grupo-participa/elaine/atm-2-2026-10/pecas/emails/prints/onboarding_a.jpg]]

### Teste A, B e C (só muda o botão)

| Versão | Botão | Hipótese | Medida |
|---|---|---|---|
| A | QUERO ENTRAR NO GRUPO AGORA → | Ação direta | `utm_content=botao_a` |
| B | RECEBER O LINK DA REUNIÃO → | O benefício (o link) | `utm_content=botao_b` |
| C | SIM, QUERO PROTEGER MEU LEGADO → | Identidade de guardião do legado | `utm_content=botao_c` |

Vence a versão com mais cliques por envio e mais entradas no grupo pelo `utm_content`.

### Estrutura e texto

1. Cabeçalho escuro com o nome dela e a foto pequena num canto (sem foto grande).
2. Barra "Sua inscrição está **98% concluída**" e o título "Falta só 1 passo: *entre no grupo.*"
3. Corpo:

> Olá, %FIRSTNAME%,
>
> Aqui é a Dra. Elaine Montenegro. Talvez você se lembre de mim do **Seminário de Estruturação Patrimonial da Família**, quando eu abri a caixa preta do inventário e mostrei por que tantas famílias perdem parte do que construíram a vida inteira.
>
> A sua inscrição na minha Reunião com os Guardiões do Legado está registrada. Nessa reunião fechada, eu vou mostrar uma nova oportunidade para proteger o patrimônio da sua família.
>
> [DIA Terça, 27/10 · HORÁRIO 19h30 de Brasília · ONDE Zoom]
>
> **O link de acesso sai pelo grupo oficial no WhatsApp**, um pouco antes de começarmos. É lá, e só lá, que eu libero a entrada. Quem não está no grupo não recebe o link e acaba perdendo.
>
> **[BOTÃO A, B ou C]**
>
> Só eu e a minha equipe falamos por lá. Não é grupo de conversa, é o seu canal de acesso ao encontro.

4. Cartão escuro **"Prazer, eu sou a" Dra. Elaine Montenegro**: "Sou advogada há quase 20 anos, especialista em estruturação patrimonial da família. Sou vice-presidente da Comissão de Estruturação de Ativos e Negócios da OAB Barra, sócia do escritório Carvalho de Sá & Montenegro e apresento o Seminário de Estruturação Patrimonial da Família. E eu sempre digo: o patrimônio não destrói as famílias. O que destrói é a falta de organização."
5. Fecho:

> Lembra do que eu sempre digo? Amar não é só sentir, é agir. É uma noite só, e vale muito você estar comigo ao vivo.
>
> **[BOTÃO]**
>
> Um beijo no coração de cada um de vocês. Fiquem com Deus.
> Dra. Elaine Montenegro

As imagens do e-mail estão no gist secreto do Marcos Paulo (temporário). Antes de reaproveitar em outro evento, subir no Content Manager do ActiveCampaign.

---

## 3. Grupo (WhatsApp): boas-vindas fixada

Enviada pela equipe assim que o grupo abre e **fixada no topo** (Fixar mensagem > 30 dias). Vai com a arte "Prazer, eu sou a Dra. Elaine" (`pecas/artes/sem_atm_27_insc.jpg`), para quem chega pelo grupo também lembrar quem ela é. Grupo só de administradores, com a antifraude ligada antes do primeiro convite (README §7). Sem `@all`.

### Mensagem fixada

> Seja bem-vindo, seja bem-vinda, guardião e guardiã do legado! 🧡
>
> Aqui é a Dra. Elaine Montenegro. Que alegria ter você aqui.
>
> Este é o grupo oficial da *Reunião com os Guardiões do Legado*:
>
> 📅 Terça-feira, 27/10
> ⏰ 19h30 (horário de Brasília)
> 📍 Zoom, com o link enviado *aqui no grupo*, um pouco antes de começarmos
>
> *Como funciona este grupo:*
>
> 1️⃣ Só eu e a minha equipe enviamos mensagens. Assim nenhum aviso importante se perde.
>
> 2️⃣ O link da reunião sai *somente aqui*. Toque no nome do grupo, lá em cima, e deixe as notificações ligadas.
>
> 3️⃣ Nunca vamos pedir senha, código, pagamento ou dados pessoais no privado. Se alguém fizer isso em nosso nome, é golpe: não responda.
>
> Nessa reunião fechada, eu vou mostrar uma nova oportunidade para proteger o patrimônio da sua família. Porque, como eu sempre digo: o patrimônio não destrói as famílias. O que destrói é a falta de organização.
>
> Um beijo no coração de cada um de vocês. Fiquem com Deus.
> *Dra. Elaine Montenegro*

### Descrição do grupo (campo "Descrição")

> Aqui é a Dra. Elaine Montenegro. Este é o grupo oficial da minha Reunião com os Guardiões do Legado: terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. Eu envio o link da reunião somente aqui. Só eu e a minha equipe enviamos mensagens. Nunca pedimos senha, código, pagamento ou dados no privado.

### Por que assim

- **Érico** (`cerebros_referencias/Erico_Rocha/frameworks/05-captacao-cli-pesquisa-e-aquecimento.md`): boas-vindas que diz que o grupo é exclusivo e fechado e que só os administradores enviam mensagens.
- **Ladeira** (`cerebros_referencias/Leandro_Ladeira/frameworks/05-whatsapp-e-pre-checkout.md`): regras do grupo claras logo na entrada (só administradores escrevem; as pessoas respondem quando solicitado).
- **Casa** (README §7): moderador por grupo, mensagem de regras na abertura e moderação contra golpe (público de patrimônio é alvo). O item 3 é a parte da antifraude que o inscrito precisa ler.
- **Público de 50+** (avatares da Elaine): instrução explícita de onde tocar para ligar as notificações.
