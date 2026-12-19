#!/usr/bin/env python3
"""Confere se a pasta do ditado pode ir para o GitHub. Rode antes do commit: python3 conferir_repo.py

Acusa telefone, e-mail, CPF, chave, áudio e frase copiada do histórico de ditados.
Mostra só o arquivo, a linha e o motivo, nunca o conteúdo. Sai com 1 se achar algo. Sem rede.
"""
import glob, os, re, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
HISTORICO = os.path.expanduser("~/Documents/ditado-historico/")
SEGUIDAS = 7  # palavras iguais em sequência para contar como trecho de ditado
PADROES = {
    "telefone": r"(?<![\w.])(?:(?:\+?55)?[1-9]{2}9\d{8}|(?:\+?55[ -]?)?\(?[1-9]{2}\)?[ -]?9?\d{4}-\d{4})(?![\w.])",
    "e-mail": r"[\w.+-]+@[\w-]+\.[a-z]{2,}",
    "CPF": r"(?<!\d)\d{3}\.\d{3}\.\d{3}-\d{2}(?!\d)",
    "chave": r"sk-ant-[\w-]{20}|AKIA[0-9A-Z]{16}|gh[po]_\w{30}|AIza[\w-]{35}|xox[bp]-\w{8}|eyJ[\w-]{20,}\.[\w-]{20,}",
}
PROIBIDOS = re.compile(r"\.(wav|pcm|flac|mp3|m4a|log|parcial)$|(^|/)(revisao.*|\d{4}-\d\d-\d\d|dicionario-pessoal)\.(md|txt)$")


def palavras(t):
    return re.findall(r"\w+", t.lower())


def sequencias(t):
    p = palavras(t)
    return {tuple(p[i:i + SEGUIDAS]) for i in range(len(p) - SEGUIDAS + 1)}


def conferir(pasta=AQUI, historico=HISTORICO):
    ditos = set()
    for arq in glob.glob(historico + "????-??-??.md"):
        with open(arq, encoding="utf-8") as f:
            for l in f:
                p = l.split(" · ", 2)
                if l.startswith("- **") and len(p) == 3:
                    ditos |= sequencias(p[2])
    # o que está no git e o que entraria com "git add"
    nomes = subprocess.run(["git", "-C", pasta, "ls-files", "-z", "--cached", "--others", "--exclude-standard", "."],
                           capture_output=True, text=True, check=True).stdout.split("\0")
    # as frases de teste que já estão no git foram ditadas de propósito e não são conversa
    teste = subprocess.run(["git", "-C", pasta, "grep", "-h", "", "HEAD", "--", "teste"], capture_output=True, text=True).stdout
    for l in teste.split("\n"):
        ditos -= sequencias(l)
    achados = []
    for nome in sorted(set(filter(None, nomes))):
        if PROIBIDOS.search(nome):
            achados.append((nome, 0, "arquivo que não pode subir"))
            continue
        try:
            with open(os.path.join(pasta, nome), encoding="utf-8") as f:
                linhas = f.read().split("\n")
        except (UnicodeDecodeError, FileNotFoundError):
            continue
        for n, l in enumerate(linhas, 1):
            achados += [(nome, n, motivo) for motivo, p in PADROES.items() if re.search(p, l)]
            if sequencias(l) & ditos:
                achados.append((nome, n, "trecho igual ao de um ditado"))
    return achados


if __name__ == "__main__":
    achados = conferir()
    for nome, n, motivo in achados:
        print(f"{nome}:{n}: {motivo}")
    print("Pode subir." if not achados else f"{len(achados)} para conferir antes de subir.")
    sys.exit(bool(achados))
