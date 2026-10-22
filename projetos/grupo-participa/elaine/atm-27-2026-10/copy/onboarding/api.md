---
tipo: copy
projeto: sem-atm-27-2026-10
canal: api (Unnichat)
status: aprovado pelo Marcos Paulo em 22/10/2026
atualizado: 2026-10-22
---

# Onboarding · API (Unnichat) · ATM 2 da Dra. Elaine

Voltar: [[projetos/grupo-participa/elaine/atm-27-2026-10/copy/onboarding/README|Onboarding]]. Imagens em `copy/onboarding/imagens/`.

**Número:** WABA do Unnichat, final 7957 (completo na aba CONFIG da planilha). **Nome dos templates:** `sem_atm_27_2026_10_insc_v1`, `_v2`, `_v3`.

## Versão Infobip + n8n (22/10, 12h30)

Pedido do Marcos Paulo: o onboarding sai pelo **número da Dra. Elaine na Infobip (final 2976)**, com o clique tratado no n8n.

1. **Template** `sem_atm_27_2026_10_insc_u1` (reserva `_u2`), Utilidade, arte `sem_atm_27_insc.jpg` no cabeçalho, botões de resposta **Entrar no grupo** (payload `QUERO_GRUPO`) e **Sair** (payload `SAIR`).
   > Olá! Aqui é a Dra. Elaine Montenegro.
   >
   > Aviso: a sua inscrição na minha Reunião com os Guardiões do Legado está registrada para terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom.
   >
   > O link de acesso é enviado somente no grupo oficial do WhatsApp. Toque em Entrar no grupo para receber o link.
2. **Clique em Entrar no grupo** abre a janela de 24h e o n8n manda a Mensagem 1 (abre com "Inscrição confirmada. ✅" no lugar de "Presença confirmada") e a Mensagem 2 como imagem (`sem_atm_27_grupo.jpg`) com o texto na legenda, que termina em "Toque no link acima para entrar".
3. **Sair**: a mensagem do botão Sair abaixo.

Fluxo: `[sem-atm-27-2026-10] ONBOARDING API · Infobip 2976` no n8n. O andamento está no [[projetos/grupo-participa/elaine/atm-27-2026-10/notas|bloco de notas]].

### Arte do template: "Prazer, eu sou a Dra. Elaine"

![[projetos/grupo-participa/elaine/atm-27-2026-10/copy/onboarding/imagens/sem_atm_27_insc.jpg]]

Na identidade da capa do grupo (v4, 22/10): ela no círculo laranja, "Prazer, eu sou a Dra. Elaine Montenegro" e a biografia embaixo, na primeira pessoa ("Sou advogada há quase 20 anos...", "Sou vice-presidente... da OAB Barra", "Apresento o Seminário de Estruturação Patrimonial da Família"). Arquivo: `copy/onboarding/imagens/sem_atm_27_insc.jpg`.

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

![[projetos/grupo-participa/elaine/atm-27-2026-10/copy/onboarding/imagens/sem_atm_27_grupo.jpg]]

Na identidade da capa do grupo: barra "98% concluída" (Érico), "Falta só 1 passo: entre no grupo" e um pedido só, "Toque em Entrar no grupo" (Ladeira). Arquivo: `copy/onboarding/imagens/sem_atm_27_grupo.jpg`. **Botão de link:** "Entrar no grupo" → `https://sndflw.com/i/sematmout2`.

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
