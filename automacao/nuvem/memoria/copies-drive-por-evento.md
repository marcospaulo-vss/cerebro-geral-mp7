---
name: copies-drive-por-evento
description: Toda copy de evento vira um Google Doc por peça em Eventos › <evento> › 01 - PRÉ-EVENTO › 01.4 - DISPAROS › 01.4.2 - MENSAGERIA, por fase › canal › dia, via script
metadata:
  type: feedback
---

Toda copy que ele mandar (print, artefato, doc) vai para o Drive do evento, **um doc por peça**, organizada em pastas e subpastas (fase › canal › dia), dentro da pasta do evento em Eventos, no funil: `01 - PRÉ-EVENTO › 01.4 - DISPAROS › 01.4.2 - MENSAGERIA`. É processo fixo: vale para toda copy nova sem ele pedir de novo.

**Why:** em 11/11/2026 ele pediu: "colocar cada cópia em documento separado, organizar por pastas e subpastas e manter isso como um processo… dentro da pasta eventos… no funil".

**How to apply:** escrever a peça em `copy/<canal>/<fase>.md` do projeto e rodar `pecas/fonte/copies-drive.py` (cria pastas, docs, registro e link na coluna COPY). Método em `mensageria/setup-de-evento.md` seção 5. HT33: pasta 01.4.2 = 1an1zUkM46xWKF3cDjXf-usqfuXF9uiWQ. Ver [[copy-link-sempre-drive]] e [[doc-padrao-previa-arte-copy]].
