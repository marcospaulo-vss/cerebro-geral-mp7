---
name: ditado-no-ar-e-a-main
description: O ditado que roda é o da pasta principal em ~/orca/cerebro-geral-mp7, não o da worktree; a limpeza dele é 100% local por decisão do usuário
metadata:
  type: project
---

O Hammerspoon carrega `automacao/ditado-whisper/ditado.lua` da pasta principal (`~/orca/cerebro-geral-mp7`, branch `main`). Uma worktree pode ter versão bem mais antiga: leia a da pasta principal antes de propor mudança. Testar: `ditadoWhisper.testeIniciar(arquivo)` não cola nada; `hs -c 'hs.reload()'` nunca responde, então rode com limite de tempo.

**Why:** em 06/11/2026 li a versão antiga da worktree e quase propus o que já existia. Na mesma data o usuário decidiu limpeza só no Mac ("pelo Mac tudo local").

**How to apply:** não reintroduzir nuvem na limpeza do ditado; modelo em `~/.local/share/llama/`.

Em 10/11/2026 ele pediu para tirar o organizador local (llama-server + organizar.py) porque o ditado ficou lento: `M.refinar` agora só repassa o texto. Não religar organizador por modelo sem ele pedir.
