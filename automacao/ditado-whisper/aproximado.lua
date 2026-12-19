-- Correção aproximada de nomes raros no ditado. Lua 5.4 puro, sem dependência.
-- Como decide: 1) acha a ÂNCORA (o fim do nome: flow, total, chat, up, hook...), palavra que quase não
-- existe em português; 2) só então compara o COMEÇO por chave fonética, com tolerância pequena e lista
-- de palavras comuns bloqueadas. Sem âncora, nada muda. Na dúvida, não mexe.
-- Uso: local ap = dofile(PASTA .. "aproximado.lua"); texto = ap.corrigirNomes(texto)
local M = {}

local ACENTO = {}
for base, lista in pairs({ a = "áàâãäÁÀÂÃÄ", e = "éèêëÉÈÊË", i = "íìîïÍÌÎÏ", o = "óòôõöÓÒÔÕÖ", u = "úùûüÚÙÛÜ", c = "çÇ", n = "ñÑ" }) do
  for ch in lista:gmatch("\xC3[\x80-\xBF]") do ACENTO[ch] = base end
end
local function simples(p) return (p:gsub("\xC3[\x80-\xBF]", ACENTO):lower()) end

local function conjunto(s) local t = {}; for p in s:gmatch("%S+") do t[p] = true end; return t end

-- Esqueleto de consoantes pelo som: "Cinder" -> sntr, "Sandy" -> snt, "Roading" -> rtng
local function esqueleto(p)
  p = p:gsub("c([eiy])", "s%1"):gsub("ch", "x"):gsub("sh", "x"):gsub("g([ei])", "j%1"):gsub("ph", "f"):gsub("^h", "r")
  p = p:gsub("[ckq]", "k"):gsub("z", "s"):gsub("d", "t"):gsub("m", "n"):gsub("[aeiouywh]", "")
  return (p:gsub("(.)%1+", "%1"))
end

-- Verdadeiro se a e b diferem em no máximo uma letra (troca, falta ou sobra)
local function quaseIgual(a, b)
  if a == b then return true end
  local la, lb = #a, #b
  if la > lb then a, b, la, lb = b, a, lb, la end
  if lb - la > 1 then return false end
  local i = 1
  while i <= la and a:byte(i) == b:byte(i) do i = i + 1 end
  if la == lb then return a:sub(i + 1) == b:sub(i + 1) end
  return a:sub(i) == b:sub(i + 1)
end

-- Começos. Cada função recebe a palavra anterior à âncora (sem acento, minúscula),
-- se havia "de" no meio ("centro de flow") e a âncora achada.
local NAO_SEND = conjunto("sem sim som sao sendo sente sinto sento sentir sentido sentia senti santo santa santos cento cinto cinta cena cenas cenario senha sinal sino semana senhor senhora sena cinema cinco cem sonho sono sonda sunday sound sun son sono soundcloud")
local SEND_EXATO = conjunto("candy fund cd ced sed")
local SEND_COM_DE = conjunto("sem cem sen cen centro sendem senti sand send cend")
local NAO_ROLD = conjunto("hosting housing roasting")
local HOLD_EXATO = conjunto("hold rold holdin road root rode roger")
local HOLD_TIME = conjunto("road rogue rodin rodem rode roding roading holy hold holdin rolding") -- só depois de "time"
local CAB = {
  wispr = conjunto("wispr whisper wisper whispr uisper esper isper easter wesper vesper whisker"),
  many = conjunto("many mani man main manny mane"),
  unni = conjunto("unni uni une unny unic"),
  click = conjunto("click clic clik flick klick"),
  web = conjunto("web zeb queb ueb weeb webi"),
  active = conjunto("active activ actives ective citative acitive"),
  hammer = conjunto("hammer hamer ammer amer ramer rammer romer homer homem home"),
  ligue = conjunto("league ligue lig liga leag"),
  vitor = conjunto("vitor victor vito victo vitr"),
  patri = conjunto("patrone patrimone patrimoni patrimonho patamao patrimon patronia patilonia"),
}

