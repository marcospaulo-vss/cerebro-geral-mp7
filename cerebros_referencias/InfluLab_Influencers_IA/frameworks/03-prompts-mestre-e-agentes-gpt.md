---
tipo: nota
curso: influlab-laboratorio-de-influencers-ia
tema: prompts mestre e agentes GPT
atualizado: 2026-10-19
---

# Prompts mestre e agentes de copy

Os prompts de vídeo do curso e a forma de trabalhar com assistentes de texto (ChatGPT, Gemini) para gerar fala, prompt e roteiro. O texto dos prompts vem do material de apoio das aulas (a transcrição só descreve o uso). Os agentes (GPTs) do curso são conteúdo pago de terceiro: aqui fica só a estrutura do que devolvem, nunca o conteúdo deles. Parâmetros de geração: [[cerebros_referencias/InfluLab_Influencers_IA/frameworks/02-video-vertical-no-flow-e-veo]]; persona: [[cerebros_referencias/InfluLab_Influencers_IA/frameworks/01-persona-e-consistencia-de-personagem]].

## 1. Prompt universal de vídeo (persona aparece e fala)

Ideia (aulas 18, 19): a fala e a imagem dirigem os gestos e a atmosfera. Se a fala diz "olha esse tecido", a personagem estica o tecido; se fala em igreja, o clima muda. Colar em "Frames para vídeo" e trocar só o bloco da fala. Versão do material de apoio (em inglês, o idioma que o gerador entende melhor), com o exemplo de fala trocável:

```text
Create a highly realistic 9:16 vertical video using the provided frame as the visual reference.
Preserve the identity, product, environment, lighting direction, and overall composition shown in the image, while allowing natural motion and continuity to bring the scene to life.

VISUAL REALISM:
- Photorealistic skin with subtle texture, natural pores, soft highlights, and realistic shadows.
- Natural hair movement with fine strand detail and believable physics.
- Accurate fabric behavior and product materials with correct reflections and weight.
- Clean, sharp image with natural color, balanced contrast, and realistic depth of field.
- No over-processing, no artificial cinematic effects.

CAMERA & MOTION:
- Apply gentle, human-like camera movement (slow push-in, slight parallax, or soft handheld stabilization).
- Movement should feel intentional and calm, never random or aggressive.
- Framing may subtly evolve to increase intimacy or focus, guided by the scene and the product.
- Avoid static shots, but keep everything smooth and coherent.

INFLUENCER BEHAVIOR:
- The influencer behaves naturally, as if recording a real casual video.
- Relaxed posture, soft gestures, small head movements, natural blinking, and micro-expressions.
- No exaggerated acting or sales performance.
- Interaction style adapts automatically to the product type.

INFLUENCER SPEECH (Portuguese):
"[colocar aqui a fala; mesmo tamanho do exemplo, cerca de 150 caracteres]"
Exemplo: "Gente... sério, olha isso. Eu não tava esperando por isso não. Depois eu te conto melhor, mas já adianto que vale muito a pena."
- Spontaneous rhythm, light pauses, natural confidence.
- Sotaque e ritmo: pode-se pedir outro (o curso usa "blogueirinha paulista").

PRODUCT INTERACTION:
- The product remains visually accurate at all times.
- Realistic hand pressure, grip, and weight proportions.
- Clean, human, and believable, not an ad.
```

Versão curta para o app gratuito de vídeo (material de apoio, aula 16), com a mesma ideia: identidade, produto, luz, ambiente e composição preservados; câmera de mão suave com push-in lento e paralaxe sutil; comportamento natural (postura relaxada, piscar, microexpressões, sem atuação exagerada); fala em português com tamanho parecido com o texto de exemplo; interação realista com o produto; resultado "humano, moderno, crível, sem cara de comercial".

## 2. Prompt POV (só o produto, voz em off)

Para vídeo sem rosto: a câmera é o olhar do espectador, só as mãos aparecem (aulas 18, 20, 38). Estrutura do material de apoio ("universal POV video prompt"):

- Câmera na altura dos olhos, handheld com micro tremores e respiração, ajustes de enquadramento.
- Luz natural, texturas precisas de pele, mãos e tecido.
- Mãos reais pegando, ajustando, testando e mostrando o produto, sem exagero e sem sensação de anúncio, com pausas e imperfeições.
- Fala opcional em português casual (voz em off): "Cara... olha isso aqui. Não é do jeito que eu imaginava não. Vou testar melhor depois, mas já curti."
- Regras: só POV, nunca mostrar o rosto, sem atuação, sem distorção do produto.

Partir de foto real do produto, não de print da vitrine (aulas 20, 38). Fluxo completo no 04.

## 3. Estrutura de um prompt

Padrão que se repete nos prompts do curso: (1) objetivo e formato; (2) preservar o que já existe (identidade, produto, cenário, luz); (3) realismo visual; (4) câmera e movimento; (5) comportamento da persona; (6) fala (com tamanho definido); (7) interação com o produto; (8) regras negativas curtas ("sem efeito cinematográfico exagerado", "sem legenda", "sem texto na imagem").

Para imagens, o pedido mais simples vence: uma alteração por comando, com "mantenha ..., altere apenas ...". Quanto mais detalhe na descrição inicial, melhor (aula 10).

Biblioteca de prompts de imagem: o curso aponta um site de terceiro com mais de 120 prompts; não foi aberto nem usado (material de apoio, link).

## 4. Ciclos de refinamento

Antes de gerar a primeira cena (aulas 51, 52):

