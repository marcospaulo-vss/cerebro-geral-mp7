-- Ditado local com Whisper (Hammerspoon), no jeito do Wispr Flow, com uma tecla só:
--   segurar      → grava enquanto segura; soltou, transcreve e cola
--   dois toques  → mãos livres: grava até tocar a tecla de novo
--   Esc          → cancela a gravação sem colar nada
-- Tudo roda no Mac: ffmpeg grava, whisper-cli (large-v3-turbo, Metal) transcreve.

-- Fica em global (_G.ditadoWhisper) para o Lua não recolher os eventtaps
local M = {}
_G.ditadoWhisper = M
M.debug = false

-- Tecla do ditado: "optesquerdo" (padrão, escolha do Marcos), "optdireito" ou "fn" (briga com o Wispr Flow)
local TECLA = "optesquerdo"
local CODIGOS = { optesquerdo = 58, optdireito = 61, fn = 63 }
local FLAGS = { optesquerdo = "alt", optdireito = "alt", fn = "fn" }
local SEGURAR_MIN = 0.3      -- segundos: acima disso é "segurar"; abaixo é toque
local JANELA_DUPLO = 0.35    -- segundos entre dois toques para virar mãos livres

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

local LOG = (os.getenv("TMPDIR") or "/tmp/") .. "ditado-whisper.log"
local function log(...)
  local f = io.open(LOG, "a")
  if not f then return end
  local partes = {}
  for _, v in ipairs({ ... }) do table.insert(partes, tostring(v)) end
  f:write(os.date("%H:%M:%S "), table.concat(partes, " "), "\n")
  f:close()
end

-- Histórico de verdade: um arquivo por dia, fora do repositório (os ditados têm dado de lead)
local HISTORICO = os.getenv("HOME") .. "/Documents/ditado-historico/"
local function salvarHistorico(app, texto)
  hs.fs.mkdir(HISTORICO)
  local arquivo = HISTORICO .. os.date("%Y-%m-%d") .. ".md"
  local novo = hs.fs.attributes(arquivo) == nil
  local f = io.open(arquivo, "a")
  if not f then return end
  if novo then f:write("# Ditados de ", os.date("%d/%m/%Y"), "\n\n") end
  f:write("- **", os.date("%H:%M:%S"), "** · ", app, " · ", texto, "\n")
  f:close()
end

local gravacao = nil
local descartar = false
local aviso = nil

-- estado: "parado", "segurando", "aguardando2" (primeiro toque curto), "maoslivres"
local estado = "parado"
local apertouEm = 0
local ignorarSoltar = false
local timerDuplo = nil

local function avisar(texto)
  if aviso then hs.alert.closeSpecific(aviso) end
  aviso = hs.alert.show(texto, 600)
end

local function fecharAviso()
  if aviso then hs.alert.closeSpecific(aviso) end
  aviso = nil
end

local function limpar(saida)
  local texto = (saida or ""):gsub("%[[^%]]*%]", ""):gsub("%s+", " "):gsub("^%s+", ""):gsub("%s+$", "")
  -- só pontuação (ex.: ".") é o Whisper ouvindo silêncio
  if not texto:find("%w") then return "" end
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
  local f = io.open(AUDIO, "rb")
  local tamanho = f and f:seek("end") or 0
  if f then f:close() end
  log("transcrever: audio bytes", tamanho)
  hs.task.new(WHISPER, function(codigo, saida, erro)
    fecharAviso()
    log("whisper codigo", codigo, "saida:", saida, "erro:", (erro or ""):sub(-300))
    if codigo ~= 0 then
      hs.alert.show("Whisper falhou: " .. (erro or ""):sub(1, 120), 4)
      return
    end
    local texto = limpar(saida)
    if texto == "" then
      hs.alert.show("Não entendi nada", 1.5)
      return
    end
    local app = hs.application.frontmostApplication()
    log("colando em", app and app:name() or "?", ":", texto)
    salvarHistorico(app and app:name() or "?", texto)
    colar(texto)
  end, { "-m", MODELO, "-l", IDIOMA, "-nt", "-np", "-t", "6",
         "--prompt", VOCABULARIO, "-f", AUDIO }):start()
