#!/usr/bin/env python3
"""Testa as trocas do dicionario.txt (e do atalhos.txt, se existir ao lado) antes de irem para o ar.

Uso: teste_regras.py [dicionario.txt]     sai com 1 se alguma troca quebra outra ou estraga texto certo
     teste_regras.py --autoteste          confere o próprio teste com dicionários ruins de propósito

Imita lerRegras/ajustar do ditado.lua: as trocas rodam em ordem, uma vez cada, sobre o texto já trocado.
No Lua a borda (%f[%w] e %f[%W]) só conhece letra sem acento, por isso aqui tudo é feito em bytes.
"""
import os, re, sys

NO_AR = os.path.expanduser("~/orca/cerebro-geral-mp7/automacao/ditado-whisper/dicionario.txt")


def ler(caminho):
    """Devolve (termos, [(errado, certo, linha)]) como o lerRegras do ditado.lua."""
    termos, regras = [], []
    with open(caminho, encoding="utf-8") as f:
        for n, linha in enumerate(f, 1):
            linha = linha.strip(" \t\r\n\v\f")
            if not linha or linha.startswith("#"):
                continue
            m = re.match(r"^(.+?)\s*=>\s*(.*)$", linha)
            if m:
                regras.append((m[1], m[2].replace("\\n", "\n"), n))
            elif "=>" not in linha:
                termos.append(linha)
    return termos, regras


def padrao(errado):
    corpo = b"".join(
        b"[" + c.lower() + c.upper() + b"]" if c.isalpha() else re.escape(c)
        for c in (bytes([b]) for b in errado.encode()))
    # %f[%w] = antes não é alfanumérico e agora é; %f[%W] = antes é e agora não é (fim do texto conta)
    return re.compile(rb"(?<![0-9A-Za-z])(?=[0-9A-Za-z])" + corpo + rb"(?<=[0-9A-Za-z])(?![0-9A-Za-z])")


class Regras:
    def __init__(self, regras):
        self.lista = [(padrao(a), b.encode(), a, b, n) for a, b, n in regras]

    def aplicar(self, texto, passos=None):
        t = texto.encode()
        for p, certo, a, b, n in self.lista:
            novo = p.sub(lambda _: certo, t)
            if passos is not None and novo != t:
                passos.append(f'linha {n} "{a} => {b}"')
            t = novo
        return t.decode("utf-8", "replace")