1. Pedir a descrição minuciosa de cenário, logo, personagem.
2. "Agora faça uma ultra-análise extremamente detalhada e reescreva todos os mínimos detalhes."
3. "Reanalise mais uma vez e veja o que ainda pode melhorar."
4. "Faça uma análise como engenheiro de prompts do Veo 3 e veja tudo o que deve ser melhorado no prompt."
5. Gerar o prompt da cena 1 com a fala.
6. Para as próximas cenas: "Esse último prompt ficou 100% perfeito. Escreva o prompt nos mínimos detalhes igual a esse último, sem esquecer nada, porém com a fala da próxima cena."
7. "Confira nos mínimos detalhes se você não esqueceu nada comparando o prompt da cena 1 com o da cena 2."

Obs.: o truque de "as 21 melhores mentes do mundo" (aula 52) é só persona de prompt para forçar profundidade, não método comprovado.

## 5. Tradução para inglês

O gerador responde melhor a prompt em inglês, com a fala em português dentro (aulas 51, 52). Pedir: "Refaça o prompt só aceitando inglês; confira se está idêntico ao prompt da cena anterior, todos os micro detalhes." O assistente às vezes muda de idioma no meio: reconferir.

## 6. Agentes de copy

O curso entrega GPTs que devolvem produção pronta. Estrutura do que cada tipo devolve (aulas 26 a 29, 53):

| Agente | Recebe | Devolve |
| ------ | ------ | ------- |
| Copy rápida de 8 s | Print do produto com preço | 3 copies diferentes para o mesmo produto (gancho, benefícios, preço, CTA), para 3 vídeos |
| Achadinhos (indicação) | Fotos do produto, descrição, medidas | Análise (produto, preço, público, dores, desejos), persona ideal, cenário, copy em 3 cenas, prompts de imagem (2 por cena) e de vídeo |
| Troca de cor (dancinha) | Print com todas as cores | Prompts de imagem por cor e de vídeo (começa numa cor, termina em outra) |
| Modelagem | Print do produto, print do vídeo original, copy original | 3 versões de copy "modeladas", em blocos |

Padrão a reaproveitar como skill própria: um agente por tarefa que devolve análise + 3 copies + prompts por cena já divididos em 8 s.

Modelos quase literais de uso (aulas 29, 38):

```
Chat, refaz a copy modelando a copy original que eu te mandei. Reescreva três versões da copy original, porém modelando ela.
Faça cada bloco em torno de 180 a 200 caracteres.
Essa é a copy do produto, eu quero que você crie três versões variáveis melhores ainda do que essa.
```

Estrutura de copy de 8 s: gancho, benefício, preço, CTA. Exemplos de forma (aula 27): "[produto] por apenas R$ X, [benefício]. Corre pro carrinho e garanta o seu." Se a copy vier curta (o assistente "preguiçoso"), pedir de novo com o tamanho por bloco.

Reescrever de verdade: copiar a copy literal de um vídeo campeão gera violação por "não original" (aulas 37, 38). Trocar duas palavras não basta como criação; reescrever a estrutura.

Quando a fala é recusada por violação (aulas 51, 52, 69):

```
Chat, deu violação nesse prompt. Refaça.
Me escreva 5 frases de ultra impacto sobre [tema] para a copy.
Me escreva 10 variações extremamente persuasivas, porém dentro das políticas do Veo 3, TikTok, Instagram e Facebook, para essa frase.
```

A causa quase sempre é a fala (promessa de saúde, estética ou resultado), não a imagem. Testar uma variação por vez, 2 a 3 gerações por cena.

## 7. Usar o Gemini para destravar bloqueio e traduzir

- Prompt com muita violação: colar no Gemini, "Tenho um prompt que está dando muitas violações no Flow. Analise e ajuste os pontos para não dar mais violações, melhorando o prompt em todos os sentidos; é um prompt universal." Depois pedir que inclua o campo da fala em português com o sotaque desejado (aula 69).
- Analisar e traduzir vídeo de referência: subir o vídeo e pedir "Analise esse vídeo e me mande a tradução dele em português do Brasil". Uso: entender a estrutura; ver o limite no 06.

## Quando usar

Sempre que precisar de volume de fala e prompt consistentes: variações de um tema, cenas de um mesmo vídeo, correção de bloqueio.

## Erros comuns

- Fala sem controle de caracteres.
- Mudar o prompt inteiro a cada cena (a persona e o cenário mudam). Reaproveitar o prompt vencedor e trocar só a fala.
- Confiar no agente sem revisar: "o agente não faz o trabalho por você, mas acelera" (aula 26).

(Origem: aulas 11, 16 a 20, 26 a 29, 37, 38, 51, 52, 69; materiais de apoio sobre prompt universal, versão curta e POV.)

## Uso para o Marcos

- Biblioteca curta de prompts-mestre reaproveitáveis: um para porta-voz falando, um para voz em off sobre imagem de apoio, um de pose.
- Skill de roteirista de vídeo curto: tema de holding vira análise, 3 copies e prompts por cena de 8 s (o mesmo desenho de 3 versões para teste A/B).
- Ciclo de refinamento e comparação cena a cena para manter consistência.
- Revisor de prompt para reduzir bloqueio em tema financeiro e jurídico, reescrevendo a promessa direta, sem esconder nada do espectador.

## Cuidados

- Os prompts e agentes do curso são de terceiro; usar a estrutura, não redistribuir.
- Truque de trocar palavra para furar filtro do gerador pode ferir os termos da ferramenta; preferir reescrever sem promessa.
- Fala de testemunho ("comprei e amei") com avatar IA é falso; ver [[cerebros_referencias/InfluLab_Influencers_IA/frameworks/06-riscos-e-limites]].
