-- Tira hesitação do ditado: "de de", "no... no", começo de frase dito duas vezes, "É... ", "hmm".
-- Só apaga cópia idêntica e vizinha; nunca troca palavra. Lua 5.4 puro, sem dependência do Hammerspoon.
-- Fica como está: ênfase ("tudo tudo", "já já", "bora bora"), "o que que", "se se", "para para pensar"
-- e qualquer repetição separada por ponto, vírgula de ênfase, "!" ou "?".

local function conjunto(s)
  local t = {}
  for p in s:gmatch("[^ \n]+") do t[p] = true end
  return t
end

-- Sem pausa, estas repetidas são sempre tropeço ("eu já para para pensar", "se se inscrever" e "nos nos" ficam de fora)
local SECA = conjunto("de do da dos das em no na num numa pra pro com por pelo pela pelos pelas ao aos à às o a os as e ou mas porque "
  .. "sobre entre como esse essa desse dessa nesse nessa meu minha seu sua eu você vocês ele ela eles elas")
-- Com reticências no meio, a primeira cópia foi abandonada
local ABERTA = conjunto("de do da dos das em no na nos nas num numa para pra pro com por pelo pela pelos pelas ao aos à às o a os as e ou mas "
  .. "porque sobre entre como que se é")
-- "cada um... Um para a Maria": só vale se a segunda vier em minúscula
local ABERTA_MINUSCULA = conjunto("um uma esse essa esses essas este esta desse dessa nesse nessa meu minha seu sua")
-- Vírgula logo depois destas nunca é de ênfase
local PREPOSICAO = conjunto("de do da dos das em no na para pra pro com por pelo pela")
local PRONOME = conjunto("eu você vocês ele ela eles elas")
-- Um recomeço de várias palavras precisa parar numa palavra que pede continuação
local PEDE_MAIS = conjunto("vai vou tem está tá foi quero preciso")
for _, t in ipairs({ ABERTA, ABERTA_MINUSCULA, PRONOME }) do for p in pairs(t) do PEDE_MAIS[p] = true end end
-- "falei com ele ele disse": sem pausa, só é tropeço se o pronome abre a oração
local ABRE_ORACAO = conjunto("que e mas se quando porque aí então como onde enquanto")
local TERCEIRA = conjunto("você vocês ele ela eles elas")
local LISTA = conjunto("e ou")
local NUMERO = conjunto("um uma dois duas três quatro cinco seis sete oito nove dez vinte trinta cem mil")
-- "você não é... É meu pai": aqui o segundo "é" começa outra frase
local ANTES_DO_E = conjunto("não que quem qual onde como quanto quando")
local SOM = conjunto("hm hmm hmmm hum humm hummm uhm uhmm ahn ahnn ãh ãhn ãhm")
-- Só estas mudam de maiúscula para minúscula quando a hesitação some; o resto pode ser nome próprio
local COMUM = conjunto("eu você vocês ele ela a o as os e é que se não mas para pra com de do da no na tudo preciso quero coloque faça")

local MAX = 8
local BORDA = "[%.,;:!%?\"'%(%)]"

-- lower() não conhece acento: À a Þ em UTF-8 soma 0x20 no segundo byte
local function minuscula(s)
  s = s:gsub("[A-Z]", function(c) return string.char(c:byte() + 32) end)
  return (s:gsub("\xC3([\x80-\x96\x98-\x9E])", function(c) return "\xC3" .. string.char(c:byte() + 32) end))
end
local function comecaMaiuscula(s) return s:find("^[A-Z]") ~= nil or s:find("^\xC3[\x80-\x96\x98-\x9E]") ~= nil end
local function comMaiuscula(s)
  if s:find("^[a-z]") then return string.char(s:byte() - 32) .. s:sub(2) end
  if s:find("^\xC3[\xA0-\xB6\xB8-\xBE]") then return "\xC3" .. string.char(s:byte(2) - 32) .. s:sub(3) end
  return s
end
local function comMinuscula(s)
  local n = comecaMaiuscula(s) and (s:byte() < 128 and 1 or 2) or 0
  return minuscula(s:sub(1, n)) .. s:sub(n + 1)
end

