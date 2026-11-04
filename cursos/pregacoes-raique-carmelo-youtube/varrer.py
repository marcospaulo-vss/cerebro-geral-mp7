#!/usr/bin/env python3
"""Cataloga as pregações do Pr. Raique Carmelo no canal Get Church TV.

--titulos    : nome no título; grava varredura.json (roda uma vez, em primeiro plano).
--descricoes : confere a descrição dos demais vídeos; grava candidatos.json, que o processar_raique.py incorpora.
"""
import argparse, concurrent.futures as cf, json, os, re, subprocess, time
from pathlib import Path

BASE = Path(__file__).resolve().parent
CANAL = "https://www.youtube.com/@Getchurchtv"
NOME = re.compile(r"ra[iy]que|carmelo", re.I)
NOME_DESC = re.compile(r"ra[iy]que", re.I)
DURACAO_MINIMA = 600  # abaixo de 10 min é corte ou Short, não pregação
BLOQUEIO = "bloqueio"
VARREDURA, CANDIDATOS = BASE / "varredura.json", BASE / "candidatos.json"


def gravar(arq, dados):
    tmp = arq.with_suffix(".tmp")
    tmp.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, arq)


def listar():
    vistos = {}
    for aba in ("videos", "streams"):
        r = subprocess.run(["yt-dlp", "--flat-playlist", "--no-warnings", "--print",
                            "%(id)s\t%(duration)s\t%(title)s", f"{CANAL}/{aba}"],
                           capture_output=True, text=True, timeout=600)
        for linha in r.stdout.splitlines():
            p = linha.split("\t", 2)
            if len(p) == 3 and p[0] not in vistos:
                dur = int(float(p[1])) if p[1] not in ("NA", "None", "") else None
                vistos[p[0]] = {"id": p[0], "dur": dur, "titulo": p[2]}
    return vistos


def metadados(video_id):
    for tentativa in range(4):
        r = subprocess.run(["yt-dlp", "-J", "--skip-download", "--no-warnings",
                            "--extractor-args", "youtube:lang=pt",
                            f"https://www.youtube.com/watch?v={video_id}"],
                           capture_output=True, text=True, timeout=180)
        if r.returncode == 0 and r.stdout.strip():
            return json.loads(r.stdout), None
        erro = r.stderr.strip()[-300:]
        if re.search(r"429|Too Many Requests|not a bot", r.stderr):
            return None, BLOQUEIO
        if re.search(r"private|unavailable|members|removed|Apoie este criador|exclusiv", erro, re.I):
            return None, erro
        time.sleep(30 * (tentativa + 1))
    return None, erro


def montar(info, origem, trecho=""):
    data = info.get("upload_date") or ""
    return {"video_id": info["id"], "url": f"https://www.youtube.com/watch?v={info['id']}",
            "titulo": " ".join((info.get("title") or "").split()), "duration_seconds": int(info.get("duration") or 0),
            "canal": "Get Church TV", "views": info.get("view_count") or 0, "data": data,
            "modulo": data[:4] or "sem data", "idioma": info.get("language") or "pt", "achado_por": origem,
            "trecho_descricao": trecho,
            "legendas": {"manual": sorted((info.get("subtitles") or {}).keys()),
                         "auto": sorted((info.get("automatic_captions") or {}).keys())}}


def titulos():
    lista = [v for v in listar().values() if NOME.search(v["titulo"])]
    print(f"{len(lista)} vídeos com o nome no título", flush=True)
    aulas, fora = [], []
    with cf.ThreadPoolExecutor(4) as ex:
        for v, (info, erro) in zip(lista, ex.map(lambda x: metadados(x["id"]), lista)):
            if info is None or info.get("live_status") == "is_upcoming":
                fora.append({"video_id": v["id"], "titulo": v["titulo"], "motivo": erro or "ainda não foi ao ar"})
            else:
                aulas.append(montar(info, "titulo"))
    aulas.sort(key=lambda a: a["data"])
    for i, a in enumerate(aulas, 1):
        a["id"], a["tag"] = i, f"[RC-{i:03d}]"
    gravar(VARREDURA, {"fonte": CANAL, "rotulo": "Pregações Raique Carmelo", "canal_id": "@Getchurchtv",
                       "total_tamanho_gb": 0, "aulas": aulas, "indisponiveis": fora})
    print(f"catalogados {len(aulas)}, indisponíveis {len(fora)}", flush=True)


def descricoes():
    """Um vídeo por vez e só depois das pregações com nome no título; retoma de onde parou."""
    estado = {"total": 0, "checados": 0, "terminou": False, "erros": [], "novos": [], "vistos": []}
    if CANDIDATOS.exists():
        salvo = json.loads(CANDIDATOS.read_text(encoding="utf-8"))
        if salvo.get("vistos"):
            estado = salvo
    gravar(CANDIDATOS, estado)
    while True:
        scan = json.loads(VARREDURA.read_text(encoding="utf-8"))
        prog = json.loads((BASE / "progresso.json").read_text(encoding="utf-8"))
        titulos_ok = {a["id"] for a in scan["aulas"] if a["achado_por"] == "titulo"}
        tentou = {int(k) for k, v in prog.get("tentativas", {}).items() if v >= 3}
        if titulos_ok <= set(prog["concluidos"]) | tentou:
            break
        time.sleep(30)
    conhecidos = {a["video_id"] for a in scan["aulas"]}
    fila = [v for v in listar().values() if v["id"] not in conhecidos and v["id"] not in estado["vistos"]
            and (v["dur"] is None or v["dur"] >= DURACAO_MINIMA)]
    estado["total"] = estado["checados"] + len(fila)
    gravar(CANDIDATOS, estado)
    espera = 600
    for v in fila:
        while True:
            info, erro = metadados(v["id"])
            if erro != BLOQUEIO:
                break
            print(f"[bloqueio] espera {espera}s", flush=True)
            time.sleep(espera)
            espera = min(espera * 2, 3600)
        espera = 600
        estado["checados"] += 1
        estado["vistos"].append(v["id"])
        if info is None:
            estado["erros"].append({"video_id": v["id"], "titulo": v["titulo"], "motivo": erro})
        elif info.get("live_status") != "is_upcoming":
            desc = info.get("description") or ""
            if NOME_DESC.search(desc) or NOME.search(info.get("title") or ""):
                linha = next((l for l in desc.splitlines() if NOME_DESC.search(l)), "")
                if re.search(r"PODGET|ABUNDANTE", info.get("title") or "", re.I):
                    estado["ignorados"] = estado.get("ignorados", 0) + 1  # podcast e louvor citam o nome sem ser pregação
                else:
                    estado["novos"].append(montar(info, "descricao", linha.strip()[:200]))
        gravar(CANDIDATOS, estado)
        time.sleep(4)
    estado["terminou"] = True
    gravar(CANDIDATOS, estado)
    print(f"descrições conferidas: {estado['checados']}, novas: {len(estado['novos'])}, erros: {len(estado['erros'])}", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--titulos", action="store_true")
    ap.add_argument("--descricoes", action="store_true")
    args = ap.parse_args()
    titulos() if args.titulos else descricoes()
