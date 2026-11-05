---
tipo: automacao
atualizado: 2026-11-05
---

# Ditado local com Whisper

Uma tecla só, a **⌥ (Option) da esquerda**, no jeito do Wispr Flow. O texto é colado onde o cursor está, em qualquer app. Roda todo no Mac, sem custo e sem nuvem.

| Gesto | O que faz |
|---|---|
| Segurar a tecla | Grava enquanto segura; soltou, transcreve e cola |
| Dois toques rápidos | Mãos livres: grava até você tocar a tecla de novo |
| Um toque só | Nada (descarta) |
| Esc | Cancela a gravação sem colar |
| Outra tecla junto | Cancela (era atalho, não ditado) |

A tecla é a ⌥ esquerda (escolha do Marcos; o Wispr Flow usa a Fn). Atalhos com ⌥ continuam funcionando: apertar outra tecla junto cancela o ditado. Para trocar, mude `TECLA` no topo do `ditado.lua` (`"optdireito"` ou `"fn"`).

## O que aparece na tela

Uma barra embaixo, no centro da tela, com o tempo, o nível do microfone e o texto ao vivo, atualizado a cada 3 s, mais ou menos. O ponto cinza é "abrindo o microfone"; vermelho é "pode falar"; laranja é "finalizando"; verde é "colado". O texto ao vivo é só prévia: o colado é o resultado final.

O ícone 🎙 na barra do Mac mostra o estado do motor e tem: colar o último ditado (também em ⌃⌥V), transcrever de novo o último áudio, copiar um ditado recente, abrir o histórico, editar dicionário e atalhos.

## Dicionário e atalhos de voz

- `dicionario.txt`: termos que ele deve reconhecer e trocas fixas (`ZebHawk => webhook`).
- `atalhos.txt`: frase falada que vira um texto pronto (`atalho assinatura => Abraço,\nMarcos Paulo`).
- Dizer "nova linha" ou "novo parágrafo" quebra o texto. "Hum" e "ahn" saem sozinhos.
- Depois de editar: menu 🎙 > Recarregar.

## Como funciona

1. O Hammerspoon escuta a tecla (`ditado.lua`) e decide o gesto: segurar mais de 0,3 s, ou dois toques em até 0,35 s.
2. O `ffmpeg` grava o microfone em 16 kHz mono num arquivo PCM, que pode ser lido enquanto grava.
3. O `whisper-server` deixa o modelo `~/.local/share/whisper/ggml-large-v3-turbo-q5_0.bin` na memória (cerca de 680 MB) e sai dela depois de 30 min sem ditar. Se ele falhar, o final cai no `whisper-cli`.
4. A cada 15 s de fala o trecho é fechado numa pausa e transcrito. Ao soltar a tecla, só falta o último trecho, por isso ditado longo não demora mais que ditado curto.
5. O texto é ajustado, colado com ⌘V e a área de transferência anterior volta em seguida.
6. Cada ditado entra no histórico, um arquivo por dia em `~/Documents/ditado-historico/AAAA-MM-DD.md` (hora, app e texto). Fica fora do repositório porque os ditados têm nomes e conversas de lead. O log técnico (`$TMPDIR/ditado-whisper.log`) mostra o tempo de cada pedido e some quando o Mac reinicia.

Medido neste M1 em 05/11/2026 com o motor na memória: cada pedido leva de 2,2 a 2,8 s, qualquer que seja o tamanho do trecho (antes, 4,3 s para 12 s de fala e 5 s para 30 s). Reduzir o `audio-ctx` acelerou áudio de 4 s, mas piorou muito o de 15 s (de 2,5 s para 6,4 s), então ficou o padrão.

## Instalação (já feita neste Mac)

- `brew install sox` (só para diagnóstico) e `brew install --cask hammerspoon`
- `~/.hammerspoon/init.lua`: `require("hs.ipc")` (permite o comando `hs` no terminal) e `dofile("./automacao/ditado-whisper/ditado.lua")`
- Permissões em Ajustes do Sistema > Privacidade e Segurança: **Acessibilidade** e **Microfone** para o Hammerspoon.
- Hammerspoon > Preferências: marcar "Launch Hammerspoon at login".

## Ajustes

No topo de `ditado.lua`: tecla (`TECLA`), tempos dos gestos, idioma, tamanho do trecho, tempo para tirar o modelo da memória e `ALUCINACOES` (frases que o Whisper inventa no silêncio). Depois de editar: menu do Hammerspoon > Reload Config.

## Problemas

- Nada acontece: falta Acessibilidade ou o Hammerspoon não está aberto.
- "Não ouvi nada" sempre, ou a barra avisa que o microfone não abriu: falta permissão de Microfone.
- A tecla dispara junto com outro app: trocar `TECLA` no topo do `ditado.lua`.
- Silêncio pode virar uma palavra inventada ("Obrigado."): o Whisper alucina sem fala; acrescentar a frase em `ALUCINACOES` se repetir.
