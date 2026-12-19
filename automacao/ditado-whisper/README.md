---
tipo: automacao
atualizado: 2026-12-19
---

# Ditado local com Whisper

Uma tecla para ditar, a **⌥ (Option) da esquerda**, no jeito do Wispr Flow. O texto é colado onde o cursor está, em qualquer app. O áudio é transcrito no Mac. Só o comando de voz usa a nuvem, e só se você ativar.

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

Um indicador pequeno no canto inferior direito de cada monitor, por cima de qualquer janela, em todas as mesas e em tela cheia. Mostra só o estado, sem o texto: ponto cinza "Abrindo…"; vermelho com o tempo e o nível do microfone, gravando; laranja "Transcrevendo" ou "Organizando…"; verde "Colado". No comando de voz, o tempo vem com "Editar". Mensagens de erro aparecem no alerta central.

O Hammerspoon fica sem ícone no Dock: é o que permite o indicador aparecer sobre apps em tela cheia. As opções dele continuam no ícone do martelo, na barra do Mac.

O ícone 🎙 na barra do Mac abre um menu curto. A primeira linha diz "Tudo certo" ou o problema do dia; nela ficam os números de hoje e dos últimos 7 dias (tempo até colar, áudio perdido, ditados sem texto, erros). Se algo vai mal, o ícone vira 🎙! até o dia melhorar, sem notificação. Depois vêm: colar o último ditado (⌃⌥V), transcrever de novo, recuperar o cancelado, copiar um recente, histórico, corrigir uma palavra (⌃⌥C) e palavras sugeridas. O resto fica em Ajustes.

## Mudanças de 18/12/2026

- **Gravador:** o `sox` grava o microfone. O `ffmpeg` perdia 10,6% do áudio, em pedacinhos espalhados; no mesmo teste o `sox` perdeu 0%. Se o `sox` falhar, o `ffmpeg` volta sozinho. O log mostra "audio X s em Y s de relogio": os dois números devem bater.
- **Quando falar:** o microfone leva cerca de 0,5 s para abrir. Fale quando aparecer "Fale" e tocar o som curto (`AVISO_SOM`). Depois de soltar, ele grava mais 0,25 s (`CAUDA`).
- **Trechos de 30 s** (antes 15 s), unidos por `emendar.lua`, que tira o ponto falso da emenda.
- **Nomes:** depois do dicionário, `aproximado.lua` corrige variantes novas de SendFlow, Holding Total, ClickUp e outros. Nome novo pede uma linha `ancora(...)` no arquivo.
- **Só com o Claude:** regra que começa com `orca:` no dicionário, e "Cláudio" virando "Claude", só valem no Orca, no Claude e no Terminal.
- **Outro idioma:** `idioma.lua` percebe e refaz o trecho uma vez no Whisper em português (cerca de 5 s, no máximo 12 s).
- **Áudios por 7 dias:** `audios.lua` guarda cada ditado em `~/Library/Application Support/ditado/audios/`, com a data e a hora da linha do histórico, só neste Mac e até 500 MB. Ligar, desligar e apagar tudo: menu 🎙. Ditado cancelado e comando de voz não são guardados.
- **Revisão semanal:** `revisar.py` (sem rede) gera `revisao.md` com as correções prováveis. Para ignorar uma palavra: `~/Documents/ditado-historico/revisao-ignorar.txt`.
- **Depois de mexer em qualquer coisa:** `teste/rodar.sh`, descrito em "Teste antes de colocar no ar".
- **Testado e descartado:** Nemotron em pt-BR (74 a 79 palavras erradas de 144, contra 44 do Parakeet) e filtros de áudio. As gravações do teste foram feitas com o `ffmpeg`, então vale refazer com gravações novas.

## Mudanças de 19/12/2026

- **Motor com votação** (FluidAudio 0.18.7): ouve o mesmo áudio 3 vezes, com começos deslocados, e fica com a maioria palavra a palavra. Custa cerca de 0,1 s a mais em frase curta. Desligar: `ultra 1` no lugar de `ultra`.
- **Números** (`numeros.lua`), **hesitação** (`hesitacao.lua`: "é...", "eu quero que... eu quero que") e **pontuação** (`pontuacao.lua`: maiúscula no começo, "?" em pergunta). Nenhum usa IA.
- **Espaço entre ditados** (`continuar.lua`): o segundo ditado no mesmo campo não gruda no primeiro.
- **Falhas:** se o microfone cai ou trava, a gravação reabre e segue. Se o Hammerspoon recarrega no meio, o ditado é recuperado.
- **Barulho:** som de fundo acima de `BARULHO_RMS` aos 3,5 s de gravação mostra um aviso, no máximo a cada 30 min.
- **Testado e descartado:** reforço de vocabulário CTC (nenhum ganho, 118 MB a mais), segunda opinião automática do Whisper, dica de idioma do Parakeet e processo fixo para abrir o microfone antes (ganho de 0,07 a 0,09 s só estimado).

