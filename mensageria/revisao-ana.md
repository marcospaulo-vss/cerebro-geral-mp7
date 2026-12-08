---
tipo: guia
dominio: mensageria
dono: Marcos Paulo
status: ativo
atualizado: 2026-12-08
---

# Como a Ana Vieira revisa copy (aprendizado)

O Marcos pediu em 08/12: aprender com as revisões da Ana para que toda copy já saia no padrão dela.

**Fonte:**
- os comentários dela na tela de Aprovação do painel (tabela `Revisao` do n8n, 04/12 a 08/12);
- o antes e depois das copies que ela editou no Drive: E013, G016, G024 e G018 (07/12) e E017, E018, E038, G037 e G041 (08/12).

O verificador `mensageria/revisao_ana.py` aponta as regras 1 a 8 no texto antes de mandar para revisão.

## A visão dela, em uma frase

A copy tem que soar como a Dra. Elaine **falando com uma pessoa**. São frases inteiras, com verbo, dizendo o que fazer, sem palavra estranha e sem nada que o leitor não entenda.

## Regras (com os casos reais)

### 1. Frase inteira, com verbo. Nunca frase telegráfica nem lista de palavras

| Eu escrevi | A Ana deixou |
|---|---|
| TV ou computador, papel e caneta, e quem decide com você do lado. | Assista pela TV ou computador, tenha papel e caneta por perto e esteja com quem decide com você do lado. |
| Papel e caneta ao lado. | Separe papel e caneta e deixe ao seu lado. |
| Quatro perguntas, papel e caneta. Não é prova, é diagnóstico. | Vou te fazer quatro perguntas. Pegue papel e caneta. Não é uma prova, é diagnóstico. |
| Hoje, o tamanho da solução: | Hoje, verá o tamanho da solução: |
| Pegue o papel: agora é o número da sua família. | Pegue o papel: agora vamos calcular o número da sua família. |

### 2. Falar com a pessoa: "te", "você" e o pedido no imperativo

| Eu escrevi | A Ana deixou |
|---|---|
| Hoje eu vou te pedir uma conta simples | Hoje eu vou te pedir para fazer uma conta simples |
| Daqui a pouco eu peço a conta | Daqui a pouco eu te peço a conta |

Verbos de ação que ela usa: assista, tenha, esteja, separe, deixe, pegue.

### 3. Lista depois de dois-pontos vira frase. Frases soltas viram uma só, com conectivo

| Eu escrevi | A Ana deixou |
|---|---|
| …que mais apareceram no chat: um imóvel só, doação com usufruto, testamento. | …que mais apareceram no chat. Elas são sobre ter um imóvel só, sobre doação com usufruto e testamento. |
| Vou te contar de três famílias… Vou fazer com você um diagnóstico… E vou abrir a conta do Rafael… | Vou te contar de famílias…, vou fazer com você um diagnóstico… e vou abrir a conta do Rafael… |
| Depois eu te mostro | Depois disso, eu te mostro |

### 4. Nada de expressão estranha ou de "bastidor"

"tem tela, exemplo e número" foi cortado **3 vezes**: E012 (04/12), F1-GRUPO (04/12) e G018 (07/12). Ela comentou: "tá esquisito a forma que tá escrito". O motivo de um pedido vai em palavras simples, ou não vai.

### 5. Todo número tem contexto

No E008 (04/12) ela comentou: "anote seu número e guarde" não diz que número é esse. Sempre explicar o número na mesma frase (o número da sua família = tudo no seu nome × 15%). Veja também [[pb-numero-curiosidade]].

### 6. Não contar o que pode não bater

"três famílias" virou "famílias" (G016, E013). Só use quantidade quando ela tem certeza de que o conteúdo da noite mostra exatamente isso.

### 7. "Entre agora" sempre com o link junto

No E018 (08/12) ela comentou: "tem um 'entre agora' sem o link da live". No e-mail, o botão não basta: o link vai escrito no texto, logo depois do chamado.

### 8. Português cuidado

"do outro jeito" virou "de outro jeito". Use "uma prova", não "prova". Os artigos ficam.

### 9. Arte: pouco texto e centralizado

- G023 (07/12): ela trocou o cartão cheio de texto por foto com só "Estamos ao vivo".
- G040 e G042 (08/12): pediu o texto mais centralizado e alinhado.
- No G040 a frase de apoio ficou mais curta: "O patrimônio espera, a vida não."

Na arte, uma frase forte e no máximo uma linha de apoio, curta. Isso já está em [[arte-grupo-pouco-texto-gif]].

### 10. Oferta só confirmada

No E022 ela comentou: "tem que confirmar a oferta". Veja [[pitch-so-com-ordem]] e [[copy-sem-fonte-nao-agendar]].

## Como usar

1. Escrever a copy já com as regras acima.
2. Rodar `python3 -I mensageria/revisao_ana.py <arquivo ou texto>` e corrigir o que ele apontar.
3. Mandar para revisão. Quando ela editar no Drive, o texto do Drive manda. Ver [[copy-ler-doc-antes-de-enviar]].
4. **Toda revisão nova dela entra aqui:** acrescentar o caso na regra certa ou criar uma regra nova, e, se der para detectar, uma linha no verificador.

## Histórico

- 08/12: guia criado a partir de 04/12 a 08/12 (10 regras e 9 copies editadas por ela).
