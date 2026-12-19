-- Conserta números, horas, datas e siglas com número que o motor escreve quebrado. Lua 5.4 puro.
-- Cada regra nasceu de um erro visto no histórico e só vale com contexto: na dúvida, o texto fica como veio.

-- Finais dos números de envio da casa. "final 12.03" e "final de 18h32" só viram 1203 e 1832 por estarem aqui.
-- Número novo? Acrescente o final.
local FINAIS = {}
for f in ("0272 0511 0541 1153 1203 1223 1410 1832 1864 2536 2976 3994 4695 5005 5975 6247 6536 6933 9725"):gmatch("%d+") do FINAIS[f] = true end

local HORA = { uma = 1, duas = 2, ["três"] = 3, quatro = 4, cinco = 5, seis = 6, sete = 7, oito = 8, nove = 9, dez = 10, onze = 11, doze = 12 }
local MESES = {}
for m in ("janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro"):gmatch("%S+") do MESES[m] = true end

-- Fim de número: não é o começo de "1,50", "1.200", "1h", "1%", nem dinheiro ou quantidade ("CPL 3 reais")
local function quantia(resto)
  return resto:find("^[%w%%/]") or resto:find("^[%.,:]%d") or resto:find("^%s*%%")
    or resto:find("^%s+reais") or resto:find("^%s+real%f[%W]") or resto:find("^%s+centavos") or resto:find("^%s+mil%f[%W]") or resto:find("^%s+por cento") or resto:find("^%s+d[eo]l")
end
-- "CPL 2 a 3 reais", "CPL 4 e 50 centavos": aqui CPL é custo por lead, não a fase
local function custo(resto)
  local perto = resto:match("^[^%.;!%?\n]*"):sub(1, 25)
  return quantia(resto) or perto:find("rea[il]") or perto:find("centavo") or perto:find("conto")
end
-- "prazo final 12/03" e "valor final 12,23" não são telefone
local NAO_TELEFONE = {}
for p in ("prazo data dia valor preço custo nota total resultado placar saldo orçamento"):gmatch("%S+") do NAO_TELEFONE[p] = true end
-- Depois de uma hora vem pausa, fim ou "da noite"; "às 7 e 30 pessoas" não é hora
local function fechaHora(resto)
  return resto == "" or resto:find("^[%.,;!%?]%s") or resto:find("^[%.,;!%?]$") or resto:find("^%s+da%s+manh") or resto:find("^%s+da%s+tarde") or resto:find("^%s+da%s+noite")
end
local function dataValida(d, m) d, m = tonumber(d), tonumber(m); return d >= 1 and d <= 31 and m >= 1 and m <= 12 end

-- gsub em que a função também recebe o que vem depois do achado
local function trocar(t, padrao, f)
  return (t:gsub(padrao .. "()", function(...)
    local a = { ... }
    local fim = table.remove(a)
    return f(t:sub(fim), table.unpack(a))
  end))
end