## Privacidade

- **Log técnico:** guarda só hora, app e número de letras, sem o texto. Fica com até 512 KB.
- **Campo de senha:** o ditado é colado e aparece "Sem registro": nada no histórico, no log nem nos áudios. Vale se o app avisar o macOS que o campo é de senha; senha pedida dentro do terminal não é reconhecida.
- **Não registrar os próximos 15 min:** menu 🎙, para ditar algo sensível em campo comum.
- **Gravação temporária:** sai do `$TMPDIR` em até 24 h. O histórico nunca é apagado (cerca de 4 MB por ano).
- **Corrigir uma palavra** grava em `~/Documents/ditado-historico/dicionario-pessoal.txt`, fora do repositório, porque a correção pode ter nome de lead. Abrir: menu 🎙 > Ajustes > Editar as minhas correções.
- **Antes do commit nesta pasta:** `python3 conferir_repo.py` acusa telefone, e-mail, CPF, chave, áudio e frase igual à do histórico, sem mostrar o conteúdo.

## Dicionário e atalhos de voz

- `dicionario.txt`: termos que ele deve reconhecer e trocas fixas (`ZebHawk => webhook`).
- `atalhos.txt`: frase falada que vira um texto pronto (`atalho assinatura => Abraço,\nMarcos Paulo`).
- **Comandos falados** (`comandos.lua`, na hora e sem IA). "Hum" e "ahn" saem sozinhos.
  - "nova linha" e "novo parágrafo" quebram o texto. Dentro de uma frase ("crie uma nova linha na planilha") ficam escritos.
  - "Número 1, faça X. Número 2, mande Y." vira lista. Vale também "item", "tópico" e "passo", de dois itens em diante, começando do 1.
  - "abre aspas ... fecha aspas" vira texto entre aspas, só com o par completo.
  - "Enviar" e "apaga isso" não são comandos: você fala os dois como ordem para o Claude. Para descartar um ditado, Esc.
  - Teste: `python3 teste_comandos.py`.
- Depois de editar: menu 🎙 > Recarregar. Vale também para `estilos.txt`.

## Nada se perde e dicionário que aprende

- **Cancelou sem querer:** menu 🎙 > Recuperar o ditado cancelado, por até 10 minutos. Vale para gravação de pelo menos 1 s. O áudio fica só no Mac.
- **Colou no lugar errado ou em lugar nenhum:** ⌃⌥V cola de novo, e o menu lista os últimos ditados. O ditado não tenta adivinhar se há campo de texto, porque o Orca não informa isso ao sistema.
- **O que estava copiado:** volta depois de colar, inclusive imagem.
- **Contexto da tela:** o título da janela e o texto selecionado viram pista para o Whisper acertar nomes. Fica no motor local, e só o Whisper vê.
- **Palavra errada:** selecione e aperte ⌃⌥C, escreva como deve ficar e dê Enter. Sem nada selecionado, aparece a lista de palavras do último ditado. Fora do Orca e do terminal, o texto selecionado já sai corrigido; no Orca, ⌃⌥V cola o último ditado corrigido. `corrigir.py` confere antes de gravar: recusa troca que estraga termo certo e, se a palavra também existe em português, mostra onde ela apareceu e pergunta. Desfazer: menu 🎙.
- **Revisão semanal:** menu 🎙 > Palavras sugeridas. Cada uma tem "Trocar sempre" ou "não sugerir mais". Sem notificação. A lista é aproximada: não pega palavra real no lugar errado ("arco" no lugar de "Orca").

Sussurro: não há ajuste de volume, porque o Whisper transcreveu igual o mesmo áudio até com 1% do volume (teste simulado de 05/11/2026). Falta confirmar com voz sussurrada, nas frases 9 e 10 do teste abaixo.

## Teste antes de colocar no ar

`teste/rodar.sh` confere o dicionário, os módulos e 44 situações do ditado simulado (tecla, gravação, motor que falha, colagem, histórico, áudios). Leva cerca de 3 s e termina em "Tudo certo." ou "FALHOU". Não usa microfone, não cola nada e não mexe no ditado aberto.

