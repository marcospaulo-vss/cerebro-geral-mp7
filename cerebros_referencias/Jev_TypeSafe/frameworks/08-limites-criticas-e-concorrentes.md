---
tipo: framework
atualizado: 2026-10-23
---

# 08. Limites, críticas e concorrentes

Voltar para [[cerebros_referencias/Jev_TypeSafe/PERFIL_E_FRAMEWORKS]].

## Hype x comprovado (#G26, #G20)

| Comprovado por terceiros | Exagerado ou não comprovado |
| --- | --- |
| O modelo existe e está em produção em várias empresas | "Não alucina": só garante o formato; ele erra a opção com cara de certa |
| Latência baixa e preço baixo | 193,6x e 444,6x: contra as piores bases (contra o par justo, cerca de 25x e 76x) |
| Saída sempre no tipo definido | Acurácia de 67,8%: mede concordância com outros modelos, não acerto real |
| Bom em muitas opções e contexto longo | Calibração: sem curva pública; no teste do Anwar não saiu tão calibrado (#J08) |
| | Demos "enquadrados": o Doombot recebe JSON pronto com a posição dos inimigos; no WikiRacing os rivais rodaram sem raciocínio (estão nas notas de rodapé da TypeSafe) |

## Críticas que procedem

- **"É só um classificador zero-shot."** Em boa parte, sim. O que é novo é juntar num produto decisão tipada, zero-shot, confiança calibrada, latência baixa e custo mínimo (#J07, #J08, #G09). O fundador aceita: "classificador geral zero-shot seria o maior elogio" (#G03).
- **Sem paper, sem pesos, sem dataset.** RLCD sem função de recompensa nem ablações publicadas (#G26). Paper "está nas cartas", sem prazo (#G03).
- **Termos de uso proibiam benchmark comparativo** (Susan Zhang, #G21); o fundador disse que vão tirar a cláusula (#G01).
- **Retenção de dados**: a TypeSafe guarda o state do cliente e promete não treinar com ele; zero retenção só no contrato Enterprise (#G25). Perguntar ao Jev "isso é privado?" já vaza o dado (#G17).
- **Prioridade contestada**: o autor do Laya diz que publicou a mesma arquitetura em março e setembro de 2025; a TypeSafe escreve "o primeiro modelo System 1 **público**" (#G25).
- **Schema fechado**: se a resposta certa não está nas opções, ele força uma errada (#G24).
- **Menos inteligente que LLM** em casos que pedem entender o contexto (o MS do Morgan Stanley, #J12) e que os maiores modelos de raciocínio em decisão (o próprio fundador admite, #G03).
- **Inglês primeiro**; português perde acurácia (#J13, #J15).
- **Sem fine-tuning** hoje; a única alavanca é reescrever a pergunta ou o limiar (#G01).

## O que dizem a favor, com dados

- Notebook do Anwar: tickets de suporte, Jev 95% sem treino, contra 65% do NLI (#J08).
- Arena de 7.671 casos: Jev 95,23%, primeiro no geral (#G23).
- JevBench comunitário: Jev 75,3, primeiro (#G21).
- Clef x Jev em 200 comentários: Jev 86% de concordância com o Opus, 4x mais rápido (#G22).

## Mapa de concorrentes (resumo; tabela completa em [[cerebros_referencias/Jev_TypeSafe/notas_curso/07-gringo-agentes-criticas-e-concorrentes]])

| Alternativa | Prefira quando |
| --- | --- |
| **Jev** (fechado, API) | Quer o melhor geral sem treinar, contexto longo, muitas opções, só com a chave |
| **Decisions da OpenAI**, versões de Databricks e Microsoft | Já está no ecossistema delas; teste a confiabilidade, que segundo o fundador ainda está atrás (#G04) |
| **Clef / Clef Flash** (Cloudflare, pesos abertos, 27B e 9B, mesma API, vê imagem) | App já roda na Cloudflare, precisa de imagem ou cabe no plano grátis (#G22) |
| **Decider 4B** (mesmo formato de API da TypeSafe), **Winnow 12B** | Decisões curtas que precisam ficar locais; ficam a menos de 1 ponto do Jev (#G23) |
| **SemIF** (lê os logits de um LLM aberto, sem treino; até 16 opções) | Quer algo sem treino no modelo que já roda; classificador de privacidade local (#G17, #G21) |
| **Laya** (cerca de 400M, roda em T4, 100 idiomas) | Tarefa estreita com seus próprios logs para fine-tune; fine-tunado venceu o Jev em tool choice, AUROC 0,91 contra 0,73 (#G27) |
| **BERT ou regressão logística treinados**, regex | Muitos dados rotulados e domínio estável; custo zero e 9 ms (#J07, #J15) |
| **LLM com raciocínio** | Multi-hop, conta, datas, explicação, texto |

## Antes de escolher, cheque (#G23)

Número máximo de opções (vários abertos travam em 16), limite de contexto (Nimble aceita 8K), VRAM, idioma e onde o dado pode ir.

## O conselho que todos repetem

"Não precisa acreditar na gente: teste e fique com o que funcionar" (o próprio fundador, #G04). Monte o seu benchmark com os seus dados (#J08, #G23).
