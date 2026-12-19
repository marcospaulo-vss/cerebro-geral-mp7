-- Uso diário: corrigir uma palavra em um passo, as palavras sugeridas e a saúde do ditado no menu 🎙.
-- A conferência e a gravação da troca ficam no corrigir.py. A saúde guarda só números por dia, nunca texto.

local U = {}

local CHAVE = "ditado.saude"
local DIAS = 7
-- Aqui colar não troca a seleção: o texto entraria no cursor
local SEM_TROCA = { orca = true, terminal = true, iterm2 = true, warp = true, ghostty = true }
local PRE_CLAUDE = { orca = true, claude = true, terminal = true } -- onde vale a regra "orca:"
local D, ultima = nil, nil

local function aparar(t) return (t:gsub("%s+", " "):gsub("^%s+", ""):gsub("%s+$", "")) end
local function nomeDe(app) return ((app and app:name()) or ""):lower() end

-- ───── Correção ─────
local function python(args, cb)
  table.insert(args, 1, D.pasta .. "corrigir.py")
  table.insert(args, "--dicionario")
  table.insert(args, D.dicionario)
  table.insert(args, "--destino")
  table.insert(args, D.destino or D.dicionario)
  U.tarefa = hs.task.new(D.python, function(codigo, saida, erro)
    local ok, r = pcall(hs.json.decode, saida or "")
    if codigo ~= 0 or not ok or type(r) ~= "table" then
      D.log("corrigir.py falhou:", codigo, (erro or ""):sub(-200))
      r = { estado = "nao", motivo = "A conferência falhou: veja o log técnico." }
    end
    cb(r)
  end, args)
  if not U.tarefa or not U.tarefa:start() then cb({ estado = "nao", motivo = "O Python não abriu." }) end
end

-- Troca a palavra inteira em todo o texto: "pit" não mexe em "capital". Devolve nil se não achou
local function trocar(texto, errado, certo)
  local baixo, alvo = texto:lower(), errado:lower()
  local partes, pos, de = {}, 1, 1
  local function letra(i) return baixo:sub(i, i):find("[%w\x80-\xFF]") end
  while true do
    local i, f = baixo:find(alvo, pos, true)
    if not i then break end
    if not letra(i - 1) and not letra(f + 1) then
      table.insert(partes, texto:sub(de, i - 1) .. certo)
      de = f + 1
    end
    pos = f + 1
  end
  if #partes == 0 then return nil end
  return table.concat(partes) .. texto:sub(de)
end

local function gravado(c, linha)
  ultima = linha
  D.recarregar()
  D.log("correcao salva")
  local pegou = D.ajustar(c.errado):lower():find(D.ajustar(c.certo):lower(), 1, true) or linha:find("^orca:")
  local ultimo = D.ultimo()
  local novo = ultimo and trocar(ultimo, c.errado, c.certo)
  if novo then D.ultimo(novo) end
  local aviso = c.errado .. " vira " .. c.certo
  if not pegou then
    aviso = "Salvo, mas outra regra mexe antes em “" .. c.errado .. "”. Confira o dicionário."
  elseif c.selecao and not SEM_TROCA[nomeDe(c.app)] then
    c.app:activate()
    U.timer = hs.timer.doAfter(0.25, function()
      local agora = hs.application.frontmostApplication()
      if agora and agora:pid() == c.app:pid() then D.colar(trocar(c.selecao, c.errado, c.certo) or c.certo) end
    end)
  else
    if c.app then c.app:activate() end
    if novo then aviso = aviso .. "\n⌃⌥V cola o último ditado já corrigido" end
  end
  hs.alert.show(aviso, 2.5)
  if c.depois then c.depois() end
end

-- c: errado, certo, app (de onde veio), selecao (texto exato selecionado), depois
function U.gravar(c, confirmado, soClaude)
  local args = { "gravar", c.errado, c.certo }
  if soClaude then table.insert(args, "--orca") end
  if confirmado then table.insert(args, "--confirmado") end
  python(args, function(r)
    if r.estado == "ok" then return gravado(c, r.linha) end
    hs.focus()
    if r.estado == "risco" then
      local claude = PRE_CLAUDE[nomeDe(c.app)]
      local texto = string.format("Ela existe em português e apareceu %d vezes nos seus ditados dos últimos %d dias. A troca vale para todas%s.\n\n%s\n\nSe em algum exemplo ela está certa, cancele e selecione junto a palavra vizinha.",
        r.vezes, r.dias, claude and ", só quando a fala vai para o Claude" or "", table.concat(r.exemplos, "\n"))
      if hs.dialog.blockAlert("Trocar sempre “" .. c.errado .. "” por “" .. c.certo .. "”?", texto, "Cancelar", "Trocar sempre") == "Trocar sempre" then
        return U.gravar(c, true, claude)
      end
    else
      hs.dialog.blockAlert("Não gravei a correção", r.motivo or "", "Entendi")
    end
    if c.app then c.app:activate() end
  end)
