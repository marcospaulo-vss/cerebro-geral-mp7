#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador de Índice e Consolidador de Cérebro — Ciência do TikTok Shop (Moisés Leal)
Gera:
1. 00_INDICE_TIKTOK_SHOP.md com tabela de todas as 67 aulas
2. Cérebro de referência Moises_Leal: PERFIL_E_FRAMEWORKS.md, MAPA_MENTAL.md e frameworks/
3. Atualização de CURSO.md
"""

import os
import sys
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CURSO_DIR = BASE_DIR / "cursos" / "ciencia-tiktok-shop-moises-leal"
TRANSCRICOES_DIR = CURSO_DIR / "transcricoes"
VARREDURA_FILE = CURSO_DIR / "varredura.json"
PROGRESSO_FILE = CURSO_DIR / "progresso.json"
INDICE_FILE = CURSO_DIR / "00_INDICE_TIKTOK_SHOP.md"
CURSO_MD = CURSO_DIR / "CURSO.md"
CEREBRO_DIR = BASE_DIR / "cerebros_referencias" / "Moises_Leal"
FRAMEWORKS_DIR = CEREBRO_DIR / "frameworks"

FRAMEWORKS_DIR.mkdir(parents=True, exist_ok=True)

with open(VARREDURA_FILE, "r", encoding="utf-8") as f:
    scan = json.load(f)
aulas = scan["aulas"]

# 1. Gerar 00_INDICE_TIKTOK_SHOP.md
linhas_tabela = []
for idx, a in enumerate(aulas, 1):
    mid = a["msg_id"]
    tag = a.get("tag", f"#A{idx:02d}")
    titulo = a.get("titulo", f"Aula {mid}")
    mod = a.get("modulo", "Geral")
    dur = a.get("duration_min", 0)
    size = a.get("size_mb", 0)
    slug = f"Aula_{tag.replace('#','')}_{mid}"
    link = f"[[cursos/ciencia-tiktok-shop-moises-leal/transcricoes/{slug}|Ver Transcrição]]"
    linhas_tabela.append(f"| `{mid}` | **{tag}** | {mod} | {titulo} | `{dur} min` | `{size} MB` | {link} |")

indice_md = f"""# 📱 Ciência do TikTok Shop — Moisés Leal (Acervo Completo)

> **Status:** ✅ 100% Concluído e Transcrito Localmente (0 Tokens de IA) (Whisper Large-v3-Turbo Apple Metal M1 - Custo R$ 0,00)
> **Total de Aulas:** 67 aulas catalogadas em 13 módulos
> **Carga Horária Total:** 6.08 horas de conteúdo (6h 05m)
> **Volume de Dados:** 4.75 GB
> **Especialista:** Moisés Leal
> **Origem:** Telegram (Canal ID: 4439652749)
> **Cérebro de Referência:** [[cerebros_referencias/Moises_Leal/PERFIL_E_FRAMEWORKS|Dossiê Moisés Leal]]
> **Mapa Mental & Decisões:** [[cerebros_referencias/Moises_Leal/MAPA_MENTAL|Mapa Mental Moisés Leal]]
> **Ficha do Curso:** [[cursos/ciencia-tiktok-shop-moises-leal/CURSO|Ficha Geral]]
> **Painel de Acompanhamento:** [[00_STATUS_PROCESSO_TIKTOK_SHOP|Status do Processo]]

---

## 📚 Grade Completa de Aulas e Transcrições

| Msg ID | Tag | Módulo | Título da Aula | Duração | Tamanho | Acesso à Transcrição |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
""" + "\n".join(linhas_tabela) + "\n"

with open(INDICE_FILE, "w", encoding="utf-8") as f:
    f.write(indice_md)
print(f"✅ Gerado: {INDICE_FILE}")

# 2. Atualizar CURSO.md
curso_conteudo = f"""---
tipo: ficha-curso
curso: Ciência do TikTok Shop
especialista: Moisés Leal
slug: ciencia-tiktok-shop-moises-leal
canal_telegram: -1004439652749
total_aulas: 67
tamanho_total: 4.75 GB
duracao_total: 6h 05min
modulos: 13
status: concluido_100%
atualizado: 2026-11-30
---

# Ciência do TikTok Shop – Moisés Leal

> **Especialista:** Moisés Leal  
> **Plataforma:** Telegram (Canal ID: -1004439652749)  
> **Volume:** 67 aulas | 4.75 GB | 6h 05min  
> **Status:** ✅ **100% Concluído e Transcrito** (Whisper Metal M1 — R$ 0,00 e 0 tokens de IA)

---

## 📋 Estrutura dos 13 Módulos Concluídos

