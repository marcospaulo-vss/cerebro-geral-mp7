---
name: criar-grupo-sendflow
description: Cria campanha e grupos de WhatsApp no SendFlow no padrão fixo do Marcos Paulo (só admins falam, só admins editam, 450 pessoas, 2 grupos de folga, modo seguro, sem comunidade, todos os números da equipe como admin). Use sempre que ele pedir "cria um grupo", "cria a campanha do grupo", "abre um grupo novo", "grupo do evento" ou "grupo do meteórico".
---

# Criar grupo no SendFlow (padrão fixo)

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
| Grupos sempre disponíveis | `group.margin` | `2` |
| Limite de pessoas por grupo | `group.limit` | `450` |
| Número da contagem no início do nome | `group.numberplacedonstart` | `false` |
| Criar grupo, não comunidade | `group.communityEnabled` | `false` |
| Criação automática de grupos | `group.disabledGroupSpawn` | `false` (para manter os 2 de folga) |
| Método de criação | `group.groupCreationMode` | `safe` |
| Nome, foto e descrição padrão | `group.name`, `group.image`, `group.fixedDescription` | os que ele passou |
| **Admins** | `group.admins` | **todos os números da equipe** (seção 3) |
| Contas associadas | `accountIds` | todas as contas conectadas (`list-accounts`) |
| Conta criadora | `accountAdvancedCreation: true` + `accountCreationIds` | só o número mais seguro (hoje o final 9725, Business e antigo) |

**Os admins vão na campanha ANTES de criar qualquer grupo.** Sem admin configurado, o grupo é criado no WhatsApp mas não entra na campanha (`actions-campaign-missing-group-admins`), e a API não devolve o ID: o grupo fica órfão (aconteceu em 11/11 com o grupo 1 do meteórico).

## 3. Números da equipe (admins de todo grupo)

Os números completos ficam **fora do repositório**, em `~/.config/sendflow/admins-equipe.json` (a trava do cérebro bloqueia telefone no git). Leia de lá e passe a lista `admins` inteira em `group.admins`.

| Final | Quem | Situação |
|---|---|---|
| 0186 | Isabela | fora do SendFlow |
| 0541 | | conta do SendFlow |
| 1153 | | fora do SendFlow |
| 1203 | Marcos Paulo | conta do SendFlow (desconectada em 11/11) |
| 1410 | | conta do SendFlow |
| 2536 | | conta do SendFlow (reconectada em 11/11; não é criador) |
| 5975 | | conta do SendFlow |
| 6264 | Elaine | fora do SendFlow |
| 9362 | | fora do SendFlow |
| 9725 | | conta do SendFlow, criador |
| 0511 | Elaine | **falta o número completo** |
| 6247 | Elaine | **falta o número completo** |
| 6209 | | **falta o número completo** |
| João Pedro | | **falta o número completo** |
| 3994 | | banido em 10/11, não usar |

Quando ele passar um número que falta, grave no `admins-equipe.json` e atualize esta tabela (só o final).

## 4. Criar os grupos com segurança

1. Conferir a campanha com `get-release` (admins, limite, modo seguro) antes de criar.
2. Criar o 1º grupo com `group-create` pela conta criadora, **com um único participante** (o 1203 ou outro número nosso). Nunca colocar várias pessoas na criação: foi assim que o 2536 caiu em 10/11.
3. Confirmar com `list-actions` que o `releaseGroupImport` deu `success` e pegar o link em `get-release-groups`.
4. **30 minutos entre duas criações no mesmo número.** Para o 2º grupo de folga, esperar ou deixar a criação automática (modo seguro) fazer.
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

## 6. Entregar

Responder com: link da campanha (`https://sndflw.com/i/<releaseId>`), convite direto de cada grupo, admins confirmados e o que falta (números incompletos, grupo sem foto). Registrar no `notas.md` do projeto e na aba NOTAS da planilha de mensageria.
