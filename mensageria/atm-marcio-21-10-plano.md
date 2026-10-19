---
tipo: plano
dominio: mensageria
dono: Marcos Paulo
status: em execução (v2)
atualizado: 2026-10-19
fonte: planilha "[THB ATIVOS] MENSAGERIA · LIVE SEGUNDA 19/10 19H30" (aprendizados de envio), cerebros_referencias/Leandro_Ladeira/frameworks/04-email.md, mensageria/template-utility.md, mensageria/fluxo-de-disparo.md, mensageria/meteorico.md
---

# Reativação dos ex-alunos do Holding Masters · live de 21/10, 19h30

Volta para [[mensageria/CONTEXT]]. Copies em [[mensageria/atm-marcio-21-10-copies]]. Base do método: [[mensageria/meteorico]].

Plano vivo: muda conforme os números. Cada mudança entra em "O que mudou", no fim.

## 1. Em uma tela

| | |
|---|---|
| **O quê** | Live do Prof. Marcio, quarta 21/10, 19h30 (horário de Brasília) |
| **Para quem** | **Ex-alunos do Holding Masters**, em duas listas: **MQL** e **não MQL** |
| **Objetivo da régua** | Fazer a pessoa **entrar no grupo** e **estar na sala às 19h30**. A régua não vende |
| **Tema** | O modelo mudou: a Holding de 3 células saiu do Sistema. Quem estruturou pelo modelo antigo precisa entender o cenário atual |
| **Canais** | API de WhatsApp (Utilidade) e e-mail. **Toda API leva o link do grupo.** O link da sala sai só no grupo. Sem ligação, sem SMS |
| **Não falar** | Time Holding Brasil, oferta, preço, Implementação, escopo de entrega, Black Friday, acesso, vencimento, renovação, replay |
| **Janela** | De hoje, segunda 19/10, às 20h30, até quarta 21/10 às 19h30 |

## 2. Por que dois públicos

Cada disparo de API tem um template para MQL e outro para não MQL. Assim cada público é medido em separado, como a régua de 19/10 fez com ativos e vencidos.

| Público | Ângulo |
|---|---|
| **MQL** | "As holdings que você já montou": a dor de quem estruturou pelo modelo antigo |
| **Não MQL** | A notícia: "o modelo mudou e você precisa saber" |

O e-mail é o mesmo para os dois públicos e sai em duas campanhas, uma por lista, para medir.

## 3. Aprendizados que entram já (régua de 19/10)

- Convite às 20h30, em Utilidade com texto claro: foi o melhor clique (20%).
- Texto de API curto (194 a 236 caracteres): a copy longa caiu no "Ler mais" e escondeu a chamada.
- **Botão de link direto para o grupo**, não resposta rápida. A resposta rápida atrasou a entrada.
- Marketing derrubou a entrega no fim de semana (52% nos vencidos). Aqui é Utilidade sempre; Marketing só com ordem.
- O clique cai a cada envio. O convite e a notícia fazem a entrada; o resto é lembrete. Medir na terça às 12h e cortar o que não paga.
- O botão de link não traz o telefone, então a entrada no grupo é medida pelo registro do grupo, não pelo clique.

## 4. Checklist de ações

Status: ☐ a fazer · ⏳ agendado · ✅ saiu · ⛔ cortado.

### Segunda 19/10 (hoje)

| ☐ | Hora | Ação | Quem |
|---|---|---|---|
| ☐ | até 18h | Separar ex-alunos do Holding Masters em MQL e não MQL, com contagem e exclusões | Marcos Paulo |
| ☐ | até 18h | Grupo pronto: link, regras, boas-vindas, antifraude ligada, dois grupos de folga | Marcos Paulo / Jéssica |
| ☐ | até 18h | Submeter na Infobip os templates `hm21_*` (várias versões) e ficar com o que voltar Utilidade | Marcos Paulo |
| ☐ | até 18h | Montar no e-mail as 7 campanhas, em duas listas e com 3 assuntos cada | Marcos Paulo |
| ☐ | até 19h | Teste no número do Marcos Paulo, pelo mesmo caminho e com o mesmo agendamento, até a entrada no grupo | Marcos Paulo |
| ☐ | **20h30** | **API 1 (MQL + não MQL) + E-mail 1 · Convite: o modelo mudou** | automático |

### Terça 20/10

