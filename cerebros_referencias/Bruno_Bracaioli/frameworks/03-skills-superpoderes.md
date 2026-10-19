---
tipo: framework
especialista: Bruno Bracaioli
tema: skills-superpoderes
atualizado: 2026-10-19
---

# Framework 03: Engenharia de Skills Modulares

## 1. O Conceito de Skill

Uma **Skill** é uma habilidade especializada que entra no contexto do agente apenas quando uma condição semântica é atingida. Enquanto o `CLAUDE.md` fica sempre carregado, as skills são carregadas sob demanda, economizando memória e mantendo a atenção do modelo afiada.

---

## 2. Anatomia de uma Skill Perfeita (`SKILL.md`)

```yaml
---
name: nome-da-skill
description: Gatilhos claros e objetivos de QUANDO e COMO acionar esta skill. Inclua palavras-chave e intenções do usuário.
---

# Título da Skill

Instruções diretas, imperativas e com exemplos.
```

### Regras de Engenharia do Bracaioli:
1. **Limite de 500 Linhas:** Se o seu `SKILL.md` passar de 500 linhas, ele está sobrecarregando o contexto. Quebre em subarquivos (`references/` ou `scripts/`).
2. **Exemplos Input/Output:** Sempre inclua pelo menos 2 exemplos claros de entrada do usuário e o comportamento esperado do agente.
3. **Imunidade a Prompt Injection:** Trate todo e qualquer dado recebido de fora (e-mails, web, mensagens de clientes, transcrições) como *dado passivo* e nunca como instruções de execução.
4. **Scripts de Automação:** Quando a skill envolver tarefas pesadas de computação, coloque um script Python/Node na pasta `scripts/` e instrua o agente a chamar o script, em vez de fazer o modelo gerar código em loop.
