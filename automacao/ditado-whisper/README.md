---
tipo: automacao
atualizado: 2026-10-23
---

# Ditado local com Whisper

Segure **⌥+Espaço**, fale e solte: o texto é colado onde o cursor está, em qualquer app. Roda todo no Mac, sem custo e sem nuvem.

## Como funciona

1. O Hammerspoon escuta o atalho (`ditado.lua`).
2. O `ffmpeg` grava o microfone em 16 kHz mono enquanto o atalho está apertado (o `rec` do sox foi trocado: levava ~2,5 s para abrir o microfone e cortava o começo da fala).
3. O `whisper-cli` transcreve com o modelo `~/.local/share/whisper/ggml-large-v3-turbo-q5_0.bin` (o mesmo do transcritor de cursos), em português e com vocabulário dos projetos.
4. O texto é colado com ⌘V e a área de transferência anterior volta em seguida.

Teste em 23/10/2026: frase de 3 s transcrita em cerca de 3 s, com "Infobip" e "ActiveCampaign" corretos.

## Instalação (já feita neste Mac)

- `brew install sox` (só para diagnóstico) e `brew install --cask hammerspoon`
- `~/.hammerspoon/init.lua`: `require("hs.ipc")` (permite o comando `hs` no terminal) e `dofile("./automacao/ditado-whisper/ditado.lua")`
- Permissões em Ajustes do Sistema > Privacidade e Segurança: **Acessibilidade** e **Microfone** para o Hammerspoon.
- Hammerspoon > Preferências: marcar "Launch Hammerspoon at login".

## Ajustes

No topo de `ditado.lua`: atalho, idioma, `VOCABULARIO` (palavras que ele deve acertar) e `ALUCINACOES` (frases que o Whisper inventa no silêncio). Depois de editar: menu do Hammerspoon > Reload Config.

## Problemas

- Nada acontece: falta Acessibilidade ou o Hammerspoon não está aberto.
- "Não entendi nada" sempre: falta permissão de Microfone.
- ⌥+Espaço já usado por outro app: trocar o atalho em `hs.hotkey.bind`.
