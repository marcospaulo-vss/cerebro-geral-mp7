---
name: criar-grupo-sendflow
description: Cria campanha e grupos de WhatsApp no SendFlow no padrão fixo do Marcos Paulo (só admins falam, só admins editam, 450 pessoas, 1 grupo de folga, modo seguro, sem comunidade, todos os números da equipe como admin). Use sempre que ele pedir "cria um grupo", "cria a campanha do grupo", "abre um grupo novo", "grupo do evento" ou "grupo do meteórico".
---

# Criar grupo no SendFlow (padrão fixo)

> **REGRAS EM VIGOR DESDE 18/12/2026 (valem sobre tudo abaixo):** `mensageria/areas/08-execucao.md`, seção 8.4. Resumo: criação automática **sempre desligada** (`disabledGroupSpawn: true`), religada só para nascer um grupo; um criador por casa (Marcio 6536, Elaine 6933 a confirmar), emissor separado (Marcio 6247, Elaine 0541); no máximo 2 criações por criador por dia com 2 h entre elas, nunca nas 48 h antes da live; 450 quente / 350 frio; cada número só nas campanhas do evento ativo da própria casa; a lista de 9 admins fixos abaixo está desatualizada: usar a lista viva (`list-accounts`).

Processo definido pelo Marcos Paulo em 11/11/2026: "sempre quando eu pedir para você criar um grupo, vai ser nesse modus operandi". O objetivo é não dar problema: nada de banimento, nada de grupo fora da campanha, nada de grupo sem os nossos admins.

## 1. Pedir só o que é dele

Pergunte apenas o que falta, numa mensagem só:

1. **Nome do grupo** (ex.: "Oportunidade 2027 | 13/11").
2. **Foto** (ou ofereça fazer no modelo aprovado: Marcio recortado sorrindo, data grande no peito, só a logo do evento, sem círculo; gerador `gera-arte-ht.js` do HT33, função `fotoGrupoModelo`).
3. **Descrição** (ou eu escrevo e mostro antes de aplicar).

O resto não se pergunta: segue o padrão abaixo. O nome da **campanha** leva a tag do evento (ex.: `holding-total-2026-11-meteorico`), ver a memória `tag-padrao-evento`.

## 2. Configuração da campanha (sempre igual)

`create-release` (tipo `WhatsRelease`) e depois **um** `update-release` com:

| Painel do SendFlow | Campo da API | Valor |
|---|---|---|
| Impedir que participantes editem imagem e nome | `group.locked` | `true` |
| Apenas admins podem enviar mensagem | `group.onlyAdminsSpeak` | `true` |
| Exigir aprovação de admin para participantes | `group.joinApprovalOnCreate` | `false` (só `true` se ele pedir) |
| Mensagens temporárias | `group.disappearingMessagesInChat` | desativado (`-1`) |
| Início da contagem | `group.countStart` | `1` |
| Grupos sempre disponíveis | `group.margin` | `2` = **um grupo em uso + um de folga**. No SendFlow esse número conta o grupo em uso; com `1` não existe reserva (testado em 11/11) |
| Limite de pessoas por grupo | `group.limit` | `450` |
| Número da contagem no início do nome | `group.numberplacedonstart` | `false` |
| Criar grupo, não comunidade | `group.communityEnabled` | `false` |
| Criação automática de grupos | `group.disabledGroupSpawn` | `false` (para manter o grupo de folga) |
| Método de criação | `group.groupCreationMode` | `safe` |
| Nome, foto e descrição padrão | `group.name`, `group.image`, `group.fixedDescription` | os que ele passou |
| **Admins** | `group.admins` | **todos os números da equipe** (seção 3) |
| Contas associadas | `accountIds` | todas as contas conectadas (`list-accounts`) |
| Conta criadora | `accountAdvancedCreation: true` + `accountCreationIds` | só o número mais seguro (hoje o final 9725, Business e antigo) |

**Os admins vão na campanha ANTES de criar qualquer grupo.** Sem admin configurado, o grupo é criado no WhatsApp mas não entra na campanha (`actions-campaign-missing-group-admins`), e a API não devolve o ID: o grupo fica órfão (aconteceu em 11/11 com o grupo 1 do meteórico).

## 3. Números da equipe (admins de todo grupo)

Os números completos ficam **fora do repositório**, em `~/.config/sendflow/admins-equipe.json` (a trava do cérebro bloqueia telefone no git). Leia de lá e passe a lista `admins` inteira em `group.admins`.

**Obrigatórios em todo grupo e campanha, de todos os projetos (Marcos Paulo, 25/11/2026):**

| Final | Quem | Situação em 25/11 |
|---|---|---|
| 9362 | | fora do SendFlow: entra pelo convite |
| 0511 | Dra. Elaine | fora do SendFlow: entra pelo convite |
| 6247 | | conectado |
| 0186 | Isa | fora do SendFlow: entra pelo convite |
| 1410 | | caiu (banido): promover quando voltar |
| 1832 | | conectado |
| 2536 | | conectado, com marca de banido no SendFlow |
| 5975 | | conectado |
| 6536 | | conectado |

**Contingência, nunca pôr em grupo:** 1203 e 3994 (Marcos Paulo), 0026 e 6209 (Arthur), 0272 (João Pedro). Teste de API continua no 1203. O 0541 e o 1223 operam as ações no SendFlow.

Quando ele passar um número que falta, grave no `admins-equipe.json` e atualize esta tabela (só o final).

