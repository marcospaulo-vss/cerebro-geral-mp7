---
name: instalar-skills-sempre
description: toda skill nova criada no repo deve ser instalada em ~/.claude/skills (symlink) além do commit/push
metadata:
  node_type: memory
  type: feedback
  originSessionId: 03cf9ad5-1da9-4401-b50d-c593c6ba4b4e
  modified: 2026-10-20T17:38:48.922Z
---

Ao criar uma skill em `.claude/skills/` do cerebro-geral-mp7, sempre instalar também em `~/.claude/skills/` como symlink para a pasta do repo (fonte única), além de commit e push.

**Why:** o Marcos Paulo pediu "precisa sempre instalar, não esqueça" (2026-10-20) depois que as skills estrategia-ladeira, estrategia-erico e conselho-de-especialistas foram só commitadas.

**How to apply:** `ln -sfn <repo>/.claude/skills/<nome> ~/.claude/skills/<nome>`; avisar que a skill aparece em sessão nova do Claude Code.
