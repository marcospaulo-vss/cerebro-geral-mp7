-- Espaço entre dois ditados seguidos. O Orca não informa o que há no campo, então acompanha só as teclas:
-- colou algo e ainda não deu Enter, o próximo ditado continua o mesmo texto. Nada do que é digitado fica guardado.
local M = {}
local LIMITE = 180 -- segundos sem tecla, contando a fala: passou disso, trata como texto novo
local ENTER, ENTER_NUM, TAB, ESPACO, APAGAR, ESC = 36, 76, 48, 49, 51, 53
local FOTO = { [20] = true, [21] = true, [23] = true } -- 3, 4 e 5
local campo = nil -- { app, em, colado }: colado = o último caractere do campo encosta no que vier

local function frente()
  local app = hs.application.frontmostApplication()
  return app and app:pid()
end

-- Recebe toda tecla do Mac: só compara códigos, e consulta o app apenas no ⌘V
function M.tecla(evento)
  local cod, f, agora = evento:getKeyCode(), evento:getFlags(), hs.timer.secondsSinceEpoch()
  local mapa = hs.keycodes.map
  if f.cmd and cod == mapa.v then campo = { app = frente(), em = agora, colado = true }; return end
  if not campo then return end
  if cod == ENTER or cod == ENTER_NUM or f.ctrl then campo = nil
  elseif f.cmd then
    -- só copiar, trocar de app e foto da tela deixam o campo como estava; aba nova, desfazer ou ⌘A não
    if not (cod == mapa.c or cod == TAB or f.shift and FOTO[cod]) then campo = nil end
  elseif cod ~= APAGAR and cod ~= ESC then -- Esc cancela o ditado, não o texto do campo
    campo.colado, campo.em = cod ~= ESPACO and cod ~= TAB, agora end
end

-- Texto pronto para colar, com o espaço na frente quando continua o anterior
function M.juntar(texto)
  if not campo or not campo.colado or campo.app ~= frente() or hs.timer.secondsSinceEpoch() - campo.em > LIMITE
    or texto:find("^[%s,%.;:!%?%)]") then return texto end
  return " " .. texto
end

return M
