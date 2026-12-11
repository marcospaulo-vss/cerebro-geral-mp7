#!/usr/bin/env python3
"""Cataloga os comentários bíblicos lidos em áudio no YouTube e monta varredura.json (uma unidade por vídeo)."""
import json, re, subprocess, time
from pathlib import Path

BASE = Path(__file__).resolve().parent
PL = "https://www.youtube.com/playlist?list="

# (obra-slug, obra, autor, lingua, prefixo da tag, canal, playlist, filtro de título ou None)
FONTES = [
 ("matthew-henry-genesis", "Matthew Henry · Comentário de Gênesis", "Matthew Henry", "pt", "MHGN", "Pr. Moisés Câmara", "PLpoTDZpzwLmLL9KAaijFvG4fzgdO1gN3q", None),
 ("matthew-henry-mateus", "Matthew Henry · Comentário de Mateus", "Matthew Henry", "pt", "MHMT", "Pr. Moisés Câmara", "PLpoTDZpzwLmLz7D91HaLESRWF0XZGHDrg", None),
 ("matthew-henry-salmos", "Matthew Henry · Comentário de Salmos", "Matthew Henry", "pt", "MHSL", "Estevão Daniel", "PLHG_FvS5WqYLISIS9l2Cn4UJud8O1bi6c", None),
 ("matthew-henry-diversos", "Matthew Henry · Comentário (trechos)", "Matthew Henry", "pt", "MHDV", "Estevão Daniel", "PLHG_FvS5WqYLIJ_HEirpRqAsnPPyaZR8v", None),
 ("wiersbe-jo", "Wiersbe · Comentário Expositivo de Jó", "Warren W. Wiersbe", "pt", "WBJO", "Estevão Daniel", "PLHG_FvS5WqYJLSCNGEef521WQqyMTs6D6", None),
 ("wiersbe-salmos", "Wiersbe · Comentário Expositivo de Salmos", "Warren W. Wiersbe", "pt", "WBSL", "Estevão Daniel", "PLHG_FvS5WqYL0k6NO3A-9cE9uM8aWqBbz", None),
 ("wiersbe-proverbios", "Wiersbe · Comentário Expositivo de Provérbios", "Warren W. Wiersbe", "pt", "WBPV", "Estevão Daniel", "PLHG_FvS5WqYLJMIqcvBRbD83PyUq6YIGa", None),
 ("wiersbe-eclesiastes", "Wiersbe · Comentário Expositivo de Eclesiastes", "Warren W. Wiersbe", "pt", "WBEC", "Estevão Daniel", "PLHG_FvS5WqYLkIFS7b8GrHl1b3HJLgH6_", None),
 ("wiersbe-lamentacoes", "Wiersbe · Comentário Expositivo de Lamentações", "Warren W. Wiersbe", "pt", "WBLM", "Estevão Daniel", "PLHG_FvS5WqYLtlpWGi6HoGvPsQFhjPvM9", None),
 ("spurgeon-tesouro-de-davi", "Spurgeon · O Tesouro de Davi (Salmos)", "Charles H. Spurgeon", "pt", "TDED", "Estevão Daniel", "PLHG_FvS5WqYL_CxecVGcuPjPX5vsm1Pra", None),
 ("spurgeon-tesouro-de-davi-mc", "Spurgeon · Os Tesouros de Davi (outra leitura)", "Charles H. Spurgeon", "pt", "TDMC", "Pr. Moisés Câmara", "PLpoTDZpzwLmJlDFICqYpvs-5ifi-Z1Vky", None),
 ("lloyd-jones-romanos", "Lloyd-Jones · Romanos (sermões)", "D. Martyn Lloyd-Jones", "pt", "LJRM", "Pr. Moisés Câmara", "PLpoTDZpzwLmLe6DndtTSTnqbmimSFHFS2", None),
 ("lloyd-jones-pregacao-e-pregadores", "Lloyd-Jones · Pregação e Pregadores", "D. Martyn Lloyd-Jones", "pt", "LJPP", "Pr. Moisés Câmara", "PLpoTDZpzwLmKM8JwAJyank5VcRcVC2QS6", None),
 ("hernandes-comentarios-expositivos", "Hernandes Dias Lopes · Comentários Expositivos Hagnos", "Hernandes Dias Lopes", "pt", "HDLC", "Maria Alice Stoppa Audiobook", "PLDgjMOHZIIYeHWwqy_wXamlU2vtj6o90_", None),
 ("calvino-salmos", "Calvino · Comentário de Salmos (trechos)", "João Calvino", "pt", "CVSL", "Claudio Lima", "PLji9H_v7Y0q3-dpx2_DOUoh-Uzn1Vagr_", None),
 ("john-owen-pt", "John Owen · Leituras (A Glória de Cristo)", "John Owen", "pt", "JOPT", "Pr. Moisés Câmara", "PLpoTDZpzwLmLb8n0dHgDFWQQWbmJVQc3l", None),
 ("biblia-thompson-mateus", "Bíblia Thompson · Mateus", "Bíblia Thompson", "pt", "BTMT", "Fernanda Reis: Essência", "PLy2AZg5z5izXqf0Or42bog3DDO7UUhtbz", None),
 ("lloyd-jones-romans-en", "Lloyd-Jones · Romans (sermões originais)", "D. Martyn Lloyd-Jones", "en", "LJRE", "MLJ Trust", "PLvVtziP2bL60NrS17FSioK8ixWLIsvLGz", None),
 ("lloyd-jones-ephesians-en", "Lloyd-Jones · Ephesians (sermões originais)", "D. Martyn Lloyd-Jones", "en", "LJEE", "MLJ Trust", "PLvVtziP2bL61GMfjC0aP4VogSXY5XJwGp", None),
 ("lloyd-jones-preaching-en", "Lloyd-Jones · Preaching and Preachers (palestras originais)", "D. Martyn Lloyd-Jones", "en", "LJPE", "MLJ Trust", "PLvVtziP2bL63NwSaFcYFqBJyl-SG-ydJk", None),
 ("matthew-henry-concise-en", "Matthew Henry · Concise Commentary", "Matthew Henry", "en", "MHCE", "God's Pillars", "PLEowEOsN4juA", r"Concise Commentary"),
 ("librivox-henry-en", "Matthew Henry · Acts e Matthew (LibriVox)", "Matthew Henry", "en", "LVMH", "LibriVox Audiobooks", "PLZ-bKJtH3G7DA4R5XoUAlGy46AVDmy7_l", r"Matthew HENRY"),
 ("librivox-calvin-en", "Calvino · Romanos, Gálatas, Efésios, Filipenses, Colossenses (LibriVox)", "João Calvino", "en", "LVCV", "LibriVox Audiobooks", "PLZ-bKJtH3G7DA4R5XoUAlGy46AVDmy7_l", r"^(A )?Commentary on (the Epistle|St)[^|]*Calvin"),
 ("librivox-luther-en", "Lutero · Gálatas e Gênesis (LibriVox)", "Martinho Lutero", "en", "LVLT", "LibriVox Audiobooks", "PLZ-bKJtH3G7DA4R5XoUAlGy46AVDmy7_l", r"Commentary on .*(Martin )?LUTHER"),
 ("librivox-owen-en", "John Owen · Hebreus 8 (LibriVox)", "John Owen", "en", "LVOW", "LibriVox Audiobooks", "PLZ-bKJtH3G7DA4R5XoUAlGy46AVDmy7_l", r"Hebrews.*Owen"),
 ("librivox-treasury-en", "Spurgeon · The Treasury of David (LibriVox)", "Charles H. Spurgeon", "en", "LVTD", "LibriVox Audiobooks", "PLZ-bKJtH3G7DA4R5XoUAlGy46AVDmy7_l", r"Treasury of David"),
]


