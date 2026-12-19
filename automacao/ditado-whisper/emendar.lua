-- Une os trechos do ditado sem o ponto falso da emenda. Lua 5.4 puro, sem dependência do Hammerspoon.
-- Só mexe na junção entre dois trechos; o que está dentro de cada trecho nunca muda.
-- Não usa %a, %s, %p, %w nem lower(): com acento (2 bytes em UTF-8) eles erram ou dependem do locale.

local function conjunto(s)
  local t = {}
  for p in s:gmatch("[^ \n]+") do t[p] = true end
  return t
end

-- Palavra que não termina frase: ponto depois dela é falso
local LIGA = conjunto("de do da dos das em no na nos nas num numa para pra pro pras pros com por pelo pela pelos pelas "
  .. "ao aos à às que e ou mas se o a os as porque nem sem sobre entre até")
-- Pode terminar frase ("um por um", "exemplo de como"): só vale com reticências ou se o próximo trecho vier em minúscula
local LIGA_FRACA = conjunto("um uma uns umas como seu sua seus suas meu minha meus minhas esse essa esses essas este esta nesse nessa desse dessa cada")
-- Depois de artigo ou contração, estas palavras mostram que a frase foi abandonada: fica a reticência
local ARTIGO = conjunto("o a os as um uma do da dos das no na nos nas ao aos pelo pela")
local ABANDONO = conjunto("eu você vocês ele ela eles elas vai vou tá como cara")
-- Começo de trecho em maiúscula que é frase nova mesmo depois de palavra de ligação
local RECOMECO = conjunto("eu tu você vocês ele ela eles elas cara cláudio claudio aí ah calma tá então bora vamos vou vai tem tipo deixa mas só já "
  .. "isso essa esse não sim agora lá desculpa beleza porque quero preciso geralmente exemplo me pode bota coloque a o os as e é")
-- Começo de trecho em minúscula que pede vírgula, não emenda seca
local ORACAO = conjunto("não eu você vocês ele ela eles elas cara mas pois então tanto aí tipo entendeu tá né beleza sabe certo")
-- Fim de frase de verdade, mesmo que o próximo trecho venha em minúscula
local ENCERRA = conjunto("tá né entendeu beleza ok obrigado obrigada parabéns sim certo valeu cara")
-- Só estas perdem a maiúscula; qualquer outra pode ser nome próprio e fica como veio
local COMUM = conjunto("de do da dos das em no na nos nas num numa para pra pro com por pelo pela ao aos à às que e ou mas se o a os as um uma "
  .. "porque nem sem sobre entre até como quando onde quem qual seu sua meu minha esse essa esses essas este esta isso todo toda todos todas "
  .. "ligar enviar mandar fazer colocar criar ver ter ser cada mais menos outro outra cerca assim")
-- Repetição com função: "já já", "não, não", "muito, muito"
local ENFASE = conjunto("não já muito muita bem tão sim pois mais logo quase só")
-- Correção de si mesmo dentro da mesma família: "de... do fluxo", "um... uma lista"
local FAMILIA = { de = "de", ["do"] = "de", da = "de", dos = "de", das = "de", em = "em", no = "em", na = "em", nos = "em", nas = "em", um = "um", uma = "um" }

local BORDA = "[%.,;:!%?\"'%(%)]"
local BRANCO = "[ \t\r\n]"
local MAX_REPETE = 8

-- A a Z e À a Þ para minúscula (em UTF-8, o segundo byte de À..Þ soma 0x20; × fica fora)
local function minuscula(s)
  s = s:gsub("[A-Z]", function(c) return string.char(c:byte() + 32) end)
  return (s:gsub("\xC3([\x80-\x96\x98-\x9E])", function(c) return "\xC3" .. string.char(c:byte() + 32) end))
end

local function maiusculaInicial(s)
  if s:find("^[a-z]") then return string.char(s:byte() - 32) .. s:sub(2) end
  if s:find("^\xC3[\xA0-\xB6\xB8-\xBE]") then return "\xC3" .. string.char(s:byte(2) - 32) .. s:sub(3) end
  return s
end

local function comecaMinuscula(s) return s:find("^[a-z]") ~= nil or s:find("^\xC3[\x9F-\xB6\xB8-\xBF]") ~= nil end
local function aparar(s) return (s:gsub("^" .. BRANCO .. "+", ""):gsub(BRANCO .. "+$", "")) end

