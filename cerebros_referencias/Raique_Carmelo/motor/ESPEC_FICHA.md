---
tipo: nota
atualizado: 2026-11-04
---

# Especificação da ficha de pregação

Cada pregação do Pr. Raique Carmelo vira uma ficha em JSON. As fichas alimentam os índices, os frameworks e a consulta. Quem usa o cérebro precisa achar qualquer ideia, versículo, frase ou história e abrir o vídeo no minuto certo. A ficha serve para isso: é um registro fiel do que ele disse, não uma opinião sobre o que ele disse.

## Como ler

1. Leia a pregação inteira, do primeiro ao último parágrafo, sem pular. Arquivos grandes: leia em partes com `offset` e `limit` até o fim.
2. Cada linha do arquivo de leitura é um parágrafo, aberto pelo minuto: `[09:15] texto`. Use sempre um desses minutos, copiado exatamente. Eles são a chave dos links.
3. O texto é legenda automática: sem pontuação confiável, com nomes e versículos errados. `>>` marca troca de voz. Música aparece misturada à fala.
4. Ele costuma pedir para outro pastor ler o versículo ("lê pra gente"). A leitura faz parte da pregação.
5. As marcas que ele usa para o que acha mais importante são pistas fortes: "vou repetir", "anota", "isso não tem no Google", "eu amo os detalhes", "se eu tivesse no teu lugar, eu aproveitaria para pegar", "repita comigo".

## Regras de conteúdo

- **Fidelidade:** só o que ele disse ou mostrou. Não acrescente doutrina, versículo ou conclusão sua. Quando a ideia for uma leitura dele, escreva como leitura dele.
- **Sem nomes de pessoas comuns:** nome de gente da plateia, da equipe ou da família dele, e dado pessoal de terceiros, nunca entram. Tire vocativos das frases ("Presta atenção, Igor"). Escreva "um pastor da equipe", "uma irmã", "a mãe dele". Podem entrar: ele mesmo, personagens bíblicos, pregadores e autores públicos citados pelo nome.
- **Sem letra de música:** nada cantado entra em `frases`, `achados` ou `resumo`. Na dúvida se o trecho é canto, deixe de fora. Marque os blocos de louvor em `fora_do_ensino`.
- **Sem texto bíblico longo:** use a referência e diga em poucas palavras o que ele faz com ela.
- **Idioma e estilo:** português do Brasil, frases diretas, sem jargão. **Nunca use travessão (—).** Use vírgula, dois-pontos ou ponto.
- **Tom:** registro neutro. Não elogie nem critique a pregação.

## Campos

Grave um JSON com exatamente estes campos, nesta ordem. Os valores abaixo definem tipo e tamanho.

