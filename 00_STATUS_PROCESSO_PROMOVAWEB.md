---
tipo: dashboard-processo
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
canal_id: -1002628646207
total_aulas: 462
tamanho_total: 49.57 GB
duracao_total: 91h 25min
atualizado: 2026-10-19
status: pausado
---

# 📊 Painel Gráfico de Processamento & Transcrição — Formação Promova Web

> **Etapa Atual do Processo:** ⏸️ **Processamento Pausado pelo Usuário — Retomada Programada para 19:00 (379 de 462 aulas salvas e sincronizadas)**  
> **Acesso Rápido:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice das 462 Aulas]] | [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Cérebro de Referência Luiz Eduardo]] | [[cursos/formacao-promova-web/CURSO|Ficha do Curso]] | [[00_DASHBOARD_MP7|Dashboard Geral MP7]]

---

## 📈 Gráfico de Distribuição do Acervo

```mermaid
pie title Distribuição do Acervo de 462 Aulas
    "Concluídas" : 379
    "Em Transcrição" : 1
    "Na Fila" : 82
```

---

## 🚦 Linha do Tempo Visual das Etapas

```mermaid
flowchart LR
    A["Etapa 1: Varredura & Catálogo<br><b>100% Concluído</b>"] --> B["Etapa 2: Frameworks & Dossiê<br><b>100% Concluído</b>"]
    B --> C["Etapa 3: Transcrição Stream Local<br><b>Em Andamento</b>"]
    C --> D["Etapa 4: Git Sync GitHub<br><b>Sincronizado</b>"]
    style A fill:#059669,stroke:#10b981,color:#fff
    style B fill:#059669,stroke:#10b981,color:#fff
    style C fill:#2563eb,stroke:#3b82f6,color:#fff
    style D fill:#7c3aed,stroke:#8b5cf6,color:#fff
```

---

## 📊 Indicadores Gráficos Principais

### Progresso Global do Curso:
`[████████████████░░░░] 82.0%` *(379 de 462 aulas concluídas)*

### Volume de Dados Processado:
`[███████████░░░░░░░░░] 53.1%` *(26.31 GB de 49.57 GB em stream)*

### Custo de Inteligência Artificial:
`0 tokens` *(Execução 100% local com Whisper Large-v3-Turbo quantizado acelerado por Metal no Apple Silicon M1)*

---

## 📁 Progresso Gráfico por Módulo (% Concluído)

| Módulo | Aulas Concluídas | Barra de Progresso Visual | % Conclusão | Status |
| :--- | :---: | :--- | :---: | :---: |
| **01. Configuração da VPS** | 39 de 39 | `[████████████████████]` | **100%** | ✅ Concluído |
| **02. Setup das Aplicações** | 114 de 114 | `[████████████████████]` | **100%** | ✅ Concluído |
| **03. Integração N8N** | 225 de 225 | `[████████████████████]` | **100%** | ✅ Concluído |
| **04. Automação WhatsApp** | 1 de 26 | `[█░░░░░░░░░░░░░░░░░░░]` | **4%** | 🔄 Em Andamento |
| **05. Automação de Marketing** | 0 de 34 | `[░░░░░░░░░░░░░░░░░░░░]` | **0%** | ⏳ Na Fila |
| **06. Produtividade** | 0 de 22 | `[░░░░░░░░░░░░░░░░░░░░]` | **0%** | ⏳ Na Fila |
| **07. Empreendedorismo e Marketing** | 0 de 2 | `[░░░░░░░░░░░░░░░░░░░░]` | **0%** | ⏳ Na Fila |

---

## 💻 Como Acompanhar em Tempo Real

1. **Dashboard do Obsidian:**
   - Acesse este arquivo `00_STATUS_PROCESSO_PROMOVAWEB.md` no Obsidian para conferir métricas atualizadas.
2. **Motor de Transcrição Local:**
   - O pipeline `processar_promovaweb_turbo.py` baixa os vídeos diretamente do Telegram, converte em áudio WAV mono 16kHz via ffmpeg, transcreve com o whisper-cli local sem consumir internet de saída e sem gastar tokens, e remove os arquivos de vídeo instantaneamente para não ocupar espaço no Mac.
3. **Repositório GitHub:**
   - Acompanhe os commits incrementais em: [GitHub marcospaulo-vss/cerebro-geral-mp7](https://github.com/marcospaulovss/cerebro-geral-mp7.git)

---
*Atualizado dinamicamente pelo motor MP7 em tempo real.*
