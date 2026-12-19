-- Áudios dos ditados por 7 dias, só neste Mac, para comparar o que foi dito com o que saiu escrito.
-- Cada arquivo tem a data e a hora da linha do histórico: 2026-12-18_21-37-05.flac é a linha
-- "**21:37:05**" de ditado-historico/2026-12-18.md.
-- Uso: reservar() quando a gravação acaba, guardar() depois de colar, descartar() se não houve texto.

local A = {}

local DIAS = 7
local TETO = 500 * 1024 * 1024 -- bytes: acima disso saem os mais antigos, mesmo com menos de 7 dias
local ESPERA = 2               -- segundos depois de colar para começar a comprimir
local RAIZ = os.getenv("HOME") .. "/Library/Application Support/ditado/"
local CHAVE = "ditado.audios"
local NOME = "^(%d%d%d%d)%-(%d%d)%-(%d%d)_(%d%d)%-(%d%d)%-(%d%d)[%-%d]*%.(%a+)$"

local ffmpeg, log = "/opt/homebrew/bin/ffmpeg", function() end
local fila, tarefa, atual = {}, nil, nil
local reservas = 0

local function existe(arq) return hs.fs.attributes(arq, "mode") ~= nil end

local function nomes()
  local lista = {}
  if not existe(A.pasta) then return lista end
  for nome in hs.fs.dir(A.pasta) do
    if nome ~= "." and nome ~= ".." then table.insert(lista, nome) end
  end
  table.sort(lista) -- a data no nome deixa do mais antigo para o mais novo
  return lista
end

function A.ligado() return hs.settings.get(CHAVE) ~= false end

function A.resumo()
  local n, bytes = 0, 0
  for _, nome in ipairs(nomes()) do
    if nome:match(NOME) then
      n = n + 1
      bytes = bytes + (hs.fs.attributes(A.pasta .. nome, "size") or 0)
    end
  end
  return n, bytes
end

-- Só apaga arquivo com o nome que este módulo cria; o que for posto à mão na pasta fica
function A.limpar()
  local limite, guardados, total = os.time() - DIAS * 86400, {}, 0
  for _, nome in ipairs(nomes()) do
    local a, m, d, h, mi, s = nome:match(NOME)
    if a then
      local arq = A.pasta .. nome
      if os.time({ year = a, month = m, day = d, hour = h, min = mi, sec = s }) < limite then
        os.remove(arq)
      else
        local bytes = hs.fs.attributes(arq, "size") or 0
        total = total + bytes
        table.insert(guardados, { arq = arq, bytes = bytes })
      end
    end
  end
  for _, g in ipairs(guardados) do
    if total <= TETO then break end
    if g.arq ~= atual then
      os.remove(g.arq)
      total = total - g.bytes
    end
  end
end

-- Um por vez e em segundo plano. O .pcm só sai depois que o .flac ficou pronto
local function proximo()
  if tarefa or #fila == 0 then return end
  local pcm = table.remove(fila, 1)
  if not existe(pcm) then return proximo() end
  local flac = pcm:gsub("%.pcm$", ".flac")
  local parcial = flac .. ".parcial"
  atual = pcm
  tarefa = hs.task.new("/usr/sbin/taskpolicy", function(codigo, _, erro)
    tarefa, atual = nil, nil
    if codigo == 0 and existe(pcm) and os.rename(parcial, flac) then
      os.remove(pcm)
    else
      os.remove(parcial)
      if codigo ~= 0 then log("audio nao comprimiu, fica em pcm:", codigo, (erro or ""):sub(-200)) end
    end
    A.limpar()
    proximo()
  end, { "-b", ffmpeg, "-nostdin", "-loglevel", "error", "-y", "-f", "s16le", "-ar", "16000", "-ac", "1", "-i", pcm,
    "-c:a", "flac", "-f", "flac", parcial })
  if not tarefa or not tarefa:start() then
    tarefa, atual = nil, nil
    log("audio: o ffmpeg nao abriu")
  end
end