-- Cada palavra com o espaço que vem antes, a forma normalizada e o sinal depois ("" , "..." ou outro)
local function palavras(texto)
  local t = {}
  for esp, bruta in texto:gmatch("([ \t\r\n]*)([^ \t\r\n]+)") do
    local s = bruta:gsub("\xE2\x80\xA6", "...")
    local corpo, sinal = s:match("^(.-)(" .. BORDA .. "*)$")
    t[#t + 1] = { esp = esp, bruta = bruta, n = minuscula(corpo), sinal = sinal:find("^%.%.+$") and "..." or sinal }
  end
  return t
end

-- As n palavras a partir de i se repetem logo depois, e a primeira cópia é descartável?
local function repete(t, i, n)
  local fim, sinal = t[i + 2 * n - 1], t[i + n - 1].sinal
  if not fim then return false end
  for k = 0, n - 1 do
    local a, b = t[i + k], t[i + n + k]
    if a.n == "" or a.n ~= b.n or a.n:find("[0-9]") then return false end
    if k < n - 1 and (a.sinal ~= "" or b.sinal ~= "") then return false end
    if k > 0 and b.esp:find("\n") then return false end
  end
  if t[i + n].esp:find("\n") then return false end
  local prim, ult = t[i].n, t[i + n - 1].n
  local maiuscula = comecaMaiuscula(t[i + n].bruta)
  local depois = t[i + 2 * n]
  if n == 1 then
    if sinal == "" and TERCEIRA[prim] then
      local antes = t[i - 1]
      if antes and antes.sinal == "" and not ABRE_ORACAO[antes.n] then return false end
    end
    if sinal == "" then return SECA[prim] and not maiuscula end -- "opção a A" é letra
    if sinal == "," then return PREPOSICAO[prim] and not maiuscula end
    if sinal ~= "..." or not depois then return false end
    if prim == "a" and depois.n == "gente" then return false end
    if prim == "é" and t[i - 1] and ANTES_DO_E[t[i - 1].n] then return false end
    return ABERTA[prim] or (ABERTA_MINUSCULA[prim] and not maiuscula)
  end
  if not depois or not PEDE_MAIS[ult] then return false end
  if sinal == "..." then return true end
  if sinal ~= "" or fim.sinal:find("[%.!%?]") then return false end
  for k = 0, n - 1 do if NUMERO[t[i + k].n] then return false end end -- "dois e dois e dois"
  local seg = t[i + 1].n
  if n == 2 then -- "mais e mais e mais" e "você e você e você" ficam
    return (ABERTA[prim] or PRONOME[prim]) and not (PRONOME[prim] and LISTA[ult] or LISTA[prim] and PRONOME[ult])
  end
  for k = 0, n - 1 do if LISTA[t[i + k].n] then return false end end -- lista dita de propósito
  return not (prim == "o" and seg == "que" or prim == "que" and seg == "é") -- pergunta repetida
end

-- Tira t[i] até t[i+n-1]; a palavra que sobe herda o espaço e a maiúscula ou minúscula do lugar
local function tirar(t, i, n, copia, noMeio)
  local primeira, sobe = t[i], t[i + n]
  if sobe then
    sobe.esp = primeira.esp
    if comecaMaiuscula(primeira.bruta) and not noMeio then sobe.bruta = comMaiuscula(sobe.bruta)
    elseif copia or COMUM[sobe.n] then sobe.bruta = comMinuscula(sobe.bruta) end
  end
  table.move(t, i + n, #t + n, i)
end

-- "Hmm," e "É..." solto: som de quem está pensando
local function tirarSons(t)
  local mudou, i = false, 1
  while i <= #t do
    local p, antes, prox = t[i], t[i - 1], t[i + 1]
    local solto = not antes or antes.sinal ~= "" -- começo de frase ou depois de pausa
    local som = SOM[p.n] and not p.sinal:find("[!%?\"'%(%)]")
    if prox and (som or (p.n == "é" and p.sinal == "..." and solto and prox.n ~= "é")) then
      -- "olha, Hmm, o link": no meio da frase a maiúscula do som não passa adiante
      tirar(t, i, 1, false, som and antes and not antes.sinal:find("[%.!%?:]$") and not prox.bruta:find("^[A-Z]"))
      mudou = true
    elseif som and antes and not prox then
      if antes.sinal == "," then antes.bruta = antes.bruta:sub(1, -2) .. (p.sinal == "," and "" or p.sinal) end
      t[i] = nil
      mudou = true
    else i = i + 1 end
  end
  return mudou
end

local function tirarRepeticoes(t)
  local mudou, i = false, 1
  while i <= #t do
    local achou
    for n = math.min(MAX, (#t - i + 1) // 2), 1, -1 do
      if repete(t, i, n) then achou = n; break end
    end
    if achou then tirar(t, i, achou, true); mudou = true else i = i + 1 end
  end
  return mudou
end

local function limparHesitacao(texto)
  local t = palavras(texto)
  local sons = tirarSons(t)
  if not tirarRepeticoes(t) and not sons then return texto end
  local partes = {}
  for k, p in ipairs(t) do partes[k] = p.esp .. p.bruta end
  return table.concat(partes)
end

-- Se algo falhar, o ditado sai como veio
return function(texto)
  local ok, novo = pcall(limparHesitacao, texto)
  return ok and novo or texto
end
