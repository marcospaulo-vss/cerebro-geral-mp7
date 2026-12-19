#!/usr/bin/env python3
"""Testa o ditado sem tocar no que está aberto. Chamado por rodar.sh; a explicação está lá.

O Lua é o mesmo do Hammerspoon (LuaSkin), carregado em processo à parte. Tudo o que o ditado grava cai numa pasta
temporária, apagada no fim. Com --precisao, sobe um segundo motor, que sai sozinho.
"""
import argparse, ctypes, json, locale, os, pathlib, re, shutil, subprocess, sys, tempfile, threading, time, unicodedata

AQUI = pathlib.Path(__file__).resolve().parent
LUASKIN = "/Applications/Hammerspoon.app/Contents/Frameworks/LuaSkin.framework/LuaSkin"
MOTOR = pathlib.Path.home() / ".local/share/parakeet/parakeet-server"
GRAVACOES = pathlib.Path(os.environ.get("DITADO_TESTES", pathlib.Path.home() / "Documents/ditado-testes"))
TETO = 37  # palavras erradas de 144 nas gravações de novembro, em 19/12/2026; regravou ou melhorou, meça e troque
NUMEROS = {"3": "três", "8": "oito", "9": "nove", "20": "vinte", "dra": "doutora"}


# ───── Lua ─────
def rodar_lua(arquivo, sandbox):
    # O Hammerspoon roda em "C" (o histórico tem os "à" inteiros); em pt_BR.UTF-8, que o Python liga sozinho, %s parte o "à"
    locale.setlocale(locale.LC_ALL, "C")
    lib = ctypes.CDLL(LUASKIN)
    p, i, s = ctypes.c_void_p, ctypes.c_int, ctypes.c_char_p
    lib.luaL_newstate.restype, lib.lua_tolstring.restype = p, s
    lib.luaL_openlibs.argtypes = [p]
    lib.luaL_loadstring.argtypes = [p, s]
    lib.lua_pcallk.argtypes = [p, i, i, i, ctypes.c_ssize_t, p]
    lib.lua_tolstring.argtypes = [p, i, p]
    estado = lib.luaL_newstate()
    lib.luaL_openlibs(estado)
    codigo = f"SANDBOX, TESTES = [[{sandbox}/]], [[{AQUI}/]]\nreturn dofile([[{arquivo}]])"
    falhou = lib.luaL_loadstring(estado, codigo.encode()) or lib.lua_pcallk(estado, 0, 1, 0, 0, None)
    sys.stdout.buffer.write((lib.lua_tolstring(estado, -1, None) or b"") + b"\n")
    return 1 if falhou else 0


def lua(nome, sandbox):
    r = subprocess.run([sys.executable, "-B", __file__, "--lua", str(nome), str(sandbox)], capture_output=True, text=True, errors="replace", timeout=60)
    return r.returncode, r.stdout.strip(), r.stderr.strip()


def suite(nome, sandbox, detalhe):
    try:
        codigo, saida, erro = lua(AQUI / nome, sandbox)
    except subprocess.TimeoutExpired:
        return False, "passou de 60 s: laço sem fim?"
    fim = re.search(r"^FIM (\d+) (\d+)$", saida, re.M)
    if codigo or not fim:  # sem a linha FIM, o arquivo parou no meio
        return False, "não rodou até o fim:\n" + (saida + "\n" + erro).strip()[-1500:]
    feitos, falhas = int(fim[1]), int(fim[2])
    corpo = saida[:fim.start()].rstrip()
    if not detalhe:
        corpo = "\n".join(re.findall(r"^FALHA.*(?:\n {9}.*)*", corpo, re.M))
    return feitos > 0 and falhas == 0, f"{feitos - falhas} de {feitos}" + ("\n" + corpo if corpo else "")


# ───── Dicionário ─────
def dicionario(pasta, sandbox, detalhe):
    regras = pasta / "teste_regras.py"
    limpo = sandbox / "regras"
    (limpo / "teste").mkdir(parents=True)
    for nome in ("dicionario.txt", "atalhos.txt"):
        if (pasta / nome).exists():  # o teste_regras.py não conhece o prefixo "orca: "
            (limpo / nome).write_text(re.sub(r"(?m)^\s*orca:\s*", "", (pasta / nome).read_text()))
    if (pasta / "teste/frases.txt").exists():
        shutil.copy(pasta / "teste/frases.txt", limpo / "teste")
    saidas, ok = [], True
    for args in (["--autoteste"], [str(limpo / "dicionario.txt")]):
        r = subprocess.run([sys.executable, "-B", str(regras), *args], capture_output=True, text=True, timeout=120)
        ok = ok and r.returncode == 0
        linhas = r.stdout.strip().splitlines() + r.stderr.strip().splitlines()[-5:]
        saidas += linhas if detalhe else [l for l in linhas if l.startswith(("FALHA", "ERRO")) or r.returncode and not l.startswith(("ok", "aviso"))]
        resumo = linhas[-1] if linhas else "sem saída"
    return ok, resumo + "".join("\n" + l for l in saidas if l != resumo)


# ───── Precisão ─────
def palavras(texto):
    """Algarismo e por extenso contam como a mesma palavra: é jeito de escrever, não erro de escuta."""
    texto = re.sub(r"(\d+) ?h\b", r"\1 horas", unicodedata.normalize("NFC", texto.lower()))
    return [NUMEROS.get(p, p) for p in re.findall(r"\w+", texto)]


