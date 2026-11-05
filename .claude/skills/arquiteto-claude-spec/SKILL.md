---
name: arquiteto-claude-spec
description: Conduz o desenvolvimento de projetos, agentes e automações complexas usando a metodologia Spec-Driven Development (SDD) de Bruno Bracaioli (Claude Code Architect). Use quando o usuário disser "faz um spec", "cria uma spec", "planeja no método do Bracaioli", "estrutura o projeto do zero", "evita alucinação", "divide em ondas", "cria plano de desenvolvimento".
---

# Arquiteto Claude — Spec-Driven Development (SDD)

Antes de decidir, leia a seção Decisões de `cerebros_referencias/Bruno_Bracaioli/MAPA_MENTAL.md` e `cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development.md`.

Metodologia anti-alucinação de Bruno Bracaioli: antes de escrever qualquer código, o sistema gera a "planta baixa" (SPEC) estruturada em ondas atômicas e contratos inegociáveis.

O Claude Code nunca deve codar livremente sem especificação validada. Instrução vaga gera alucinação; especificação estruturada gera determinismo.

---

## As 4 Etapas Obrigatórias

```
Specify (Definir O QUÊ e contratos) ──▶ Plan (Arquitetura e Ondas) ──▶ Tasks (Checklist atômico) ──▶ Implement (Execução onda a onda)
```

1. **Specify (Especificação Funcional & Contratos):**
   - Nome e objetivo do sistema em uma frase.
   - Entradas e saídas tipadas (schemas Zod ou interfaces TypeScript / Pydantic).
   - Modelo de dados (tabelas, colunas, chaves estrangeiras, índices e RLS deny-by-default).
   - Gotchas e restrições de segurança (segredos em `.env.local`, nunca PII em logs).

2. **Plan (Plano em Ondas Verticais):**
   - Dividir a construção em **Ondas sequenciais** (da Onda 0 - Fundações até a Onda N - Hardening).
   - Cada onda deve ser uma vertical slice funcional com:
     - **Objetivo claro**
     - **Entregáveis (arquivos exatos)**
     - **Critérios de aceite auditáveis via terminal**
     - **Prompt sugerido para colar no agente**

3. **Tasks (Decomposição Atômica):**
   - Lista numerada de passos que não saltam etapas.
   - Nenhuma onda seguinte pode iniciar sem os critérios de aceite da onda anterior estarem verdes.

4. **Implement (Execução Controlada):**
   - Commit atômico por onda (Conventional Commits: `feat(onda-1): ...`, `test(onda-2): ...`).
   - Se houver falha, o agente corrige mantendo o contrato original da spec.

---

## Estrutura Canônica de uma SPEC (`docs/specs/SPEC-XXX.md`)

```markdown
# SPEC-XXX — [Nome do Sistema / Módulo]

> **Objetivo:** [Missão clara em uma frase].
> **Status:** [Draft | Aprovado | Em Implementação | Concluído].

## 1. Visão Geral & Arquitetura
[Diagrama em blocos ou ASCII mostrando os componentes e canais de comunicação]

## 2. Pré-requisitos & Variáveis de Ambiente
| Serviço | Propósito | Variáveis (.env) |
|---|---|---|

## 3. Contratos de Dados & Schemas
- Tabelas / Modelos: [Detalhamento de tipos, chaves, RLS]
- Schemas de Validação: [Zod / Pydantic]

## 4. Plano de Construção em Ondas
### Onda 0 — Fundações e Tooling
- **Objetivo:** [Setup inicial de pastas e configs]
- **Entregáveis:** [...]
- **Critérios de Aceite:** [Comando shell para validar]
- **Prompt para o Claude:** "[Prompt canônico]"

### Onda 1 — Camada de Dados & Persistência
...

## 5. Requisitos Transversais de Qualidade
- Tratamento de erros e fallbacks
- Logs estruturados sem dados sensíveis (Zero PII)
- Testes unitários e de integração
```

---

## Regras de Ouro do Bruno Bracaioli

- **Single Source of Truth:** Nunca misturar estado entre planos. O banco de dados (ex: Supabase Postgres) é a única fonte da verdade.
- **Fail-Safe & Idempotência:** Se o script rodar duas vezes seguidas, não duplica dados nem gera cobrança indevida.
- **Human-in-the-Loop:** Ações financeiras, envio de mensagens em massa ou deleção exigem confirmação em dois turnos.
