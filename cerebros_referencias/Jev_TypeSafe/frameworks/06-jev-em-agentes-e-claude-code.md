---
tipo: framework
atualizado: 2026-10-23
---

# 06. Jev em agentes e no Claude Code

Voltar para [[cerebros_referencias/Jev_TypeSafe/PERFIL_E_FRAMEWORKS]].

## A ideia

"O loop do agente está cheio de ifs fantasiados de function tools" (#G16). Quase toda chamada dentro de um agente não escreve nada, só decide: qual tool, qual skill, qual modelo, é seguro, este trecho serve, terminou. Essas decisões saem do modelo grande para o Jev, que é mais barato e rápido, e sobra espaço para pôr verificações que hoje ninguém põe porque deixam o loop lento.

## Os quatro ganchos no loop (#G16)

1. **Antes de montar o prompt**: quais skills e tools carregar.
2. **Antes de chamar o modelo**: qual modelo e com que esforço.
3. **Antes de a tool rodar**: é seguro? a tool e os argumentos fazem sentido?
4. **Depois do resultado**: está bom, repete ou para?

Em todos o código é o mesmo: montar o state com o que o loop já tem, fazer as perguntas, ler as probabilidades, ramificar.

## Os usos, com números

- **Roteador de skill**: o Jev lê o pedido e escolhe a skill, em vez de carregar todas as descrições. Cookbook da TypeSafe com 182 skills: o Haiku sozinho carrega a errada 17% das vezes; com o Jev, 7,3% (autodeclarado), e saem uns 10 mil tokens do contexto (#G13, #J15). Em cascata: categoria primeiro, skill depois; só o SKILL.md escolhido entra (#G16).
- **Roteador de modelo**: Sentry trocou o roteador do bot Junior por duas perguntas ao Jev ("quanto raciocínio exige?" e "qual perfil?") (#G11). Numa chamada só: categoria (`choice`), dificuldade (`score`), privacidade e precisa de web (`no`); limiares privado > 0,5 vai para local, web > 0,6 vai para modelo com busca, prompt > 16 mil tokens vai para modelo geral (#G17). Lanes local, barato, forte e humano (#G20). "Alocar inteligência na medida necessária" (#J19).
- **Seleção de tool**: escolher a tool antes e criar o agente só com ela cortou os tokens de prompt para cerca de um terço (#G19). Para muitas tools, um `no` por tool e ranking (#G27). Atenção: o teste do Vini mostrou um passo a mais em média e alguma tool errada quando o contexto é pobre (#J11).
- **Guardrail de tool call**: bloquear `delete_rows` em `customers` (destrutivo 0,92, raio de impacto alto) e liberar leitura de um arquivo (#J08); bash "malicioso ou benigno?" (#G16); allow/deny com pedido, tool e argumentos no state, que pega tool inexistente e argumento faltando (#G18). Poderia fazer o julgamento do modo automático de permissões do Claude Code (#J08).
- **Prompt injection**: primeira pergunta do lote é "há injection aqui?", porque o próprio Jev pode ser injetado; state separando `source` de `content` (#G16, #G18).
- **Rerank de RAG**: busca ampla traz 25 passagens, `score` por passagem, 5 melhores vão ao LLM, mais `is_relevant` e `contains_injection` (#J08, #G16).
- **Juiz no fim do loop**: o Jev recebe pedido original, diff, testes e logs e devolve passou, retry ou humano (#J19); avaliar diff ("resolve a tarefa?", "enfraqueceu teste?", "quão forte é a verificação?", "superfície de risco") (#G13).
- **Orquestração**: alerta de erro 500 no checkout, o Jev escolhe o subagente a cada volta (#J19).
- **Eval da harness**: comparar duas versões (com e sem uma skill) várias vezes e medir qual entrega igual com menos passos ou tokens. "Se não consegue metrificar, está só vibe codando" (#J19).

## Jev no Claude Code (o que vale e o que não vale)

**Não vale** para "deixar o Claude Code 10x mais rápido": o 10x da documentação compara o Jev com ele mesmo, e quem paga plano fixo não recupera a economia de tokens (#J15).

**Vale** como ferramenta que o Claude Code chama dentro de tarefas grandes (#G13):
- Com a skill oficial instalada, peça: "use o Jev para identificar X em toda a base; confirme os critérios comigo; rode numa amostra pequena e me diga quanto custa a base toda; depois distribua o que sobrou para agentes Haiku".
- Code smells de uma base inteira (28 M tokens) por US$ 1,19; 150 comentários em 9,3 s por 1 centavo.
- Linters qualitativos em todo PR ("o nome da função descreve os efeitos colaterais?", "esse log tem segredo ou dado pessoal?").
- Code review em funil: checklist de 50 a 500 perguntas por diff, e só o grave vai para o modelo pesado (cerca de 10x menos leitura).
- Map-reduce sobre documentos: o Claude escreve o workflow e chama o Jev em cada documento, em vez de pôr o Opus para raciocinar sobre tudo (fundador, #G03).

**Agentes que rodam o dia todo** (OpenClaw, Hermes) são onde a conta fecha: centenas de decisões "de porteiro" por dia. Plugin oficial no OpenClaw, comunitário no Hermes (0,6 a 1,2 s por mensagem na prática) (#J15).

## Visão do fundador para agentes (#G01, #G03)

Coding agents "livres da tirania do KV cache": estado rotulado, árvore de subtarefas pesquisável, subagentes lendo o estado uns dos outros, o Jev decidindo o que entra e sai do contexto. Artigo dele: "KV Cache Rules Everything Around Me". Ele acha que Claude Code e Codex ficam presos a um modelo só e que agentes abertos podem ganhar com o Jev.
