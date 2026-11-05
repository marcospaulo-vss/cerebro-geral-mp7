#!/usr/bin/env python3
"""Grava as frases de teste com o microfone. Os áudios ficam fora do repositório."""
import pathlib, signal, subprocess

AQUI = pathlib.Path(__file__).parent
PASTA = pathlib.Path.home() / "Documents" / "ditado-testes"
PASTA.mkdir(exist_ok=True)
frases = [l.strip() for l in (AQUI / "frases.txt").read_text().splitlines() if l.strip() and not l.startswith("#")]

for i, frase in enumerate(frases, 1):
    sussurro = i > len(frases) - 2
    print(f"\n[{i}/{len(frases)}]{' (SUSSURRANDO)' if sussurro else ''}\n{frase}")
    input("Enter para começar a falar...")
    p = subprocess.Popen(["/opt/homebrew/bin/ffmpeg", "-loglevel", "error", "-y", "-f", "avfoundation", "-i", ":default",
                          "-ar", "16000", "-ac", "1", str(PASTA / f"{i:02d}.wav")])
    input("Enter para terminar...")
    p.send_signal(signal.SIGINT)
    p.wait()
print(f"\nPronto: {PASTA}")
print("Agora abra um bloco de notas, dite as mesmas frases no Wispr Flow, uma por linha, e salve em wispr.txt nessa pasta.")
