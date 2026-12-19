-- Módulos de texto sozinhos e cada regra do dicionário passando pelo ajuste de verdade. Frases inventadas: nada do histórico.
-- Módulo novo: acrescente aqui um caso com o que ele deve mudar e outro com o que não pode mudar.
local Sim, C = dofile(TESTES .. "simulador.lua"), dofile(TESTES .. "conferir.lua")
local caso, igual, certo, PASTA = C.caso, C.igual, C.certo, Sim.PASTA
local function cada(lista, f) -- mostra todas as falhas de uma vez
  local erros = {}
  for _, x in ipairs(lista) do local e = f(x); if e then erros[#erros + 1] = e end end
  certo(#erros == 0, #erros .. " de " .. #lista .. ":\n" .. table.concat(erros, "\n", 1, math.min(#erros, 15)))
end
local function partir(s) local l = {}; for x in s:gmatch("[^|\n]+") do l[#l + 1] = x end return l end

caso("emendar.lua", function()
  local emendar = dofile(PASTA .. "emendar.lua")
  cada({ -- trechos, resultado
    { "Preciso disso para.", "fazer o envio.", "Preciso disso para fazer o envio." },
    { "O fluxo de.", "de recuperação.", "O fluxo de recuperação." },
    { "Na lista de...", "do mês.", "Na lista do mês." },
    { "Me manda um…", "uma lista.", "Me manda uma lista." },
    { "Vai acontecer.", "às sete horas.", "Vai acontecer às sete horas." },
    { "Vai ser para.", "Às sete horas.", "Vai ser para às sete horas." },
    { "Envia para.", "Érica e Ângela.", "Envia para Érica e Ângela." },
    { "Não.", "não é isso.", "Não, não é isso." },
    { "Não.", "Não é isso.", "Não. Não é isso." },
    { "Ficou muito.", "muito bom.", "Ficou muito, muito bom." },
    { "Pode enviar.", "Amanhã eu vejo.", "Pode enviar. Amanhã eu vejo." },
    { "Você entendeu?", "que eu falei ontem.", "Você entendeu? Que eu falei ontem." },
    { "Escolhe a opção A.", "A opção B não.", "Escolhe a opção A. A opção B não." },
    { "Faltam 10.", "10 em 10 minutos.", "Faltam 10. 10 em 10 minutos." },
    { "Associa no.", "Eu vou conectar depois.", "Associa no... Eu vou conectar depois." },
    { "Está pronto,", "mas falta a arte.", "Está pronto, mas falta a arte." },
    { "Você vai colocar.", "o link do grupo.", "Você vai colocar o link do grupo." },
    { "", "Oi.", " ", "Tudo bem?", "Oi. Tudo bem?" },
  }, function(x)
    local partes = table.move(x, 1, #x - 1, 1, {})
    local r = emendar(partes)
    if r ~= x[#x] then return table.concat(partes, " + ") .. " -> " .. r end
  end)
  igual(emendar({}), ""); igual(emendar({ "Só um." }), "Só um.")
end)

caso("idioma.lua", function()
  local I = dofile(PASTA .. "idioma.lua")
  cada(partir [[participácia únia štátu súper republicované|Ele tem mais la démocratie.|Se trataba de una casa en la playa|To jest bardzo dobre
Je ne sais pas ce que vous voulez|Non sono sicuro che questo funzioni|Ich weiß nicht|Det er ikke så farligt|I think that we should see the report|Это сообщение|Mañana]],
    function(t) if not I.estrangeiro(t) then return "não percebeu: " .. t end end)
  cada(partir [[Preciso da copy da live com o webhook do n8n e o template aprovado.|O check-in e o check-out ficam no link in bio.|Faz o call to action, o follow up e o upload do backup.
A live é em Los Angeles ou Las Vegas?|Ele escreveu the best of na capa do caderno.|Moro no ES, e o IT de LA cuida do EN.|Se der para fazer, ótimo. Em si, não há problema.|A democracia, o período, a memória, os órgãos e as bênçãos.
É o número 1º, a 2ª opção — “entre aspas” … €10|Político, científico, câmaras, espontâneo, acadêmico, econômico, veículo.|O pré-evento, o pós-estratégico e o pré-aquecimento.|Pode fazê-lo, mandá-las e enviá-los.]],
    function(t) local s, m = I.estrangeiro(t); if s then return "falso (" .. m .. "): " .. t end end)
  certo(not I.estrangeiro(nil) and not I.estrangeiro("\xC3"), "entrada inválida")
end)

caso("hesitacao.lua, numeros.lua e pontuacao.lua", function()
  local function par(arq, lista)
    local f = dofile(PASTA .. arq)
    cada(lista, function(x) local r = f(x[1]); if r ~= x[2] then return arq .. ": " .. x[1] .. " -> " .. r end end)
  end
  par("hesitacao.lua", { { "Quando eu falei com ele ele disse que sim.", "Quando eu falei com ele ele disse que sim." }, { "Já já eu volto.", "Já já eu volto." } })
  par("numeros.lua", { { "vê lá no 8N", "vê lá no n8n" }, { "o prazo final 12/03", "o prazo final 12/03" }, { "a data final 18.32", "a data final 18.32" }, { "o CPL 2 a 3 reais", "o CPL 2 a 3 reais" } })
  par("pontuacao.lua", { { "git status", "Git status" }, { "Tudo certo.", "Tudo certo." } })
end)

caso("aproximado.lua", function()
  local A = dofile(PASTA .. "aproximado.lua")
  cada({ { "Manda no Send Flow.", "Manda no SendFlow." }, { "no sem de flow, tá", "no SendFlow, tá" }, { "no Sender Flow", "no SendFlow" }, { "os números do CD flow", "os números do SendFlow" },
    { "do Rolding total", "do Holding Total" }, { "lá no click-up.", "lá no ClickUp." }, { "na Infovip", "na Infobip" }, { "no Mani Chat", "no ManyChat" }, { "pelo Unichat", "pelo Unnichat" },
    { "no switch, é", "no Switchy, é" }, { "o Zeb Hawk do n8n", "o webhook do n8n" }, { "“Sandy Flow” — já", "“SendFlow” — já" } },
    function(x) local r = A.corrigirNomes(x[1]); if r ~= x[2] then return x[1] .. " -> " .. r end end)
  cada(partir [[o fluxo do centro|um centro de flores|o centro de flor|o centro flor abriu|santa flor|em estado de flow|o workflow|cash flow|user flow|valor total|o gasto total|controle total|hoje total|no chat|mini chat|live chat
clicou|clica aí|clique no app|start up|e-book|facebook|o look|a campanha|ativa a campanha|grupo VIP|info do grupo|o Brasil|ligue lá|a suíte|o nó Switch do n8n|switch case
https://sendflow.com.br/sandyflow|a@sandyflow.com|sandy, flow|click. Up|SendFlow|Wispr Flow|Holding Total|ClickUp|webhook|ação não é pão]],
    function(t) local r = A.corrigirNomes(t); if r ~= t then return "mexeu em " .. t .. " -> " .. r end end)
end)

-- O teste_regras.py confere o arquivo; aqui a regra passa por tudo o que roda depois dela no ditado
local S = Sim.novo()
local regras, termos = {}, {}
for linha in (Sim.ler(PASTA .. "dicionario.txt") .. "\n"):gmatch("[ \t]*([^\r\n]-)[ \t]*\r?\n") do
  if linha ~= "" and linha:sub(1, 1) ~= "#" then
    local a, b = linha:match("^(.-)%s*=>%s*(.*)$")
    if a then
      local orca = a:match("^orca:%s*(.+)$")
      regras[#regras + 1] = { orca or a, (b:gsub("\\n", "\n")), orca ~= nil }
    else termos[#termos + 1] = linha end
  end
end
caso(#regras .. " regras do dicionário dão o texto certo no ditado", function()
  certo(#regras > 0, "nenhuma regra lida")
  cada(regras, function(r)
    local saiu = S.ajustar("Xx " .. r[1] .. " xx.", "Orca")
    if saiu ~= "Xx " .. r[2] .. " xx." then -- só a primeira letra pode vir maiúscula, como no original
      if not (r[1]:find("^%u") and saiu == "Xx " .. r[2]:sub(1, 1):upper() .. r[2]:sub(2) .. " xx.") then return r[1] .. " => " .. r[2] .. ", saiu " .. saiu end
    end
  end)
end)
caso(#termos .. " termos certos não mudam", function()
  cada(termos, function(t) local s = S.ajustar("Xx " .. t .. " xx.", "Orca"); if s ~= "Xx " .. t .. " xx." then return t .. " -> " .. s end end)
end)
caso("regra orca: não vale nos outros apps", function()
  for _, r in ipairs(regras) do
    if r[3] then
      local t = "Xx " .. r[1] .. " xx."
      igual(S.ajustar(t, "Google Chrome"), t)
    end
  end
end)
caso("texto comum passa intacto", function()
  cada(partir [[Bom dia, tudo bem com você?|A reunião ficou para amanhã, depois do almoço.|Não é isso; é aquilo.|Ação, coração, pães e órgãos.|O total do mês foi maior.|Já já eu volto.|Manda o contato do fornecedor.|Às vezes, à noite.]],
    function(t) for _, app in ipairs({ "Orca", "Notas" }) do local s = S.ajustar(t, app); if s ~= t then return t .. " -> " .. s end end end)
end)
return C.fim()
