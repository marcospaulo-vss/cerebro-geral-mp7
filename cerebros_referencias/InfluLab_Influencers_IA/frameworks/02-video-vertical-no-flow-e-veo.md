---
tipo: nota
curso: influlab-laboratorio-de-influencers-ia
tema: vídeo vertical no Flow e Veo
atualizado: 2026-10-19
---

# Vídeo vertical 9:16 no Flow e no Veo

Receita operacional para gerar vídeo vertical curto a partir de uma imagem. Tudo que é nome de modelo, plano, crédito e preço é "como dito na gravação" (início do ano de gravação) e pode ter mudado. A imagem de partida e a persona estão no [[cerebros_referencias/InfluLab_Influencers_IA/frameworks/01-persona-e-consistencia-de-personagem]]; o texto do prompt está no [[cerebros_referencias/InfluLab_Influencers_IA/frameworks/03-prompts-mestre-e-agentes-gpt]].

## 1. Configuração fixa

Para cada vídeo (aulas 11, 12, 19):

1. Abrir o projeto da persona (ou "Novo projeto").
2. Escolher a imagem, usar a opção de adicionar ao comando.
3. Trocar o modo de "Imagem" para vídeo e selecionar **"Frames para vídeo"** (não "Ingredientes"). Após uma atualização do Flow o padrão passou a ser "Ingredientes", que faz rosto e produto mudarem; trocar toda vez.
4. Modelo mais barato (Veo 3 Light/Fast, dito 10 créditos por vídeo; modelos maiores gastam muito mais). Prioridade baixa quando o plano permitir.
5. Uma resposta por comando (1 vídeo por vez).
6. Formato retrato 9:16.
7. Colar o prompt universal (ou POV) e escrever a fala.
8. Gerar (cerca de 1 min), baixar e conferir.

Créditos e planos como dito (aulas 9, 12, 14, 32): conta Gmail nova com cerca de 150 créditos iniciais e depois 50 por dia que não acumulam; imagens sem custo de crédito na época; plano Google AI Pro com 1.000 créditos por mês (cerca de 100 vídeos de 8 s, dito R$ 48 por mês); plano maior com 25.000 créditos; plano de cerca de R$ 600 por mês citado nas aulas 32 e 52. Na aula 52, cada cena gastou 20 créditos e foram necessárias em média 3 gerações por cena (6 cenas = 360 a 500 créditos por vídeo). Para orçar: gerações por cena x créditos x cenas.

## 2. Cena de 8 segundos

A unidade de produção é a cena de 8 s com a fala dentro. Gerar a imagem, depois animar. Vídeo de 8 s serve a produto simples e barato (aula 27); acima disso, 16 a 24 s encadeados (aulas 16, 53).

## 3. Tamanho da fala

Fala errada causa voz em inglês, lenta, cortada ou vídeo que "bugueia" depois da fala (aulas 13, 29, 37):

| Situação | Parâmetro dito |
| -------- | -------------- |
| Fala de uma cena de 8 s | 140 a 160 caracteres (cerca de 2 linhas) |
| Blocos de copy por cena (aula 29) | 180 a 200 caracteres, no máximo 2 linhas |
| Fala curta demais | O vídeo bugueia ou a IA inventa |
| Fala longa demais | A fala é cortada |

Dicas: contar caracteres antes; escrever valores por extenso (centavos escritos de forma que quebre a fala atrapalham); trocar palavras que o gerador bloqueia (o curso cita "sutiã" por "top").

## 4. Encadear cenas

Vídeo longo = várias cenas de 8 s com falas consecutivas (aulas 16, 24, 27, 29, 32, 39):

1. Gerar a cena 1; para as seguintes usar "Reutilizar comando" trocando só a fala (mesmo prompt, mesma imagem).
2. Opcional: imagem inicial e imagem final na mesma cena (só 2 imagens), para ir de um cenário a outro ou de uma cor a outra.
3. No app gratuito de vídeo do YouTube (aulas 15, 16): subir até 3 imagens, colar a versão curta do prompt, trocar a fala (cerca de 3 linhas); para estender, gerar de novo com a nova fala usando o último quadro, chegando a 16 e 24 s.
4. Estrutura de 3 cenas + CTA para vídeo de 30 s: problema, benefício, prova, CTA.

## 5. Motion control com Kling (copiar movimento)

Para transferir gesto, dança ou fala de um vídeo real para a persona (aulas 25, 31):

