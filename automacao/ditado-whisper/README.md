---
tipo: automacao
atualizado: 2026-10-26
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

## Como funciona

1. O Hammerspoon escuta a tecla (`ditado.lua`) e decide o gesto: segurar mais de 0,3 s, ou dois toques em até 0,35 s.
2. O `ffmpeg` grava o microfone em 16 kHz mono enquanto o atalho está apertado (o `rec` do sox foi trocado: levava ~2,5 s para abrir o microfone e cortava o começo da fala).
3. O `whisper-cli` transcreve com o modelo `~/.local/share/whisper/ggml-large-v3-turbo-q5_0.bin` (o mesmo do transcritor de cursos), em português e com vocabulário dos projetos.
4. O texto é colado com ⌘V e a área de transferência anterior volta em seguida.
5. Cada ditado entra no histórico, um arquivo por dia em `~/Documents/ditado-historico/AAAA-MM-DD.md` (hora, app e texto). Fica fora do repositório porque os ditados têm nomes e conversas de lead. O log técnico (`$TMPDIR/ditado-whisper.log`) só serve para diagnóstico e some quando o Mac reinicia.

Teste em 23/10/2026: frase de 3 s transcrita em cerca de 3 s, com "Infobip" e "ActiveCampaign" corretos.

## Instalação (já feita neste Mac)

- `brew install sox` (só para diagnóstico) e `brew install --cask hammerspoon`
- `~/.hammerspoon/init.lua`: `require("hs.ipc")` (permite o comando `hs` no terminal) e `dofile("./automacao/ditado-whisper/ditado.lua")`
- Permissões em Ajustes do Sistema > Privacidade e Segurança: **Acessibilidade** e **Microfone** para o Hammerspoon.
- Hammerspoon > Preferências: marcar "Launch Hammerspoon at login".

## Ajustes

No topo de `ditado.lua`: tecla (`TECLA`), tempos dos gestos, idioma, `VOCABULARIO` (palavras que ele deve acertar) e `ALUCINACOES` (frases que o Whisper inventa no silêncio). Depois de editar: menu do Hammerspoon > Reload Config.

## Problemas

- Nada acontece: falta Acessibilidade ou o Hammerspoon não está aberto.
- "Não entendi nada" sempre: falta permissão de Microfone.
- A tecla dispara junto com outro app: trocar `TECLA` no topo do `ditado.lua`.
- Silêncio pode virar uma palavra inventada ("Obrigado."): o Whisper alucina sem fala; acrescentar a frase em `ALUCINACOES` se repetir.
