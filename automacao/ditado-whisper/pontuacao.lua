-- Pontuação e maiúscula dentro do ditado pronto. Só troca a caixa de uma letra ou um ponto por "?"; nunca muda palavra.
-- Cada regra foi contada no histórico; o que não passava de "quase sempre" ficou de fora.
-- Lua 5.4 puro. Não usa %s, %S, %u nem %l: dependem do locale e partem letra acentuada ("à" tem o byte A0).

-- Nenhuma destas é nome próprio depois de vírgula. "E", "O" e "A" ficam de fora ("opção, A")
local MINUSCULA = {}
for p in ("Eu Você Se Mas Aí Que Porque Quando Então"):gmatch("%S+") do MINUSCULA[p] = true end
-- Frase curta que começa assim é sempre pergunta para ele; "tem como" e "dá para" também abrem afirmação
local PERGUNTA = { "^[Vv]ocê consegue ", "^[Cc]onsegue ", "^[Cc]omo é que " }
local MAX_PERGUNTA = 12 -- palavras; frase longa costuma emendar um pedido no fim

local function maiuscula(palavra)
  -- "n8n", "iPhone", link e e-mail ficam como vieram
  if palavra:find("[A-Z0-9@/_]") or palavra:find("%.[a-z0-9]") then return nil end
  if palavra:find("^[a-z]") then return string.char(palavra:byte() - 32) .. palavra:sub(2) end
  if palavra:find("^\xC3[\xA0-\xB6\xB8-\xBE]") then return "\xC3" .. string.char(palavra:byte(2) - 32) .. palavra:sub(3) end
end

local function pergunta(frase)
  if frase:find("[,;:]") or frase:find(" e me ", 1, true) then return false end
  local _, n = frase:gsub("[^ ]+", "")
  if n < 3 or n > MAX_PERGUNTA then return false end
  for _, p in ipairs(PERGUNTA) do if frase:find(p) then return true end end
  return false
end

-- Só o ponto seguido de espaço ou do fim encerra frase (não o de "1.297" nem o de "...")
local function perguntas(linha)
  local saida, de = {}, 1
  for i, sinal, f in linha:gmatch("()([%.!%?]+)()") do
    if f > #linha or linha:sub(f, f) == " " then
      local frase = linha:sub(de, i - 1)
      local continua = linha:find("^ [a-z\xC3]", f) -- minúscula depois do ponto: a frase não acabou ali
      if sinal == "." and not continua and pergunta((frase:gsub("^ +", ""))) then sinal = "?" end
      saida[#saida + 1] = frase .. sinal
      de = f
    end
  end
  return table.concat(saida) .. linha:sub(de)
end

local function pontuar(texto)
  texto = texto:gsub("[^\n]+", perguntas) -- antes das maiúsculas, que dependem do "?"
  -- uma palavra só pode ser termo de busca ou nome de arquivo: fica como o motor deu
  if texto:find(" ", 1, true) then texto = texto:gsub("^[^ \n]+", maiuscula) end
  texto = texto:gsub("([%?!] +)([^ \n]+)", function(sinal, p) local m = maiuscula(p); return m and sinal .. m end)
  texto = texto:gsub("(, )([A-Za-z0-9\xC3\x80-\xBF%-]+)", function(v, p)
    if MINUSCULA[p] then return v .. string.char(p:byte() + 32) .. p:sub(2) end
  end)
  return texto
end

return pontuar