def erros(certo, saiu):
    a, b = palavras(certo), palavras(saiu)
    linha = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        nova = [i]
        for j, y in enumerate(b, 1):
            nova.append(min(linha[j] + 1, nova[j - 1] + 1, linha[j - 1] + (x != y)))
        linha = nova
    return linha[-1], len(a)


def transcrever(wavs):
    """Um motor só para o teste, com o mesmo modelo. O que está aberto não recebe nada."""
    p = subprocess.Popen([MOTOR, "ultra"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    limite = threading.Timer(180, p.kill)
    limite.start()

    def resposta():
        for linha in p.stdout:
            if linha.startswith("{"):
                r = json.loads(linha)
                if "erro" in r:
                    raise RuntimeError("o motor respondeu erro: " + str(r["erro"])[:200])
                return r
        raise RuntimeError("o motor saiu antes de responder")

    try:
        resposta()
        saida = []
        for wav in wavs:
            t = time.time()
            p.stdin.write(f"{wav}\n")
            p.stdin.flush()
            saida.append((resposta()["texto"], time.time() - t))
        return saida
    finally:
        limite.cancel()
        p.kill()
        p.wait()


def precisao(pasta, sandbox, teto):
    frases = [l.strip() for l in (pasta / "teste/frases.txt").read_text().splitlines() if l.strip() and l[0] != "#"]
    wavs = [GRAVACOES / f"{i:02d}.wav" for i in range(1, len(frases) + 1)]
    faltam = [w.name for w in wavs if not w.exists()]
    if faltam or not MOTOR.exists():
        return False, f"faltam gravações em {GRAVACOES}: {', '.join(faltam)}" if faltam else f"falta o motor em {MOTOR}"
    try:
        brutos = transcrever(wavs)
    except RuntimeError as e:
        return False, str(e)
    (sandbox / "brutos.txt").write_text("\n".join(" ".join(t.split()) for t, _ in brutos))
    (sandbox / "ajustar.lua").write_text('local S = dofile(TESTES .. "simulador.lua").novo()\nlocal r = {}\n'
        'for l in io.lines(SANDBOX .. "brutos.txt") do r[#r + 1] = (S.ajustar(l, "Orca"):gsub("\\n", " ")) end\nreturn table.concat(r, "\\n")')
    codigo, saida, _ = lua(sandbox / "ajustar.lua", sandbox)
    prontos = saida.split("\n")
    if codigo or len(prontos) != len(frases):
        return False, "o ajuste do texto falhou:\n" + saida[-800:]
    linhas, errado, total, cru = [], 0, 0, 0
    for i, (frase, texto, (bruto, seg)) in enumerate(zip(frases, prontos, brutos), 1):
        e, n = erros(frase, texto)
        errado, total, cru = errado + e, total + n, cru + erros(frase, bruto)[0]
        linhas.append(f"{i:02d}  {e:2d} de {n}  {seg:.2f} s  {texto}")
    tempos = [s for _, s in brutos]
    return errado <= teto, (f"{errado} palavras erradas de {total}, teto {teto} (sem dicionário e nomes: {cru}); "
                            f"{sum(tempos) / len(tempos):.2f} s por frase\n" + "\n".join(linhas))


def main():
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("--precisao", action="store_true")
    ap.add_argument("--teto", type=int, default=TETO)
    ap.add_argument("--pasta", type=pathlib.Path, default=AQUI.parent)
    ap.add_argument("--detalhe", action="store_true")
    a = ap.parse_args()
    pasta = a.pasta.resolve()
    if not (pasta / "ditado.lua").exists():
        sys.exit(f"não achei o ditado.lua em {pasta}")
    if not os.path.exists(LUASKIN):
        sys.exit("não achei o Lua do Hammerspoon em /Applications")
    sandbox = pathlib.Path(tempfile.mkdtemp(prefix="ditado-teste-")).resolve()
    try:
        for sub in ("ditado", "tmp", "home/Documents/ditado-historico", "home/Library/Application Support/ditado/audios"):
            (sandbox / sub).mkdir(parents=True)
        for f in [*pasta.glob("*.lua"), *pasta.glob("*.txt")]:
            shutil.copy(f, sandbox / "ditado")
        etapas = [
            ("Dicionário", lambda: dicionario(pasta, sandbox, a.detalhe)),
            ("Módulos", lambda: suite("modulos.lua", sandbox, a.detalhe)),
            ("Ditado simulado", lambda: suite("casos.lua", sandbox, a.detalhe)),
        ]
        if a.precisao:
            etapas.append(("Precisão", lambda: precisao(pasta, sandbox, a.teto)))
        falhou = False
        for nome, f in etapas:
            ok, texto = f()
            falhou = falhou or not ok
            print(f"{'ok   ' if ok else 'FALHA'}  {nome}: " + texto.replace("\n", "\n         "), flush=True)
        print("\nFALHOU: não coloque no ar." if falhou else "\nTudo certo.")
        return 1 if falhou else 0
    finally:
        shutil.rmtree(sandbox, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(rodar_lua(*sys.argv[2:]) if sys.argv[1:2] == ["--lua"] else main())
