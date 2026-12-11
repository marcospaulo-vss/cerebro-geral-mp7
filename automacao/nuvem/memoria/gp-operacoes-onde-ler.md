---
name: gp-operacoes-onde-ler
description: "o clone do gp-operacoes (empresa/) fica fora do repo, em ~/Documents/cerebro-geral-mp7/empresa; ler a versão de origin/homologacao"
metadata:
  node_type: memory
  type: reference
  originSessionId: 8a30f210-7bb1-4074-b5a1-8b90bef53fd7
  modified: 2026-10-22T03:09:36.454Z
---

O `empresa/` citado no CLAUDE.md não existe em ~/orca/cerebro-geral-mp7. O clone do gp-operacoes está em `/Users/admcsm/Documents/cerebro-geral-mp7/empresa` (branch `marcos-paulo`).

Em 22/10/2026 a branch local estava 28 commits atrás e divergida da `origin/marcos-paulo` (não dá fast-forward). Para ler o mais novo sem mexer na branch: `git fetch` e `git show origin/homologacao:<caminho>`.

**How to apply:** antes de levantar qualquer coisa da casa, fazer fetch e ler pelo remoto; citar o caminho do arquivo. Projeto que usou isso: ATM 2 da Dra. Elaine ([[atm-elaine-terminais]]).