def ler_lista(pl, lingua):
    for t in range(3):
        r = subprocess.run(["yt-dlp", "--no-warnings", "--flat-playlist", "-J", "--sleep-requests", "1",
                            "--extractor-args", f"youtube:lang={lingua}", PL + pl], capture_output=True, text=True)
        if r.stdout.strip():
            return json.loads(r.stdout)
        time.sleep(20 * (t + 1))
    print("  falhou:", pl, r.stderr[-160:], flush=True)
    return {}


def main():
    aulas, resumo, vistos, cache = [], [], set(), {}
    for slug, obra, autor, lingua, pre, canal, pl, filtro in FONTES:
        key = (pl, lingua)
        if key not in cache:
            cache[key] = ler_lista(pl, lingua)
        n = 0
        for v in cache[key].get("entries", []):
            if not v or not v.get("duration") or v.get("title") in ("[Private video]", "[Deleted video]"):
                continue
            if filtro and not re.search(filtro, v["title"], re.I):
                continue
            if v["id"] in vistos:
                continue
            vistos.add(v["id"])
            n += 1
            aulas.append({"id": v["id"], "msg_id": v["id"], "tag": f"#{pre}{n:03d}", "ordem": n, "titulo": v["title"],
                          "modulo": obra, "obra": slug, "autor": autor, "lingua": lingua, "canal": canal, "playlist": pl,
                          "url": f"https://www.youtube.com/watch?v={v['id']}", "duration_seconds": int(v["duration"]),
                          "size_bytes": int(v["duration"] * 16000 * 2)})
        h = sum(a["duration_seconds"] for a in aulas if a["obra"] == slug) / 3600
        resumo.append({"obra": slug, "nome": obra, "autor": autor, "lingua": lingua, "canal": canal, "videos": n, "horas": round(h, 1)})
        print(f"{n:4d} vídeos {h:7.1f} h  {obra}", flush=True)
    d = {"fonte": "YouTube", "rotulo": "Comentários bíblicos em áudio", "aulas": aulas, "resumo": resumo,
         "duracao_total_horas": round(sum(a["duration_seconds"] for a in aulas) / 3600, 1),
         "total_tamanho_gb": round(sum(a["size_bytes"] for a in aulas) / 1024 ** 3, 2)}
    (BASE / "varredura.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Total: {len(aulas)} vídeos, {d['duracao_total_horas']} h", flush=True)


if __name__ == "__main__":
    main()
