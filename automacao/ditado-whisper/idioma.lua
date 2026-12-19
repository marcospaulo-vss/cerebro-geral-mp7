-- Detector de outro idioma no texto do Parakeet. Lua 5.4 puro, sem hs.*.
--   local Idioma = dofile(PASTA .. "idioma.lua")
--   local sim, motivo = Idioma.estrangeiro(texto)
-- Dispara em três casos:
--   "letra"   letra que o português não usa (š, ñ, å, ē, cirílico...)
--   "acento"  acento impossível em português: dois agudos/circunflexos na palavra, ou antes da antepenúltima sílaba
--   idioma    palavras gramaticais da mesma língua perto uma da outra ("en la casa", "to jest")
-- Uma palavra estrangeira sozinha sem esses sinais ("flujo", "importance") NÃO dispara: refazer 15 a 30 s de áudio
-- por uma palavra custa mais do que conserta. Essas vão no dicionario.txt.
local I = {}

local JANELA = 6 -- palavras seguidas em que os sinais precisam aparecer

local function conjunto(s)
  local c = {}
  for p in s:gmatch("%S+") do c[p] = true end
  return c
end

-- Só palavras que não existem em português nem são jargão de trabalho. Fora de propósito: to, for, in, on, up,
-- off, all, mais, para, das, der, si, no, me, som, este.
local LINGUAS = {
  es = conjunto "el los las la lo del en y una un es muy pero hay con sin su sus mi yo ya también ahora aquí así más qué cómo cuando donde hacer hace hecho tiene tienen puede pueden gracias bueno entonces nosotros ustedes usted eso esto fue son había estaba volver trabajo",
  fr = conjunto "le la les du est et dans pour avec vous nous je ce cette ces une un sont qui pas sur ne il elle mon votre notre être fait très",
  it = conjunto "il lo la le gli di che per non sono una un della dello delle nel nella con mi ti questo questa anche perché più è ma io siamo hanno molto",
  en = conjunto "the of and is are was were you your this that these those with from have has had what when where which will would should could they we our my his her let see there their been but not because how who it i it's i'm don't let's",
  de = conjunto "die und ist nicht ein eine einen mit für auf ich sie wir zu von den dem auch wie aber sind",
  nordico = conjunto "det og jeg ikke er på til har med av är och inte att en ett den",
  eslavo = conjunto "to jest nie się że jak czy bardzo je není jsem som sa pre ako ktoré ale",
  nl = conjunto "het een niet ik zijn voor met dat van de wij maar ook",
  ro = conjunto "și sunt pentru în că cu din ale mai nu",
}
-- Existem em português ou no trabalho: só somam se houver outra palavra da língua que não esteja aqui
local FRACAS = {
  es = conjunto "y mi un cuando donde son",
  fr = conjunto "ne un fait",
  it = conjunto "per di con mi ti un ma io",
  en = conjunto "i it my not how",
  de = conjunto "die von den",
  nordico = conjunto "med en den er",
  eslavo = conjunto "to je som sa pre ale",
  nl = conjunto "de van met voor dat een",
  ro = conjunto "cu mai nu din ale",
}
-- Quantos sinais na janela. Inglês pede 3 porque o trabalho tem "out of the box", "end of the day"
local MINIMO = { en = 3, de = 2, nl = 3, ro = 3 }

-- Nomes próprios e expressões que passariam pela regra das palavras
local NOMES = { "los angeles", "las vegas", "la casa de papel", "el salvador", "del rey", "buenos aires",
  "punta del este", "la paz", "el niño", "state of the art", "out of the box" }

-- Letra minúscula (número Unicode); só o que interessa aqui: ASCII e Latin-1
local function minuscula(c)
  if (c >= 65 and c <= 90) or (c >= 0xC0 and c <= 0xDE and c ~= 0xD7) then return c + 32 end
  return c
end

local PT = {} -- á à â ã ç é ê í ó ô õ ú ü
for _, c in utf8.codes("áàâãçéêíóôõúü") do PT[c] = true end
local FECHADO = {} -- agudo e circunflexo, que marcam a sílaba tônica
for _, c in utf8.codes("áâéêíóôú") do FECHADO[c] = true end
local VOGAL = {}
for _, c in utf8.codes("aeiouáàâãéêíóôõúü") do VOGAL[c] = true end

