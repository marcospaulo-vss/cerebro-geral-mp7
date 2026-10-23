-- Ditado local com Whisper (Hammerspoon)
-- Segure ⌥+Espaço, fale, solte: o texto é colado onde o cursor está.
-- Tudo roda no Mac: ffmpeg grava, whisper-cli (large-v3-turbo, Metal) transcreve.

local M = {}

-- ffmpeg abre o microfone em ~0,5 s; o rec do sox levava ~2,5 s e cortava o começo da fala
local REC = "/opt/homebrew/bin/ffmpeg"
local WHISPER = "/opt/homebrew/bin/whisper-cli"
local MODELO = os.getenv("HOME") .. "/.local/share/whisper/ggml-large-v3-turbo-q5_0.bin"
local AUDIO = (os.getenv("TMPDIR") or "/tmp/") .. "ditado-whisper.wav"
local IDIOMA = "pt"
-- Vocabulário que o Whisper deve reconhecer melhor (nomes de ferramentas e projetos)
local VOCABULARIO = "Claude, Claude Code, Infobip, ActiveCampaign, SendFlow, n8n, MCP, skill, hook, " ..
  "holding, Grupo Participa, Patrimônio Brasil, WhatsApp, template, disparo, mensageria."
-- Frases que o Whisper inventa quando o áudio é silêncio
local ALUCINACOES = { "legendas pela comunidade", "amara.org", "obrigado por assistir" }

local gravacao = nil
local inicio = 0
local aviso = nil

local function avisar(texto)
  if aviso then hs.alert.closeSpecific(aviso) end
  aviso = hs.alert.show(texto, 30)
end

local function fecharAviso()
  if aviso then hs.alert.closeSpecific(aviso) end
  aviso = nil
end

local function limpar(saida)
  local texto = (saida or ""):gsub("%[[^%]]*%]", ""):gsub("%s+", " "):gsub("^%s+", ""):gsub("%s+$", "")
  local minusculo = texto:lower()
  for _, frase in ipairs(ALUCINACOES) do
    if minusculo:find(frase, 1, true) then return "" end
  end
  return texto
end

local function colar(texto)
  local anterior = hs.pasteboard.getContents()
  hs.pasteboard.setContents(texto)
  hs.eventtap.keyStroke({ "cmd" }, "v", 0)
  hs.timer.doAfter(0.8, function()
    if anterior then hs.pasteboard.setContents(anterior) end
  end)
end

local function transcrever()
  avisar("✍️ Transcrevendo…")
  hs.task.new(WHISPER, function(codigo, saida, erro)
    fecharAviso()
    if codigo ~= 0 then
      hs.alert.show("Whisper falhou: " .. (erro or ""):sub(1, 120), 4)
      return
    end
    local texto = limpar(saida)
    if texto == "" then
      hs.alert.show("Não entendi nada", 1.5)
      return
    end
    colar(texto)
  end, { "-m", MODELO, "-l", IDIOMA, "-nt", "-np", "-t", "6",
         "--prompt", VOCABULARIO, "-f", AUDIO }):start()
end

function M.comecar()
  if gravacao then return end
  os.remove(AUDIO)
  inicio = hs.timer.secondsSinceEpoch()
  gravacao = hs.task.new(REC, function()
    gravacao = nil
    if hs.timer.secondsSinceEpoch() - inicio < 0.4 then
      fecharAviso()
      return
    end
    transcrever()
  end, { "-loglevel", "error", "-y", "-f", "avfoundation", "-i", ":default",
         "-ar", "16000", "-ac", "1", AUDIO })
  gravacao:start()
  avisar("🎙️ Gravando… solte para transcrever")
end

function M.parar()
  if gravacao then gravacao:interrupt() end
end

hs.hotkey.bind({ "alt" }, "space", M.comecar, M.parar)
hs.alert.show("Ditado Whisper pronto: segure ⌥+Espaço", 2)

return M
