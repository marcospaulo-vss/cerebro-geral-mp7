---
name: drive-mensageria-atm-elaine
description: Toda peça enviada (copy, imagem, foto) do ATM 2 Elaine vai para o Drive na pasta 01.4.1 - MENSAGERIA, por fase, na hora
metadata:
  type: feedback
---

Tudo o que for enviado ou programado (API, e-mail, grupo: copy, arte, foto) sobe para o Drive, em documento por peça dentro da pasta da fase, e entra no 00 · ÍNDICE. ATM 2 Elaine: Seminário ATM 2 - Outubro (27/10) → 01 - PRÉ-EVENTO → 01.4 - DISPAROS → 01.4.1 - MENSAGERIA (copies e artes), id 1XR4bAmCgEGZEllZMDZuKECBBqLyRDFKs; fases 01 ONBOARDING 1rUfe0x3DFkdzqlY0AKkXmU9-ri12Ok2B, 02 REATIVAÇÃO 1yx0A9UBHI_KSDViUXnht71AXbf3xadjH, 03 VÉSPERA 1CZtKjULBHAi6uLOmyv_F19AArTQIp-CU, 04 DIA DO EVENTO 17O-s1THlcK29nUHq9Z5ufDerQiS0XOM2; índice 1VLji7fgw15xD6KjMKSrEfVO1LtRodxd71vcXSQz9ae8.

Desde 28/10/2026 a organização vale por etapa, igual à planilha: `00 · POR ETAPA` (id 1ZekcKeOvVTXRVNpA-gMyMXEYxP3fLsB5) → etapa → API / E-MAIL / GRUPO, um doc por peça, índice `00 · ÍNDICE POR ETAPA`; a coluna COPY da planilha aponta para o doc. GitHub espelha: `copy/<canal>/<etapa>/<data>_<hora>_<código>_<nome>.md`. Geradores em `pecas/fonte/organiza/`. As pastas 01 a 04 por fase ficam como histórico.

**Why:** o Marcos Paulo, em 26/10/2026: "a partir de agora, tudo que a gente mandar vai subir para lá... absolutamente tudo".
**How to apply:** peça nova vai para a pasta da etapa e do canal, com o código da planilha no nome;  documento novo pelo conector do Google Drive (`create_file` com HTML; `<img src>` de link público embute a arte), nome `CANAL · PEÇA · tema · dd-mm hh · STATUS`; arte solta pela ponte (`planilha.py subir_url`). Mudou o status, atualizar o nome/índice. Em evento novo, criar a mesma estrutura na pasta de disparos do evento. Ver [[planilha-sempre-atualizada]].
