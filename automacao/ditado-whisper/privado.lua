-- Privacidade do ditado: o que não deve ficar registrado e o que não precisa continuar no disco.
-- Nunca apaga histórico. Uso: iniciar() ao carregar e agora() antes de registrar um ditado.

local P = {}

local PAUSA = 15 * 60        -- segundos do "Não registrar" do menu
local PCM_DURA = 24 * 3600   -- gravação temporária: folga para "Transcrever de novo" se o motor falhar
local LOG_MAX = 512 * 1024   -- bytes do log técnico que sobram ao carregar
local ate = 0

local function campoDeSenha(app)
  local ok, sub = pcall(function()
    local sistema = hs.axuielement.systemWideElement()
    sistema:setTimeout(0.1)
    local foco = sistema:attributeValue("AXFocusedUIElement")
    return foco and foco:attributeValue("AXSubrole")
  end)
  if ok and sub == "AXSecureTextField" then return true end
  -- Navegador nem sempre informa o campo, mas liga a entrada segura do macOS. Só vale se quem ligou foi o app
  -- da frente: outro programa pode deixá-la presa, e aí o histórico pararia sem motivo
  local ok2, ligada = pcall(hs.eventtap.isSecureInputEnabled)
  if not ok2 or not ligada or not app then return false end
  local saida = hs.execute("/usr/sbin/ioreg -n Root -d 1 -w 0") or ""
  return tonumber(saida:match('"kCGSSessionSecureInputPID"%s*=%s*(%d+)')) == app:pid()
end

-- "pausa", "senha" ou nil
function P.agora(app)
  if os.time() < ate then return "pausa" end
  local ok, senha = pcall(campoDeSenha, app) -- um erro aqui não pode segurar a colagem
  return ok and senha and "senha" or nil
end

-- Versões antigas escreviam o ditado no log: tira o texto e deixa a hora, o app e o tamanho
function P.limparLog(arq)
  local f = io.open(arq, "r")
  if not f then return end
  local antes = f:read("a")
  f:close()
  local linhas, dentro = {}, false
  for linha in antes:gmatch("([^\n]*)\n") do
    local hora = linha:find("^%d%d:%d%d:%d%d ")
    if hora then
      local ini, texto = linha:match("^(%S+ colando em .- : )(.*)$")
      dentro = ini ~= nil and not texto:find("^%d+ letras$")
      if dentro then linha = ini .. (utf8.len(texto) or #texto) .. " letras" end
      linha = linha:gsub("^(%S+ outro idioma: %S+) [^|]*|", "%1 |")
    end
    if hora or not dentro then table.insert(linhas, linha) end -- ditado com quebra de linha continua na linha de baixo
  end
  local depois = table.concat(linhas, "\n") .. (#linhas > 0 and "\n" or "")
  if #depois > LOG_MAX then depois = depois:sub(-LOG_MAX):gsub("^[^\n]*\n", "") end
  if depois == antes then return end
  f = io.open(arq, "w")
  if f then f:write(depois); f:close() end
end

function P.limparTemporarios(tmp)
  local velhos = {}
  for nome in hs.fs.dir(tmp) do
    if nome:find("^ditado%-%d+%.pcm$") or nome:find("^ditado%-pedido%-%d+%.wav$") then
      local quando = hs.fs.attributes(tmp .. nome, "modification")
      if quando and os.time() - quando > PCM_DURA then table.insert(velhos, tmp .. nome) end
    end
  end
  for _, arq in ipairs(velhos) do os.remove(arq) end
  return #velhos
end

function P.itensMenu()
  local ligada = os.time() < ate
  return {
    { title = ligada and os.date("Sem registrar até %H:%M (clique para voltar a registrar)", ate)
        or "Não registrar os próximos " .. PAUSA // 60 .. " min (histórico e áudio)", checked = ligada, fn = function()
      ate = ligada and 0 or os.time() + PAUSA
      hs.alert.show(ligada and "Os ditados voltam a ficar registrados"
        or "Por " .. PAUSA // 60 .. " min, os ditados só são colados: nada no histórico nem nos áudios", 2.5)
    end },
  }
end

function P.iniciar(opcoes)
  P.limparLog(opcoes.log)
  os.execute("/bin/chmod 600 '" .. opcoes.log .. "' 2>/dev/null; /bin/chmod 700 '" .. opcoes.historico .. "' '"
    .. os.getenv("HOME") .. "/Documents/ditado-testes' 2>/dev/null")
  P.limparTemporarios(opcoes.tmp)
  P.relogio = hs.timer.doEvery(3600, function() P.limparTemporarios(opcoes.tmp) end)
end

return P
