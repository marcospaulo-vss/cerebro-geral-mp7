#!/usr/bin/env python3
"""Grava uma correção no dicionario.txt só depois de conferir. Quem chama é o uso.lua; responde em JSON.

Uso: corrigir.py sugerir ERRADO                              {"sugestao": "SendFlow" ou ""}
     corrigir.py gravar ERRADO CERTO [--orca] [--confirmado] {"estado": "ok" | "risco" | "nao", "motivo", "linha"}
     corrigir.py desfazer "errado => certo"                  tira a linha, se ainda for a última igual
     --dicionario arquivo   usa outro dicionário (teste)
     --destino arquivo      confere com o dicionário, mas grava neste (correções pessoais, fora do repositório)

"nao": brigaria com outra regra ou estragaria texto certo. "risco": a palavra também existe no português,
então só grava com --confirmado. Roda só no Mac e não escreve trecho de ditado em arquivo nenhum.
"""
import datetime as dt, json, os, re, sys
from revisar import NOMES, NO_AR, TERMOS, corretor, ditados, nucleo, parecido, sem_acento
from teste_regras import ler, padrao, testar

DIAS = 30


def tudo(dic, destino=None):
    termos, regras = ler(dic)
    if destino and destino != dic and os.path.exists(destino):
        mais = ler(destino)
        termos, regras = termos + mais[0], regras + mais[1]
    # dicionário lido por uma versão do teste_regras.py que ainda não tira o prefixo
    regras = [(re.sub(r"^orca:\s*(?=\S)", "", a), b, n) for a, b, n in regras]
    pasta = os.path.dirname(os.path.abspath(dic))
    atalhos, frases = (os.path.join(pasta, p) for p in ("atalhos.txt", "teste/frases.txt"))
    if os.path.exists(atalhos):
        regras += ler(atalhos)[1]
    if not os.path.exists(frases):
        return termos, regras, []
    return termos, regras, [l.strip() for l in open(frases, encoding="utf-8") if l.strip() and l[0] != "#"]


def sugerir(errado, dic):
    termos, regras, _ = tudo(dic)
    alvos = {t for t in termos + [nucleo(b) for _, b, _ in regras] + TERMOS if t and t.lower() != errado.lower()}
    nota, alvo = max(((parecido(errado, a), a) for a in sorted(alvos)), default=(0, ""))
    return {"sugestao": alvo if nota >= 0.6 else ""}


def comum(errado, conhece):
    """Todas as palavras existem em português (ou são nome de gente)."""
    ps = re.findall(r"[^\W\d_]+", errado.lower())
    return bool(ps) and all(sem_acento(p) in NOMES or (conhece and conhece(p)) for p in ps)


def gravar(errado, certo, dic, orca=False, confirmado=False, destino=None):
    errado, certo = (re.sub(r"\s+", " ", t).strip() for t in (errado, certo))
    nao = lambda motivo: {"estado": "nao", "motivo": motivo}
    if not errado or not certo:
        return nao("Faltou uma das palavras.")
    if "=>" in errado + certo or errado[0] == "#" or re.match(r"orca:", errado, re.I):
        return nao("Sinais como => e # não podem entrar na correção.")
    if errado == certo:
        return nao("As duas palavras são iguais.")
    termos, regras, frases = tudo(dic, destino)
    for a, b, n in regras:
        if a.lower() == errado.lower():
            return nao(f"Essa troca já existe: {b}." if b == certo else f"O dicionário já troca {a} por {b}.")
    linha = f"{'orca: ' if orca else ''}{errado} => {certo}"
    antes = set(testar(termos, regras, frases)[0])
    novas = [f for f in testar(termos, regras + [(errado, certo, 0)], frases)[0] if f not in antes]
    p = padrao(errado)
    if novas:
        for c in termos + [b for _, b, _ in regras] + frases:
            saiu = p.sub(lambda _: certo.encode(), c.encode()).decode()
            if saiu != c:
                return nao(f"Estragaria o que já sai certo: “{c}” viraria “{saiu}”.")
        return nao(f"Brigaria com outra regra do dicionário. {novas[0]}")
    so_maiuscula = " " in errado and errado.lower() == certo.lower()
    if not confirmado and not so_maiuscula and comum(errado, corretor()):
        usos = [(t.encode(), m) for t in ditados(dt.date.today(), DIAS) for m in p.finditer(t.encode())]
        # frase comum que quase não aparece é erro do motor; palavra solta sempre pede confirmação
        if " " not in errado or len(usos) > 2:
            trecho = lambda t, m: "…" + re.sub(r"^\S*\s|\s\S*$", "", " " + t[max(0, m.start() - 30):m.end() + 30]
                                               .decode("utf-8", "ignore").replace("\n", " ") + " ") + "…"
            return {"estado": "risco", "vezes": len(usos), "linha": linha, "dias": DIAS,
                    "exemplos": [trecho(t, m) for t, m in usos[:3]]}
    with open(destino or dic, "ab+") as f:
        f.seek(0, 2)
        if f.tell():
            f.seek(-1, 2)
            if f.read(1) != b"\n":
                f.write(b"\n")
        f.write((linha + "\n").encode())
    return {"estado": "ok", "linha": linha}


def desfazer(linha, dic):
    linhas = open(dic, encoding="utf-8").read().split("\n")
    for i in range(len(linhas) - 1, -1, -1):
        if linhas[i] == linha:
            del linhas[i]
            with open(dic + ".novo", "w", encoding="utf-8") as f:
                f.write("\n".join(linhas))
            os.replace(dic + ".novo", dic)
            return {"estado": "ok"}
    return {"estado": "nao", "motivo": "A linha não está mais no dicionário."}


def main(args):
    arqs = {"--dicionario": NO_AR, "--destino": None}
    for a in arqs:
        if a in args:
            i = args.index(a)
            arqs[a] = args[i + 1]
            del args[i:i + 2]
    dic, destino = arqs.values()
    marcas = {a for a in args[-2:] if a in ("--orca", "--confirmado")}
    args = [a for a in args if a not in marcas]
    if args[0] == "sugerir":
        return sugerir(args[1], dic)
    if args[0] == "desfazer":
        return desfazer(args[1], destino or dic)
    return gravar(args[1], args[2], dic, "--orca" in marcas, "--confirmado" in marcas, destino)


if __name__ == "__main__":
    print(json.dumps(main(sys.argv[1:])))