end

local function gravar()
  if gravacao then return end
  os.remove(AUDIO)
  descartar = false
  log("gravar: inicio")
  gravacao = hs.task.new(REC, function(codigo, _, erro)
    log("ffmpeg terminou codigo", codigo, "descartar", descartar, "erro:", erro)
    gravacao = nil
    if descartar then
      fecharAviso()
      return
    end
    transcrever()
  end, { "-loglevel", "error", "-y", "-f", "avfoundation", "-i", ":default",
         "-ar", "16000", "-ac", "1", AUDIO })
  gravacao:start()
end

local function parar()
  log("parar")
  if gravacao then gravacao:interrupt() end
end

local function cancelar()
  log("cancelar")
  descartar = true
  if gravacao then gravacao:interrupt() else fecharAviso() end
end

local function zerar()
  if timerDuplo then timerDuplo:stop() end
  timerDuplo = nil
  estado = "parado"
end

local function apertou()
  if estado == "parado" then
    gravar()
    estado = "segurando"
    apertouEm = hs.timer.secondsSinceEpoch()
    avisar("🎙️ Gravando… solte para transcrever")
  elseif estado == "aguardando2" then
    if timerDuplo then timerDuplo:stop() end
    timerDuplo = nil
    estado = "maoslivres"
    ignorarSoltar = true
    avisar("🎙️ Mãos livres: toque de novo para transcrever · Esc cancela")
  elseif estado == "maoslivres" then
    zerar()
    ignorarSoltar = true
    parar()
  end
end

local function soltou()
  if ignorarSoltar then
    ignorarSoltar = false
    return
  end
  if estado ~= "segurando" then return end
  if hs.timer.secondsSinceEpoch() - apertouEm >= SEGURAR_MIN then
    zerar()
    parar()
  else
    -- toque curto: espera o segundo toque; se não vier, descarta
    estado = "aguardando2"
    timerDuplo = hs.timer.doAfter(JANELA_DUPLO, function()
      zerar()
      cancelar()
    end)
  end
end

-- Escuta só a tecla escolhida (modificadora): apertar e soltar chegam como flagsChanged
M.teclaTap = hs.eventtap.new({ hs.eventtap.event.types.flagsChanged }, function(evento)
  if M.debug then print("ditado tecla", evento:getKeyCode(), hs.inspect(evento:getFlags()), estado) end
  if evento:getKeyCode() ~= CODIGOS[TECLA] then return false end
  if evento:getFlags()[FLAGS[TECLA]] then apertou() else soltou() end
  return false
end)

-- Qualquer outra tecla durante "segurar" ou o primeiro toque cancela (era atalho, não ditado);
-- Esc cancela também no mãos livres
M.outrasTap = hs.eventtap.new({ hs.eventtap.event.types.keyDown }, function(evento)
  if estado == "parado" then return false end
  local esc = evento:getKeyCode() == hs.keycodes.map.escape
  if estado == "maoslivres" and not esc then return false end
  zerar()
  ignorarSoltar = false
  cancelar()
  if esc then hs.alert.show("Ditado cancelado", 1) return true end
  return false
end)

M.teclaTap:start()
M.outrasTap:start()

-- O macOS desliga eventtaps que demoram; religa se acontecer
M.vigia = hs.timer.doEvery(5, function()
  if not M.teclaTap:isEnabled() then M.teclaTap:start() end
  if not M.outrasTap:isEnabled() then M.outrasTap:start() end
end)

hs.alert.show("Ditado Whisper pronto: segure ⌥ esquerdo, ou dois toques para mãos livres", 3)

return M
