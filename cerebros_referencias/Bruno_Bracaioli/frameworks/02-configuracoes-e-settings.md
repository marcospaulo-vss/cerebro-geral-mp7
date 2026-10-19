---
tipo: framework
especialista: Bruno Bracaioli
tema: configuracoes-e-settings
atualizado: 2026-10-19
---

# Framework 02: Governança via CLAUDE.md e Settings

## 1. O Papel do CLAUDE.md

O `CLAUDE.md` é a constituição inegociável do repositório. Ele é lido automaticamente na inicialização de qualquer sessão do Claude Code.

### O Que Deve Estar no CLAUDE.md:
- **Mapa Topográfico:** Lista das principais pastas e onde ler cada assunto.
- **Regras de Escrita e Formatação:** Convenções de nomenclatura, tipagem e idioma.
- **Limites de Segurança:** O que é terminantemente proibido (ex.: nunca gravar senhas, nunca executar scripts sem ler).
- **Repositórios e Branches:** Indicação clara de quais branches são protegidas.

### O Que NÃO Deve Estar no CLAUDE.md:
- Tutoriais longos ou código extenso (coloque em `skills` ou `docs/`).
- Documentação que muda diariamente.
- Dados voláteis de clientes ou métricas diárias.

---

## 2. A Hierarquia de Permissões em 5 Níveis

O Claude Code resolve permissões seguindo uma precedência estrita:

```
1. Flag de CLI (--dangerously-skip-permissions) -> Uso excepcional
2. Política Corporativa / Managed Settings
3. Settings Locais do Projeto (.claude/settings.local.json)
4. Settings Globais do Projeto (.claude/settings.json)
5. Settings Globais do Usuário (~/.claude/settings.json)
```

### Ordem de Validação Interna:
Quando uma ferramenta (tool) é invocada, a regra aplicada é:
`DENY` (Bloqueio absoluto) > `ASK` (Pergunta confirmação ao humano) > `ALLOW` (Execução direta).

Se houver qualquer regra de `deny` aplicável àquele comando ou caminho de arquivo, ela tem prioridade total e não pode ser sobrescrita por regras mais permissivas.
