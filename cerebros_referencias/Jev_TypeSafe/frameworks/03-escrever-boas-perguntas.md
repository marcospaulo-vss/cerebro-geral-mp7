---
tipo: framework
atualizado: 2026-10-23
---

# 03. Escrever boas perguntas: decompor, critérios e "ML sem o ML"

Voltar para [[cerebros_referencias/Jev_TypeSafe/PERFIL_E_FRAMEWORKS]].

## O princípio

O Jev é bom em **perguntas pequenas, literais e de um salto**. A qualidade vem mais de como você pergunta do que do modelo.

## As provas

- **Phishing (#J15):** "este e-mail é golpe?" deu 62,6% (Haiku 81,3%). Quebrado em cinco perguntinhas (domínio do remetente bate com o do link? link encurtado ou hospedagem grátis? pede login ou abrir documento? tem pressão, prazo ou ameaça? Gmail fingindo ser empresa?) somadas numa conta simples: **95,1%**.
- **Ticker MS (#J12):** perguntar o sentimento direto errou (achou que MS era Morgan Stanley). Filtrar antes a short list de empresas citadas e perguntar um `no` por empresa ("está referenciando o Morgan Stanley?") acertou, a 200x menos que o GPT 6 Astra.
- **Tool choice (#G27):** 38 tools numa `choice` foram mal; virar 38 perguntas `no` ("o agente vai usar a tool X?") e ordenar deu muito mais. E mudar de "qual foi a primeira tool?" para "usou a tool em algum momento?" subiu o top-1 de 27% para 36%.

## Passo a passo

1. **Escreva a política como o humano decide hoje** (as regras, os casos, as exceções).
2. **Separe o que é regra exata** (campo, data, valor, lista) e deixe no código. Use o Jev só no que é julgamento (#J18: filtros de nota e ano ficam no código).
3. **Quebre o julgamento em perguntas independentes de baixo nível.** Não pergunte "devo escalar?"; pergunte "o cliente cita cancelamento?", "o tom é agressivo?", "é cliente pagante?" (fundador, #G04). Nível certo: legível e mantível por um engenheiro, sem chegar a cem subperguntas (#G03).
4. **Junte as respostas no código** com pesos e regras (ex.: currículo, liderança 40%, tempo 30%, ferramenta 20%, #J17). "Quando algo muda, você troca um número no código, não um prompt" (#G15).
5. **Escreva critérios como descrição de cargo, com exemplos dentro da linha.** Critério vago gera decisão vaga (#G20). Escreva você mesmo; não deixe o LLM redigir critérios genéricos (#G16).
6. **Inclua uma saída para a dúvida**: opção "não está claro" ou "evidência insuficiente" no `choice` (#J16, #G15). Sem espaço de resposta definido, ele devolve "informação insuficiente" (#G14).
7. **Dê contexto suficiente**: entrada curta derruba a confiança (#G15); o histórico da conversa vai no state para entender continuidade (#G11).
8. **Teste em amostra, ajuste a redação e congele.** O Anwar precisou reescrever instruções no domínio dele (#J08).

## "ML sem o ML" (o ciclo de melhoria do fundador)

Achou um caso que escapou? **Adicione a pergunta, defina o limiar e guarde o exemplo como caso de teste.** "Está resolvido para sempre" (#G01). No lugar de um system prompt gigante com dez regras, um classificador para cada `if`: cada regra fica medível e nenhuma é esquecida (#G04).

Versão com modelo grande (#G13): registre as decisões e os resultados; de tempos em tempos o Claude (System 2) lê os erros e reescreve critérios, exemplos e limiares do Jev (System 1).

## Dados contrastivos (para testar ou treinar)

Pares quase iguais em que muda um fato e a resposta inverte ("só a Mira autoriza reembolso": assinado pela Mira, sim; pelo Noah, não). Mostram se a pergunta pega a evidência certa (#G21).

## Erros comuns

- Pergunta composta ("é urgente e do financeiro?"): separe.
- Opções que não cobrem a realidade (o "iPhone preto" fora do schema): ele força uma opção errada com cara de certa (#G24).
- Esperar conta, contagem de letras ou comparação de datas (#G03, #J15).
- Tratar "não alucina" como "não erra": o formato é garantido, o julgamento não (#G20, #G26).