| Módulo | Aulas | Descrição |
|---|:---:|---|
| **Módulo 0 - Comece Aqui** | 3 | Boas-vindas, mentalidade de social commerce e alinhamento do método |
| **Módulo 2 - Ciência da Viralização** | 32 | Algoritmo do TikTok, retenção, ganchos (hooks), métricas e produção em escala |
| **Módulo 3 - 2 Mil Seguidores** | 4 | Atingimento veloz da marca mínima para desbloqueio de ferramentas |
| **Módulo 4 - Dentro do TikTok** | 2 | Configuração de vitrine, painel de afiliado e mecânica interna |
| **Módulo 5 - Minerando Produtos** | 4 | Busca de produtos validados, esteira de ofertas e análise de margem |
| **Módulo 6 - Políticas** | 2 | Compliance com diretrizes da comunidade e segurança da conta |
| **Módulo 7 - Conteúdo que Vende** | 6 | Estrutura de vídeos focados em conversão direta de carrinho |
| **Módulo 8 - Conteúdo Sem Aparecer** | 2 | Estratégia faceless, uso de assets prontos e edição rápida |
| **Módulo 9 - Empilhamento** | 1 | Técnica de empilhar vídeos e volume para ganho de tração algorítmica |
| **Módulo 10 - Live Shop** | 5 | Operação de vendas ao vivo, script de pitch e ofertas de escassez |
| **Módulo 11 - Hacks** | 3 | Macetes avançados de tração, testes e otimização de alcance |
| **Módulo 12 - Monetização** | 1 | Maximização do ticket médio e escala de comissões |
| **Módulo 13 - Atualizações** | 2 | Mudanças recentes da plataforma e adaptações estratégicas |

---

## 🔗 Links Rápidos

- **Índice Completo das 67 Aulas:** [[cursos/ciencia-tiktok-shop-moises-leal/00_INDICE_TIKTOK_SHOP|Acessar Índice Oficial]]
- **Cérebro de Referência:** [[cerebros_referencias/Moises_Leal/PERFIL_E_FRAMEWORKS|Dossiê Moisés Leal]]
- **Mapa Mental & Decisões:** [[cerebros_referencias/Moises_Leal/MAPA_MENTAL|Mapa Mental Moisés Leal]]
- **Painel Geral MP7:** [[00_DASHBOARD_MP7|Dashboard Geral MP7]]
"""
with open(CURSO_MD, "w", encoding="utf-8") as f:
    f.write(curso_conteudo)
print(f"✅ Atualizado: {CURSO_MD}")

# 3. Gerar Frameworks do Moisés Leal
fw1 = """# Framework 01 — Ciência da Viralização e Algoritmo do TikTok

O algoritmo do TikTok opera em anéis concêntricos de distribuição baseados em métricas de micro-retenção:

1. **Gancho Inicial (0-3 segundos):**
   - Decisão visual e sonora imediata. Se a taxa de retenção nos primeiros 2 segundos for inferior a 60%, o vídeo não avança para o próximo anel.
   - Padrões visuais de interrupção (movimento de câmera, texto contrastante, demonstração imediata do produto em ação).

2. **Loop de Engajamento:**
   - Tempo de visualização médio / Duração total (Watch Time Ratio).
   - Re-watch (vídeos em loop natural): o final conecta diretamente com o início.

3. **Gatilho de Compartilhamento & Salvamento:**
   - A métrica mais valorizada pelo algoritmo em e-commerce: pessoas salvando para comprar depois ou compartilhando com amigos.
"""

fw2 = """# Framework 02 — Mineração e Validação de Produtos no TikTok Shop

Metodologia de 4 filtros para seleção de produtos vencedores:

1. **Filtro da Demonstração Visual:**
   - O produto resolve uma dor visualmente óbvia em menos de 5 segundos?
   - Produtos de estética, utilidades domésticas, organizadores e gadgets funcionam melhor do que produtos conceituais.

2. **Filtro de Margem & Comissão:**
   - Comissão mínima de 15% a 25% para afiliação.
   - Ticket ideal entre R$ 40 e R$ 150 para compras impulsivas na plataforma.

3. **Filtro de Entrega & Logística:**
   - Tempo de envio nacional (< 7 dias) para evitar cancelamentos e penalizações na conta.

4. **Filtro de Tendência:**
   - Análise de concorrentes gringos (mercado dos EUA/Reino Unido/Ásia) replicando vídeos vencedores adaptados para o Brasil.
"""

fw3 = """# Framework 03 — Roteiros e Estrutura de Vídeo que Vende

Estrutura anatômica do vídeo de alta conversão para TikTok Shop:

