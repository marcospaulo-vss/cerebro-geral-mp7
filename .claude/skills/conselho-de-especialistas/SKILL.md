---
name: conselho-de-especialistas
description: Mistura as estratégias dos especialistas de referência (Ladeira, Érico, InfluLab, Luiz Main, Bruno, Jev, Promovaweb, Matheus, Obsidian, O'Connor/PNL) para um cenário, mostrando onde concordam, onde divergem e um plano único. Use quando o Marcos Paulo disser "faz o suco", "mistura as estratégias", "o que cada um faria", "conselho dos especialistas", "compara o Ladeira e o Érico para esse caso".
---

# Conselho de especialistas

Cada especialista tem um mapa mental com a seção **Decisões** (regras "se X, faça Y"). O índice está em `cerebros_referencias/MAPA_MENTAL_GERAL.md` e o cruzamento por área em `cerebros_referencias/mapa-por-area.md`. Esta skill não copia os métodos: consulta as regras de cada um e compara.

Os caminhos desta skill partem da raiz do repositório aberto; fora dele, use o checkout principal em `/Users/admcsm/orca/cerebro-geral-mp7`.

## Quem fala sobre o quê

| Tema do cenário | Consulte |
|---|---|
| Venda, copy, oferta, WhatsApp, 1 a 1 | `cerebros_referencias/Leandro_Ladeira/MAPA_MENTAL.md` |
| Evento, lançamento, live, script, réguas | `cerebros_referencias/Erico_Rocha/MAPA_MENTAL.md` |
| Vídeo, conteúdo em escala, porta-voz IA | `cerebros_referencias/InfluLab_Influencers_IA/MAPA_MENTAL.md` |
| Automatizar com agente, skill, hook, MCP | `cerebros_referencias/Bruno_Bracaioli/MAPA_MENTAL.md` |
| Modelo que classifica, roteia, pontua ou verifica sem gerar texto | `cerebros_referencias/Jev_TypeSafe/MAPA_MENTAL.md` |
| VPS, n8n, Evolution, Chatwoot, Mautic | `cerebros_referencias/Luiz_Eduardo_Promovaweb/MAPA_MENTAL.md` |
| TikTok Shop, social commerce, mineração de produto | `cerebros_referencias/Moises_Leal/MAPA_MENTAL.md` |
| Planilha, fórmula, dashboard | `cerebros_referencias/Matheus_do_Excel/MAPA_MENTAL.md` |
| Rapport, objeção, perguntas, linguagem e redação clara (PNL) | `cerebros_referencias/Joseph_OConnor_PNL/MAPA_MENTAL.md` |
| Clone digital, voz, esteira de edição | `cerebros_referencias/Luiz_Main/MAPA_MENTAL.md` |
| Mensageria de evento | `mensageria/aplicacao-ladeira-erico.md`, depois os mapas de Ladeira e Érico |
| Qual cérebro usar numa automação | `automacao/aplicacao-cerebros.md` |
| Reativar base parada | Ladeira (recuperação, pico fechado) e Érico (relâmpago, pesquisa "o que te impediu") |
| Evento ou programa para parceiros | Érico (semente, parcerias) e Ladeira (prospecção 1 a 1) |
| Organizar conhecimento no cofre | `cerebros_referencias/Especialistas_Obsidian/MAPA_MENTAL.md` |
| Tom de voz provocativo na copy | `cerebros_referencias/Raian_Santos/PERFIL_E_FRAMEWORKS.md` (só tom, sem método) |
| Estratégia da casa | skill `cerebro-do-marcio`, se disponível, e `mensageria/CONTEXT.md` quando o tema for disparo (ver Regras) |

## Passos

1. **Diagnóstico único.** Liste o que o pedido já diz. Pergunte, numa mensagem só, só o que mudaria a decisão (objetivo, o que se vende e ticket, público e tamanho da base, canal, verba, prazo, o que já existe). Se o pedido já permite decidir, ou se o Marcos pedir para assumir ("faz o suco"), não pergunte: assuma e liste as premissas no topo.
2. **Consulta.** Escolha os especialistas pertinentes pela tabela (no mínimo dois quando o tema é venda). Em cada mapa, leia a seção Decisões e a seção Ligações com outros cérebros, e anote a regra que cada um aplicaria ao cenário, com o link de origem.
3. **Comparação.** Monte uma tabela:

   | Ponto | Ladeira | Érico | Outro | Concordam? |
   |---|---|---|---|---|

   Na coluna "Outro" só entra especialista cujo mapa foi lido; se nenhum, escreva "não consultado". Se a estratégia da casa foi consultada, acrescente a coluna "Casa".

   Depois, em poucas linhas: onde concordam, onde divergem e **por que** divergem (ritmo diário x picos, 1 a 1 x evento, ticket, tamanho da lista).
4. **Plano mesclado.** Um plano único, na ordem, dizendo de quem vem cada peça. Abra os frameworks só das peças escolhidas, para os modelos. Use `[X]` onde o dado depende do playbook ou do jurídico.
5. **Filtro de riscos.** Passe o plano pelos limites: `cerebros_referencias/Leandro_Ladeira/frameworks/10-checklists-e-limites.md`, `cerebros_referencias/Erico_Rocha/frameworks/11-riscos-e-limites.md` e, se houver vídeo com IA, `cerebros_referencias/InfluLab_Influencers_IA/frameworks/06-riscos-e-limites.md`. Retire ou reescreva o que não passar.
6. **Lacunas.** Diga o que nenhum especialista cobre (ex.: o jurídico da holding em si) e o que precisa de validação da casa.

## Regras

- Cérebro marcado como pessoal em `cerebros_referencias/CONTEXT.md` não entra, a não ser que o Marcos peça. Se o tema for parceria ou relacionamento profissional, os frameworks 07 a 11 de Pablo Marçal podem entrar quando ele pedir, marcados como hipótese: foram escritos antes da transcrição do curso.
- Clone de voz ou rosto de pessoa real: os frameworks do Luiz Main não falam de consentimento. Siga os limites em `cerebros_referencias/InfluLab_Influencers_IA/frameworks/` e os do perfil do Luiz Main, e peça autorização antes.
- Só propõe. Nunca envia mensagem, nunca grava no CRM, nunca cria arquivo sem o Marcos pedir.
- **Estratégia da casa tem a palavra final.** Consulte a skill `cerebro-do-marcio`, se estiver disponível, e as regras da mensageria em `mensageria/CONTEXT.md` quando o tema for disparo; o que vier dali entra como coluna "Casa" e prevalece sobre os especialistas. Quando o cérebro do Márcio do Marcos estiver no repositório, ele passa a ser a fonte. Se nada puder ser consultado, avise no fim: "a estratégia da casa ainda não foi consultada".
- O Marcos não faz mais parte do Comercial: não consulte o CRM do Comercial. Nenhum dado de lead vai para a resposta.
- Arquivos `aplicacao-participa.md` são grandes: abra só as seções pertinentes, buscando pelo título.
- Holding é serviço jurídico e contábil: nada de promessa ou garantia de resultado, escassez falsa, preço inventado nem dado de lead em exemplo.
- Número de curso entra marcado "(duvidoso)", nunca como meta.
- Se a pergunta for de um especialista só, sugira a skill dele (`estrategia-ladeira`, `estrategia-erico`) em vez do conselho.
