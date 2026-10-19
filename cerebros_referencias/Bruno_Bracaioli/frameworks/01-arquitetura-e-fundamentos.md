---
tipo: framework
especialista: Bruno Bracaioli
tema: arquitetura-e-fundamentos
atualizado: 2026-10-19
---

# Framework 01: Arquitetura e Ecossistema Anthropic

## 1. Princípio Fundamental: Pense como Arquiteto

O usuário comum usa IA para gerar texto ou snippets soltos de código. O **Arquiteto de Software com IA** constrói sistemas duráveis, onde o modelo atua como um motor de raciocínio dentro de um arcabouço estruturado de limites, contexto e validação.

### Regras de Ouro:
1. **O Modelo Não Lê Mentes:** Toda ambiguidade no prompt resulta em variância probabilística indesejada.
2. **Contexto É Recurso Escasso:** Quanto maior o payload enviado desnecessariamente, menor é a acurácia do modelo nos detalhes finos.
3. **Divisão de Responsabilidades:** Separe o que é raciocínio de alto nível (orquestrador) do que é execução atômica (ferramenta/script).

---

## 2. A Tríade de Modelos Anthropic

| Modelo | Perfil de Trabalho | Latência | Custo de Tokens | Quando Usar |
| :--- | :--- | :--- | :--- | :--- |
| **Claude Opus** | Raciocínio profundo, arquitetura pesada, refatorações complexas | Alta | Alto | Planejamento inicial de sistema, resolução de bugs obscuros |
| **Claude Sonnet** | Equilíbrio perfeito entre código refinado, velocidade e raciocínio | Média | Moderado | Dia a dia de desenvolvimento, criação de features, pair-programming |
| **Claude Haiku** | Ultra-rápido, conciso e eficiente | Baixa | Muito Baixo | Triagem, classificação de mensagens, resumos rápidos, extração |

---

## 3. Gestão Inteligente de Contexto

- **Prompt Caching:** A Anthropic permite cachear prefixos de contexto estáticos (como especificações de sistema, esquemas de banco e `CLAUDE.md`). Isso reduz o custo de leitura em até 90% e acelera o tempo até o primeiro token.
- **Isolamento de Memória:** Não misture documentos de áreas não relacionadas na mesma sessão. Um repositório bem organizado possui arquivos de contexto modulares (`CONTEXT.md`).