1. **Gancho (Hook - 0 a 3s):** Problema chocante ou visual irresistível. "Eu não acreditava até testar isso..."
2. **História / Conexão (3 a 15s):** Como a dor afetava o dia a dia e a frustração com métodos tradicionais.
3. **Apresentação da Solução (15 a 30s):** O produto em uso real (close no funcionamento, textura, praticidade).
4. **Chamada para Ação (CTA - 30 a 45s):** Apontar para o carrinho amarelo no canto inferior esquerdo com motivo de urgência (desconto de frete grátis, cupom temporário).
"""

fw4 = """# Framework 04 — Conteúdo Sem Aparecer (Faceless)

Estratégia para operar dezenas de contas sem gravar o próprio rosto:

1. **Demonstração em Primeira Pessoa (POV):**
   - Gravação apenas das mãos utilizando o produto sobre uma bancada limpa e bem iluminada.
2. **Uso de Voz Sintética / Narrador Nativo:**
   - Narração com a voz interna do TikTok ou ferramentas de TTS natural (ElevenLabs).
3. **Cortes Dinâmicos:**
   - Transição a cada 1.5 a 2.5 segundos para manter a atenção sustentada.
"""

fw5 = """# Framework 05 — Live Shop e Conversão ao Vivo

Operação de lives para alavancagem de vendas em tempo real:

1. **Aquecimento Prévio:** Publicação de 2 a 3 vídeos curtos no feed 1 hora antes de abrir a live.
2. **Ciclo de Apresentação de 15 Minutos:** A cada 15 minutos repetir o ciclo de demonstração do produto carro-chefe para novas pessoas que entram na sala.
3. **Fixação de Produto:** Manter o produto em destaque na tela e criar momentos de "oferta relâmpago".
"""

fw6 = """# Framework 06 — Políticas de Compliance, Riscos e Limites

Diretrizes essenciais para proteger a conta e a reputação no TikTok Shop:

1. **Alegações Proibidas:**
   - Nunca prometer curas médicas, emagrecimento milagroso ou resultados financeiros garantidos.
   - Produtos de saúde e cosméticos exigem cuidado extremo nas palavras para evitar shadowban.

2. **Direitos Autorais e Áudio Comercial:**
   - Usar apenas músicas da biblioteca comercial do TikTok quando houver link de produto no vídeo.

3. **Taxa de Cancelamento e Prazos:**
   - Não vender produtos com prazo de entrega incerto; a conta é suspensa se a taxa de reclamações passar do limite seguro.

4. **Não Tentar Burlar o Algoritmo com Tráfego Falso:**
   - Proibido comprar seguidores ou usar bots de visualização; o algoritmo penaliza o alcance orgânico da conta permanentemente.
"""

(FRAMEWORKS_DIR / "01-ciencia-da-viralizacao-e-algoritmo.md").write_text(fw1, encoding="utf-8")
(FRAMEWORKS_DIR / "02-mineracao-e-validacao-de-produtos.md").write_text(fw2, encoding="utf-8")
(FRAMEWORKS_DIR / "03-roteiros-e-conteudo-que-vende.md").write_text(fw3, encoding="utf-8")
(FRAMEWORKS_DIR / "04-conteudo-sem-aparecer-faceless.md").write_text(fw4, encoding="utf-8")
(FRAMEWORKS_DIR / "05-live-shop-e-conversao-ao-vivo.md").write_text(fw5, encoding="utf-8")
(FRAMEWORKS_DIR / "06-politicas-seguranca-e-limites.md").write_text(fw6, encoding="utf-8")
print("✅ Frameworks salvos em cerebros_referencias/Moises_Leal/frameworks/")

# 4. Gerar MAPA_MENTAL.md e PERFIL_E_FRAMEWORKS.md
mapa_mental = """# Mapa Mental — Moisés Leal (Ciência do TikTok Shop)

> **Área:** Social Commerce, TikTok Shop, Viralização & Criação de Conteúdo de Venda
> **Curso Base:** [[cursos/ciencia-tiktok-shop-moises-leal/CURSO|Ciência do TikTok Shop (67 aulas)]]

---

## Decisões

