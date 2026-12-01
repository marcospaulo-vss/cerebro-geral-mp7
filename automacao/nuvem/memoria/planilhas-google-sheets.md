---
name: planilhas-google-sheets
description: Planilha para ele é sempre Google Sheets, nunca arquivo xlsx; como criar (conector do Drive converte) e quais contas estão em cada conector
metadata:
  type: feedback
---

Toda planilha entregue a ele precisa ser Google Sheets. Arquivo .xlsx no Mac não serve.

**Why:** em 23/11/2026 entreguei o modelo das 3 planilhas em xlsx e ele corrigiu: "as planilhas precisam ser do google sheets". O Mac dele não tem Excel nem Numbers.

**How to apply:** gerar o xlsx e subir com `create_file` do Drive (base64Content = `sha256:<hash>:<caminho>`), que converte mantendo fórmulas, cores e menus; pasta própria com edição só para a conta de trabalho dele. Conector do Drive = isabela@ (dona do arquivo); conector do Sheets e ponte local abrem o que a conta marcospaulo@ abre. Depois: fuso America/Sao_Paulo, `;` nas fórmulas, conferir com a ponte. Modelo: pasta 1XQ5GM3qUSVSZcALQbWMShcc4Jhwm_nDA. Ver [[planilha-ponte-local]] e [[regua-no-drive-para-revisao]].
