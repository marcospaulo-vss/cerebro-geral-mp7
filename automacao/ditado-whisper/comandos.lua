-- Comandos falados e atalhos de voz. Lua 5.4 puro, sem dependência do Hammerspoon.
-- Na dúvida o texto fica como foi dito: só vira comando o que não cabe numa frase comum
-- ("crie uma nova linha na planilha" é pedido, não quebra). "Enviar" e "apaga isso" não existem de propósito:
-- ele fala os dois o dia todo como ordem para o Claude.
local C = {}

-- Não usa %w, %s, %a nem lower() no texto: conforme o locale, eles partem "à" e "é" no meio
local LETRA = "0-9A-Za-z\xC3\x80-\xBF"
local INI, FIM = "%f[" .. LETRA .. "]", "%f[^" .. LETRA .. "]"

local function conjunto(s)
  local t = {}
  for p in s:gmatch("[^ \n]+") do t[p] = true end
  return t
end

local function minusculo(s)
  return (s:gsub("[A-Z]", string.lower):gsub("\xC3([\x80-\x9E])", function(c) return "\xC3" .. string.char(c:byte() + 32) end))
end
local function maiusculo(s) -- só a primeira letra
  return (s:gsub("^[a-z]", string.upper):gsub("^\xC3([\xA0-\xBE])", function(c) return "\xC3" .. string.char(c:byte() - 32) end))
end

-- Frase em padrão: ignora maiúscula e aceita vírgula ou ponto entre as palavras ("Atalho, assinatura")
local function padrao(frase)
  local p = frase:gsub("[%^%$%(%)%%%.%[%]%*%+%-%?]", "%%%0")
  p = p:gsub("[A-Za-z]", function(c) return "[" .. c:lower() .. c:upper() .. "]" end)
  p = p:gsub("\xC3([\x80-\x9E\xA0-\xBE])", function(c)
    local b = c:byte() & 0x1F
    return "\xC3[" .. string.char(0x80 + b, 0xA0 + b) .. "]"
  end)
  return INI .. p:gsub("[ \t\n]+", "[ \t\n,%%.]+") .. FIM
end

-- ───── Quebra de linha ─────
-- Antes destas palavras ou depois daquelas, "nova linha" faz parte da frase
local ANTES = conjunto("a o as os um uma à ao na no da do de em e ou cada essa esse esta este nessa nesse nesta neste dessa desse outra outro "
  .. "sua seu minha meu por pela pelo para pra com sem mais que toda todo "
  .. "cria crie criar adiciona adicione adicionar coloca coloque colocar insere insira inserir inclui inclua incluir bota bote botar "
  .. "põe ponha pôr abre abra abrir faz faça fazer tem ter quero precisa preciso começa comece começar pula pule pular usa use usar "
  .. "adicionei criei coloquei inseri entra entrar entrou chega chegar chegou tiver houver")
local DEPOIS = conjunto("da do das dos de na no nas nos em para pra com que entre abaixo acima embaixo vazia vazio é foi fica vai")

local function quebrar(texto, frase, quebra)
  local p, saida, pos = padrao(frase), {}, 1
  while true do
    local a, b = texto:find(p, pos)
    if not a then break end
    local antes, depois = texto:sub(pos, a - 1), texto:sub(b + 1)
    local anterior = antes:match("([" .. LETRA .. "]+)[ \t\n]*$")
    local seguinte = depois:match("^[ \t\n]*([" .. LETRA .. "]+)")
    if (anterior and ANTES[minusculo(anterior)]) or (seguinte and DEPOIS[minusculo(seguinte)]) then
      table.insert(saida, texto:sub(pos, b))
      pos = b + 1
    else
      table.insert(saida, (antes:gsub("[ \t\n,]+$", ""))) -- a vírgula é só a pausa; ponto e interrogação ficam
      table.insert(saida, quebra)
      pos = b + 1 + #depois:match("^[ \t\n,%.:;]*")
      local resto = maiusculo(texto:sub(pos))
      texto = texto:sub(1, pos - 1) .. resto
    end
  end
  table.insert(saida, texto:sub(pos))
  return table.concat(saida)
end

-- ───── Aspas ───── só com o par completo: "abre aspas" sozinho fica escrito e ele vê
local ABRE = { "abre aspas", "abrir aspas", "abra aspas" }
local FECHA = { "fecha aspas", "fechar aspas", "feche aspas" }

local function acharPrimeiro(texto, frases, pos)
  local ma, mb
  for _, f in ipairs(frases) do
    local a, b = texto:find(padrao(f), pos)
    if a and (not ma or a < ma) then ma, mb = a, b end
  end
  return ma, mb
end

