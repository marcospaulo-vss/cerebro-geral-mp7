---
name: canais-padrao-api-email
description: "API em massa sempre pela Infobip (Unnichat quase nunca); e-mail sempre pelo ActiveCampaign; todo disparo de API para base tira os inscritos antes; estratégia de API e de e-mail em MDs separados; sempre olhar a estratégia anterior no gp-operacoes"
metadata:
  type: feedback
---

Regras do Marcos Paulo (22/10/2026, ATM 2 da Dra. Elaine):
- **API = sempre Infobip** (número do especialista; Elaine = final 2976). O Unnichat ele "quase não vai usar" (fica o onboarding). **E-mail = sempre ActiveCampaign.**
- **Todo disparo de API para base: tirar antes quem já se inscreveu.** Só quem não se inscreveu recebe o link da página.
- **Estratégia de API e de e-mail em MDs separados** (`planos/api.md`, `planos/email.md`): são públicos diferentes.
- Toda copy de API vai com **imagem**. Teste de **formato por dia** (quadrado, retangular 1,91:1, vertical foto grande, vertical texto) para ver o que converte.
- "Falta 1 hora" e "ao vivo" não entram na régua de captação: ele faz na hora da live.
- Antes de montar a estratégia, **ler a estratégia anterior no gp-operacoes** (ex.: `projetos/2026-10-atm-elaine-1/concepcao.md`: reativação, by the way, 3 ao cubo, live) e os templates usados na Infobip.
- Links: planilha "Links e UTM's" (1EJW0dvSBECjK8iar8QtRNoLYcr26Ol-DrsC_HaA8vpA), aba do evento (ATM Elaine: "Seminário ATM"), encurtados por fase e canal.

**Why:** ele padroniza ferramentas por canal e quer medir cada canal separado.
**How to apply:** ver [[link-inscrito-vs-nao-inscrito]], [[tag-padrao-evento]], [[copy-primeira-pessoa]]. Import na Infobip: People API, criar a tag e `PATCH /people/2/tags/{nome}/persons` (lotes de 1.000); quem já existe dá 409 no batch de criação, mas recebe a tag.
