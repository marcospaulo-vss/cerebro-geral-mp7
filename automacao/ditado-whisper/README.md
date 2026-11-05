---
tipo: automacao
atualizado: 2026-11-05
---

# Ditado local com Whisper

Uma tecla para ditar, a **⌥ (Option) da esquerda**, no jeito do Wispr Flow. O texto é colado onde o cursor está, em qualquer app. O áudio é transcrito no Mac. O texto só sai dele se a IA estiver ativada (veja abaixo).

| Gesto | O que faz |
|---|---|
| Segurar a tecla | Grava enquanto segura; soltou, transcreve e cola |
| Dois toques rápidos | Mãos livres: grava até você tocar a tecla de novo |
| Um toque só | Nada (descarta) |
| Esc | Cancela a gravação sem colar |
| Outra tecla junto | Cancela (era atalho, não ditado) |
| Selecionar um texto e segurar a **⌥ direita** | Comando de voz: diga o que mudar ("deixa mais curto"); o resultado substitui a seleção |

A tecla é a ⌥ esquerda (escolha do Marcos; o Wispr Flow usa a Fn). Atalhos com ⌥ continuam funcionando: apertar outra tecla junto cancela o ditado. Para trocar, mude `TECLA` no topo do `ditado.lua` (`"optdireito"` ou `"fn"`).

## O que aparece na tela

Um indicador pequeno no canto inferior direito de cada monitor, por cima de qualquer janela, em todas as mesas e em tela cheia. Mostra só o estado, sem o texto: ponto cinza "Abrindo…"; vermelho com o tempo e o nível do microfone, gravando; laranja "Transcrevendo" ou "Limpando…"; verde "Colado". No comando de voz, o tempo vem com "Editar". Mensagens de erro aparecem no alerta central.

O Hammerspoon fica sem ícone no Dock: é o que permite o indicador aparecer sobre apps em tela cheia. As opções dele continuam no ícone do martelo, na barra do Mac.

O ícone 🎙 na barra do Mac mostra o estado do motor e tem: colar o último ditado (também em ⌃⌥V), transcrever de novo o último áudio, copiar um ditado recente, abrir o histórico, editar dicionário e atalhos.

## Dicionário e atalhos de voz

- `dicionario.txt`: termos que ele deve reconhecer e trocas fixas (`ZebHawk => webhook`).
- `atalhos.txt`: frase falada que vira um texto pronto (`atalho assinatura => Abraço,\nMarcos Paulo`).
- Dizer "nova linha" ou "novo parágrafo" quebra o texto. "Hum" e "ahn" saem sozinhos.
- Depois de editar: menu 🎙 > Recarregar. Vale também para `estilos.txt`.

## Nada se perde e dicionário que aprende

- **Cancelou sem querer:** menu 🎙 > Recuperar o ditado cancelado, por até 10 minutos. Vale para gravação de pelo menos 1 s. O áudio fica só no Mac.
- **Colou no lugar errado ou em lugar nenhum:** ⌃⌥V cola de novo, e o menu lista os últimos ditados. O ditado não tenta adivinhar se há campo de texto, porque o Orca não informa isso ao sistema.
- **O que estava copiado:** volta depois de colar, inclusive imagem.
- **Contexto da tela:** o título da janela e o texto selecionado viram pista para o Whisper acertar nomes. Fica no motor local, e só o Whisper vê.
- **Erro repetido:** menu 🎙 > Adicionar correção (`MEC => Mac`).
- **Revisão semanal:** o ditado avisa quando há palavras que o corretor pt-BR não conhece. A lista fica em `~/Documents/ditado-historico/revisao.md`. Ela é aproximada: traz termos em inglês e não pega palavra real no lugar errado ("arco" no lugar de "Orca").

Sussurro: não há ajuste de volume, porque o Whisper transcreveu igual o mesmo áudio até com 1% do volume (teste simulado de 05/11/2026). Falta confirmar com voz sussurrada, nas frases 9 e 10 do teste abaixo.

## Teste de qualidade

As frases ficam em `teste/frases.txt`; as gravações, em `~/Documents/ditado-testes/`, fora do repositório.

1. Menu 🎙 > Gravar as frases do teste de qualidade: mostra uma frase por vez e grava as 10. Fale só quando aparecer "🔴 Fale agora": o aviso espera o microfone abrir.
2. Dite as mesmas frases no Wispr Flow, uma por linha, e salve em `~/Documents/ditado-testes/wispr.txt`. É outra fala, então a comparação com o Wispr Flow é aproximada.
3. `python3 teste/comparar.py` mostra as palavras erradas e o tempo. Rode depois de cada mudança no motor ou no dicionário.

## Limpeza com IA e comando de voz

Usam o Claude Haiku 5.5 (`claude-haiku-5-5`). A chave da API fica em `~/.config/anthropic/api_key`, fora do repositório.

**Para ativar:** copie a chave da API e clique em menu 🎙 > Ativar a IA. O ditado salva a chave, limpa a área de transferência e testa.