## 4. Criar os grupos com segurança

> **26/11/2026, vale sobre os passos 2 e 4 abaixo:** o grupo é criado pela própria campanha (criação automática, modo seguro), nunca à mão com uma pessoa só. Associar à campanha só os números da lista de [[mensageria/criar-grupos-sendflow]] (nunca o 5005 nem a reserva), um único criador, e avisar o Marcos Paulo de toda campanha e grupo criados. Nome, foto e descrição não são obrigatórios para criar.

1. Conferir a campanha com `get-release` (admins, limite, modo seguro) antes de criar.
2. Criar o 1º grupo com `group-create` pela conta criadora, **com um único participante** (um dos obrigatórios conectados). Nunca colocar várias pessoas na criação: foi assim que o 2536 caiu em 10/11.
3. Confirmar com `list-actions` que o `releaseGroupImport` deu `success` e pegar o link em `get-release-groups`.
4. **30 minutos entre duas criações no mesmo número.** Para o grupo de folga, esperar ou deixar a criação automática (modo seguro) fazer.
5. Contas do SendFlow entram pelo link, **uma por vez**, com 1 a 2 min entre elas (`join-groups-action` com `accountIds` de uma conta e o `groupIds`).
6. A conta criadora promove os números a admin (`make-group-admin`, `chooseSpecificGroups: true`). Números fora do SendFlow entram pelo convite e são promovidos depois.
7. Conferir de verdade com `check-account-release-compatibility` (o campo `admins` de `get-release-groups` não é confiável).
8. Nome, foto e descrição: `update-group-subject-action`, `update-group-picture-action` e `update-group-description-action`, cada um por **uma conta só** (`accountIds` com um ID). Omitir `accountIds` faz todas as contas da campanha agirem ao mesmo tempo.

## 5. Regras de segurança (valem sempre)

- Uma conta por ação. Nunca "todas as contas" em envio ou alteração de grupo.
- No máximo ~1 chamada a cada 20 a 30 s na API; GET /releases só a cada 5 min. Parar no primeiro `api-key-blocked`.
- Número com "Connection Closed" fica parado por 24 h.
- Nunca `resume` em ação agendada (dispara na hora).
- Ver as memórias `sendflow-banimentos` e `sendflow-envio-seguro`.

## 7. Lições ao ajustar campanha que já existe (11/11/2026)

- `update-release` com `group` numa campanha ativa **propaga sozinho** para os grupos existentes, usando uma conta qualquer da campanha. Em 11/11 ele escolheu o 2536, que não estava no grupo, e falhou ("forbidden"). Antes de mudar admins numa campanha existente, garanta que todas as contas associadas estejam no grupo, ou refaça à mão: `update-group-setting-action` (`locked`) e `make-group-admin` por uma conta que já é admin.
- Tirar um número da lista de admins faz o SendFlow **rebaixar** esse número nos grupos (`demoteGroupAdmin`).
- A propagação pode **agendar troca do link de convite** (`updateGroupInviteCode`). O link da campanha (sndflw) continua funcionando, mas convites diretos já enviados param. Confira `list-actions` logo depois e cancele (`cancel-actions`) se não foi pedido.
- Ligar a criação automática (`disabledGroupSpawn: false`) com folga faz o SendFlow criar grupo na hora, pela conta criadora; em modo seguro ele cria só com o criador e agenda a entrada dos admins com 4 a 7 min entre cada um. Respeitar 30 min desde a última criação do mesmo número antes de ligar.
- Números fora do SendFlow só viram admin depois de entrar no grupo pelo convite. Mandar o convite para eles e promover depois.

## 6. Entregar

Responder com: link da campanha (`https://sndflw.com/i/<releaseId>`), convite direto de cada grupo, admins confirmados e o que falta (números incompletos, grupo sem foto). Registrar no `notas.md` do projeto e na aba NOTAS da planilha de mensageria.

## 8. Lições de 25/11/2026

- `update-group-subject-action` e `update-release-group` acrescentam o "#n" sozinhos: mandar o nome **sem** número, senão vira "#2 #2".
- `update-release` com descrição não chega aos grupos que já existem: usar `update-group-description-action`.
- Quem troca nome ou descrição precisa ser ADM do grupo, senão volta "forbidden".
- Depois de criar, registrar o grupo e os números na aba NÚMEROS da planilha e conferir no painel, em Grupos › Números e links.
- **Testar o link `sndflw.com/i/<releaseId>` só com User-Agent de navegador** (10/12/2026): para robô (curl puro) ele devolve convites aleatórios, até de campanha que não existe. No navegador leva ao grupo certo, ou dá 404 "nenhum grupo disponível" enquanto o grupo não nasce.
- Antes de escolher o criador, ver `list-accounts` (`whatsappSuspension`) e as últimas ações do número: banido, com "Connection Closed" recente ou no meio de envio não cria grupo (10/12/2026).
- **Modo seguro deixa o "só administradores falam" para o dia seguinte** (10/12/2026): depois que o grupo nasce, mandar `update-group-setting-action` com `announcement`, por uma conta admin, em cada grupo, e conferir em `check-account-release-compatibility` (`settings.onlyAdminsSend`).
- Com `margin: 2` numa campanha nova, o SendFlow criou o #2 só 10 minutos depois do #1, pelo mesmo número, e o criador caiu às 18h20 (10/12/2026). Começar com `margin: 1` e subir para 2 depois de 30 minutos.