1. Ter o vídeo de movimento (próprio ou autorizado).
2. Salvar o frame inicial do vídeo (botão direito ou print).
3. Gerar a persona na mesma pose desse frame (pose não precisa ser 100% igual). Prompt de pose, quase literal do material de apoio:

```
Edit the character in the main image to maintain the exact same face, facial features, hair, art style, and visual identity as the original character. Apply the pose and body language from the reference image. The pose should be identical to the reference, including the position of the arms, legs, torso, and body tilt. Maintain natural proportions, correct anatomy, and a consistent appearance. Do not alter the art style of the original image. The lighting, shadows, and quality should be realistic and harmonized with the scene. Use a neutral background or one similar to the original image. High quality and high level of detail. Do not add any text to the image.
```

4. No app de fluxo em nós (Weavy, escrito "REV/Wive" na transcrição; conta Google, 150 créditos grátis): importar imagem e vídeo, adicionar o nó Kling Motion Control (Standard, versão 2.6, cerca de 50 créditos, uns 3 vídeos grátis), orientação "vídeo", ligar ao nó de exportação e rodar.
5. Alternativa paga: Freepik (hoje Magnific), Kling 3.0 Motion Control, de 720 a 1080 p, cerca de 900 a 1.430 créditos por vídeo, plano de 8.000 créditos (como dito).
6. Se o movimento falhar, trocar de vídeo; se fundo ou roupa mudarem, cortar o trecho.

Para clone do rosto próprio: gravar clipes de 10 a 15 s e aplicar um por vez; a voz é a do vídeo original.

## 6. Correção de bugs

- Preferir cortar a refazer, para economizar crédito (aula 28).
- No editor do TikTok: dividir no ponto do erro e aplicar transição (esmaecimento ou preto) para esconder o corte (aulas 19, 28).
- Bug comum: objeto some (celular, bolsa). Evitar pedir que a personagem segure celular; remover o objeto antes (ver 01).
- Só refazer se o produto mudar, aparecer mão extra ou o produto sumir; bug leve não justifica regerar (aula 27).
- Regerar com imagem mais nítida quando o produto muda de forma (aula 38).
- Apagar a cena com bug e juntar as boas.
- Se vier legenda indesejada: reescrever o prompt "sem legenda" (aula 51).
- Violação de política: quase sempre vem da fala; ver tratamento no 03.
- O Flow é instável em certos horários: tentar de novo mais tarde.

## 7. Junção

- Dentro do Flow: "Adicionar ao cenário" (Scenebuilder) em cada cena na ordem; ao voltar, os vídeos podem sumir, então atualizar a página (aulas 28, 29, 39, 67).
- Fora: CapCut ou editor do TikTok, para cortar silêncio no fim, colocar áudio, legenda e link do produto antes de editar (para a música não bugar) (aulas 28, 32, 51).
- Transferir arquivo entre computador e celular por Telegram ou Google Drive, nunca por WhatsApp, que recomprime e perde qualidade (aula 39).
- Produção em paralelo: abrir 2 ou 3 abas do Flow e gerar vídeos ao mesmo tempo (aula 28).

## Quando usar

Qualquer vídeo curto com porta-voz IA, demonstração de produto ou conteúdo de perfil.

## Erros comuns

- Modo "Ingredientes" ligado: o rosto muda.
- Fala curta ou longa fora da faixa.
- Objeto na mão da personagem.
- Misturar vídeo real e IA na mesma conta (ver 04).
- Mandar o arquivo por WhatsApp.

(Origem: aulas 9 a 17, 19, 24, 25, 27 a 29, 31, 32, 37 a 39, 51, 52, 67 e materiais de apoio de prompt de pose.)

## Uso para o Marcos

- Clipes de 8 s com fala de cerca de 150 caracteres para dica de holding; roteiros longos viram várias cenas encadeadas (30 s a 1 min).
- Motion control: gravar uma vez (com autorização) e aplicar em cenários diferentes.
- Orçamento de produção por cena (créditos x gerações).
- Estratégia de bug: cortar e transicionar em vez de regerar.

## Cuidados

- Rotular como IA; ver [[cerebros_referencias/InfluLab_Influencers_IA/frameworks/06-riscos-e-limites]].
- Baixar vídeo de terceiro para usar a coreografia pode violar direito autoral e termos da plataforma.
- Contas Gmail em quantidade para burlar limite e serviços de "rateio" de IA violam termos; não usar em conta corporativa.
- Preços e créditos: "como dito na gravação".
