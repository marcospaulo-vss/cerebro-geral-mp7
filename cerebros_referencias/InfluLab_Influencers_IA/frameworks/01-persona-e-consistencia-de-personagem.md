---
tipo: nota
curso: influlab-laboratorio-de-influencers-ia
tema: persona e consistência de personagem
atualizado: 2026-10-19
---

# Persona e consistência de personagem

Como criar uma personagem (ou porta-voz) de IA e manter o mesmo rosto, o mesmo cenário e a mesma identidade em todas as imagens e vídeos. Tudo que é ferramenta ou crédito vale "como dito na gravação": os nomes e os limites mudam. Os parâmetros de vídeo ficam em [[cerebros_referencias/InfluLab_Influencers_IA/frameworks/02-video-vertical-no-flow-e-veo]]; os prompts de texto em [[cerebros_referencias/InfluLab_Influencers_IA/frameworks/03-prompts-mestre-e-agentes-gpt]]; os limites em [[cerebros_referencias/InfluLab_Influencers_IA/frameworks/06-riscos-e-limites]].

## Princípio

O realismo do vídeo depende do realismo da imagem de partida. Imagem com rosto bem próximo da câmera, pele com textura e cenário limpo gera vídeo mais crível e com menos bug. Gastar tempo na imagem base é o que mais rende (aulas 10, 11, 67 e material de apoio sobre clone).

## 1. Imagem base realista (criar a persona)

Passo a passo (aulas 22, 35, 67):

1. Escolher uma foto de referência de rosto em pé e de perto (quanto mais perto, mais realista). Não usar pessoa famosa nem pessoa real identificável: o curso admite que o gerador recusa famosos e ensina a "mudar traços" para contornar; este cérebro não segue isso (ver 06).
2. No gerador de imagem (Flow, formato 9:16, 4 imagens por vez), subir a referência.
3. Pedir a alteração dos traços mantendo o ângulo, para que a personagem seja outra pessoa.
4. Escolher a melhor imagem e salvá-la como "imagem mestre" da persona (nome do projeto igual ao nome da persona, para reusar).
5. Gerar um close do rosto com micro detalhes: é o "segredo do realismo" (aula 67).

Modelos quase literais:

```
Mantenha o mesmo ângulo e fisionomia, altere o tom de pele para [..] e o cabelo para [..].
Quero que a influência tenha olhos [..], cabelo [..], imagem ultra-realista e ela deve estar [cenário]. Mesmo ângulo de imagem.
Gere uma nova imagem. Mantenha a mesma influencer e cenário, porém aproxime bem a imagem do rosto dela, mostrando os micro detalhes ultrarrealistas.
```

## 2. Imagem de referência para cenário, look e produto

- Para trocar só o look: "Mantenha o mesmo cenário e a influenciadora. Altere o look para [..]" (aula 10).
- Para combinar duas imagens: adicionar as duas ao comando e citar "imagem 1" e "imagem 2": "Eu quero que a minha influenciadora da imagem 1 esteja com o mesmo look e no mesmo cenário da imagem 2" (aulas 10, 67, 69).
- Para vestir um item ou segurar um objeto: persona (imagem 1) + foto do item (imagem 2): "Eu quero a minha influência usando o look da imagem 2" (aulas 23, 37).
- Para gerar só a peça: "Coloque essa blusa e essa calça em cima da cama no formato flat lay" (aula 10).
- Cenário de luxo ou limpo: "Mantenha a mesma influenciadora e altere a cor da parede e da cama. Quero algo mais real e de luxo."
- Conferir sempre se o item aparece idêntico ao real antes de animar (aulas 23, 37).

## 3. A regra "mesma pessoa, mesmo ângulo"

Frase-âncora de todos os pedidos de variação (aulas 22, 29, 35, 67):

```
Mantenha a mesma influência, mesmo cenário, mesmo ângulo. Altere apenas [o cenário | o look | a pose | a cor da parede].
Mesma influencer, mesmo ângulo, altere apenas o cenário para [..].
```

Usar para gerar a mesma persona em vários cenários e poses (praia, podcast, academia, escritório, rotina do dia). A mesma frase serve para trocar a pessoa e manter cenário e ângulo de uma referência: "Mantenha o mesmo cenário, mesmo ângulo, mesmo produto idêntico, altere apenas a influência" (aula 29).