local function corrigir(texto)
  if not texto:find("%d") and not texto:find("e meia", 1, true) then return texto end
  local t = " " .. texto -- o espaço na frente faz "começo do texto" valer como começo de palavra

  -- n8n sem a primeira letra ou com outra
  t = t:gsub("(%s)[Mm]?8[Nn]%f[^%w\xC3\x80-\xBF]", "%1n8n")

  -- fases da contagem: "Falton 3", "Falcon 3", "Faltão 5", "falta um 4." → Faltam N
  for _, p in ipairs({ "([Ff])alton", "([Ff])alcon", "([Ff])altão" }) do
    t = trocar(t, "(%s)" .. p .. " ([1-7])%f[%D]", function(resto, e, f, n) if not quantia(resto) then return e .. f .. "altam " .. n end end)
  end
  t = t:gsub("(%s[Ff])alta um ([2-7])([%.,]%s)", "%1altam %2%3")

  -- siglas: CPL 1 → CPL1, HT 34 → HT34, Live2 → Live 2
  local lista = select(2, t:gsub("%sCPL é [1-5]%f[%D]", "")) > 1
  t = trocar(t, "(%sCPL) é ([1-5])", function(resto, sigla, n)
    if custo(resto) then return end
    if lista or resto:find("^, [1-5]%f[%D]") or resto:find("^ e [1-5]%f[%D]") then return sigla .. n end
  end)
  t = trocar(t, "(%sCPL) ([1-5])", function(resto, sigla, n) if not custo(resto) then return sigla .. n end end)
  t = trocar(t, "(%sHT) (%d%d)", function(resto, sigla, n) if not quantia(resto) then return sigla .. n end end)
  t = trocar(t, "(%s[Ll]ive)(%d)", function(resto, l, n) if resto == "" or resto:find("^[%s,;!%?]") or resto:find("^%.%s") or resto == "." then return l .. " " .. n end end)

  -- final de telefone partido: "final 29,76", "final 18/64", "final de 18h32"
  local function final(resto, palavra, antes, a, b)
    if NAO_TELEFONE[(palavra:gsub("[A-Z]", string.lower))] then return end
    antes = palavra .. antes
    if FINAIS[a .. b] and not quantia(resto) then return antes .. a .. b end
  end
  t = trocar(t, "([%w\x80-\xFF]*)(%s[Ff]inal )(%d%d)[%.,/h ](%d%d)", final)
  t = trocar(t, "([%w\x80-\xFF]*)(%s[Ff]inal )de (%d%d)h(%d%d)", final)
  if t:find("%s[Ff]inal %d%d%d%d%f[%D]") then
    t = trocar(t, "(%s)(%d%d)/(%d)/(%d)", function(resto, e, a, b, c)
      if FINAIS[a .. b .. c] and not resto:find("^[%w/]") then return e .. a .. b .. c end
    end)
  end

  -- horas: "para as 7 e 5." → 7h05; "às sete e meia" → às 7h30; "à 9h30" → às 9h30
  for _, p in ipairs({ "(%sàs )", "(%spara as )", "(%sumas )" }) do
    t = trocar(t, p .. "(%d%d?) e (%d%d?)", function(resto, antes, h, m)
      h, m = tonumber(h), tonumber(m)
      if h <= 23 and m <= 59 and (m >= 25 or (m == 5 and h > 5)) and fechaHora(resto) then return antes .. h .. string.format("h%02d", m) end
    end)
    t = trocar(t, p .. "([%a\xC3\xAA]+) e meia", function(resto, antes, h)
      if HORA[h] and fechaHora(resto) then return antes .. HORA[h] .. "h30" end
    end)
  end
  t = t:gsub("(%s)à (%d%d?h)", function(e, h) if h ~= "1h" and h ~= "01h" then return e .. "às " .. h end end)

  -- datas: "07 barra 12", "09 do11", "0,9 do 12", "dia 6. de janeiro"
  t = trocar(t, "(%s)(%d%d?) barra (%d%d?)", function(resto, e, d, m) if dataValida(d, m) and not quantia(resto) then return e .. d .. "/" .. m end end)
  t = trocar(t, "(%s)(%d%d?) do(%d%d?)", function(resto, e, d, m) if dataValida(d, m) and not quantia(resto) then return e .. d .. " do " .. m end end)
  for _, p in ipairs({ "(%sa )", "(%saté )", "(%sdia )", "(%s[Ll]ive )" }) do -- "subiu 0,5 do 10" é decimal
    t = trocar(t, p .. "0,([1-9]) do (%d%d?)", function(resto, e, d, m) if dataValida(d, m) and not quantia(resto) then return e .. "0" .. d .. " do " .. m end end)
  end
  t = t:gsub("(%sdia %d%d?)%. de ([%l\xC3\xA7]+)", function(d, m) if MESES[m] then return d .. " de " .. m end end)

  t = t:gsub("(%s10 em )dez( minutos)", function(a, b) return a .. "10" .. b end)
  return t:sub(2)
end

return corrigir