| ☐ | Hora | Canal | Peça |
|---|---|---|---|
| ☐ | 09h | API 2 + E-mail 2 | **A notícia em detalhe.** MQL: "e as holdings que você já montou?" |
| ☐ | 12h | — | **Medição** por público: entregues, cliques, entradas no grupo, Sair. Decidir se a tarde segue |
| ☐ | durante o dia | Grupo | **G1 ·** uma mensagem, de preferência áudio do Marcio, sem revelar o como |
| ☐ | 17h | API 3 + E-mail 3 | **Pauta: três pontos, uma hora** (antes da live de consultoria das 19h30) |

### Quarta 21/10, dia da live

| ☐ | Hora | Canal | Peça |
|---|---|---|---|
| ☐ | 08h | API 4 + E-mail 4 + Grupo (G2) | **É hoje**, às 19h30 |
| ☐ | 15h | E-mail 5 | **O que eu faria no seu lugar** |
| ☐ | 18h30 | API 5 + E-mail 6 + Grupo (G3) | **Última chamada para o grupo**: o link da sala sai lá às 19h20 |
| ☐ | 19h20 | Grupo (G4) | **Link da sala** |
| ☐ | 19h30 | API 6 + E-mail 7 + Grupo (G5) | **Estamos ao vivo** |

**Totais:** 6 disparos de API, cada um com 2 templates (MQL e não MQL), 7 e-mails e 5 mensagens no grupo.

**Antes de cada lote:** tirar quem clicou Sair, a blocklist, os bounces e **quem já entrou no grupo**. Rodar a simulação ("receberiam: N") e conferir a trava de [[mensageria/fluxo-de-disparo]].

## 5. Regras de copy

- **API:** abertura impessoal ("Comunicado aos ex-alunos do Holding Masters:"), data e hora com "horário de Brasília", 194 a 236 caracteres, arte única por disparo, botão de URL "Entrar no grupo" mais "Sair". Detalhes em [[mensageria/template-utility]].
- **E-mail (Ladeira):** um objetivo e um link (o grupo), em linha própria; parágrafos de 1 a 5 linhas; o primeiro e-mail pede resposta; história curta como quebra de objeção; assuntos A, B e C com pré-cabeçalho; fecho "Forte abraço, Prof. Marcio".
- **Grupo:** uma mensagem por dia antes do dia da live; nada de marcação em massa até o dia; gente responde, robô não.
- **Fora de qualquer peça:** Time Holding Brasil, oferta, preço, Implementação, Black Friday, acesso, vencimento, renovação, replay, "blindagem", travessão e emoji. "Marcio" sem acento.

## 6. Métricas por envio

| Peça | Público | Enviados | Entregues | Cliques | Entraram no grupo até a próxima | Sair | Abertura (e-mail) | Custo |
|---|---|---|---|---|---|---|---|---|
| API 1 + E1 | MQL | | | | | | | |
| API 1 + E1 | não MQL | | | | | | | |
| API 2 + E2 | MQL | | | | | | | |
| API 2 + E2 | não MQL | | | | | | | |
| API 3 + E3 | MQL | | | | | | | |
| API 3 + E3 | não MQL | | | | | | | |
| API 4 + E4 | MQL | | | | | | | |
| API 4 + E4 | não MQL | | | | | | | |
| E5 | ambos | | | | | | | |
| API 5 + E6 | MQL | | | | | | | |
| API 5 + E6 | não MQL | | | | | | | |
| API 6 + E7 | ambos | | | | | | | |
| **Live** | | pico na sala: | ex-HM presentes: | | | | | |

Quando a plataforma não informar, registrar `n/d`, nunca zero.

## 7. Marcadores e pendências

| Marcador | Quem resolve |
|---|---|
| `[LINK DO GRUPO]` | Marcos Paulo |
| `[LINK DA SALA]` | Marcos Paulo, com quem cria a sala |
| `[CASO REAL]` no E2 | Vem do Marcio; se não vier, o parágrafo sai |

## 8. O que mudou

| Data | Mudança | Por quê |
|---|---|---|
| 19/10 | v1: ATM para ex-alunos, sem grupo, com "confirmar presença" | Primeiro pedido |
| 19/10 | **v2:** só ex-alunos do Holding Masters, em MQL e não MQL; nada de Time Holding Brasil; toda API com o link do grupo; começa hoje às 20h30; gp-operacoes fora | Correção do Marcos Paulo |