Para tirar um objeto antes de animar: "Mantenha a mesma influência, mesmo cenário, mesmo ângulo e remova o produto das mãos dela" / "Mantenha a foto 100% idêntica, só remova essa mão" (aulas 29, 38).

## 4. Congelar a identidade em texto

Quando a persona vai aparecer em muitas cenas ou para um cliente, a imagem sozinha não basta. O método (aulas 51, 52):

1. Abrir um chat só para essa persona (ou cliente).
2. Anexar logo, fotos do cenário e a persona. Pedir: "Antes de gerar o prompt, descreva nos mínimos detalhes o cenário, a logo, a fonte da logo, a identidade visual. Busque 100% de semelhança."
3. Pedir a ficha da personagem: fisionomia, cor dos olhos, roupa, tom de voz, humor, penteado, sotaque, postura, microexpressões.
4. Fixar regras de constância: "nunca mudar figurino, acessórios, maquiagem, voz, cenário".
5. Reanalisar 3 a 4 vezes (ver ciclos de refinamento no 03).
6. A partir do prompt aprovado, trocar só a fala em cada cena.

A meta dita é fidelidade de 85 a 90%; a IA não garante logo ou cenário idênticos, então nunca prometer isso a cliente (aulas 50, 52).

## 5. Limpar a imagem antes de animar

Para evitar sumiço de objeto, mão extra ou rosto mudando (aulas 11, 19, 28, 38):

- Ambiente limpo, sem excesso de objetos.
- Remover bolsa, celular ou qualquer coisa que a personagem segure se o item não for essencial. O celular some da mão com frequência.
- Usar imagem nítida: foto turva do produto faz o produto mudar de forma no vídeo.
- Se a mão do produto estiver no frame, remover a mão por edição de imagem antes.

## 6. Clone do próprio rosto

Dois modos, ambos com o rosto de quem autorizou (aulas 30 a 32):

- Clone com movimento (aula 31): foto nítida e próxima do rosto, gerar a imagem em outro ambiente (iterar: "mesma imagem, só mudando o ambiente", "remova as pessoas do fundo"), gravar o vídeo falando e aplicar o movimento na imagem. A voz continua sendo a gravada. Ver motion control no 02.
- "Sabor clone" (aula 32): imagem do rosto vira vídeo falando, direto no gerador, com voz gerada pela IA (não é a voz da pessoa). Clone parecido, não idêntico.

Modelo de pedido de imagem (aula 31):

```
Foto profissional e realista do homem da imagem enviada em um escritório corporativo moderno e elegante, formato 16:9, iluminação cinematográfica, tons quentes e aconchegantes, luz principal suave.
```

O mentor usa clone só para conteúdo de menor relevância e mantém o humano nos pontos de conexão, porque automatizar tudo pode reduzir conversão (aula 30). A aula de clonar voz não existe no curso (material de apoio: "aula em atualização").

## Quando usar

- Porta-voz fixo que aparece em muitos vídeos.
- Mesma persona em cenários diferentes para uma série.
- Apresentador consistente para um cliente.

## Erros comuns

- Rosto muda entre vídeos: o modo de vídeo estava em "Ingredientes"; usar "Frames para vídeo" (ver 02).
- Referência de rosto distante: perde realismo.
- Pedir muita coisa de uma vez: fazer uma alteração por comando.
- Gerar a persona a partir de foto de pessoa real e mudar "um pouco": ainda pode ser identificável.

(Origem: aulas 10, 11, 19, 22, 23, 28 a 32, 35, 37, 38, 50 a 52, 67, 69 e materiais de apoio sobre clone e imagem de rosto.)

## Uso para o Marcos

- Porta-voz de holding como personagem fixa e fictícia, não clone de pessoa real, gerada em escritório, reunião de família e podcast, sempre com aviso de ser IA.
- Se um dia houver avatar do próprio Marcos ou de um especialista do grupo, só com autorização por escrito e decisão consciente; o humano segue nos pontos de conexão (reunião, fechamento).
- Ficha de persona (aparência, voz, sotaque, figurino, cenário, regras de constância) guardada como arquivo reaproveitável, sem dado de cliente.

## Cuidados

- Direito de imagem, voz e deepfake: ver [[cerebros_referencias/InfluLab_Influencers_IA/frameworks/06-riscos-e-limites]].
- Não usar a técnica de esconder traços de famoso para driblar o filtro do gerador.
- Ferramentas e preços mudam: "como dito na gravação".