local function aspas(texto)
  local pos = 1
  while true do
    local a, b = acharPrimeiro(texto, ABRE, pos)
    if not a then return texto end
    local c, d = acharPrimeiro(texto, FECHA, b + 1)
    local outra = acharPrimeiro(texto, ABRE, b + 1)
    if not c then return texto end
    local dentro = texto:sub(b + 1, c - 1):gsub("^[ \t\n,%.:]+", ""):gsub("[ \t\n,%.]+$", "")
    if dentro == "" or (outra and outra < c) then
      pos = b + 1
    else
      local antes = texto:sub(1, a - 1):gsub("[ \t\n,]+$", "")
      antes = antes .. (antes == "" and "" or " ") .. '"' .. dentro .. '"'
      texto, pos = antes .. texto:sub(d + 1), #antes + 1
    end
  end
end

-- ───── Lista ───── "Número 1, faça X. Número 2, mande Y." vira uma linha por item
local NUMEROS = { um = 1, dois = 2, ["três"] = 3, tres = 3, quatro = 4, cinco = 5, seis = 6, sete = 7, oito = 8, nove = 9, dez = 10 }
-- Item que começa assim fala do número ("número 1 é o do grupo") ou responde a uma lista ("número 1, ok")
local NAO_ITEM = conjunto("é foi era está tá são da do das dos de na no ok sim não e ou a")

local function lista(texto)
  for _, rotulo in ipairs({ "número", "item", "tópico", "passo" }) do
    local marcas, pos, vale = {}, 1, true
    while true do
      local a, b, n = texto:find(padrao(rotulo) .. "[ \t\n]+([" .. LETRA .. "]+)", pos)
      if not a then break end
      local v = n:match("^%d%d?$") and tonumber(n) or NUMEROS[minusculo(n)]
      if v then
        -- toda marca do texto tem de estar na ordem e abrir frase; uma fora do lugar e nada muda
        local antes = texto:sub(1, a - 1)
        if v ~= #marcas + 1 or not (antes:find("^[ \t\n]*$") or antes:find("[,%.:;!%?\n][ \t\n]*$")) then vale = false break end
        table.insert(marcas, { a, b + #texto:sub(b + 1):match("^[ \t\n,%.:;]*") })
      end
      pos = b + 1
    end
    if vale and #marcas >= 2 then
      local linhas = {}
      for i, m in ipairs(marcas) do
        local item = texto:sub(m[2] + 1, marcas[i + 1] and marcas[i + 1][1] - 1 or #texto):gsub("[ \t\n,;]+$", "")
        local primeira = item:match("^[" .. LETRA .. "]+")
        if not item:find("[^ \t\n][ \t\n]+[^ \t\n]") or (primeira and NAO_ITEM[minusculo(primeira)]) then vale = false break end
        if not item:find("[%.!%?].") then item = item:gsub("%.$", "") end
        linhas[i] = i .. ". " .. maiusculo(item)
      end
      if vale then
        local intro = texto:sub(1, marcas[1][1] - 1):gsub("[ \t\n]+$", ""):gsub("[,;]$", ":")
        if intro ~= "" then table.insert(linhas, 1, intro) end
        return table.concat(linhas, "\n")
      end
    end
  end
  return texto
end

-- ───── Atalhos ───── linhas "frase falada => texto pronto" do atalhos.txt
function C.ler(arquivo)
  local atalhos, f = {}, io.open(arquivo, "r")
  if not f then return atalhos end
  for linha in f:lines() do
    local a, b = linha:match("^[ \t\n]*([^# \t\n].-)[ \t\n]*=>[ \t\n]*(.-)[ \t\n]*$")
    if a then table.insert(atalhos, { padrao(a), (b:gsub("\\n", "\n")) }) end
  end
  f:close()
  return atalhos
end

function C.aplicar(texto, atalhos)
  texto = aspas(texto)
  texto = quebrar(texto, "novo parágrafo", "\n\n")
  texto = quebrar(texto, "nova linha", "\n")
  texto = lista(texto)
  -- por último: nada mais mexe no texto pronto, e o ponto que o motor põe no fim não entra num link
  for _, t in ipairs(atalhos or {}) do
    local base = texto
    local function pronto(a) -- "cria o atalho planilha" fala do atalho, não chama
      local anterior = base:sub(1, a - 1):match("([" .. LETRA .. "]+)[ \t\n]*$")
      return not (anterior and ANTES[minusculo(anterior)]) and t[2] or nil
    end
    texto = texto:gsub("()" .. t[1] .. "[%.,]?[ \t\n]*$", pronto)
    if texto == base then texto = texto:gsub("()" .. t[1], pronto) end
  end
  return (texto:gsub("^[ \t\n]+", ""):gsub("[ \t\n]+$", ""))
end

return C