end

local function perguntar(errado, app, selecao)
  python({ "sugerir", errado }, function(r)
    hs.focus()
    local botao, certo = hs.dialog.textPrompt("Corrigir “" .. errado .. "”", "Como deve ficar? Vale para os próximos ditados.", r.sugestao or "", "Salvar", "Cancelar")
    if botao ~= "Salvar" or not certo:find("%S") then
      if app then app:activate() end
      return
    end
    U.gravar({ errado = errado, certo = aparar(certo), app = app, selecao = selecao })
  end)
end

-- Sem seleção: escolher na lista o que saiu errado no último ditado, sem digitar a palavra errada
function U.opcoes(texto)
  local lista, vistos, ps = {}, {}, {}
  for p in texto:gmatch("%S+") do table.insert(ps, p) end
  local function entra(a, b)
    local t = aparar(table.concat(ps, " ", a, b))
    if t:find("%S[%.,;:!%?]+ ") then return end -- atravessa pontuação
    t = t:gsub("^[%p]+", ""):gsub("[%p]+$", "")
    if #t < 2 or vistos[t:lower()] then return end
    vistos[t:lower()] = true
    table.insert(lista, { text = t })
  end
  for i = 1, #ps do entra(i, i) end
  for n = 2, 3 do for i = 1, #ps - n + 1 do entra(i, i + n - 1) end end
  return lista
end

local function escolher(app)
  local texto = D.ultimo()
  if not texto then return hs.alert.show("Selecione a palavra errada e use ⌃⌥C", 2) end
  U.lista = hs.chooser.new(function(escolha) if escolha then perguntar(escolha.text, app) end end)
  U.lista:placeholderText("O que saiu errado no último ditado?")
  U.lista:choices(U.opcoes(texto))
  U.lista:show()
end

-- ⌃⌥C: com uma palavra selecionada, corrige ela; sem seleção, mostra o último ditado
function U.corrigir()
  local M = D.M
  local app = hs.application.frontmostApplication()
  D.largar()
  U.timer = hs.timer.doAfter(0.15, function()
    -- logo depois de um ditado, o original da área de transferência ainda está com o colar()
    local antes = M.timerColar and M.areaOriginal or hs.pasteboard.readAllData()
    local contagem = hs.pasteboard.changeCount()
    M.teclaPropria = hs.timer.secondsSinceEpoch()
    hs.eventtap.keyStroke({ "cmd" }, "c", 0)
    U.timer = hs.timer.doAfter(0.2, function()
      local copiou = hs.pasteboard.changeCount() ~= contagem
      local selecao = copiou and hs.pasteboard.getContents() or ""
      if copiou then
        hs.pasteboard.clearContents()
        if antes and next(antes) then hs.pasteboard.writeAllData(antes) end
      end
      local errado = aparar(selecao):gsub("^[%p]+", ""):gsub("[%p]+$", "")
      local _, espacos = errado:gsub(" ", "")
      if errado == "" or #errado > 60 or espacos > 4 or selecao:find("\n.") then return escolher(app) end
      perguntar(errado, app, selecao)
    end)
  end)
end

function U.desfazer()
  python({ "desfazer", ultima }, function(r)
    hs.alert.show(r.estado == "ok" and ("Desfeito: " .. ultima) or r.motivo, 2)
    ultima = nil
    D.recarregar()
  end)
end

-- ───── Palavras sugeridas pela revisão semanal ─────
function U.sugestoes()
  local lista = {}
  local f = io.open(D.revisao, "r")
  if not f then return lista end
  for l in f:lines() do
    local errado, certo, n = l:match("^%- (.-) => (.-) %((%d+)")
    if errado then table.insert(lista, { errado = errado, certo = certo, vezes = tonumber(n) }) end
  end
  f:close()
  return lista
end

local function ignorar(errado)
  local f = io.open(D.ignorar, "a+")
  if not f then return end
  f:seek("set", 0)
  local tudo = f:read("a")
  f:write((tudo == "" or tudo:sub(-1) == "\n") and "" or "\n", errado, "\n")
  f:close()
  D.revisar()
end

-- ───── Saúde ─────
local function hoje()
  local s = hs.settings.get(CHAVE) or {}
  local dia = os.date("%Y-%m-%d")
  if not s[dia] then
    s[dia] = { ditados = 0, vazios = 0, erros = 0, espera = 0, lentos = 0, audio = 0, relogio = 0 }
    local limite = os.date("%Y-%m-%d", os.time() - DIAS * 86400)
    for d in pairs(s) do if d <= limite then s[d] = nil end end
  end
  return s[dia], s