local function ehSend(p, de, ancora)
  if de then return ancora == "flow" and SEND_COM_DE[p] end
  if ancora == "flor" and not p:find("[dgty]$") then return false end -- "flor" é palavra comum
  if SEND_EXATO[p] then return ancora == "flow" end
  if NAO_SEND[p] or not p:find("^[sc][aeiy]") then return false end
  local k = esqueleto(p)
  if k:sub(1, 2) ~= "sn" then return false end
  return #k <= 4 and (k:sub(1, 3) == "snt" or quaseIgual(k, "snt"))
end

local function ehHolding(p, de)
  if de or NAO_ROLD[p] then return false end
  if HOLD_EXATO[p] then return true end
  if not p:find("^[hr]o") or not p:find("ing$") then return false end
  local k = esqueleto(p) -- rltng; aceita rtng, rlng, rjng, rxng
  return #k >= 4 and #k <= 5
end

local function lista(nome) return function(p, de) return not de and CAB[nome][p] end end

-- âncora -> { começo, nome certo }, na ordem de teste
local ANCORAS = {}
local function ancora(formas, testa, certo)
  for f in formas:gmatch("%S+") do
    ANCORAS[f] = ANCORAS[f] or {}
    table.insert(ANCORAS[f], { testa, certo })
  end
end
ancora("flow flor", ehSend, "SendFlow")
ancora("flow", lista("wispr"), "Wispr Flow")
ancora("total totais", ehHolding, "Holding Total")
ancora("chat", lista("many"), "ManyChat")
ancora("chat", lista("unni"), "Unnichat")
ancora("up ap app", lista("click"), "ClickUp")
ancora("hook hawk huck look hoot", lista("web"), "webhook")
ancora("campaign campanha campain campaing campagne", lista("active"), "ActiveCampaign")
ancora("lead lid lide", lista("ligue"), "LigueLead")
ancora("hugo ugo hogo", lista("vitor"), "Victor Hugo")
ancora("brasil", lista("patri"), "Patrimônio Brasil")
ancora("spoon spon spont spond spom", lista("hammer"), "Hammerspoon")

-- Palavra única, sem âncora
local EXATO = { ["8n"] = "n8n", m8n = "n8n", n8m = "n8n", infobitro = "Infobip", cendlow = "SendFlow", sendlow = "SendFlow", sandlow = "SendFlow", unchat = "Unnichat", inchat = "Unnichat", switch = "Switchy", suitchy = "Switchy", switchi = "Switchy" }

-- "Switch" também é um nó do n8n e palavra de programação: só vira Switchy depois de artigo e longe de n8n/nó/case
local ANTES_SWITCH = conjunto("o no do ao na da a pelo pela")
local DEPOIS_SWITCH = conjunto("case statement node account it over back")
-- e também é o aparelho de rede e o videogame
local PERTO_SWITCH = conjunto("n8n 8n nintendo node rede cabo cabos vlan gigabit roteador cisco ethernet")
local function switchEhFerramenta(pal, i)
  if not ANTES_SWITCH[pal[i - 1] or ""] or DEPOIS_SWITCH[pal[i + 1] or ""] then return false end
  for j = i - 4, i + 4 do
    local p = pal[j]
    if PERTO_SWITCH[p or ""] or (p == "no" and j == i - 2) then return false end
  end
  return true
end