| Campo | O que é |
|---|---|
| `video_id` | O id do cabeçalho do arquivo de leitura. |
| `e_pregacao_dele` | `true` se o ensino principal do vídeo é dele. `false` se quem prega é outra pessoa. Nesse caso preencha só o essencial e explique em `qualidade.obs`. |
| `pregador` | `Raique Carmelo` ou quem de fato prega. |
| `inicio_ensino`, `fim_ensino` | Minuto em que o ensino dele começa e termina. Fora disso há louvor, avisos ou apelo. |
| `fora_do_ensino` | Blocos de 1 minuto ou mais que não são ensino dele: `{"ini","fim","tipo"}`. Tipos: `louvor`, `aviso`, `oferta`, `testemunho-de-terceiro`, `outro-pregador`, `oracao`, `apelo`, `batismo`. |
| `texto_base` | Lista com a passagem central, quase sempre uma. Lista vazia se não houver. |
| `tese` | Uma frase, até 280 caracteres: a ideia central, afirmada como ideia dele, sem "esta pregação fala sobre". |
| `resumo` | 80 a 150 palavras contando o caminho da pregação: de onde parte, como avança, onde chega. |
| `movimentos` | 4 a 12 etapas na ordem em que acontecem: `{"t","titulo","ideia"}`. Título curto. Ideia em uma ou duas frases. Devem cobrir o ensino do início ao fim. |
| `temas` | 3 a 6 temas do vocabulário, do mais central para o menos. Só o que a pregação de fato ensina, não o que cita de passagem. |
| `situacoes` | 2 a 7 situações de vida do vocabulário a que ela responde: `{"id","t","nota"}`. `t` é o minuto em que ele toca nisso. `nota` diz em uma frase o que ele diz a quem está nessa situação. Não force: situação sem trecho claro fica de fora. |
| `personagens` | Personagens bíblicos com papel real na pregação, sem os citados de passagem. |
| `passagens` | Toda passagem bíblica lida ou citada com clareza, inclusive paráfrases: `{"ref","t","uso"}`. `uso` em até 15 palavras. |
| `achados` | 3 a 8 detalhes do texto bíblico que ele destaca e o que conclui deles: `{"t","ref","observacao","conclusao"}`. É o coração da ficha: o que a pessoa não veria lendo sozinha. Priorize o que ele marca como revelação. Se o ponto não sai de um versículo, deixe `ref` como `null`. |
| `frases` | 6 a 16 falas dele: `{"t","texto","destaque"}`. Veja as regras abaixo. |
| `historias` | Testemunhos, causos, comparações e piadas com função no argumento: `{"t","tipo","titulo","resumo"}`. Tipos: `testemunho` (da vida dele), `ilustracao` (causo ou história), `analogia`, `humor`. Narrativa bíblica não entra aqui. Lista vazia se não houver. |
| `aplicacoes` | 2 a 5 frases dizendo o que ele manda a pessoa fazer, começando com verbo. |
| `apelo` | Como termina: `{"t","tipo","resumo"}`, ou `null` se o vídeo acaba sem apelo. |
| `cuidados` | O que não pode ser repetido sem conferir: `{"t","tipo","nota"}`. Tipos: `fato` (número, história ou ciência que parece errado ou exagerado), `original` (alegação sobre hebraico ou grego), `doutrina` (leitura dele que outros cristãos contestam), `conselho` (saúde, dinheiro ou decisão com risco), `legenda` (trecho que muda o sentido e não dá para entender, nunca para avisar que há música). Lista vazia se não houver. Não invente problema. |
| `qualidade` | `{"legenda","obs"}`. `legenda`: `boa`, `media` ou `ruim`. `obs`: o que atrapalhou, em uma frase. |

## Regras de `frases`

- Copie a fala como está no parágrafo daquele minuto. Pode corrigir pontuação, acento e erro evidente de legenda ("mão doleiro" vira "mão do oleiro"). Não reescreva, não junte falas distantes, não melhore o texto. Um conferidor automático compara cada frase com a transcrição e recusa o que não bater.
- Escolha as que valem por si: quem nunca viu a pregação entende e quer anotar. Fragmento que depende do contexto fica de fora.
- `destaque: true` quando ele mesmo marca a frase, repetindo, mandando anotar ou pedindo para a igreja repetir.
- Se a frase começa no fim de um parágrafo e termina no seguinte, use o minuto do parágrafo em que ela começa.

## Regras de `passagens`

- Corrija a referência pelo sentido: a legenda engole os dois-pontos, então "Lamentações 339" é `Lamentações 3:39` e "Isaías 55:89" é `Isaías 55:8-9`.
- Formato: `Livro C`, `Livro C:V` ou `Livro C:V-V`. Livros com número: `1 Samuel`, `2 Coríntios`. Use `Salmos`, nunca `Salmo`.
- Se ele cita sem dar a referência e você reconhece com segurança, inclua. Se não tem certeza, deixe de fora.

## Exemplos

Leia estas duas fichas antes de começar. Elas são o padrão de profundidade e de escrita:

- `cerebros_referencias/Raique_Carmelo/dados/fichas/2025-07-22-voce-nao-e-descartavel-5vspm4atlbi.json`
- `cerebros_referencias/Raique_Carmelo/dados/fichas/2026-02-17-encerre-ciclos-khlryzqg6ms.json`

## Depois de gravar

Rode o conferidor nas suas fichas, a partir da pasta `motor/`, e corrija até zerar os erros:

```
python3 validar.py --corrigir /caminho/ficha1.json /caminho/ficha2.json
```

Avisos não bloqueiam, mas olhe cada um. Se uma frase não for encontrada, volte ao parágrafo e copie direito, em vez de insistir.