end

-- Ouve as linhas do log técnico: assim nenhum outro ponto do ditado precisa saber da saúde
function U.ouvir(linha)
  if not D or D.M.modoTeste then return end
  if linha == "parar" then U.parou = hs.timer.secondsSinceEpoch(); return end
  if linha == "cancelar" or linha:find("^audio curto demais") then U.parou = nil; return end
  local a, r = linha:match("^audio ([%d%.]+)s em ([%d%.]+)s de relogio")
  local campo = a and "audio" or linha:find("^colando em") and "ditados" or linha:find("^ditado vazio") and "vazios"
    or linha:find("^ERRO:") and "erros"
  if not campo then return end
  local h, s = hoje()
  if a then
    h.audio, h.relogio = h.audio + tonumber(a), h.relogio + tonumber(r)
  else
    h[campo] = h[campo] + 1
    local e = U.parou and hs.timer.secondsSinceEpoch() - U.parou
    if campo == "ditados" and e and e < 120 then -- mais que isso é "transcrever de novo", não espera
      h.espera, h.medidos = h.espera + e, (h.medidos or 0) + 1
      if e > 2 then h.lentos = h.lentos + 1 end
    end
    U.parou = nil
  end
  hs.settings.set(CHAVE, s)
end

local function perda(h) return h.relogio > 0 and math.max(0, 100 * (1 - h.audio / h.relogio)) or 0 end

-- O que está ruim hoje, em uma frase; nil se está tudo certo
function U.problema()
  local h = hoje()
  if h.relogio >= 20 and perda(h) > 3 then return string.format("o microfone está perdendo %.0f%% do áudio", perda(h)) end
  local ruins, total = h.vazios + h.erros, h.ditados + h.vazios + h.erros
  if ruins >= 3 and ruins / total > 0.2 then return string.format("%d de %d ditados não saíram", ruins, total) end
  if h.lentos >= 3 and h.lentos / h.ditados > 0.2 then return string.format("%d de %d ditados demoraram mais de 2 s", h.lentos, h.ditados) end
end

local function numero(v, casas) return (string.format("%." .. casas .. "f", v):gsub("%.", ",")) end

function U.itemSaude(motor)
  local h, s = hoje()
  local ruim = U.problema()
  local semana = { ditados = 0, vazios = 0, erros = 0, espera = 0, medidos = 0, audio = 0, relogio = 0 }
  for _, d in pairs(s) do for k in pairs(semana) do semana[k] = semana[k] + (d[k] or 0) end end
  local function linhas(nome, d)
    local l = { { title = string.format("%s: %d %s", nome, d.ditados, d.ditados == 1 and "ditado" or "ditados"), disabled = true } }
    if (d.medidos or 0) > 0 then table.insert(l, { title = "    De soltar a tecla até colar: " .. numero(d.espera / d.medidos, 1) .. " s", disabled = true }) end
    if d.relogio > 0 then table.insert(l, { title = "    Áudio perdido: " .. numero(perda(d), 1) .. "%", disabled = true }) end
    table.insert(l, { title = string.format("    Sem texto: %d    Erros: %d", d.vazios, d.erros), disabled = true })
    return l
  end
  local itens = { { title = motor, disabled = true }, { title = "-" } }
  for _, i in ipairs(linhas("Hoje", h)) do table.insert(itens, i) end
  for _, i in ipairs(linhas("Últimos " .. DIAS .. " dias", semana)) do table.insert(itens, i) end
  return { title = ruim and ("Atenção: " .. ruim) or "Tudo certo", menu = itens }
end

function U.itens()
  local itens = { { title = "Corrigir uma palavra (⌃⌥C)", fn = function() U.corrigir() end } }
  if ultima then table.insert(itens, { title = "Desfazer: " .. ultima, fn = U.desfazer }) end
  local lista = U.sugestoes()
  if #lista > 0 then
    local sub = {}
    for _, x in ipairs(lista) do
      table.insert(sub, { title = string.format("%s => %s (%d)", x.errado, x.certo, x.vezes), menu = {
        { title = "Trocar sempre", fn = function() U.gravar({ errado = x.errado, certo = x.certo, app = hs.application.frontmostApplication(), depois = D.revisar }) end },
        { title = "Está certo assim, não sugerir mais", fn = function() ignorar(x.errado) end },
      } })
    end
    table.insert(itens, { title = "Palavras sugeridas (" .. #lista .. ")", menu = sub })
  end
  return itens
end

function U.iniciar(opcoes)
  D = opcoes
  U.atalho = hs.hotkey.bind({ "ctrl", "alt" }, "c", U.corrigir)
end

return U
