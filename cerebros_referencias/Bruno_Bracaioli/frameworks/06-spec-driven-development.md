---
tipo: framework
especialista: Bruno Bracaioli
tema: spec-driven-development
atualizado: 2026-10-19
---

# Framework 06: Spec-Driven Development (Anti-Alucinação)

## 1. O Problema da Codificação Direta

Pedir para um modelo de linguagem *"Crie uma aplicação completa de X"* é a receita perfeita para o fracasso:
- O modelo toma decisões arquiteturais silenciosas e incompatíveis.
- Erros de lógica se acumulam camada sobre camada.
- Refatorar o código resultante é mais demorado do que construir do zero.

---

## 2. As 4 Etapas Obrigatórias

O método **Spec-Driven Development** resolve a alucinação exigindo aprovação humana explícita entre as fases:

```
[1. Specify] ──(Aprovação Humana)──> [2. Plan] ──(Aprovação Humana)──> [3. Tasks] ──> [4. Implement]
```

### Fase 1: SPECIFY (Especificação Funcional)
- O que o sistema faz e o que explicitamente NÃO faz.
- Requisitos de usuário, regras de negócio e limites de performance.
- Nenhuma linha de código técnico é escrita aqui.

### Fase 2: PLAN (Arquitetura Técnica)
- Escolha do stack, schemas de dados, interfaces e protocolos de integração.
- Diagramas de fluxo e divisão em módulos desacoplados.

### Fase 3: TASKS (Decomposição Atômica)
- Quebra do plano em tarefas numeradas, independentes e testáveis.
- Cada tarefa deve levar de 5 a 15 minutos para ser implementada pelo agente.

### Fase 4: IMPLEMENT (Execução Disciplinada)
- O agente implementa exatamente uma tarefa por vez.
- Roda testes unitários/validação após cada tarefa.
- Só avança para a próxima tarefa com o checklist validado.