local FINAIS = {} -- para palavra colada: "cineflow", "manchat"
for a in pairs(ANCORAS) do table.insert(FINAIS, a) end
table.sort(FINAIS, function(a, b) return #a > #b or (#a == #b and a < b) end)

local function testar(p, de, anc)
  for _, r in ipairs(ANCORAS[anc]) do if r[1](p, de, anc) then return r[2] end end
end

function M.corrigirNomes(texto)
  if type(texto) ~= "string" or texto == "" then return texto, 0, {} end
  -- 1. palavras, com posição (só ASCII e letras acentuadas em \xC3: não depende do idioma do sistema)
  local ini, fim, pal, n = {}, {}, {}, 0
  for a, p, b in texto:gmatch("()([A-Za-z0-9\xC3][A-Za-z0-9\xC3\x80-\xBF]*)()") do
    n = n + 1; ini[n], fim[n], pal[n] = a, b - 1, simples(p)
  end
  local function ligada(i) -- palavra i e a seguinte separadas só por um espaço ou hífen
    return ini[i + 1] == fim[i] + 2 and texto:find("^[ %-]", fim[i] + 1) ~= nil
  end
  local function emEndereco(i, j) -- link, e-mail, arquivo ou tag: não mexe
    return texto:find("^[%./@_\\:#=&%-]", ini[i] - 1) ~= nil and ini[i] > 1
      or texto:find("^[%./@_\\:%-=][A-Za-z0-9]", fim[j] + 1) ~= nil or texto:find("^[/@_]", fim[j] + 1) ~= nil
  end

  -- 2. procura; cada troca guarda o trecho { de, até, nome }
  local trocas, usado = {}, 0
  for i = 1, n do
    local p, certo, de = pal[i], nil, i
    if p:find("flowflow", 1, true) then p = p:gsub("flow[flow]*$", "flow") end
    if ANCORAS[p] and i > 1 and ligada(i - 1) then
      local q = pal[i - 1]
      if p == "brasil" and q == "timbuktu" then
        certo, de = "Time Holding Brasil", i - 1
      elseif p == "brasil" and HOLD_TIME[q] and pal[i - 2] == "time" and ligada(i - 2) then
        certo, de = "Holding Brasil", i - 1
      elseif p == "brasil" and (q == "do" or q == "no") and i > 3 and HOLD_TIME[pal[i - 2]] and pal[i - 3] == "time" and ligada(i - 2) and ligada(i - 3) then
        certo, de = "Holding Brasil", i - 2
      elseif (q == "de" or q == "di") and i > 2 and ligada(i - 2) then
        certo, de = testar(pal[i - 2], true, p), i - 2
      elseif p == "total" and q == "em" and i > 2 and (pal[i - 2] == "rold" or pal[i - 2] == "rod") and ligada(i - 2) then
        certo, de = "Holding Total", i - 2
      else
        certo, de = testar(q, false, p), i - 1
        if q == "liga" and (pal[i + 1] == "por" or pal[i + 1] == "a") then certo = nil end -- "liga lead por lead"
      end
    elseif EXATO[p] then
      certo = EXATO[p]
      if p == "switch" and not switchEhFerramenta(pal, i) then certo = nil end
    elseif #p >= 6 then
      for _, f in ipairs(FINAIS) do
        if #p > #f + 1 and p:sub(-#f) == f then
          certo = testar(p:sub(1, -#f - 1), false, f)
          if certo then break end
        end
      end
      if not certo and p:find("^[ie]nfo[bv]") then
        local k = p:gsub("^e", "i"):gsub("v", "b"):gsub("ee", "i")
        if k ~= "infobox" and p ~= "infovia" and quaseIgual(k, "infobip") then certo = "Infobip" end
      end
    elseif (p == "bip" or p == "vip" or p == "beep") and i > 1 and pal[i - 1] == "info" and ligada(i - 1) then
      certo, de = "Infobip", i - 1
    end
    if certo and de > usado and not emEndereco(de, i) and texto:sub(ini[de], fim[i]) ~= certo then
      trocas[#trocas + 1] = { ini[de], fim[i], certo }
      usado = i
    end
  end
  if #trocas == 0 then return texto, 0, trocas end

  -- 3. remonta
  local partes, pos = {}, 1
  for _, t in ipairs(trocas) do
    partes[#partes + 1] = texto:sub(pos, t[1] - 1)
    partes[#partes + 1] = t[3]
    pos = t[2] + 1
  end
  partes[#partes + 1] = texto:sub(pos)
  return table.concat(partes), #trocas, trocas -- as posições (em bytes) servem para log e medição
end

return M