def testar(termos, regras, frases=()):
    """Devolve (falhas, avisos)."""
    r, falhas, avisos, vistos = Regras(regras), [], [], {}
    caixa_alta = 0

    def caminho(texto):
        p = []
        r.aplicar(texto, p)
        return " e depois ".join(p) or "nenhuma troca"

    mapa = {a.lower(): b.lower() for a, b, _ in regras}
    for a, b, n in regras:
        regra = f'linha {n} "{a} => {b}"'
        chave = a.lower()
        if not (a[0].isascii() and a[0].isalnum() and a[-1].isascii() and a[-1].isalnum()):
            falhas.append(f"{regra}: nunca dispara, porque começa ou termina com acento ou sinal")
            continue
        if not b.strip():
            falhas.append(f"{regra}: a troca apaga o texto")
            continue
        if chave in vistos:
            (avisos if vistos[chave][0] == b else falhas).append(f"{regra}: repete a linha {vistos[chave][1]}")
            continue
        vistos[chave] = (b, n)
        atual, trilha = chave, [chave]
        while mapa.get(atual, atual) != atual and len(trilha) < 50:
            atual = mapa[atual]
            if atual in trilha:
                falhas.append(f"{regra}: laço, {' > '.join(trilha + [atual])}")
                break
            trilha.append(atual)
        # frase em volta: início, meio, pontuação e maiúsculas não podem mudar o resultado
        for molde in ("{}", "abc {} abc", "abc, {}.", "({})"):
            saiu = r.aplicar(molde.format(a))
            if saiu != molde.format(b):
                falhas.append(f'{regra}: saiu "{saiu}" ({caminho(molde.format(a))})')
                break
        else:
            for forma in (a.lower(), a.upper()):
                if r.aplicar(forma) != b:
                    if forma.isascii():
                        falhas.append(f'{regra}: não vale para "{forma}"')
                    else:
                        caixa_alta += 1
        if r.aplicar(b) != b:
            falhas.append(f'{regra}: estraga o texto já certo, "{b}" vira "{r.aplicar(b)}" ({caminho(b)})')

    certos = list(dict.fromkeys(termos + [b for _, b, _ in regras]))
    for t in termos:
        if r.aplicar(t) != t:
            falhas.append(f'termo "{t}" vira "{r.aplicar(t)}" ({caminho(t)})')
    for f in frases:
        if r.aplicar(f) != f:
            falhas.append(f'frase de referência alterada: "{f}" ({caminho(f)})')
    # dois termos certos lado a lado não podem formar, na emenda, o lado errado de uma troca
    if regras:
        for p, _, a, b, n in r.lista:
            if not re.search(r"[\s-]", a):
                continue
            partes = [m.start() for m in re.finditer(r"\s", a)]
            for i in partes:
                esq, dir_ = a[:i].lower(), a[i + 1:].lower()
                e = next((c for c in certos if re.search(r"(?<![0-9a-z])" + re.escape(esq) + "$", c.lower())), None)
                d = next((c for c in certos if re.match(re.escape(dir_) + r"(?![0-9a-z])", c.lower())), None)
                if e and d and r.aplicar(f"{e} {d}") != f"{e} {d}":
                    avisos.append(f'linha {n} "{a} => {b}": também mexe em "{e} {d}"')
    if caixa_alta:
        avisos.append(f"{caixa_alta} trocas com acento não valem se a letra acentuada mudar de maiúscula para minúscula")
    return falhas, avisos


def autoteste():
    casos = [
        ("encadeamento", ["A1 => Bola", "Bola => Casa"], True),
        ("laço", ["Bola => Casa", "Casa => Bola"], True),
        ("cresce a cada uso", ["holding => Holding Total"], True),
        ("estraga termo certo", ["Claude Code", "claude => Claudio"], True),
        ("troca curta come a longa", ["Whisper => Wispr", "Whisper Flow => Wispr Flow X"], True),
        ("acento na borda", ["olá => oi"], True),
        ("chave repetida", ["Inchat => Unnichat", "inchat => ManyChat"], True),
        ("só muda maiúscula", ["n8n", "N8N => n8n"], False),
        ("em ordem, sem conflito", ["Whisper Flow => Wispr Flow", "Esper Flow => Wispr Flow", "Whisper"], False),
        ("sinal de porcentagem", ["cem por cento => 100%"], False),
    ]
    erros = 0
    for nome, linhas, deve in casos:
        termos = [l for l in linhas if "=>" not in l]
        regras = [(*l.split(" => "), i) for i, l in enumerate(linhas, 1) if "=>" in l]
        ok = bool(testar(termos, regras)[0]) == deve
        erros += not ok
        print("ok   " if ok else "ERRO ", nome)
    return erros


def main():
    args = sys.argv[1:]
    if "--autoteste" in args:
        return 1 if autoteste() else 0
    aqui = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dicionario.txt")
    dic = args[0] if args else aqui if os.path.exists(aqui) else NO_AR
    termos, regras = ler(dic)
    pasta = os.path.dirname(os.path.abspath(dic))
    atalhos = os.path.join(pasta, "atalhos.txt")
    if os.path.exists(atalhos):
        regras += ler(atalhos)[1]
    arq = os.path.join(pasta, "teste", "frases.txt")
    frases = [l.strip() for l in open(arq, encoding="utf-8") if l.strip() and l[0] != "#"] if os.path.exists(arq) else []
    falhas, avisos = testar(termos, regras, frases)
    for a in avisos:
        print("aviso:", a)
    for f in falhas:
        print("FALHA:", f)
    print(f"{len(termos)} termos, {len(regras)} trocas, {len(frases)} frases de referência: "
          f"{len(falhas)} falhas, {len(avisos)} avisos")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
