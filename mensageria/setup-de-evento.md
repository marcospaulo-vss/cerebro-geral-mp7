---
tipo: processo
dominio: mensageria
dono: Marcos Paulo
status: v1 (primeira vez no ATM 2 da Dra. Elaine, 27/10/2026)
atualizado: 2026-10-22
---

# Setup de mensageria de um evento (live, ATM, lançamento)

Volta para [[mensageria/CONTEXT]]. O que montar antes do primeiro disparo de qualquer evento. Primeira aplicação: [[projetos/grupo-participa/elaine/atm-27-2026-10/README|ATM 2 da Dra. Elaine]].

## 1. A tag padrão manda em tudo

Cada evento tem **uma tag padrão** no formato `<produto>-<dia>-<ano>-<mês>` (ex.: `sem-atm-27-2026-10`). Ela vem na frente de **todo** nome:

| Onde | Nome |
|---|---|
| Tag de lead (AC) | `[<tag>] LEAD` |
| Lista de leads (AC) | `[<tag>] LEADS` |
| Automação de onboarding (AC) | `[<tag>] ONBOARDING` |
| Campanha de e-mail (AC) | `[<tag>] E-MAIL · <momento> · <base> · v<n>` |
| Disparo de API (Infobip) | `[<tag>] API · <momento> · <base> · v<n>` |
| Template (Unnichat/Infobip) | `<tag com _>_<momento>_v<n>` (só minúsculas e underscore) |
| Planilha de mensageria | `[<tag>] MENSAGERIA · <evento> · <data>` |

## 2. Checklist do setup

1. **Números:** WABA do Unnichat (fluxo de inscrição) e remetentes da Infobip (disparos). Anotar na aba CONFIG, nunca no repositório (a trava bloqueia telefone).
2. **ActiveCampaign:** tag de lead, lista de leads e automação de onboarding (gatilho: entrou na lista → e-mail de confirmação). Campos usados: nome, e-mail, telefone e `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, `utm_term`, que já existem na conta. Não criar campo novo por evento.
3. **Unnichat:** template de inscrição (Utilidade, 3 variantes) com botões **Confirmar participação** e **Sair** → Mensagem 1 (pré-agendamento) → Mensagem 2 (foto com CTA + link do grupo + informações). Regras: [[mensageria/template-utility]].
4. **Peças:** sempre foto do especialista com CTA grande no meio + copy embaixo. Cada peça leva para um destino só: página de captura, grupo ou live ([[link-inscrito-vs-nao-inscrito]] na memória).
5. **Planilha de mensageria** (modelo: a do ATM 2 da Elaine): abas CONFIG, NOTAS, API, E-MAIL, GRUPO, API · CONFIRMAÇÃO DE INSCRIÇÃO, E-MAIL · CONFIRMAÇÃO DE INSCRIÇÃO. Toda ação entra na NOTAS e no `notas.md` do projeto na hora.
6. **Grupo:** Sendflow (campanha, 2 grupos de folga, antifraude). Ver [[mensageria/meteorico]].
7. **Aprovação:** copy e imagem no chat antes de subir. Teste no final 1203 de 15 a 10 min antes de todo disparo agendado. Depois do disparo, skill `registro-disparo-api`.

## 3. Ordem

Tag → lista e tag no AC → copies (aprovação) → templates no Unnichat (aprovação da Meta) → automação de onboarding (inativa, teste, ativa) → planilha → grupo → régua.

Se fizer isto pela terceira vez, vira skill (`setup-evento-mensageria`).
