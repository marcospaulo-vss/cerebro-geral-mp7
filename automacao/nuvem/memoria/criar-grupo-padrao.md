---
name: criar-grupo-padrao
description: Todo grupo/campanha no SendFlow segue a skill criar-grupo-sendflow (só admins falam e editam, 450, 1 de folga, modo seguro, sem comunidade, equipe toda admin); pedir só nome, foto e descrição
metadata:
  type: feedback
---

Sempre que ele pedir para criar grupo, usar a skill `criar-grupo-sendflow` e pedir só nome, foto e descrição. Padrão: impedir edição de imagem e nome, só admins enviam, aprovação de entrada desmarcada (só se ele pedir), mensagens temporárias desativadas, contagem a partir de 1, grupos sempre disponíveis = 2 no SendFlow (= um em uso + um de folga; o número conta o grupo em uso), limite de 450, número da contagem no início desativado, grupo (não comunidade), criação em modo seguro, e todos os números da equipe como admin. Números completos em `~/.config/sendflow/admins-equipe.json` (fora do git).

**Why:** em 11/11/2026 ele pediu "como um padrão… um processo… para não dar problema", com o print das configurações da campanha.
**How to apply:** admins configurados antes de criar o grupo; criação com 1 participante; 30 min entre criações no mesmo número; uma conta por ação. Ver [[sendflow-banimentos]] e [[sendflow-envio-seguro]].

**Nome no SendFlow (25/11/2026):** `update-group-subject-action` acrescenta o "#n" sozinho: mandar o nome sem número, senão vira "#2 #2". `update-release` com descrição não propaga aos grupos existentes: usar `update-group-description-action`.

**Números obrigatórios (ordem de 25/11/2026):** em todo grupo ou campanha nova, de todos os projetos, são ADM: finais 9362, 0511 (Dra. Elaine), 6247, 0186 (Isa), 1410, 1832, 2536, 5975 e 6536. Contingência, nunca pôr em grupo: 1203 e 3994 (Marcos Paulo), 0026 e 6209 (Arthur), 0272 (João Pedro). 9362, 0511 e 0186 não estão no SendFlow: entram pelo convite e depois viram ADM. A lista vale sobre a antiga (1203, 6209, 6264 e 9725 saíram). Números completos só em `~/.config/sendflow/admins-equipe.json`.

**Processo de 26/11/2026 (vale sobre "criação com 1 participante"):** campanha → associar só os números da lista (nunca 5005 nem reserva) → um único criador → a campanha cria os grupos. Dra. Elaine (0511) e Isa (0186) sempre em todos os grupos. Avisar o Marcos Paulo de toda campanha e grupo criados. Não vale para o ALP. Documento: mensageria/criar-grupos-sendflow.md.
