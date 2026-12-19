-- Carrega o ditado.lua com um hs falso, relógio virtual e disco preso numa pasta temporária (SANDBOX).
-- O ditado só enxerga o que está em `env`: sem isso, um teste poderia matar o motor aberto ou escrever no histórico real.
-- O "áudio" é uma amplitude constante, e o motor falso responde com as amplitudes que ouviu: p901 p902.
local PASTA, HOME, TMP = SANDBOX .. "ditado/", SANDBOX .. "home", SANDBOX .. "tmp/"
local EPOCA = os.time({ year = 2026, month = 1, day = 15, hour = 10 })
local disco = {} -- arquivos criados pelo ditado, para listar a pasta e limpar entre os casos

local function preso(c)
  assert(type(c) == "string" and c:sub(1, #SANDBOX) == SANDBOX and not c:find("..", 1, true), "o ditado tentou mexer fora da pasta de teste: " .. tostring(c))
  return c
end
local function ler(c) local f = io.open(c, "rb"); if not f then return nil end; local d = f:read("a"); f:close(); return d end
local function gravar(c, d) local f = assert(io.open(preso(c), "wb")); f:write(d); f:close(); disco[c] = true end
local function tamanho(c) local f = io.open(c, "rb"); if not f then return nil end; local n = f:seek("end"); f:close(); return n end
local function estrito(nome, t) -- função do hs que o simulador não conhece vira erro claro, não "nil value"
  return setmetatable(t, { __index = function(_, k) error(nome .. "." .. tostring(k) .. " não existe no simulador: acrescente em teste/simulador.lua", 2) end })
end

-- O que o motor falso "ouve": as amplitudes na ordem, sem o silêncio
local function ouvir(d)
  local r, ult = {}, nil
  for i = 1, #d - 1, 3200 do
    local v = string.unpack("<i2", d, i)
    if v ~= ult and v > 1 then r[#r + 1] = "p" .. v end
    ult = v
  end
  return table.concat(r, " ")
end

-- opc: motor(dados, n) e whisper(dados) devolvem texto, nil (não responde) ou "ERRO"; arquivos = { nome = conteúdo } troca um txt;
--      settings, atraso (s até o app ler a área), carga (s do motor), espera, demora, semMicrofone, soxQuebrado, gravadorPreso
local function novo(opc)
  opc = opc or {}
  for c in pairs(disco) do os.remove(c) end
  disco = {}
  local S = { t = 1000, colados = {}, coladoEm = {}, alertas = {}, whisper = 0, pedidos = 0, subidas = 0, mortos = 0, gravadores = {} }
  local timers, taps, gravadores = {}, {}, {}
  local settings = opc.settings or {}
  local motor, whisper = opc.motor or ouvir, opc.whisper

  local function timer(d, f, rep)
    local o = { q = S.t + d, f = f, rep = rep, on = true }
    function o:stop() self.on = false; return self end
    function o:running() return self.on end
    timers[#timers + 1] = o
    return o
  end
  function S.anda(d)
    local fim = S.t + d
    while true do
      local p, i = nil, nil
      for k = #timers, 1, -1 do if not timers[k].on then table.remove(timers, k) end end
      for k, x in ipairs(timers) do if x.q <= fim and (not p or x.q < p.q) then p, i = x, k end end
      if not p then break end
      S.t = math.max(S.t, p.q)
      if p.rep then p.q = p.q + p.rep else table.remove(timers, i); p.on = false end
      p.f()
    end
    S.t = fim
  end

  -- área de transferência
  local area, conta = "ORIGINAL", 1
  local function copiar(v) area = v; conta = conta + 1 end
  S.copiar = copiar
  function S.area() return area end

  local function evento(cod, fl)
    return { getKeyCode = function() return cod end, getFlags = function() return fl end, getCharacters = function() return "" end, getType = function() return 2 end }
  end
  local app = { name = function() return S.app or "Notas" end, bundleID = function() return "teste" end, pid = function() return 1 end,
    focusedWindow = function() return { title = function() return "Janela" end } end }
  local tela = setmetatable({}, { __index = function(t, k)
    if type(k) == "string" and (k == "ponto" or k == "status" or k:find("^nivel")) then t[k] = {}; return t[k] end
    return function(s) return s end
  end })

  local function tarefa(bin, fim, b, c)
    local fluxo, args = b, c
    if c == nil then fluxo, args = nil, b end
    local o = { vivo = false }
    local function morre(cod, saida, erro)
      if o.vivo then o.vivo = false; timer(0.01, function() if fim then fim(cod, saida or "", erro or "") end end) end
    end
    o.morre = morre
    function o:isRunning() return self.vivo end
    function o:pid() return 777 end
    function o:terminate() morre(15); return o end
    function o:interrupt() if not opc.gravadorPreso then morre(255) end return o end
    function o:waitUntilExit() return o end
    function o:start()
      self.vivo = true
      if bin:find("/sox$") or bin:find("/ffmpeg$") then
        o.arq = args[#args]
        gravadores[#gravadores + 1] = o
        S.gravadores[#S.gravadores + 1] = bin:match("[^/]+$")
        gravar(o.arq, "")
        if opc.soxQuebrado and bin:find("/sox$") then morre(2, "", "sox: erro") end
      elseif bin:find("/parakeet%-server$") then
        S.motor = o
        S.subidas = S.subidas + 1
        timer(opc.carga or 1, function() if o.vivo then fluxo(o, "{pronto=true}\n") end end)
      elseif bin:find("/whisper%-cli$") or bin:find("/curl$") then
        if bin:find("cli$") then S.whisper = S.whisper + 1 end
        local wav
        for i, a in ipairs(args) do wav = wav or (a == "-f" and args[i + 1]) or a:match("^file=@(.*)") end
        local d = assert(ler(preso(wav)), "pediu transcrição de um arquivo que não existe"):sub(45)
        S.ultimosArgs = args
        timer(opc.demora or 3, function() local r = whisper and whisper(d); morre(r and 0 or 1, r) end)
      elseif bin:find("/taskpolicy$") then -- audios.lua comprimindo
        local entrada
        for i, a in ipairs(args) do if a == "-i" then entrada = args[i + 1] end end
        timer(0.5, function() if o.vivo then gravar(args[#args], ler(entrada)); morre(0) end end)
      elseif bin:find("/tmutil$") then morre(0)
      end
      return o
    end
    function o:setInput(linha)
      local d = assert(ler(preso((linha:gsub("\n", "")))), "pediu transcrição de um arquivo que não existe"):sub(45)
      S.pedidos = S.pedidos + 1
      local r = motor(d, S.pedidos, o)
      if not r then return end
      timer(opc.resposta or 0.25, function()
        if o.vivo then fluxo(o, (r == "ERRO" and "{erro=%q}\n" or "{texto=%q}\n"):format(r):gsub("\\\n", "\\n") .. "") end
      end)
    end
    return o
  end

  local hs = estrito("hs", {
    inspect = tostring, focus = function() end, execute = function() return "" end,
    fs = estrito("hs.fs", {
      pathToAbsolute = function(p) return p end,
      mkdir = function(p) return os.execute("/bin/mkdir -p '" .. preso(p) .. "'") end,
      link = function(a, b) local d = ler(preso(a)); if not d then return nil, "não existe" end; gravar(b, d); return true end,
      dir = function(p)
        local l = {}
        for c in pairs(disco) do local n = c:sub(#p + 1); if c:sub(1, #p) == p and not n:find("/") then l[#l + 1] = n end end
        local i = 0
        return function() i = i + 1; return l[i] end
      end,
      attributes = function(c, k)
        local n
        if c:find("/parakeet%-server$") or c:find("^/opt/homebrew/bin/") then n = 1 else n = tamanho(preso(c)) end
        if not n then return nil end
        local a = { size = n, mode = "file", modification = EPOCA }
        if k then return a[k] end
        return a
      end }),
    settings = estrito("hs.settings", { get = function(k) return settings[k] end, set = function(k, v) settings[k] = v end, clear = function(k) settings[k] = nil end }),
    timer = estrito("hs.timer", { secondsSinceEpoch = function() return S.t end, absoluteTime = function() return S.t * 1e9 end, usleep = function() end,
      doAfter = function(d, f) return timer(d, f) end, doEvery = function(d, f) return timer(d, f, d) end }),
    alert = estrito("hs.alert", { show = function(m) S.alertas[#S.alertas + 1] = m end }),
    screen = estrito("hs.screen", { allScreens = function() return { { frame = function() return { x = 0, y = 0, w = 100, h = 100 } end } } end }),
    canvas = estrito("hs.canvas", { new = function() return tela end, windowLevels = { screenSaver = 1 } }),
    application = estrito("hs.application", { frontmostApplication = function() return app end }),
    axuielement = estrito("hs.axuielement", { systemWideElement = function() error("sem acessibilidade no teste") end }),
    json = estrito("hs.json", { decode = function(l) return load("return " .. l, "json", "t", {})() end, encode = function() return "{}" end }),
    pasteboard = estrito("hs.pasteboard", { getContents = S.area, setContents = copiar, changeCount = function() return conta end,
      clearContents = function() copiar(nil) end, readAllData = function() return { txt = area } end, writeAllData = function(d) copiar(d.txt) end,
      readURL = function() end, writeObjects = copiar }),
    menubar = estrito("hs.menubar", { new = function() return { setTitle = function() end, setMenu = function(_, f) S.menu = f end } end }),
    hotkey = estrito("hs.hotkey", { bind = function() end }),
    caffeinate = estrito("hs.caffeinate", { watcher = setmetatable({ new = function() local v = {}; function v:start() return v end; function v:stop() return v end; return v end },
      { __index = function(_, k) return k end }) }), -- os eventos (systemWillSleep...) valem o próprio nome
    notify = estrito("hs.notify", { new = function() return { send = function() end } end }),
    dialog = estrito("hs.dialog", { blockAlert = function() return "Cancelar" end, textPrompt = function() return "Cancelar", "" end }),
    dockicon = estrito("hs.dockicon", { hide = function() end }),
    keycodes = estrito("hs.keycodes", { map = { escape = 53, v = 9, c = 8 } }),
    http = estrito("hs.http", { asyncGet = function(_, _, f) timer(0.01, function() f(200, "") end) end,
      asyncPost = function() S.nuvem = (S.nuvem or 0) + 1 end }),
    sound = estrito("hs.sound", { getByName = function() end }),
    task = estrito("hs.task", { new = tarefa }),
    eventtap = estrito("hs.eventtap", { isSecureInputEnabled = function() return false end, event = { types = { flagsChanged = 1, keyDown = 2 } },
      new = function(t, f) taps[t[1]] = f; return { start = function() end, isEnabled = function() return true end } end,
      keyStroke = function(_, k)
        -- o app lê a área um pouco depois, e o ⌘V passa pelo próprio tap do ditado
        timer(opc.atraso or 0.05, function() if k == "v" then table.insert(S.colados, area or ""); table.insert(S.coladoEm, S.t) end end)
        timer(0.01, function() taps[2](evento(k == "v" and 9 or 8, { cmd = true })) end)
      end }),
  })

  local function abrir(c, modo)
    preso(c)
    local troca = opc.arquivos and opc.arquivos[c:sub(#PASTA + 1)]
    if troca and c:sub(1, #PASTA) == PASTA and not (modo or "r"):find("[wa]") then c = SANDBOX .. "tmp/troca.txt"; gravar(c, troca) end
    if (modo or "r"):find("[wa]") then disco[c] = true end
    return io.open(c, modo)
  end
  local env = { hs = hs, print = function() end, string = string, table = table, math = math, utf8 = utf8, coroutine = coroutine,
    pairs = pairs, ipairs = ipairs, next = next, select = select, type = type, tostring = tostring, tonumber = tonumber, pcall = pcall, xpcall = xpcall,
    error = error, assert = assert, setmetatable = setmetatable, getmetatable = getmetatable, rawget = rawget, rawset = rawset, rawequal = rawequal, rawlen = rawlen,
    io = estrito("io", { open = abrir }),
    os = estrito("os", { clock = os.clock, difftime = os.difftime,
      time = function(t) return t and os.time(t) or EPOCA + math.floor(S.t) end,
      date = function(f, t) return os.date(f, t or EPOCA + math.floor(S.t)) end,
      getenv = function(k) return ({ HOME = HOME, TMPDIR = TMP })[k] end,
      remove = function(c) disco[preso(c)] = nil; return os.remove(c) end,
      rename = function(a, b) local ok, e = os.rename(preso(a), preso(b)); if ok then disco[a] = nil; disco[b] = true end return ok, e end,
      execute = function(c) -- nenhum comando roda de verdade; só o kill do gravador tem efeito na simulação
        if c:find("kill %-9 777") then S.mortos = S.mortos + 1; for _, g in ipairs(gravadores) do g.morre(9) end end
        return true
      end }) }
  env._G = env
  env.debug = { getinfo = function() return { source = "@" .. PASTA .. "ditado.lua" } end }
  env.dofile = function(c)
    local fonte = assert(ler(preso(c)), "arquivo não existe: " .. c)
    return assert(load(fonte, "@" .. c:match("[^/]+$"), "t", env))()
  end

  local fonte, n = assert(ler(PASTA .. "ditado.lua")):gsub("\nreturn M%s*$", "\nM._ajustar, M._limpar = ajustar, limpar\nreturn M\n")
  assert(n == 1, "o ditado.lua precisa terminar com 'return M'")
  S.M = assert(load(fonte, "@ditado.lua", "t", env))()

  -- ───── O que a pessoa faz ─────
  function S.fala(seg, amp) -- amp 1 é silêncio
    for _ = 1, math.floor(seg * 10 + .5) do
      local g = gravadores[#gravadores]
      if g and g.vivo and not opc.semMicrofone then
        local h = io.open(g.arq, "ab"); h:write(string.pack("<i2", amp):rep(1600)); h:close()
      end
      S.anda(0.1)
    end
  end
  function S.aperta(cod) taps[1](evento(cod or 58, { alt = true })) end
  function S.solta(cod) S.soltouEm = S.t; taps[1](evento(cod or 58, {})) end
  function S.outraTecla(cod) return taps[2](evento(cod, {})) end
  function S.dita(seg, amp) S.aperta(); S.fala(seg, amp); S.solta() end
  function S.ajustar(t, nomeApp) S.app = nomeApp; return S.M._ajustar(S.M._limpar(t)) end

  function S.log() return ler(TMP .. "ditado-whisper.log") or "" end
  function S.ler(c) return ler(preso(HOME .. "/" .. c)) end
  function S.criar(c, d) gravar(HOME .. "/" .. c, d) end
  function S.arquivos(padrao)
    local l = {}
    for c in pairs(disco) do if c:find(padrao) then l[#l + 1] = c:match("[^/]+$") end end
    table.sort(l)
    return l
  end
  S.anda(opc.espera or 3)
  return S
end

return { novo = novo, ouvir = ouvir, ler = ler, PASTA = PASTA }