-- Letra fora do português. Acento solto (U+0300 a U+036F), ª, º, aspas, travessão e emoji não contam
local function letraDeFora(c)
  if c < 0xC0 or c == 0xD7 or c == 0xF7 then return false end
  if c <= 0xFF then return not PT[minuscula(c)] end
  return c <= 0x24F                         -- latim estendido: š ă ē ł ő
    or (c >= 0x370 and c <= 0x1FFF)         -- grego, cirílico, árabe, hebraico, vietnamita...
    or (c >= 0x3040 and c <= 0x9FFF)        -- japonês e chinês
    or (c >= 0xAC00 and c <= 0xD7A3)        -- coreano
end

local function ehLetra(c)
  return (c >= 65 and c <= 90) or (c >= 97 and c <= 122) or (c >= 0xC0 and c <= 0x24F and c ~= 0xD7 and c ~= 0xF7)
end

-- "démocratie", "Généraux": acento onde a ortografia do português não deixa
local function acentoImpossivel(letras)
  local acentos, grupos, naVogal = 0, 0, false
  for _, c in ipairs(letras) do
    if FECHADO[c] then
      acentos, grupos, naVogal = acentos + 1, 0, true
    elseif VOGAL[c] then
      if not naVogal then grupos = grupos + 1 end
      naVogal = true
    elseif c == 45 then -- cada parte do hífen tem a sua tônica: pré-evento, pós-estratégico
      acentos, grupos, naVogal = 0, 0, false
    else
      naVogal = false
    end
    if acentos >= 2 or (acentos == 1 and grupos >= 3) then return true end
  end
  return false
end

function I.estrangeiro(texto)
  if type(texto) ~= "string" or not utf8.len(texto) then return false end
  local palavras, letras, maiusculas = {}, {}, 0
  local impossivel
  local function fechar()
    if #letras == 0 then return end
    local p = utf8.char(table.unpack(letras))
    -- sigla (ES, LA, IT) não é palavra; "I" e "Y" sozinhos passam
    if #letras > 1 and maiusculas == #letras then p = "" end
    if p ~= "" and not impossivel and #letras <= 40 and acentoImpossivel(letras) then impossivel = p end
    palavras[#palavras + 1] = p
    letras, maiusculas = {}, 0
  end
  local pendente -- hífen ou apóstrofo só entra se vier letra depois: check-in e don't são uma palavra
  for _, c in utf8.codes(texto) do
    if letraDeFora(c) then return true, "letra " .. utf8.char(c) end
    if ehLetra(c) then
      if pendente then letras[#letras + 1] = pendente; maiusculas = maiusculas + 1; pendente = nil end
      local m = minuscula(c)
      if m ~= c then maiusculas = maiusculas + 1 end
      letras[#letras + 1] = m
      if #letras >= 60 then fechar() end
    elseif #letras > 0 and not pendente and (c == 45 or c == 39 or c == 0x2019) then
      pendente = c == 0x2019 and 39 or c
    else
      pendente = nil
      fechar()
    end
  end
  fechar()
  if impossivel then return true, "acento " .. impossivel end

  local frase = " " .. table.concat(palavras, " ") .. " "
  for _, n in ipairs(NOMES) do frase = frase:gsub(" " .. n .. " ", " . ") end
  palavras = {}
  for p in frase:gmatch("%S+") do palavras[#palavras + 1] = p end

  for lingua, lista in pairs(LINGUAS) do
    local minimo = MINIMO[lingua] or 2
    if lingua == "en" and #palavras <= 6 then minimo = 2 end -- "Let me see professional"
    local pos = {}
    for i, p in ipairs(palavras) do
      if lista[p] then
        pos[#pos + 1] = i
        local primeiro = pos[#pos - minimo + 1]
        if primeiro and i - primeiro < JANELA then
          local fortes = 0
          for k = #pos - minimo + 1, #pos do if not FRACAS[lingua][palavras[pos[k]]] then fortes = fortes + 1 end end
          if fortes > 0 then return true, lingua .. " " .. table.concat(palavras, " ", primeiro, i) end
        end
      end
    end
  end
  return false
end

return I
