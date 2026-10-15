# Diário do Comercial

Registro do que o Marcos Paulo pediu e do que foi feito na frente Comercial. A nota amarela "Comercial" do canvas tem o mesmo texto. O registro de tudo, inclusive o que não é do Comercial, está em `bloco-de-notas.md`.

Status: pendente, fazendo, concluído.

## Pendências

- [ ] Testar os agentes `comercial-atendimento` e `comercial-reuniao`, só leitura
- [ ] Melhorar o `comercial-contato-historico`: buscar os nomes dos parados (a busca não traz nome nem dias parados)
- [ ] Revogar depois o token que foi colado no chat (CRM, Configurações > Conectar ao Claude), se for pessoal
- [ ] Organizar o Comercial no topo do canvas (o Maestri não tem comando de posição; o Marcos arrasta)

## Decisões

- Fonte da verdade: o CRM Participa. A Clint só termina o que já estava aberto. O playbook do `empresa/` (versão 1) ainda trata a Clint como CRM.
- Três agentes só de leitura (opção A). Quem grava no CRM, envia WhatsApp ou posta no Slack é o agente "Marcos Paulo" ou o Maestro, depois do ok, item por item.
- Slack sempre o do Marcos Paulo (marcospaulo@advmais.com, PARTICIPA). Nunca o do Jonathan.
- O token do CRM pode enxergar o time inteiro. Os agentes só agem em lead do Marcos.
- Commits só no repo `cerebro-geral-mp7`. Nunca no `empresa/`.

## Registro

### 2026-10-15

| Hora | Pedido | O que foi feito | Status |
| ---- | ------ | --------------- | ------ |
| 11:23 | Estudar o Comercial e propor a estrutura de agentes, sem criar nada | Li `empresa/` (branch marcos-paulo), o playbook do departamento e a porta de Atendimento. CRM bloqueado (token) | concluído |
| 12:25 | Token novo do CRM | MCP `comercial` conectado nos dois perfis, token fora de qualquer arquivo | concluído |
| 12:33 | Reler o que não consegui ler | CRM: 11 funis, 71 seções de playbook, 4 números de WhatsApp. Slack e Clint abriram | concluído |
| 14:14 | Montar a estrutura | Três agentes em `.claude/agents/` e `regras-comuns.md` | concluído |
| 14:39 | Ligar CRM, Slack e Clint no lado do Marcos | Clint copiada para o perfil dele; Slack já estava; CRM já estava | concluído |
| 15:08 | Concluir o teste de leitura | 234 negócios abertos sem próximo passo; os 5 mais parados em "Checkout e recuperação · HM", etapa "Ligar em até 15 min", desde 06/10. Nada gravado | concluído |
| 15:11 | Montar os agentes no Maestri | Terminais "Atendimento", "Reunião" e "Contato e histórico", com `claude --agent` | concluído |
| 15:15 | Qual o limite para operar? | Sim, com ok antes. Slack e ClickUp do Marcos só pelo agente "Marcos Paulo" | concluído |
| 15:18 | Opção A | Agentes ficam só de leitura | concluído |
| 15:25 | Separar Comercial e Mensageria no cérebro, com nota amarela só do Comercial | Pastas `comercial/` e `mensageria/`, regras movidas para `comercial/`, nota "Comercial" no canvas | concluído |
