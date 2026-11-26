---
tipo: procedimento
atualizado: 2026-11-26
status: rascunho em montagem com o Marcos Paulo
---

# Criar grupos no SendFlow com segurança

Volta para [[mensageria/CONTEXT]]. O detalhe técnico (campos da API) fica na skill `.claude/skills/criar-grupo-sendflow/SKILL.md`; a história dos banimentos, em [[mensageria/licoes-e-incidentes]].

**Vale para todos os projetos (Dra. Elaine, Prof. Marcio, Patrimônio Brasil), menos o do ALP**, que tem conta própria no SendFlow. Números aqui só pelo final; os completos ficam fora do repositório, em `~/.config/sendflow/admins-equipe.json`.

## O jeito certo, em 4 passos

1. **Criar a campanha** no SendFlow, com a tag do evento no nome.
2. **Associar os números à campanha.** Associar só os números da lista abaixo (os que estão conectados no SendFlow), e nenhum outro, mesmo que apareça como conectado. Quem não está na lista só entra se o Marcos Paulo mandar acrescentar.
3. **Escolher um número só como criador.** Só ele cria grupo.
4. **Deixar a campanha criar os grupos** (criação pela campanha, em modo seguro). Nunca criar grupo à mão com uma pessoa só ou com várias pessoas dentro.

Nome, foto e descrição **não são obrigatórios** para criar. Se não vierem, o grupo nasce sem eles e depois se pede a troca.

## Configuração da campanha (sempre igual)

| Item | Valor |
|---|---|
| Quem fala no grupo | só administradores |
| Quem muda nome e foto | só administradores |
| Pessoas por grupo | 450 |
| Grupos disponíveis | 2 (um em uso e um de folga) |
| Aprovação para entrar | desligada |
| Mensagens temporárias | desligadas |
| Tipo | grupo (não comunidade) |
| Modo de criação | seguro |
| Administradores | os 9 da lista abaixo, **colocados antes de criar qualquer grupo**. Sem isso o grupo nasce fora da campanha |

## Números

**Os 9 administradores de todo grupo** (ordem de 25/11/2026, confirmada em 26/11):

| Final | Quem | No SendFlow? |
|---|---|---|
| 9362 | a definir | não: entra pelo convite e depois vira administrador |
| 0511 | Dra. Elaine | não: entra pelo convite e depois vira administrador |
| 6247 | a definir | sim |
| 0186 | Isa | não: entra pelo convite e depois vira administrador |
| 1410 | a definir | sim (caiu em 17/11; promover quando voltar) |
| 1832 | a definir | sim |
| 2536 | a definir | sim |
| 5975 | a definir | sim |
| 6536 | a definir | sim |

**A Dra. Elaine (0511) e a Isa (0186) precisam estar em todos os grupos, sempre.** Como não estão no SendFlow, depois que o grupo nasce é preciso mandar o convite para elas e promovê-las a administradoras. Conferir que entraram.

**Número criador:** um só por campanha, escolhido entre os associados. Qual: **a definir** (o 9725, criador antigo, foi banido em 17/11).

**Nunca associar:**
- **5005**: mesmo aparecendo no SendFlow, não entra na campanha.
- **Reserva**, que nunca entra em grupo: 1203 e 3994 (Marcos Paulo), 0026 e 6209 (Arthur), 0272 (João Pedro).

## Avisar o Marcos Paulo

Ele é avisado **sempre** que se cria uma campanha ou um grupo, e só disso. O aviso diz:
- o nome da campanha e do grupo;
- o número criador;
- o link do grupo;
- se a Dra. Elaine e a Isa já entraram e são administradoras.

## Cuidados para não perder número

- Uma ação por vez, por um número só. Nunca "todas as contas" ao mesmo tempo.
- Número que deu erro de conexão ("Connection Closed") fica parado 24 h.
- Antes de usar um número, conferir se não está banido: o SendFlow pode mostrar como conectado um número que caiu.
- Nunca retomar uma ação agendada (ela dispara na hora).
- Mudar os administradores de uma campanha que já tem grupos mexe nos grupos sozinho e pode trocar o link de convite: conferir as ações logo depois.

## A definir com o Marcos Paulo

- Qual é o número criador hoje (e qual é o de reserva, se o criador cair).
- O nome de quem usa os finais 9362, 6247, 1410, 1832, 2536, 5975 e 6536.
- Quem segue este passo a passo: a equipe no site do SendFlow, o Claude pela integração, ou os dois.
- Limite de criações por número por dia.
