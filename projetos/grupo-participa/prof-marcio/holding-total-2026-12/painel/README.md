---
tipo: spec
projeto: holding-total-2026-12
atualizado: 2026-11-26
---

# HT34 no sistema de mensageria

O HT34 usa a tela única do sistema (`projetos/grupo-participa/elaine/sem-07-2026-12/painel/tela.html`). Clicar no cartão Holding Total da tela de projetos troca a fonte de dados, as fases, o logo e as cores.

| Peça | O quê |
|---|---|
| `plano.py` | Fases e peças iniciais (da concepção e das tarefas do ClickUp). Sem copy, sem dado de lead |
| `sobe_ht34.py` | Cria a tabela `ht34_painel`, grava o plano (`--plano`), sobe o fluxo `[holding-total-2026-12] PAINEL · dados` (webhook `painel-seminario-dados-ht34`, mesmo login do sistema) e o cartão `proj:ht34` |
| `patch_tela.py`, `patch_tela2.py` | Deixam a tela pronta para mais de um projeto (`PJS`, `PJ()`, `aplicaPJ()`). Já aplicados; só rodam de novo numa tela sem `PJS` |
| `cores_ht.py` | Gera as regras `body.pj-ht` com a paleta do HT (noite, grafite, papel, kraft, laranja). Roda de novo sem duplicar |

**Ainda não tem:** planilha de mensageria do HT34 e coleta (API, e-mail, grupo, cliques). Quando a planilha existir, a coleta grava a chave `planilha` na `ht34_painel` e o `plano.py` sai de cena.
