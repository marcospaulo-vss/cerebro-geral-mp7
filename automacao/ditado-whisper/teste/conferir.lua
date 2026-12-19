-- Conta os casos. caso(nome, f): f chama igual(), certo() ou diz(); o primeiro que falhar encerra o caso.
local C = { linhas = {}, feitos = 0, falhas = 0 }

local function mostra(v)
  if type(v) ~= "table" then return type(v) == "string" and '"' .. v:gsub("\n", "\\n") .. '"' or tostring(v) end
  local r = {}
  for i, x in ipairs(v) do r[i] = mostra(x) end
  return "[" .. table.concat(r, ", ") .. "]"
end
function C.igual(saiu, esperado, nota)
  if mostra(saiu) ~= mostra(esperado) then error({ (nota and nota .. ": " or "") .. "saiu " .. mostra(saiu) .. ", esperado " .. mostra(esperado) }) end
end
function C.certo(ok, nota) if not ok then error({ nota }) end end
function C.caso(nome, f)
  C.feitos = C.feitos + 1
  local ok, e = xpcall(f, function(e) return type(e) == "table" and e[1] or tostring(e) end)
  if not ok then C.falhas = C.falhas + 1 end
  C.linhas[#C.linhas + 1] = (ok and "ok     " or "FALHA  ") .. nome .. (ok and "" or "\n         " .. e:gsub("\n", "\n         "))
end
-- A última linha prova que o arquivo rodou até o fim
function C.fim() return table.concat(C.linhas, "\n") .. "\nFIM " .. C.feitos .. " " .. C.falhas end
return C
