---
tipo: framework
atualizado: 2026-10-23
---

# 01. Quando usar o Jev (e quando não)

Voltar para [[cerebros_referencias/Jev_TypeSafe/PERFIL_E_FRAMEWORKS]].

## A regra em uma linha

**Se a saída da etapa é um valor que o código usa para ramificar, considere o Jev. Se é um texto que uma pessoa vai ler, use LLM.** (#J09, #G07)

## Teste rápido (responda em ordem)

1. **Precisa gerar, explicar, resumir ou conversar?** LLM. O Jev não escreve uma frase sequer (#J05, #G12).
2. **Dá para resolver com regra exata (regex, campo, data, conta, filtro numérico)?** Código. O Jev não é calculadora nem compara datas (#J15, #G07); em phishing, uma regex sozinha deu 91,6% contra 62,6% do Jev com pergunta direta (#J15).
3. **É julgamento semântico com respostas que você consegue listar antes?** Jev. Exemplos: urgente ou não, qual time, quão irritado, é lead bom, quer falar com humano, é spam, é Utilidade ou Marketing.
4. **Um painel de pessoas inteligentes responderia em poucos segundos?** Jev. Se precisariam sair e redigir algo elaborado, LLM (regra da própria TypeSafe, #G16).
5. **Tem volume ou precisa de tempo real?** Aí o Jev brilha. Em pouco volume não vale trocar de ferramenta (#J06); o ganho vem de rodar milhares de vezes ou em menos de meio segundo.
6. **Tem dados rotulados de sobra e a tarefa é estreita e estável?** Teste também um classificador treinado: BERT de 22M deu 93% contra 80% do Jev no Banking77 (#J07); Laya fine-tunado venceu o Jev em escolha de tool (#G27).
7. **A decisão tem risco alto?** Jev com faixa humana obrigatória (ver [[cerebros_referencias/Jev_TypeSafe/frameworks/04-confianca-e-limiares]]). O fundador: "não deixe a IA tomar decisões com risco" (#G06).

## Assistência x automação (a navalha do fundador)

- **Assistência**: há um humano no loop para agradar (chat, Claude Code, copywriting). LLM de chat serve, porque foi otimizado para isso via RLHF.
- **Automação**: roda no servidor sem ninguém olhar, milhares de vezes, como dependência permanente. É aí que entra o Jev. Sinal de tarefa otimizada para assistência: respostas plausíveis, bonitas e erradas (#G06).
- Teste do fundador: "você confiaria num agente de código sem controle de versão?" Se não, ele não toma decisão com risco sozinho (#G06).

## Quando vale o esforço de engenharia

Fluxo valioso, de alto volume, rodando em segundo plano como dependência permanente. Para tarefa pontual, "dê ao LLM e confira" (fundador, #G03). Automatize primeiro o trabalho fácil e repetitivo (#G05).

## O que o Jev não faz

Não gera texto, não explica o porquê, não faz conta nem data, não lê imagem (só texto; o Clef da Cloudflare vê até 4 imagens), não busca na internet, não serve para multi-hop (cai a cada salto), não serve para pergunta composta, não serve para trading (#J05, #G01, #G12, #G16, #G24).

## Onde ele é forte de verdade

Julgamento semântico de um salto, muitas opções (até 255 no `choice`; foi bem no Banking77 com 77 classes), muitas perguntas paralelas sobre o mesmo state, contexto longo sem perder velocidade (0,36 s com manual de 20 mil tokens, contra 2 a 3 s dos modelos locais) (#G08, #G13, #G23).
