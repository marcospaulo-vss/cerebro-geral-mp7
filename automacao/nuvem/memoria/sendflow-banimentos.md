---
name: sendflow-banimentos
description: Números do SendFlow banidos em sequência (10/11/2026); padrão observado e regras para criar grupo sem queimar número
metadata:
  node_type: memory
  type: project
  originSessionId: a1e2f6a5-8ebd-4dcc-a3a7-bc4ca314d94c
  modified: 2026-11-10T15:41:01.011Z
---

Em 10/11/2026 (horário de Brasília): 3994 (Elaine 2) banido às 10h57. 2536 (Marcio 1) criou um grupo às 11h01, trocou dois links às 11h08 e 11h12 (o SendFlow troca os links sozinho quando um número cai) e recebeu meu `group-create` com 6 participantes às 11h14. A criação falhou com "Connection Closed" e o número foi banido às 11h15. O 1410 caiu às 11h36, sem banimento. O 9725 (número antigo, Business) criou o grupo Holding Total às 11h16 e continuou de pé. Na noite de 09/11 o 2536 já tinha apagado cerca de 30 mensagens em grupos em poucos minutos ([[sendflow-envio-seguro]]).

**Why:** o WhatsApp não informa o motivo do banimento. Pela ordem dos fatos, o que mais pesa é muita ação automática em sequência no mesmo número: criar grupo já colocando pessoas dentro, trocar links, apagar mensagens em massa e mandar para muitos grupos.

**How to apply:** criar grupo só por número antigo e aquecido; colocar no máximo 1 participante na criação, e os outros entram pelo link e depois viram admin; esperar ≥ 30 min entre criações no mesmo número; nunca insistir no mesmo número depois de "Connection Closed"; usar `groupCreationMode: "safe"`; não apagar mensagens em massa; dividir as ações entre vários números.

**Configuração de 10/11 (pedido dele):** 9725 associado às 71 campanhas ativas e marcado como criador em 25, com a criação automática de grupos desligada em todas as campanhas em que ele poderia criar. Ele não pode criar grupo sozinho. As duas do PB (MQL e GERAL) seguem criando pelo 5975. Campanha que perde todas as contas associadas (número banido ou apagado) aparece como desativada no painel. 0541 = …0541.

**Depois (10/11, pedido dele):** os 5 números conectados (0541, 5975, 1203, 1410, 9725) estão associados às 71 campanhas ativas. Por isso, envio de grupo sempre com conta indicada (`accountsFrom: "accounts"`); usar "todas as contas da campanha" duplica a mensagem.

**Campanha nova (11/11/2026):** antes do `group-create`, a campanha precisa ter pelo menos um admin em `group.admins` (use o número que entra na criação, ex.: 1203). Sem isso o grupo é criado no WhatsApp, mas a importação para a campanha falha (`actions-campaign-missing-group-admins`) e a API não devolve o GID: o grupo fica órfão e só volta com o link ou o ID tirado do celular.

**17/11/2026:** 9725 (Elaine Antigos) banido às 10h02. 2536 voltou como conta nova (Lys05…) e foi associado às 72 campanhas ativas. 1223, 3994 e 6933 estão conectados mas fora dos grupos da Black e do CNHF; admins reais lá são 0541, 1410 e 5975. Ver mensageria/numeros-nos-grupos-sendflow.md.
**17/11/2026, grupos SV:** 1410 banido às 13h44 depois de criar 3 grupos (12h45, 13h15, 13h45 tentativa) com 1 participante, 30 min entre criações no mesmo número, além do 2536 e 9725 já caídos. A criação seguinte deu "Connection Closed" (428). Logo depois o SendFlow agendou sozinho uma troca de link de convite (updateGroupInviteCode) na conta que sobrou — cancelada para não quebrar links já entregues. 30 min entre criações não bastou para o 1410 (android, não Business).

**18/11/2026:** a 5975 foi banida (13h49 na campanha PB, 14h45 nos antigos); ações dela falham com "conta não está logada" e não avisam. Sobrou o 3994 para tudo nos antigos e nas trocas de nome do VIP/GERAL (o 0541 não pertence à campanha VIP para troca de nome). Depois de um banimento: `list-accounts` → cancelar as ações futuras da conta em todas as campanhas (mensagens E trocas de nome) → refazer em outra conta.

**18/11/2026 à noite:** 1223 banido 19h24, 3994 e 0541 19h35, 2536 21h47 (5975 13h47). 1223 e 3994 vinham entrando em ~25 grupos cada em 3h30 e mandando a régua da live no mesmo dia; 0541 não entrou em nada e caiu igual. Banido pode aparecer como "connected" no SendFlow: conferir `whatsappSuspension.suspended` antes de usar.