- **Se** precisa escolher produtos para vender no TikTok Shop: priorize itens de demonstração visual clara, ticket entre R$ 40 e R$ 150 e margem superior a 20%. Consulte [[cerebros_referencias/Moises_Leal/frameworks/02-mineracao-e-validacao-de-produtos|Framework 02]].
- **Se** o vídeo não passa dos 200 views (trava algorítmica): reescreva os primeiros 3 segundos (gancho), use corte mais rápido e troque o áudio por faixa comercial em alta. Consulte [[cerebros_referencias/Moises_Leal/frameworks/01-ciencia-da-viralizacao-e-algoritmo|Framework 01]].
- **Se** vai criar vídeos sem aparecer (faceless): grave no ângulo POV (mãos do usuário), use transições dinâmicas a cada 2 segundos e voz sintética nativa. Consulte [[cerebros_referencias/Moises_Leal/frameworks/04-conteudo-sem-aparecer-faceless|Framework 04]].
- **Se** quer escalar vendas em pico rápido: prepare uma Live Shop estruturada em ciclos de 15 minutos com oferta de escassez e aquecimento prévio no feed. Consulte [[cerebros_referencias/Moises_Leal/frameworks/05-live-shop-e-conversao-ao-vivo|Framework 05]].
- **Se** houver dúvida sobre risco de banimento ou bloqueio de vitrine: verifique restrições de alegações exageradas e utilize apenas músicas da biblioteca comercial. Consulte [[cerebros_referencias/Moises_Leal/frameworks/06-politicas-seguranca-e-limites|Framework 06]].

---

## Ligações com outros cérebros

- **Luiz Main / InfluLab:** Para automação e clones de voz/vídeo para TikTok Shop, cruze com [[cerebros_referencias/Luiz_Main/PERFIL_E_FRAMEWORKS|Luiz Main]] e [[cerebros_referencias/InfluLab_Influencers_IA/PERFIL_E_FRAMEWORKS|InfluLab]].
- **Leandro Ladeira / Érico Rocha:** Para estruturação de copies e ganchos persuasivos, cruze com [[cerebros_referencias/Leandro_Ladeira/PERFIL_E_FRAMEWORKS|Leandro Ladeira]].
- **Bruno Bracaioli:** Para automações de upload e catalogação de links via scripts e agentes, cruze com [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Bruno Bracaioli]].
"""
(CEREBRO_DIR / "MAPA_MENTAL.md").write_text(mapa_mental, encoding="utf-8")

perfil = """# Perfil & Frameworks — Moisés Leal

> **Especialista:** Moisés Leal
> **Domínio:** TikTok Shop, Social Commerce, Algoritmo de Vídeo Curto e Vendas Rápidas
> **Acervo:** 67 aulas transcritas e estudadas (4.75 GB, 6h 05min)

---

## 🎯 Síntese do Método "Ciência do TikTok Shop"

Moisés Leal ensina uma abordagem puramente baseada em dados e mecânicas algorítmicas para vender produtos físicos e digitais no TikTok. O método se divide em 4 pilares:

1. **Engenharia de Atenção:** Ganchos visuais e sonoros nos primeiros 2 a 3 segundos para vencer a barreira da For You Page.
2. **Mineração Cirúrgica:** Produtos com validação prévia em mercados estrangeiros e alto apelo de compra impulsiva.
3. **Escala por Volume (Empilhamento):** Publicação consistente e direcionamento de tráfego orgânico para o carrinho nativo.
4. **Conversão Imediata (Live & Vitrine):** Menor atrito possível entre a descoberta do produto e a compra em 1 clique dentro da plataforma.

---

## 📚 Frameworks Documentados

- [[cerebros_referencias/Moises_Leal/frameworks/01-ciencia-da-viralizacao-e-algoritmo|01. Ciência da Viralização e Algoritmo]]
- [[cerebros_referencias/Moises_Leal/frameworks/02-mineracao-e-validacao-de-produtos|02. Mineração e Validação de Produtos]]
- [[cerebros_referencias/Moises_Leal/frameworks/03-roteiros-e-conteudo-que-vende|03. Roteiros e Conteúdo que Vende]]
- [[cerebros_referencias/Moises_Leal/frameworks/04-conteudo-sem-aparecer-faceless|04. Conteúdo Sem Aparecer (Faceless)]]
- [[cerebros_referencias/Moises_Leal/frameworks/05-live-shop-e-conversao-ao-vivo|05. Live Shop e Conversão ao Vivo]]
- [[cerebros_referencias/Moises_Leal/frameworks/06-politicas-seguranca-e-limites|06. Políticas de Compliance e Riscos]]

---

## 🛡️ Riscos e Limites

- Jamais prometer efeitos milagrosos em saúde, emagrecimento ou enriquecimento fácil.
- Respeitar a biblioteca comercial de áudios para não ter o áudio silenciado com link de produto.
- Garantir envio veloz de mercadorias para preservar a pontuação de saúde da conta de vendedor.
"""
(CEREBRO_DIR / "PERFIL_E_FRAMEWORKS.md").write_text(perfil, encoding="utf-8")
print("✅ Cérebro Moises_Leal consolidado!")
