---
name: app-limite-300-caracteres
description: Avisos do app do PB têm limite de 300 caracteres no texto; conferir a contagem antes de entregar
metadata:
  type: feedback
---

O texto do aviso no app do Patrimônio Brasil corta em 300 caracteres (título à parte). Toda copy de app sai com no máximo 300, contada antes de ir para doc e planilha.

**Why:** em 10/11/2026 o Marcos Paulo mostrou o CPL2-APP-01 cortado no meio ("quanto a s") e pediu para ajustar todos.
**How to apply:** contar com len() antes de entregar; mirar 280 a 295. `aba-app.py` do PB para se algum texto passar de 300. Ver [[pb-fatos-do-projeto]].
