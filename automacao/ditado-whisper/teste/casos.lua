-- Ditado inteiro simulado: tecla, gravação, fila do motor, colagem, histórico e áudios guardados.
local Sim, C = dofile(TESTES .. "simulador.lua"), dofile(TESTES .. "conferir.lua")
local novo, ouvir, caso, igual, certo = Sim.novo, Sim.ouvir, C.caso, C.igual, C.certo
novo() -- se o ditado.lua nem carrega, para aqui com um erro só
local ESC, LETRA_A, DIREITA = 53, 0, 61

-- Trecho fechado no meio de uma amplitude a repete: "p5 p5" conta como uma
local function emOrdem(texto, de, ate)
  local r, ult = {}, nil
  for p in texto:gmatch("p(%d+)") do if p ~= ult then r[#r + 1] = tonumber(p) end; ult = p end
  local esperado = {}
  for i = de, ate do esperado[#esperado + 1] = i end
  igual(r, esperado, "ordem da fala")
end
-- Espaço antes e maiúscula na primeira letra são acabamento, não fala perdida
local function solto(t)
  local r = {}
  for i, x in ipairs(t) do r[i] = x:gsub("^%s+", ""):gsub("^%a", string.lower) end
  return r
end
local function colou(S, esperado, nota) igual(solto(S.colados), solto(esperado), nota or "colado") end
local function avisou(S, parte)
  for _, a in ipairs(S.alertas) do if a:find(parte, 1, true) then return end end
  error({ 'faltou o aviso "' .. parte .. '"' })
end

caso("todos os módulos carregam", function()
  local S = novo()
  local ruim = S.log():match("[^\n]*nao carregou[^\n]*") or S.log():match("[^\n]*falhou ao iniciar[^\n]*")
  certo(not ruim, ruim)
end)
caso("menu abre", function() certo(#novo().menu() > 0, "menu vazio") end)

-- ───── Gestos ─────
caso("segurar, falar e soltar cola uma vez", function()
  local S = novo(); S.dita(3, 900); S.anda(5)
  colou(S, { "p900" })
  igual(S.area(), "ORIGINAL", "área de transferência")
end)
caso("dois toques: mãos livres até o terceiro", function()
  local S = novo()
  S.aperta(); S.fala(0.1, 1); S.solta(); S.fala(0.1, 1); S.aperta(); S.solta()
  S.fala(5, 901); colou(S, {}, "antes do terceiro toque")
  S.aperta(); S.solta(); S.anda(5)
  colou(S, { "p901" })
end)
caso("um toque curto não cola", function() local S = novo(); S.dita(0.1, 900); S.anda(5); colou(S, {}) end)
caso("Esc cancela, e dá para recuperar", function()
  local S = novo(); S.aperta(); S.fala(3, 901)
  certo(S.outraTecla(ESC), "o Esc passou para o app"); S.solta(); S.anda(5)
  colou(S, {}, "depois do Esc")
  S.M.recuperarCancelado(); S.anda(5)
  colou(S, { "p901" }, "recuperado")
end)
caso("⌥ com outra tecla é atalho, não ditado", function()
  local S = novo(); S.aperta(); S.fala(1, 901); certo(not S.outraTecla(LETRA_A), "engoliu a tecla"); S.solta(); S.anda(5); colou(S, {})
end)
caso("comando de voz sem seleção não cola nem usa a nuvem", function()
  local S = novo(); S.aperta(DIREITA); S.fala(2, 901); S.solta(DIREITA); S.anda(5)
  colou(S, {}); igual(S.nuvem, nil, "pedidos à nuvem"); avisou(S, "sem texto selecionado")
end)

-- ───── Nada se perde ─────
caso("fala logo depois de soltar entra", function()
  local S = novo(); S.dita(3, 900); S.fala(0.1, 940); S.fala(0.1, 950); S.anda(5); colou(S, { "p900 p940 p950" })
end)
caso("apertar de novo em seguida: saem os dois, na ordem", function()
  local S = novo(); S.dita(3, 901); S.anda(0.1); S.dita(3, 902); S.anda(5); colou(S, { "p901", "p902" })
end)
caso("o ⌘V do próprio ditado não cancela o seguinte", function()
  local S = novo(); S.dita(3, 901); S.anda(0.05); S.dita(4, 902); S.anda(5); colou(S, { "p901", "p902" })
end)
caso("ditado de 1 min sai inteiro e na ordem", function()
  local S = novo(); S.aperta(); for i = 1, 12 do S.fala(5, 1000 + i) end; S.solta(); S.anda(10)
  igual(#S.colados, 1, "colagens"); emOrdem(S.colados[1], 1001, 1012)
end)
caso("motor lento: trechos continuam na ordem", function()
  local S = novo({ resposta = 5 }); S.aperta(); for i = 1, 15 do S.fala(5, 1000 + i) end; S.solta(); S.anda(60)
  igual(#S.colados, 1, "colagens"); emOrdem(S.colados[1], 1001, 1015)
end)
caso("palavra baixa no meio do silêncio é ouvida", function()
  local S = novo(); S.aperta(); S.fala(5, 1); S.fala(0.6, 300); S.fala(8, 1); S.solta(); S.anda(5); colou(S, { "p300" })
end)
caso("só silêncio: não chama o motor nem cola", function()
  local S = novo(); S.dita(4, 1); S.anda(5); colou(S, {}); igual(S.pedidos, 0, "pedidos")
end)

-- ───── Falhas ─────
caso("ditar antes de o motor carregar", function()
  local S = novo({ espera = 0, carga = 4, whisper = ouvir }); S.dita(2, 901); S.anda(20)
  colou(S, { "p901" }); igual(S.whisper, 0, "chamadas ao Whisper")
end)
caso("motor mudo: o Whisper cobre os dois ditados", function()
  local S = novo({ motor = function() end, whisper = ouvir })
  S.aperta(); S.fala(16, 901); S.fala(3, 902); S.solta(); S.anda(1); S.dita(4, 903); S.anda(90)
  colou(S, { "p901 p902", "p903" })
end)
caso("motor morre no meio: sobe de novo e nada falta", function()
  local S = novo({ motor = function(d, n, o) if n == 1 then o.morre(9) return nil end return ouvir(d) end, whisper = ouvir })
  S.aperta(); for i = 1, 14 do S.fala(5, 900 + i) end; S.solta(); S.anda(60)
  igual(#S.colados, 1, "colagens"); emOrdem(S.colados[1], 901, 914); igual(S.subidas, 2, "vezes que o motor subiu")
end)
caso("um trecho perdido: cola o resto e avisa", function()
  local S = novo({ motor = function(d, n) return n == 1 and "ERRO" or ouvir(d) end })
  S.aperta(); for i = 1, 8 do S.fala(5, 900 + i) end; S.solta(); S.anda(40)
  igual(#S.colados, 1, "colagens"); certo(S.colados[1]:find("p908$"), "perdeu o final: " .. S.colados[1]); avisou(S, "Faltou um pedaço")
end)
caso("tudo falhou: não cola, avisa e permite refazer", function()
  local volta = false
  local S = novo({ motor = function(d) return volta and ouvir(d) or "ERRO" end })
  S.dita(3, 901); S.anda(40); colou(S, {}); avisou(S, "falhou")
  volta = true; S.M.retranscrever(); S.anda(5); colou(S, { "p901" }, "transcrever de novo")
end)
caso("gravador preso é morto e o ditado sai", function()
  local S = novo({ gravadorPreso = true }); S.dita(3, 901); S.anda(6); S.dita(3, 902); S.anda(6)
  colou(S, { "p901", "p902" }); igual(S.mortos, 2, "mortos")
end)
caso("sox falhou: o seguinte grava com o ffmpeg", function()
  local S = novo({ soxQuebrado = true }); S.dita(2, 901); S.anda(5); S.dita(2, 902); S.anda(5)
  igual(S.gravadores, { "sox", "ffmpeg" }); colou(S, { "p902" })
end)
caso("microfone não abre: avisa", function()
  local S = novo({ semMicrofone = true }); S.dita(6, 901); S.anda(5); colou(S, {}); avisou(S, "microfone não abriu")
end)
caso("motor Whisper escolhido no menu", function()
  local S = novo({ settings = { ["ditado.motor"] = "whisper" }, whisper = ouvir }); S.dita(3, 901); S.anda(20)
  colou(S, { "p901" }); igual(S.subidas, 0, "o Parakeet subiu")
end)

-- ───── Colagem ─────
caso("app que lê a área 1 s depois recebe o ditado", function()
  local S = novo({ atraso = 1 }); S.dita(2, 901); S.anda(5); colou(S, { "p901" }); igual(S.area(), "ORIGINAL", "área")
end)
caso("copiar algo logo depois de colar não é desfeito", function()
  local S = novo(); S.dita(2, 901); S.anda(0.9); igual(#S.colados, 1, "colagens"); S.copiar("CÓPIA NOVA"); S.anda(5); igual(S.area(), "CÓPIA NOVA")
end)
caso("colar o último duas vezes devolve a área original", function()
  local S = novo({ atraso = 0.4 }); S.dita(2, 901); S.anda(1.2); S.M.colarUltimo(); S.anda(5)
  colou(S, { "p901", "p901" }); igual(S.area(), "ORIGINAL", "área")
end)

-- ───── Rapidez (relógio virtual; o motor falso responde em 0,25 s) ─────
caso("de soltar a colar, até 0,8 s, curto ou longo", function()
  for _, seg in ipairs({ 3, 80 }) do
    local S = novo(); S.dita(seg, 901); S.anda(10)
    local d = (S.coladoEm[1] or 1e9) - S.soltouEm
    certo(d <= 0.8, string.format("%d s de fala demoraram %.2f s", seg, d))
  end
end)
caso("ajustes de 500 palavras em até 0,1 s de processador", function()
  local S, t = novo(), ("preciso que você organize a lista do grupo e me diga quantas saíram hoje, tá bom? "):rep(33)
  local c = os.clock(); S.ajustar(t, "Orca"); c = os.clock() - c
  certo(c <= 0.1, string.format("levou %.2f s", c))
end)

-- ───── Texto ─────
caso("emenda de trechos sem ponto falso", function()
  local S = novo({ motor = function(_, n) return n == 1 and "Quero organizar os projetos." or "para o ano que vem." end })
  S.dita(40, 900); S.anda(5); colou(S, { "Quero organizar os projetos para o ano que vem." })
end)
caso("outro idioma é refeito no Whisper", function()
  local certoPt = "participação do estado no grupo"
  local S = novo({ motor = function() return "participácia štátu súper no grupo" end, whisper = function() return certoPt end })
  S.dita(3, 901); S.anda(15); colou(S, { certoPt }); igual(S.whisper, 1, "chamadas ao Whisper")
end)
caso("trecho que está sendo refeito não é atropelado pelo final", function()
  local S = novo({ motor = function(_, n) return n == 1 and "Participácia štátu súper no grupo." or "Depois a gente fala." end, whisper = function() return "Participação do estado no grupo." end, demora = 8 })
  S.dita(33, 900); S.anda(20); colou(S, { "Participação do estado no grupo. Depois a gente fala." })
end)
caso("Whisper demorou a refazer: fica o texto do motor", function()
  local S = novo({ motor = function() return "participácia štátu súper no grupo" end, whisper = function() return "tarde demais" end, demora = 60 })
  S.dita(3, 901); S.anda(80); colou(S, { "participácia štátu súper no grupo" })
end)
caso("frase inventada no silêncio some; dentro de um ditado fica", function()
  local frase = "Inscreva-se no canal."
  local S = novo({ motor = function() return frase end }); S.dita(2, 900); S.anda(5); colou(S, {})
  frase = "Na descrição coloque o pedido, inscreva-se no canal, e depois o link do grupo."
  S.dita(2, 900); S.anda(5); colou(S, { frase })
end)
caso("dicionário: palavra inteira, acento, maiúscula e quebra de linha", function()
  local S = novo({ arquivos = { ["dicionario.txt"] = "# nota\nTermo\nMEC => Mac\nóbvil => Óbvio\nLançá => Lança\norca: tabelo => tabela\nduas linhas => a\\nB\n" } })
  for de, para in pairs({ ["A mecânica do MEC."] = "A mecânica do Mac.", ["No óbvil e ÓBVIL"] = "No Óbvio e Óbvio", ["Isso lançá, ok"] = "Isso Lança, ok",
    ["Veja duas linhas"] = "Veja a\nB", ["Óbviloso"] = "Óbviloso" }) do igual(S.ajustar(de), para, de) end
  igual(S.ajustar("O tabelo"), "O tabelo", "regra orca: fora do Orca")
  igual(S.ajustar("O tabelo", "Orca"), "O tabela", "regra orca: no Orca")
end)
caso("barulho em volta: um aviso só; lugar calmo não avisa", function()
  local function avisos(S) local n = 0; for _, a in ipairs(S.alertas) do if a:find("Muito barulho", 1, true) then n = n + 1 end end return n end
  local S = novo(); S.dita(6, 1500); S.anda(3); S.dita(6, 1500); S.anda(3)
  igual(avisos(S), 1, "avisos com barulho")
  S = novo(); S.aperta(); S.fala(2, 900); S.fala(1, 200); S.fala(3, 900); S.solta(); S.anda(3)
  igual(avisos(S), 0, "avisos em lugar calmo")
end)
caso("dois ditados seguidos no mesmo campo não ficam grudados", function()
  local S = novo(); S.dita(2, 901); S.anda(3); S.dita(2, 902); S.anda(3)
  certo(not S.colados[1]:find("^ "), "espaço no primeiro"); igual(#S.colados, 2)
end)

caso("comandos falados e hesitação", function()
  local S = novo()
  igual(S.ajustar("Primeira parte. Novo parágrafo. segunda parte"):match("^(.-)%.?\n"), "Primeira parte", "novo parágrafo")
  certo(S.ajustar("Primeira parte. Novo parágrafo. segunda parte"):find("\n\nSegunda parte"), "novo parágrafo não quebrou")
  certo(S.ajustar("Um item. Nova linha. outro item"):find("[^\n]\nOutro item"), "nova linha não quebrou")
  igual(S.ajustar("Eu, hum, quero isso"):lower():gsub(",", ""), "eu quero isso", "hum")
end)
caso("Cláudio é o Claude só no Orca, e nunca com sobrenome", function()
  local S = novo()
  igual(S.ajustar("Cláudio, abre o link.", "Orca"), "Claude, abre o link.")
  igual(S.ajustar("Cláudio, abre o link.", "Google Chrome"), "Cláudio, abre o link.")
  igual(S.ajustar("Cláudia Souza ligou", "Orca"), "Cláudia Souza ligou")
end)

-- ───── Histórico e áudios ─────
caso("histórico: uma linha com hora, app e texto", function()
  local S = novo(); S.dita(3, 901); S.anda(5)
  local nome = S.arquivos("/ditado%-historico/")[1] or error({ "não gravou o histórico" })
  local h = S.ler("Documents/ditado-historico/" .. nome)
  certo(h:find("%- %*%*%d%d:%d%d:%d%d%*%* · Notas · p901\n"), "linha fora do formato: " .. h)
end)
caso("áudio guardado com a hora da linha do histórico", function()
  local S = novo(); S.dita(3, 901); S.anda(10)
  local dia = S.arquivos("/ditado%-historico/")[1]
  local hora = S.ler("Documents/ditado-historico/" .. dia):match("%*%*([%d:]+)%*%*"):gsub(":", "-")
  igual(S.arquivos("/audios/"), { dia:gsub("%.md$", "") .. "_" .. hora .. ".flac" })
end)
caso("cancelado, comando de voz e guarda desligada não deixam áudio", function()
  local S = novo(); S.aperta(); S.fala(3, 901); S.outraTecla(ESC); S.solta(); S.anda(10); igual(S.arquivos("/audios/"), {}, "cancelado")
  S.aperta(DIREITA); S.fala(2, 901); S.solta(DIREITA); S.anda(10); igual(S.arquivos("/audios/"), {}, "comando")
  S = novo({ settings = { ["ditado.audios"] = false } }); S.dita(3, 901); S.anda(10); igual(S.arquivos("/audios/"), {}, "desligado")
end)
caso("áudio velho sai, recente e arquivo alheio ficam", function()
  local S = novo()
  local p = "Library/Application Support/ditado/audios/"
  for _, n in ipairs({ "2026-01-02_10-00-00.flac", "2026-01-14_10-00-00.flac", "minha-nota.txt" }) do S.criar(p .. n, "x") end
  S.M.audiosGuardados.limpar()
  igual(S.arquivos("/audios/"), { "2026-01-14_10-00-00.flac", "minha-nota.txt" })
end)
-- ───── Saúde no menu ─────
caso("saúde: microfone não abriu e refez depois: não conta como demora", function()
  local opc = {}; local S = novo(opc); S.dita(3, 901); S.anda(5)
  opc.semMicrofone = true; S.dita(1, 901); S.anda(600); S.M.retranscrever(); S.anda(5)
  local h; for _, i in ipairs(S.menu()[1].menu) do h = h or i.title:match("até colar: (.+) s") end
  certo(h and tonumber((h:gsub(",", "."))) < 1, "espera média " .. tostring(h)); certo(S.menu()[1].title == "Tudo certo", S.menu()[1].title)
end)
return C.fim()