-- Palavras com a forma normalizada, a posição no texto e se havia pontuação depois
local function palavras(s)
  local t = {}
  for i, bruta, f in s:gmatch("()([^ \t\r\n]+)()") do
    local n = bruta:gsub("\xE2\x80\xA6", ""):gsub("^" .. BORDA .. "+", ""):gsub(BORDA .. "+$", "")
    t[#t + 1] = { n = minuscula(n), crua = n, i = i, f = f, ponto = bruta:find(BORDA .. "$") ~= nil or bruta:find("\xE2\x80\xA6$") ~= nil }
  end
  return t
end

-- Quantas palavras do fim de a se repetem no começo de b
local function repetidas(a, b)
  for n = math.min(MAX_REPETE, #a, #b), 1, -1 do
    local igual = true
    for k = 1, n do
      local x = a[#a - n + k]
      if x.n == "" or x.n ~= b[k].n or x.n:find("[0-9]") or (k < n and x.ponto) then igual = false; break end
    end
    if igual then return n end
  end
  return 0
end

-- "criação de campanha. criação de grupo": a palavra já apareceu há pouco, é enumeração e pede vírgula
local DETERMINANTE = conjunto("o a os as um uma")
local function infinitivo(p) return #p > 2 and p:find("[aei]r$") ~= nil end
-- "API. abrir uma janela", "na live. as APIs": depois de nome pede vírgula; depois de verbo ("colocar. o link") não
local function novaOracao(ult, prim)
  return (infinitivo(prim) or DETERMINANTE[prim]) and not infinitivo(ult)
end

local function paralelo(a, prim)
  if LIGA[prim] or #prim < 2 then return false end
  for k = math.max(1, #a - 7), #a do if a[k].n == prim then return true end end
  return false
end

local function juntar(antes, depois)
  local corpo, sinal = antes, ""
  local base = antes:gsub("\xE2\x80\xA6$", "...")
  local c, p = base:match("^(.-)([%.!%?,;:]+)$")
  if c and c ~= "" then corpo, sinal = c, p end
  local a, b = palavras(corpo), palavras(depois)
  if #a == 0 or #b == 0 then return antes .. " " .. depois end

  -- pergunta e exclamação são do falante: ficam, e o que vem depois começa frase
  if sinal:find("[!%?]") then return antes .. " " .. maiusculaInicial(depois) end

  local ult, prim = a[#a].n, b[1].n
  local minusc = comecaMinuscula(depois)
  local reticencia = sinal:find("%.%.") ~= nil
  local letraSolta = a[#a].crua:find("^[A-Z]$") ~= nil and #a > 1 -- "opção A."
  local liga = not letraSolta and (LIGA[ult] or (LIGA_FRACA[ult] and (reticencia or minusc))) or false

  -- 1. palavra repetida na junção: tira a primeira cópia
  local n = repetidas(a, b)
  if n > 0 and not letraSolta and (sinal ~= "" or n == 1) then
    local enfase = n == 1 and (ENFASE[ult] or not (LIGA[ult] or LIGA_FRACA[ult]))
    if n == 1 and b[2] and b[2].n == "por" then enfase = true end -- "um por um"
    local segue = #b > n and not b[n].ponto
    if not enfase and (liga or reticencia or (minusc and segue)) then
      -- fica a segunda cópia, com a maiúscula ou minúscula que a primeira tinha
      local x = a[#a - n + 1]
      if comecaMinuscula(x.crua) then depois = minuscula(depois:sub(1, b[1].f - 1)) .. depois:sub(b[1].f)
      else depois = maiusculaInicial(depois) end
      return corpo:sub(1, x.i - 1) .. depois
    end
  end

  -- 2. começou com uma palavra e corrigiu na mesma família ("de... do")
  if liga and #a > 1 and sinal ~= "" and ult ~= prim and FAMILIA[ult] and FAMILIA[ult] == FAMILIA[prim] and COMUM[prim] then
    local primeira = minuscula(depois:sub(1, b[1].f - 1))
    return corpo:sub(1, a[#a].i - 1) .. primeira .. depois:sub(b[1].f)
  end

  if sinal == "" or sinal == "," or sinal == ";" or sinal == ":" then return antes .. " " .. depois end

  if reticencia and prim == "como" and b[2] and b[2].n == "é" then return corpo .. "... " .. depois end -- "como é que fala?"

  -- 3. palavra de ligação antes do ponto: o ponto é falso
  if liga then
    if (minusc and ARTIGO[ult] and ABANDONO[prim]) or (not minusc and RECOMECO[prim]) then
      return corpo .. "... " .. depois -- frase abandonada no meio
    end
    if not minusc and COMUM[prim] then depois = minuscula(depois:sub(1, b[1].f - 1)) .. depois:sub(b[1].f) end
    return corpo .. " " .. depois
  end

  -- 4. o motor só começa em minúscula quando a fala continua
  if minusc then
    if ult == "etc" then return corpo .. ". " .. maiusculaInicial(depois) end
    if ENCERRA[ult] then return corpo .. sinal .. " " .. maiusculaInicial(depois) end
    if ORACAO[prim] or n > 0 or paralelo(a, prim) or (not reticencia and novaOracao(ult, prim)) then return corpo .. ", " .. depois end
    return corpo .. " " .. depois
  end
  return antes .. " " .. depois
end

local function emendar(partes)
  local texto = ""
  for i = 1, #partes do
    local p = partes[i]
    p = type(p) == "string" and aparar(p) or ""
    if p ~= "" then texto = texto == "" and p or juntar(texto, p) end
  end
  return texto
end

return emendar
