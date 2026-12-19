#!/usr/bin/env python3
"""Testa comandos.lua: casos fixos e replay no histórico (nada além do esperado pode mudar). Roda no Lua do Hammerspoon, sem abri-lo."""
import ctypes, glob, os, re, sys, tempfile, time
AQUI = os.path.dirname(os.path.abspath(__file__))
L = ctypes.CDLL('/Applications/Hammerspoon.app/Contents/Frameworks/LuaSkin.framework/LuaSkin')
P, I = ctypes.c_void_p, ctypes.c_int
L.luaL_newstate.restype = P
for f, a in dict(luaL_openlibs=[P], luaL_loadstring=[P, ctypes.c_char_p], lua_pcallk=[P, I, I, I, ctypes.c_ssize_t, P], lua_tolstring=[P, I, P], lua_settop=[P, I]).items():
    getattr(L, f).argtypes = a
L.lua_tolstring.restype = ctypes.c_char_p
S = L.luaL_newstate(); L.luaL_openlibs(S)
def lua(c):
    if L.luaL_loadstring(S, c.encode()) or L.lua_pcallk(S, 0, 1, 0, 0, None): raise SystemExit(L.lua_tolstring(S, -1, None).decode())
    r = L.lua_tolstring(S, -1, None); L.lua_settop(S, 0); return (r or b'').decode()
def q(s): return '"' + ''.join('\\%03d' % b for b in s.encode()) + '"'
arq = tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False)
arq.write('# atalho antigo => não vale\natalho assinatura => Abraço,\\nMarcos Paulo\natalho página => https://exemplo.com/a%20b\n'); arq.close()
lua(f'C = dofile({q(AQUI + "/comandos.lua")}); A = C.ler({q(arq.name)})'); os.unlink(arq.name)
def ap(t): return lua(f'return C.aplicar({q(t)}, A)')
IGUAL = None
CASOS = [
 # o que o Parakeet escreveu de fato com fala sintética (say), vírgula ou ponto em volta
 ("Bom dia, pessoal, nova linha, a transmissão começa às 8, nova linha, te espero lá.", "Bom dia, pessoal\nA transmissão começa às 8\nTe espero lá."),
 ("Bom dia, pessoal. Nova linha. É hoje? Nova linha. Te espero lá.", "Bom dia, pessoal.\nÉ hoje?\nTe espero lá."),
 ("Primeiro bloco do texto. Novo parágrafo. época de teste.", "Primeiro bloco do texto.\n\nÉpoca de teste."),
 ("Segue a mensagem novo parágrafo o grupo abre amanhã", "Segue a mensagem\n\nO grupo abre amanhã"),
 ("Oi, nova linha, nova linha, tudo bem?", "Oi\n\nTudo bem?"),
 ("Vou à, nova linha, à noite", "Vou à\nÀ noite"), ("ATALHO ASSINATURA", "Abraço,\nMarcos Paulo"),
 ("Quero que você crie uma nova linha na planilha para cada disparo.", IGUAL),
 ("Coloca isso na nova linha da planilha e apaga a antiga.", IGUAL),
 ("Escreve um novo parágrafo, por favor.", IGUAL),
 ("Nova linha na planilha, por favor.", IGUAL), ("Adiciona nova linha, depois salva.", IGUAL),
 ("Pule uma linha, dia 32, outra linha, dia 2.", IGUAL),
 ("Preciso de três coisas. Número 1, faça o template. Número 2, mande o teste. Número 3 agende o disparo.", "Preciso de três coisas.\n1. Faça o template\n2. Mande o teste\n3. Agende o disparo"),
 ("Item 1  revisar a copy. Item 2  conferir o link.", "1. Revisar a copy\n2. Conferir o link"),
 ("Exemplo, número um, abre a live, número dois, manda o link. Depois me avisa.", "Exemplo:\n1. Abre a live\n2. Manda o link. Depois me avisa."),
 ("O número 1 da lista ligou e o número 2 não atendeu.", IGUAL), ("Ok, ah, o número um, ok. Número dois, ok.", IGUAL),
 ("Número 1 é o do grupo. Número 2 é o da lista.", IGUAL), ("Número 1, ok. Número 2, ok, pode fazer.", IGUAL),
 ("Número 4, pode fazer. Número 5, não precisa agora.", IGUAL), ("Número 1, faça isso. Número 3, faça aquilo.", IGUAL),
 ("Manda pelo número 1203, depois pelo número 1410.", IGUAL), ("Número 1, faça o bolo.", IGUAL),
 ("Troca o título por, abre aspas, o encontro é hoje, fecha aspas, e me avisa.", 'Troca o título por "o encontro é hoje", e me avisa.'),
 ("Abre aspas. Quem vem? Fecha aspas.", '"Quem vem?".'),
 ("Troca o botão, abre aspas, quero participar.", IGUAL), ("Coloca entre aspas a frase.", IGUAL),
 ("Atalho, assinatura.", "Abraço,\nMarcos Paulo"), ("Até amanhã. Atalho assinatura.", "Até amanhã. Abraço,\nMarcos Paulo"),
 ("Veja atalho página.", "Veja https://exemplo.com/a%20b"), ("O atalho da assinatura não abriu.", IGUAL), ("Cria o atalho assinatura para mim.", IGUAL), ("Usa o atalho assinatura.", IGUAL),
 ("Toda vez que entrar nova linha, avise.", IGUAL),
 ("Apaga isso. Pode enviar.", IGUAL), ("", IGUAL),
]
ruins = 0
for e, s in CASOS:
    r = ap(e); s = e if s is IGUAL else s
    if r != s: ruins += 1; print("FALHOU", repr(e), "\n  saiu   ", repr(r), "\n  deveria", repr(s))
print(f"{len(CASOS) - ruins} de {len(CASOS)} casos certos")
H = [l.rstrip('\n').split(' · ', 2)[-1].split(' ⟵ ')[-1] if ' ⟵ ' in l else l.rstrip('\n').split(' · ', 2)[-1]
     for f in sorted(glob.glob(os.path.expanduser('~/Documents/ditado-historico/20*.md'))) for l in open(f) if l.startswith('- **')]
H = [re.sub(r'^ditado original: ', '', t).strip() for t in H]
t0 = time.time(); mud = [(t, r) for t in H for r in [ap(t)] if r != t]; dt = time.time() - t0
print(f"histórico: {len(H)} ditados, {len(mud)} mudariam, {dt / max(1, len(H)) * 1000:.2f} ms cada")
if '--ver' in sys.argv:
    for t, r in mud: print('---\n' + t[:700] + '\n>>>\n' + r[:700])
sys.exit(ruins > 0)
