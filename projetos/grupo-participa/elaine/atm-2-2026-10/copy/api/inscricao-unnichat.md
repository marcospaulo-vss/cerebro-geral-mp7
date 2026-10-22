---
tipo: copy
canal: api (Unnichat)
projeto: sem-atm-27-2026-10
status: aprovado pelo Marcos Paulo em 22/10/2026
atualizado: 2026-10-22
---

# Fluxo de inscrição no Unnichat · ATM 2 da Dra. Elaine

Voltar: [[projetos/grupo-participa/elaine/atm-2-2026-10/README|ATM 2 Elaine]]. Regras: [[mensageria/template-utility]] e seção 3 do README (base da Elaine).

**Número:** Unnichat, WABA "Marcio Carvalho de Sá - CSM Soluções de Estruturação Patrimonial da Família", final 7957 (número completo na aba CONFIG da planilha).
**Disparo:** automático, quando o lead se inscreve na página `atm.guardioesdolegado.com.br/ak1`.
**Nome padrão:** `sem_atm_27_2026_10_insc_<variante>` (o Unnichat só aceita minúsculas e underscore).

> **Hora:** 19h30 (confirmada pelo Marcos Paulo em 22/10). A página de captura ainda diz 19h: precisa ser corrigida.

**Artes:** cabeçalho do template `pecas/artes/sem_atm_27_insc.jpg`; Mensagem 2 `pecas/artes/sem_atm_27_grupo.jpg` (geradas por `pecas/fonte/gera-artes.js`, com a foto da Dra. Elaine e a mini biografia na arte; fotos em `elaine/referencias/fotos/`).

## Como o fluxo anda

| Passo | O que sai | Tipo |
|---|---|---|
| 1 | Template de inscrição (foto + texto + botões **Confirmar participação** e **Sair**) | template Utilidade |
| 2 | Clicou em Confirmar → **Mensagem 1**: presença confirmada e pré-agendamento | mensagem livre (janela de 24h) |
| 3 | Logo depois → **Mensagem 2**: foto com CTA + link do grupo + informações e por que entrar | mensagem livre com botão de link |
| Sempre | Clicou em Sair → "Pronto, você não vai mais receber mensagens sobre este encontro." | mensagem livre |

## Passo 1 · Três templates (submeter os três, usar o primeiro que voltar Utilidade)

Todos: categoria **Utilidade** (o formulário abre em Marketing: conferir), rodapé `Para parar de receber mensagens, toque em Sair.`, botões de resposta rápida **Confirmar participação** e **Sair**.

### v1 · `sem_atm_27_2026_10_insc_v1` (foto no cabeçalho, molde "Aviso" que passou em 14 e 15/10)

> Aviso: a sua inscrição na Reunião com os Guardiões do Legado, com a Dra. Elaine Montenegro, está registrada para terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom.
>
> O link de acesso será enviado somente no grupo oficial do WhatsApp.
>
> Toque em Confirmar participação para receber o link do grupo.

### v2 · `sem_atm_27_2026_10_insc_v2` (foto no cabeçalho, molde "Olá! Este é um aviso")

> Olá! Este é um aviso referente à sua inscrição na Reunião com os Guardiões do Legado, com a Dra. Elaine Montenegro, do Seminário de Estruturação Patrimonial da Família.
>
> 📅 Terça-feira, 27/10
> ⏰ 19h30 (horário de Brasília)
> 📍 Zoom, com o link enviado no grupo oficial do WhatsApp
>
> Toque em Confirmar participação para receber o link do grupo.

### v3 · `sem_atm_27_2026_10_insc_v3` (sem foto, a reserva mais segura)

> Inscrição registrada: Reunião com os Guardiões do Legado, terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom.
>
> Confira mais informações abaixo.

**Biografia (22/10):** a base é antiga, então a arte de cada template leva a mini biografia dela. No texto do template entra só o nome ("com a Dra. Elaine Montenegro"), porque autoridade e currículo no corpo puxam a Meta para Marketing. A biografia completa vai na Mensagem 1, que é livre (dentro da janela de 24h).

**Por que três:** a foto no cabeçalho aumenta o risco de virar Marketing (skill `whatsapp-template-utility`). A v1 e a v2 levam a foto, que é o padrão do ATM. A v3 fica de reserva caso as duas caiam em Marketing.

## Passo 2 · Mensagem 1 (pré-agendamento)

> Presença confirmada. ✅
>
> Anote na sua agenda:
> *Terça-feira, 27 de outubro, às 19h30 (horário de Brasília), pelo Zoom.*
>
> Nessa reunião fechada, a Dra. Elaine Montenegro vai mostrar uma nova oportunidade para proteger o patrimônio da sua família, para que os seus filhos não passem por anos de inventário e desentendimento.
>
> *Quem é a Dra. Elaine:* advogada há quase 20 anos, especialista em estruturação patrimonial da família, vice-presidente da Comissão de Estruturação de Ativos e Negócios da OAB Barra, sócia do escritório Carvalho de Sá & Montenegro e apresentadora do Seminário de Estruturação Patrimonial da Família. É ela quem diz: "O patrimônio não destrói as famílias. O que destrói é a falta de organização."
>
> Falta um passo para você receber o link de acesso. Vou te mandar agora.

## Passo 3 · Mensagem 2 (grupo + informações)

**Imagem:** foto da Dra. Elaine com o CTA grande no meio: **ENTRAR NO GRUPO**. Arte: `pecas/artes/sem_atm_27_grupo.jpg` (foto + mini biografia).
**Botão de link:** "Entrar no grupo" → `https://sndflw.com/i/sematmout2` (o mesmo da página de obrigado do ATM 2).

> Último passo: entre no grupo oficial da reunião.
>
> 👉 https://sndflw.com/i/sematmout2
>
> *Reunião com os Guardiões do Legado*
> 📅 Terça-feira, 27/10
> ⏰ 19h30 (horário de Brasília)
> 📍 Zoom, com a Dra. Elaine Montenegro
>
> *Por que entrar no grupo:*
> • O link do Zoom é enviado somente no grupo, pouco antes de começar. Quem não está no grupo não recebe.
> • Só a Dra. Elaine e a equipe falam por lá. Não é grupo de conversa.
> • É no grupo que saem os avisos e os materiais de preparação para a reunião.
>
> Toque no botão abaixo para entrar. Leva menos de 30 segundos.

## Conferência das regras da base (README §3)

- Sem holding, blindagem, aula, professor, aluno, replay. Sem travessão. Dia, hora e onde em todas as mensagens. ✔
- Sem promessa de resultado nem números. ✔ "Para que os seus filhos não passem por anos de inventário" é dor, não promessa: confirmar se passa.
- O vocativo "guardião / guardiã do legado" ficou de fora porque não sabemos o gênero de cada lead. Se quiser, entra "Guardiã ou guardião do legado," na abertura da Mensagem 1.
- "Materiais de preparação" só vale se a playlist dos CPLs for mesmo para o grupo (README §7). Confirmar com a frente Grupo.