- `--precisao`: transcreve também as 10 gravações num segundo motor e falha se houver mais palavras erradas que o teto (37 de 144 em 19/12/2026, `TETO` em `teste/rodar.py`). Precisa de cerca de 600 MB de memória livre por alguns segundos.
- `--pasta CAMINHO`: testa uma cópia. `--detalhe`: lista todos os casos.
- Módulo novo: um caso em `teste/modulos.lua`. Função nova do Hammerspoon: o teste pede para acrescentá-la em `teste/simulador.lua`.

## Teste de qualidade

As frases ficam em `teste/frases.txt`; as gravações, em `~/Documents/ditado-testes/`, fora do repositório.

1. Menu 🎙 > Gravar as frases do teste de qualidade: mostra uma frase por vez e grava as 10. Fale só quando aparecer "🔴 Fale agora": o aviso espera o microfone abrir.
2. Dite as mesmas frases no Wispr Flow, uma por linha, e salve em `~/Documents/ditado-testes/wispr.txt`. É outra fala, então a comparação com o Wispr Flow é aproximada.
3. `python3 teste/comparar.py` mostra as palavras erradas e o tempo. Rode depois de cada mudança no motor ou no dicionário.

## Organização do texto (desligada desde 10/11/2026, por deixar o ditado lento)

O ditado passa por `organizar.py` antes de colar. Áudio e texto não saem do Mac; o único endereço usado é o `llama-server` em `127.0.0.1`.

- **Listas, na hora e sem IA:** "número 1, faça um bolo, número 2, sirva o bolo" vira uma linha por item. Também vale "item", "tópico", "passo", "ponto", "1." e "primeiro, ... segundo, ...". Precisa de pelo menos dois itens em sequência. Lista não passa pelo modelo, que trocava palavras dos itens.
- **Vícios, sem IA:** tira "né", "entendeu" e "tipo assim" quando estão soltos entre vírgulas ou no fim da frase, e palavra repetida ("a gente a gente"). "Já já" e "não, não" ficam.
- **Limpeza com modelo local:** o Gemma 4 E2B (`~/.local/share/llama/gemma-4-E2B-it-Q4_0.gguf`, 2,8 GB) acerta pontuação, tira hesitações e aplica o tom do app (`estilos.txt`). Desligar: menu 🎙 > Organizar com IA local. Listas e vícios continuam.
- **Memória:** o modelo sobe quando você começa a ditar e sai depois de 30 min sem uso. Até carregar (14 a 28 s medidos com o Mac ocupado), o ditado cola só com as regras.
- **Trava:** a resposta do modelo é descartada se inventar palavras, cortar demais, mudar número ou link, ou responder em vez de revisar. Nesses casos, ou se passar do limite de 8 a 25 s, cola o texto das regras. O motivo fica no menu 🎙 e no log técnico.
- **Para desfazer:** menu 🎙 > Colar o último sem organizar. O histórico guarda as duas versões.

Medido em 06/11/2026 neste M1 de 8 GB, com a transcrição da Bíblia ocupando o chip: de 2 a 13 s por ditado com o modelo. Sem essa carga ainda não foi medido. Comparados com as mesmas falas: Qwen3 1.7B (deixou vícios e mudou o sentido de uma correção) e Gemma 3 4B (mais lento, cortou "da noite").

Limites: correção falada nem sempre sai ("às oito, ou melhor, às nove" saiu; "otimizar não, melhorar" não). O modelo pode fazer pequenas trocas que a trava não pega ("8 giga" virou "8 GB"). Testes: `python3 teste/test_organizar.py` (regras e trava) e `python3 teste/avaliar_organizar.py` (modelo, com o servidor ligado).

## Comando de voz

Edita o texto selecionado e é a única função que usa a nuvem: vai para o Claude Haiku 5.5 (`claude-haiku-5-5`), com a chave em `~/.config/anthropic/api_key`. Sem chave, não funciona; o ditado segue normal. Para ativar: copie a chave e clique em menu 🎙 > Ativar o comando de voz na nuvem. O texto selecionado e o pedido saem do Mac. Se falhar, o texto fica como estava.

## Como funciona