- **Limpeza:** tira a parte que você corrigiu ("otimizar não, melhorar" vira "melhorar"), hesitações e frases recomeçadas. Ditados com menos de 4 palavras não passam pela IA.
- **Tom por app:** `estilos.txt` define como o texto sai no WhatsApp, Slack, e-mail e nos apps de código.
- **Comando de voz:** edita o texto selecionado. Se falhar, o texto fica como estava.
- **Se a IA falhar ou demorar:** cola o texto do Whisper e avisa na barra. A limpeza espera de 5 a 30 s, conforme o tamanho do texto.
- **Se a resposta fugir do tamanho do ditado:** ela é descartada, porque a IA pode ter respondido em vez de revisar.
- **Para desfazer:** menu 🎙 > Colar o último sem a edição da IA. O histórico guarda as duas versões.
- **Privacidade:** com a IA ligada, o texto ditado vai para a API da Anthropic, inclusive nomes e conversas de lead. Para ficar 100% local, desmarque Limpeza com IA no menu. O comando de voz sempre usa a API, porque não existe sem IA.
- **Custo:** o menu mostra os pedidos e o gasto estimado do dia, a US$ 0,10 por milhão de tokens de entrada e US$ 0,50 de saída (preço de 06/10/2026).

## Como funciona

1. O Hammerspoon escuta a tecla (`ditado.lua`) e decide o gesto: segurar mais de 0,3 s, ou dois toques em até 0,35 s.
2. O `ffmpeg` grava o microfone em 16 kHz mono num arquivo PCM, que pode ser lido enquanto grava.
3. O motor padrão é o Parakeet Ultra (`parakeet-server/`), que fica na memória e roda no chip neural do Mac. Se ele não estiver pronto ou não responder em 8 s, o trecho cai no `whisper-cli`. Com o Motor: Whisper no menu 🎙, o `whisper-server` deixa o modelo `~/.local/share/whisper/ggml-large-v3-turbo-q5_0.bin` na memória e sai dela depois de 30 min sem ditar. A skill de transcrição de cursos usa o `whisper-cli` com esse mesmo arquivo: não apague o modelo.
4. A cada 15 s de fala o trecho é fechado numa pausa e transcrito. Ao soltar a tecla, só falta o último trecho, por isso ditado longo não demora mais que ditado curto.
5. O texto é ajustado, passa pela limpeza com IA se ela estiver ligada, é colado com ⌘V e a área de transferência anterior volta em seguida.
6. Cada ditado entra no histórico, um arquivo por dia em `~/Documents/ditado-historico/AAAA-MM-DD.md` (hora, app e texto). Fica fora do repositório porque os ditados têm nomes e conversas de lead. O log técnico (`$TMPDIR/ditado-whisper.log`) mostra o tempo de cada pedido e some quando o Mac reinicia.

Medido neste M1 em 05/11/2026 com o Parakeet Ultra na memória: 0,2 a 0,3 s por pedido, de 4 a 15 s de fala; cerca de 625 MB de memória, quase toda no chip neural (610 MB). Nas 10 frases gravadas por Marcos Paulo, antes das correções do dicionário: Whisper 59 de 144 palavras erradas, Parakeet v3 45, Ultra 44. O vocabulário do Parakeet (`--custom-vocab`) não ajudou (46 no v3) e trocou palavras comuns, por isso ficou de fora; o motor também não usa o contexto da tela, só o Whisper usa.

Whisper medido no mesmo M1 com o motor na memória: cada pedido leva de 2,2 a 2,8 s, qualquer que seja o tamanho do trecho (antes, 4,3 s para 12 s de fala e 5 s para 30 s). Reduzir o `audio-ctx` acelerou áudio de 4 s, mas piorou muito o de 15 s (de 2,5 s para 6,4 s), então ficou o padrão.

## Instalação (já feita neste Mac)

- `brew install sox` (só para diagnóstico) e `brew install --cask hammerspoon`
- `~/.hammerspoon/init.lua`: `require("hs.ipc")` (permite o comando `hs` no terminal) e `dofile("./automacao/ditado-whisper/ditado.lua")`
- Permissões em Ajustes do Sistema > Privacidade e Segurança: **Acessibilidade** e **Microfone** para o Hammerspoon.
- Hammerspoon > Preferências: marcar "Launch Hammerspoon at login".

## Parakeet

Compilar e instalar, depois de mudar `parakeet-server/` (FluidAudio em commit fixo no `Package.swift`):

```
cd parakeet-server && swift build -c release
mkdir -p ~/.local/share/parakeet
cp -Rf .build/release/parakeet-server .build/release/FluidAudio_LuxTtsG2pResources.bundle ~/.local/share/parakeet/
```

Na primeira execução, ele baixa o modelo (cerca de 600 MB) para `~/Library/Application Support/FluidAudio/` e compila, o que levou cerca de 100 s; depois, sobe em cerca de 1 s. Depois de instalar: menu do Hammerspoon > Reload Config.

## Ajustes

No topo de `ditado.lua`: tecla (`TECLA`), tempos dos gestos, idioma, tamanho do trecho, tempo para tirar o modelo da memória e `ALUCINACOES` (frases que o Whisper inventa no silêncio). Depois de editar: menu do Hammerspoon > Reload Config.

## Problemas

- Nada acontece: falta Acessibilidade ou o Hammerspoon não está aberto.
- "Não ouvi nada" sempre, ou a barra avisa que o microfone não abriu: falta permissão de Microfone.
- A barra avisa "Colado sem IA": o motivo aparece nela e no menu 🎙. Chave recusada: copie outra e use Trocar a chave da IA.
- A tecla dispara junto com outro app: trocar `TECLA` ou `TECLA_COMANDO` no topo do `ditado.lua`.
- Silêncio pode virar uma palavra inventada ("Obrigado."): o Whisper alucina sem fala; acrescentar a frase em `ALUCINACOES` se repetir.
