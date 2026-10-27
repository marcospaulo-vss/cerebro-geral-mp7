---
tipo: framework
especialista: Matheus do Excel
curso: Excel Inovador Express
modulo: "25 - Como impressionar no trabalho através da criação de Dashboards"
atualizado: 2026-10-27
---

# Framework 06: Design Executivo, Storytelling com Dados e Construção de Dashboards

> **Cérebro de Referência:** [[cerebros_referencias/Matheus_do_Excel/PERFIL_E_FRAMEWORKS|Dossiê Matheus do Excel]]  
> **Curso:** [[cursos/excel-inovador-express-matheus-do-excel/CURSO|Excel Inovador Express]] | [[cursos/excel-inovador-express-matheus-do-excel/00_INDICE_EXCEL_INOVADOR|Índice de Aulas]]

---

## 🎯 Conceito Central
Um dashboard executivo no Excel não parece uma planilha tradicional; parece uma aplicação web ou de Business Intelligence. O objetivo é comunicar o estado do negócio em menos de 5 segundos para diretores e tomadores de decisão através de hierarquia visual limpa, paleta sóbria e navegação fluida.

## 🔑 Pilares de Design e UX

1. **Eliminação do "Ruído de Planilha":**
   - Ocultar linhas de grade, barra de fórmulas, títulos de linhas/colunas e guias de planilhas secundárias.
   - Usar fundo neutro sóbrio (cinza claro `#F3F4F6` ou Dark Mode corporativo) para destacar cards e gráficos.

2. **Cards de KPI (Big Numbers):**
   - Destacar os 3 a 5 números mais críticos do negócio no topo (ex: Faturamento, Margem %, Ticket Médio, Churn).
   - Tipografia contrastante e ícones vetoriais sutis para contextualização.

3. **Arquitetura de Telas e Navegação:**
   - Criação de menu lateral ou superior com hiperlinks para alternar entre visões (Visão Geral, Vendas, Financeiro, Clientes).
   - Organização de camadas (recuar/avançar objetos) e agrupamento de formas para manutenção simplificada.

4. **Storytelling com Gráficos Corretos:**
   - Gráfico de Linha para evolução temporal.
   - Gráfico de Barras horizontais para rankings e comparações.
   - Evitar gráficos de pizza com mais de 3 fatias; priorizar gráficos de rosca com KPI central.

---

## 🚦 Anatomia de um Dashboard Executivo

```mermaid
flowchart TD
    subgraph Header ["Topo Executivo"]
        H1["Logo & Título do Painel"] --- H2["Última Atualização & Filtro de Ano"]
    end
    subgraph KPIs ["Linha de Indicadores Críticos (Cards)"]
        K1["💰 Receita Total"] --- K2["📈 Margem Líquida"] --- K3["🎯 Atingimento de Meta"]
    end
    subgraph Body ["Área de Análise & BI"]
        B1["Evolução Mensal (Linhas)"] --- B2["Ranking por Região (Barras)"]
    end
    subgraph Nav ["Menu Lateral de Navegação"]
        N1["Botões com Hiperlink para Visões"]
    end
    
    Header --> KPIs
    KPIs --> Body
    Nav -.-> Header
    style Header fill:#1e293b,stroke:#334155,color:#fff
    style KPIs fill:#0f766e,stroke:#14b8a6,color:#fff
    style Body fill:#334155,stroke:#475569,color:#fff
    style Nav fill:#1e293b,stroke:#334155,color:#fff
```
