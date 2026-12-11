---
name: atm-elaine-numero-envio
description: ATM da Dra. Elaine — API (Infobip) sai só pelo remetente final 1864 (foto dela); o final 2976 é do Holding Brasil
metadata:
  node_type: memory
  type: feedback
  originSessionId: 0d1811c5-63ad-430c-b835-85319d059902
  modified: 2026-10-27T20:49:38.115Z
---

Todo disparo de API (Infobip) do ATM da Dra. Elaine sai **somente** pelo remetente de final 1864, que tem a foto dela. Nunca pelo de final 2976, que está com a foto do Holding Brasil. O número completo está no `FROM` do `envia.py` do projeto. Os templates `sem_atm_27_*` são da mesma conta e já aparecem no 1864.

**Why:** ordem do Marcos Paulo em 27/10/2026 17h45: o lead precisa ver a foto da Elaine no remetente.

**How to apply:** conferir o `FROM` do `envia.py` (e de qualquer script de API) antes de disparar; submeter templates pelo caminho do sender 1864. Grupos no SendFlow seguem a conta que ele indicar (em 27/10: Disparo 3, final 9725). Ver [[canais-padrao-api-email]] e [[atm-elaine-terminais]].

**Grupos (SendFlow), 29/10/2026:** as contas com a foto da Dra. Elaine são as de final **9725** (Disparo 3), **1153** e **5975**. Se um envio de grupo falhar, reenviar só por uma delas, nunca por conta com a foto do Prof. Marcio. Ordem do Marcos Paulo: "garanta quem tá com a foto da Dra. Elaine… acompanhe até tudo ser enviado". Ver [[grupo-acompanhar-sendflow]].
