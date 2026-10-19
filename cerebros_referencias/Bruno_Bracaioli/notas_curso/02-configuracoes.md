---
tipo: notas-modulo
modulo: "06. Módulo 2 - Configurações"
aulas: "F35 a F38"
curso: Claude Code Architect
especialista: Bruno Bracaioli
atualizado: 2026-10-19
---

# Módulo 2: Configurações (Aulas F35 a F38)

## Visão Geral do Módulo
O Módulo 2 detalha os arquivos que controlam o comportamento, os limites e as habilidades do Claude Code. Mostra como transformar o agente em um especialista no contexto do projeto e como impedir que ele execute operações indesejadas no ambiente de trabalho.

---

## Grade das Aulas e Tópicos Abordados

### Aula F35: Os Arquivos Que Ensinam os Agentes (2.2 min)
- A anatomia de um repositório orquestrado por IA.
- Diferença entre memória perene (`CLAUDE.md`), permissões (`settings.json`) e capacidades sob demanda (`skills`).

### Aula F36: CLAUDE.md — O Coração da Configuração (9.2 min)
- Como estruturar um `CLAUDE.md` de alta eficiência.
- Inclusão do mapa de navegação do repositório, comandos de build/teste e diretrizes de estilo.
- Por que manter o `CLAUDE.md` conciso e sem tutoriais volumosos que desperdiçam a janela de contexto.

### Aula F37: Settings — O Painel de Controle do Claude Code (2.9 min)
- Estruturação do `settings.json`.
- A regra de ouro de segurança: `deny` prevalece sobre `ask`, que prevalece sobre `allow`.
- Configurações por projeto vs configurações globais da máquina do usuário.

### Aula F38: Skills — Os Superpoderes do Claude (2.5 min)
- Como criar e registrar skills em `.claude/skills/`.
- Uso do frontmatter YAML com `name` e `description` rica em gatilhos semânticos.
- Como o Claude Code decide carregar a skill apenas quando a intenção do usuário a requisita.