1. O Hammerspoon escuta a tecla (`ditado.lua`) e decide o gesto: segurar mais de 0,3 s, ou dois toques em até 0,35 s.
2. O `sox` grava o microfone em 16 kHz mono num arquivo PCM, que pode ser lido enquanto grava.
3. O motor padrão é o Parakeet Ultra (`parakeet-server/`), que fica na memória e roda no chip neural do Mac. Se ele não estiver pronto ou não responder em 8 s, o trecho cai no `whisper-cli`. Com o Motor: Whisper no menu 🎙, o `whisper-server` deixa o modelo `~/.local/share/whisper/ggml-large-v3-turbo-q5_0.bin` na memória e sai dela depois de 30 min sem ditar. A skill de transcrição de cursos usa o `whisper-cli` com esse mesmo arquivo: não apague o modelo.
4. A cada 30 s de fala o trecho é fechado numa pausa e transcrito. Ao soltar a tecla, só falta o último trecho, por isso ditado longo não demora mais que ditado curto.
5. O texto é ajustado, passa por `organizar.py`, é colado com ⌘V e a área de transferência anterior volta em seguida.
6. Cada ditado entra no histórico, um arquivo por dia em `~/Documents/ditado-historico/AAAA-MM-DD.md` (hora, app e texto). Fica fora do repositório porque os ditados têm nomes e conversas de lead. O log técnico (`$TMPDIR/ditado-whisper.log`) mostra o tempo de cada pedido e some quando o Mac reinicia.

Medido neste M1 em 05/11/2026 com o Parakeet Ultra na memória: 0,2 a 0,3 s por pedido, de 4 a 15 s de fala; cerca de 625 MB de memória, quase toda no chip neural (610 MB). Nas 10 frases gravadas por Marcos Paulo, antes das correções do dicionário: Whisper 59 de 144 palavras erradas, Parakeet v3 45, Ultra 44. O vocabulário do Parakeet (`--custom-vocab`) não ajudou (46 no v3) e trocou palavras comuns, por isso ficou de fora; o motor também não usa o contexto da tela, só o Whisper usa.

Whisper medido no mesmo M1 com o motor na memória: cada pedido leva de 2,2 a 2,8 s, qualquer que seja o tamanho do trecho (antes, 4,3 s para 12 s de fala e 5 s para 30 s). Reduzir o `audio-ctx` acelerou áudio de 4 s, mas piorou muito o de 15 s (de 2,5 s para 6,4 s), então ficou o padrão.

## Instalação (já feita neste Mac)

- `brew install sox` (grava o microfone) e `brew install --cask hammerspoon`
- `~/.hammerspoon/init.lua`: `require("hs.ipc")` (permite o comando `hs` no terminal) e `dofile("./automacao/ditado-whisper/ditado.lua")`
- Permissões em Ajustes do Sistema > Privacidade e Segurança: **Acessibilidade** e **Microfone** para o Hammerspoon.
- Hammerspoon > Preferências: marcar "Launch Hammerspoon at login".

## Parakeet

Compilar e instalar, depois de mudar `parakeet-server/` (FluidAudio em commit fixo no `Package.swift`):

```
cd parakeet-server && swift build -c release
D=~/.local/share/parakeet; mkdir -p $D/anterior
mv -f $D/parakeet-server $D/anterior/   # nunca gravar por cima do motor em uso: derruba o processo
cp -Rf .build/release/parakeet-server .build/release/FluidAudio_LuxTtsG2pResources.bundle $D/
```

Na primeira execução, ele baixa o modelo (cerca de 600 MB) para `~/Library/Application Support/FluidAudio/` e compila, o que levou cerca de 100 s; depois, sobe em cerca de 1 s. Depois de instalar: menu do Hammerspoon > Reload Config.

## Ajustes

No topo de `ditado.lua`: tecla (`TECLA`), tempos dos gestos, idioma, tamanho do trecho, tempo para tirar o modelo da memória e `ALUCINACOES` (frases que o Whisper inventa no silêncio). Depois de editar: menu do Hammerspoon > Reload Config.

## Problemas

- Nada acontece: falta Acessibilidade ou o Hammerspoon não está aberto.
- "Não ouvi nada" sempre, ou a barra avisa que o microfone não abriu: falta permissão de Microfone.
- Saiu sem a limpeza do modelo: o motivo aparece no menu 🎙.
- A tecla dispara junto com outro app: trocar `TECLA` ou `TECLA_COMANDO` no topo do `ditado.lua`.
- Silêncio pode virar uma palavra inventada ("Obrigado."): o Whisper alucina sem fala; acrescentar a frase em `ALUCINACOES` se repetir.