-- Segundo nome para a mesma gravação (hard link): é na hora, não ocupa espaço e o áudio
-- continua existindo quando o ditado seguinte apaga o ditado-N.pcm. Devolve nil se não guardar
function A.reservar(arq)
  if not A.ligado() or not arq then return nil end
  reservas = reservas + 1
  local reserva = A.pasta .. ".reserva-" .. reservas .. ".pcm"
  os.remove(reserva)
  local ok, erro = hs.fs.link(arq, reserva)
  if not ok then log("audio nao reservado:", erro); return nil end
  return reserva
end

function A.descartar(reserva)
  if reserva then os.remove(reserva) end
end

-- quando: o mesmo os.time() gravado na linha do histórico
function A.guardar(reserva, quando)
  if not reserva then return end
  if not A.ligado() then return A.descartar(reserva) end
  local base = A.pasta .. os.date("%Y-%m-%d_%H-%M-%S", quando)
  local destino, n = base, 1
  while existe(destino .. ".pcm") or existe(destino .. ".flac") do
    n = n + 1
    destino = base .. "-" .. n
  end
  local ok, erro = os.rename(reserva, destino .. ".pcm")
  if not ok then log("audio nao guardado:", erro); return end
  table.insert(fila, destino .. ".pcm")
  if A.timer then A.timer:stop() end
  A.timer = hs.timer.doAfter(ESPERA, proximo)
end

function A.apagarTudo()
  fila = {}
  if tarefa then tarefa:terminate() end -- o callback apaga o parcial
  for _, nome in ipairs(nomes()) do
    if nome:match(NOME) or nome:match("^%.reserva%-%d+%.pcm$") or nome:match("%.flac%.parcial$") then
      os.remove(A.pasta .. nome)
    end
  end
end

function A.itensMenu()
  local n, bytes = A.resumo()
  return {
    { title = "Guardar os áudios por " .. DIAS .. " dias, só neste Mac", checked = A.ligado(), fn = function()
      hs.settings.set(CHAVE, not A.ligado())
      hs.alert.show(A.ligado() and "Os próximos áudios ficam guardados por " .. DIAS .. " dias"
        or "Áudios novos não ficam mais guardados. Os antigos saem em até " .. DIAS .. " dias", 2.5)
    end },
    { title = string.format("Abrir a pasta dos áudios (%d, %.0f MB)", n, bytes / 1048576), disabled = n == 0,
      fn = function() hs.execute('open "' .. A.pasta .. '"') end },
    { title = "Apagar todos os áudios agora", disabled = n == 0, fn = function()
      hs.focus()
      if hs.dialog.blockAlert("Apagar os áudios guardados?", "Não dá para desfazer. O histórico em texto continua.", "Apagar", "Cancelar") ~= "Apagar" then return end
      A.apagarTudo()
      hs.alert.show("Áudios apagados", 1.5)
    end },
  }
end

function A.iniciar(opcoes)
  ffmpeg, log = opcoes.ffmpeg or ffmpeg, opcoes.log or log
  local raiz = opcoes.raiz or RAIZ
  A.pasta = raiz .. "audios/"
  hs.fs.mkdir(raiz)
  hs.fs.mkdir(A.pasta)
  os.execute("/bin/chmod 700 '" .. raiz .. "' '" .. A.pasta .. "'")
  A.tarefaTM = hs.task.new("/usr/bin/tmutil", function(codigo, _, erro)
    if codigo ~= 0 then log("audios: Time Machine nao excluiu a pasta:", (erro or ""):sub(-200)) end
  end, { "addexclusion", A.pasta })
  if A.tarefaTM then A.tarefaTM:start() end
  -- sobras de um Hammerspoon fechado no meio: reserva sem linha no histórico sai; .pcm com data é comprimido
  for _, nome in ipairs(nomes()) do
    if nome:match("^%.reserva%-%d+%.pcm$") or nome:match("%.flac%.parcial$") then
      os.remove(A.pasta .. nome)
    elseif nome:match(NOME) and nome:match("%.pcm$") then
      table.insert(fila, A.pasta .. nome)
    end
  end
  A.limpar()
  A.timer = hs.timer.doAfter(20, proximo)
  A.relogio = hs.timer.doEvery(3600, A.limpar)
end

return A
