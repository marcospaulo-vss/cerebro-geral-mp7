---
tipo: ferramenta
atualizado: 2026-10-28
---

# Organização das copies (GitHub e Drive)

- `organiza_copy.py`: gera `copy/<canal>/<etapa>/<data>_<hora>_<código>_<nome>.md` (uma peça por arquivo) e os índices `copy/README.md` e `copy/<canal>/README.md`. Lê um retrato da planilha (`API_v/f.json`, `E-MAIL_v/f.json`, `GRUPO_v/f.json`, da ponte `ler`/`formulas`), os templates da Infobip (`tpls.json`), os HTML de e-mail e os MDs de `copy/<canal>/_antigos/`.
- `sobe_drive.py`: sobe um Google Doc por peça para `01.4.1 - MENSAGERIA/00 · POR ETAPA/<etapa>/<canal>/` pela ponte (`doc_html`) e grava os links em `docs_novos.json`.
- A pasta de trabalho (retrato da planilha, templates, links) fica fora do git: `ORG_DIR=<pasta> python3 organiza_copy.py`.
- Peça nova: entra na planilha na seção certa, roda os dois scripts, e a coluna COPY da linha recebe o link do doc.
