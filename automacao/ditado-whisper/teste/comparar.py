#!/usr/bin/env python3
"""Compara motores nas frases gravadas: erro por palavra (menor é melhor) e tempo de cada frase.

Uso: comparar.py                      Whisper (precisa do whisper-server ligado)
     comparar.py --parakeet CAMINHO   inclui o Parakeet (caminho do fluidaudiocli)
Se existir wispr.txt na pasta das gravações, entra na comparação, só com erro por palavra.
"""
import argparse, os, pathlib, re, subprocess, time, unicodedata

AQUI = pathlib.Path(__file__).parent
PASTA = pathlib.Path(os.environ.get("DITADO_TESTES", pathlib.Path.home() / "Documents" / "ditado-testes"))


def palavras(texto):
    texto = unicodedata.normalize("NFC", texto.lower())
    return re.findall(r"[\wÀ-ÿ]+", texto)


def erro(ref, hip):
    a, b = palavras(ref), palavras(hip)
    linha = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        nova = [i]
        for j, y in enumerate(b, 1):
            nova.append(min(linha[j] + 1, nova[j - 1] + 1, linha[j - 1] + (x != y)))
        linha = nova
    return linha[-1], len(a)


def whisper(wav):
    prompt = "Ditado em português do Brasil, com vírgulas, pontos e maiúsculas. Termos: " + ", ".join(
        l.strip() for l in (AQUI.parent / "dicionario.txt").read_text().splitlines()
        if l.strip() and not l.startswith("#") and "=>" not in l)
    r = subprocess.run(["curl", "-sS", "--max-time", "60", "http://127.0.0.1:8178/inference", "-F", f"file=@{wav}",
                        "-F", "language=pt", "-F", "response_format=text", "-F", "temperature=0",
                        "--form-string", f"prompt={prompt}"], capture_output=True, text=True, check=True)
    return " ".join(r.stdout.split())


def parakeet(cli):
    def rodar(wav):
        r = subprocess.run([cli, "transcribe", str(wav), "--model-version", "v3"], capture_output=True, text=True)
        achado = re.findall(r"^Final transcription:\s*\n?(.*)$", r.stdout, re.M) or re.findall(r"^Final transcription:\s*(.+)$", r.stdout, re.M)
        return " ".join((achado[-1] if achado else r.stdout.strip().splitlines()[-1]).split())
    return rodar


ap = argparse.ArgumentParser()
ap.add_argument("--parakeet")
args = ap.parse_args()
frases = [l.strip() for l in (AQUI / "frases.txt").read_text().splitlines() if l.strip() and not l.startswith("#")]
for i, frase in enumerate(frases, 1):
    wav = PASTA / f"{i:02d}.wav"
    if wav.exists() and wav.stat().st_size / 32000 < 0.3 * len(palavras(frase)):
        print(f"AVISO: {wav.name} curto demais para a frase; a gravação pode ter cortado a fala")
motores = {"Whisper": whisper}
if args.parakeet:
    motores["Parakeet"] = parakeet(args.parakeet)

totais = {}
for nome, motor in motores.items():
    print(f"\n== {nome}")
    errados = total = tempo = 0
    for i, frase in enumerate(frases, 1):
        wav = PASTA / f"{i:02d}.wav"
        if not wav.exists():
            continue
        t0 = time.time()
        saida = motor(wav)
        dt = time.time() - t0
        e, n = erro(frase, saida)
        errados += e; total += n; tempo += dt
        print(f"{i:02d}  {e}/{n} erros  {dt:4.1f}s  {saida}")
    if total:
        totais[nome] = (errados / total, tempo)

wispr = PASTA / "wispr.txt"
if wispr.exists():
    print("\n== Wispr Flow")
    linhas = [l for l in wispr.read_text().splitlines() if l.strip()]
    errados = total = 0
    for i, (frase, saida) in enumerate(zip(frases, linhas), 1):
        e, n = erro(frase, saida)
        errados += e; total += n
        print(f"{i:02d}  {e}/{n} erros  {saida}")
    if total:
        totais["Wispr Flow"] = (errados / total, None)

print("\n== Resumo")
for nome, (taxa, tempo) in totais.items():
    print(f"{nome}: {taxa:.1%} de palavras erradas" + (f", {tempo:.1f}s no total" if tempo else ""))
