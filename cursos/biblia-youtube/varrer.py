#!/usr/bin/env python3
"""Cataloga as versões da Bíblia no YouTube e monta varredura.json (uma unidade por livro de cada versão)."""
import json, re, subprocess, sys, time
from pathlib import Path
from livros import LIVROS, DEUTERO, ORDEM, INFO, achar, norm

BASE = Path(__file__).resolve().parent
PL = "https://www.youtube.com/playlist?list="
MEDIANA = json.loads((BASE / "medianas.json").read_text())

# Cada versão: fontes em ordem de preferência; a fonte seguinte só preenche livros que faltam.
# tipo "lista" = uma playlist; "canal" = playlists do canal cujo título casa com o filtro.
VERSOES = [
 ("pt","nvi","NVI — Nova Versão Internacional",False,[("lista","Holy Bible and Christianity","PLFwhQ-HLXkUaaY93_2jOLbTGcYrjYRgXO"),("lista","Transbordando Graça","PLNpkSOnKbSv8l9To0NZAr0H7vM33MK-6J"),("lista","Transbordando Graça","PLNpkSOnKbSv8ua17xMX02cUVJb8lvXQh0")]),
 ("pt","naa","NAA — Nova Almeida Atualizada",False,[("canal","Bíblia em Audio","PLAuteUIMbkhkMljTNxhkAI27TtOdT1Vde",r"NAA|Nova Almeida|B[ií]blia Sagrada",r"\bNAA\b|Nova Almeida"),("canal","Bíblia 100%","PLrhqoCMenIOB09rq3rUe0qqVuglGf-BMW",r"NAA",r"\bNAA\b")]),
 ("pt","ara","ARA — Almeida Revista e Atualizada",False,[("canal","Ponto com a Palavra","PLzWjmBOf3rY0hkkcaiQFJlG_NwPbMfztD",r"Almeida Revista e Atualizada")]),
 ("pt","arc","ARC — Almeida Revista e Corrigida",False,[("lista","A Biblia Completa","PLcQu2WoauxZ8"),("canal","Bíblia JFA Offline","PL7mfZqrXp2RtJsO8l2xVgQl442C3ypdtq",None),("canal","Bíblia em Audio","PLAuteUIMbkhkMljTNxhkAI27TtOdT1Vde",r"B[ií]blia Sagrada",r"\bARC\b")]),
 ("pt","acf","ACF — Almeida Corrigida Fiel",False,[("lista","Bíblia Falada Fiel ACF","PLY9ZCyQDLVhI"),("lista","Bíblia Falada Fiel ACF","PLD2cHAAHLMVk"),("lista","The Audio Power","PL3aVKqLhcR7XI9EElk8veTT01v_7EE5bc")]),
 ("pt","ntlh","NTLH — Nova Tradução na Linguagem de Hoje",False,[("lista","Nova Jerusalém","PLTffD-gcC8MruUD3mkjWHH8q1X_QfkvyM")]),
 ("pt","nvt","NVT — Nova Versão Transformadora",False,[("lista","Evangelho Eterno","PLKy1PeqPjYdYeVHfjfcF24xLtI3ObIDCw"),("lista","Wesley Moura","PLrOS_wKCVsfWUSJGrFUTdxPmUYDJY2gYu"),("lista","Wesley Moura","PLrOS_wKCVsfWFa7nuYqFztlqfLnZwG-Wf")]),
 ("pt","kj1611","BKJ — Bíblia King James 1611",False,[("lista","Bíblia King James, Áudio","PL-aB072FGTWAQqIe2cRyHCpUj_bNWhppr"),("lista","Bíblia King James, Áudio","PL-aB072FGTWDxPYcoLM-qTx6xRnJ9hItq")]),
 ("pt","mensagem","A Mensagem",False,[("canal","Ponto com a Palavra","PLzWjmBOf3rY0hkkcaiQFJlG_NwPbMfztD",r"Tradução A Mensagem"),("lista","Bíblia Falada A Mensagem","PL3TeQIsDMCU-Igl5yGxnOgSIl-6cR6hRj"),("lista","Bíblia Falada A Mensagem","PL3TeQIsDMCU9poHCYTrAfbyBLYHsvrXAN")]),
 ("pt","cid-moreira","Cid Moreira — Bíblia narrada",False,[("canal","Holy Bible","PLLXWR4NrK0ykibs_GUroCIhs7R2zJmBjH",r"Cid Moreira")]),
 ("pt","ave-maria","Ave Maria (católica)",True,[("lista","Bíblia Católica Online","PLHK8V31Vci_ictf1bF915208FLe1D8lxi")]),
 ("en","kjv","KJV — King James Version",False,[("lista","Audio Bible Channel","PLvv7azZwnFlQMepXusWkVjQ-Yh1BHqFrJ")]),
 ("en","nkjv","NKJV — New King James Version",False,[("lista","The Bible-smith Project","PLHZp_z2RSv22iNN3VGCR0x_EzqCPvUU2n"),("lista","Main Point Ministries","PLMtYkFCCurnzyNF0x7GsY8igyq00tBh87")]),
 ("en","web","WEB — World English Bible",False,[("lista","GodsWord","PL84WMXfSt-b-ju0R_A4TtVEL4_Q3zIX1Y"),("lista","CISK AudioWorks","PLcM8aSrz9eSM")]),
 ("en","niv","NIV — New International Version (David Suchet)",False,[("lista","Fruit Tree","PLs0kYUO87ryQ58A2PZGnrHd4Ie1zFPzbn")]),
 ("es","rv60","RVR1960 — Reina-Valera 1960",False,[("lista","Canal Cristiano Colombia","PLnODhvP3ubv2SXOsR__z8wUqgcxLEVyhD")]),
]

def ler_lista(url):
    for t in range(3):
        r = subprocess.run(["yt-dlp","--no-warnings","--flat-playlist","-J","--sleep-requests","1",url],capture_output=True,text=True)
        if r.stdout.strip():
            return json.loads(r.stdout)
        time.sleep(20*(t+1))
    print("  falhou:",url,r.stderr[-120:],flush=True)
    return None

def do_canal(pl, filtro):
    d = ler_lista(PL+pl+"&playlist_end=1") or {}
    url = d.get("channel_url") or d.get("uploader_url")
    c = ler_lista(url+"/playlists") if url else None
    ent = [x for x in (c or {}).get("entries",[]) if x]
    if filtro is None:
        nomes = {norm(l[1]) for l in LIVROS}
        return sorted((x for x in ent if norm(x["title"]).replace(" voz feminina","") in nomes), key=lambda x: "feminina" in norm(x["title"]))
    return [x for x in ent if re.search(filtro,x["title"],re.I)]

def lancar(mapa, ent, canal, pl, so_se_vazio, titulo_pl=None, filtro_video=None):
    """Registra vídeos por (livro, capítulo). Bloco de playlist por livro herda o livro do título da playlist."""
    livro_pl = achar(titulo_pl)[0] if titulo_pl else None
    for v in ent:
        if not v or v.get("title") in ("[Private video]","[Deleted video]") or not v.get("duration"):
            continue
        if filtro_video and not re.search(filtro_video, v["title"], re.I):
            continue
        s, cap = achar(v["title"])
        if livro_pl:
            if s != livro_pl:
                # título sem o livro: só aceita se disser o capítulo; outro livro ou outro assunto fica de fora
                m = re.search(r"(?:capitulo|chapter)\s+(\d{1,3})", norm(v["title"]))
                if s or not m:
                    continue
                cap = int(m.group(1))
            s = livro_pl
        if not s or s in so_se_vazio:
            continue
        mapa.setdefault(s,[]).append({"id":v["id"],"titulo":v["title"],"dur":int(v["duration"]),"cap":cap,"canal":canal,"playlist":pl})

def consolidar(itens, cap_total, mediana):
    """Livro inteiro em um vídeo vence se tiver duração de livro; senão, um vídeo por capítulo."""
    inteiros = [i for i in itens if i["cap"] is None]
    caps = {}
    for i in itens:
        if i["cap"] is not None:
            caps.setdefault(i["cap"],i)
    melhor = max(inteiros,key=lambda i:i["dur"]) if inteiros else None
    bom = melhor and melhor["dur"] >= .55*mediana
    if bom and (len(caps) < cap_total or cap_total == 1):
        return [melhor], "livro"
    if caps and (not melhor or sum(i["dur"] for i in caps.values()) >= melhor["dur"]):
        return [caps[c] for c in sorted(caps)], f"{len(caps)}/{cap_total} cap"
    return [melhor], "livro" if bom else "parcial"

def main():
    aulas, resumo, prox = [], [], 1
    for lang, slug, nome, catolica, fontes in VERSOES:
        cobertos, fonte_de = {}, {}
        print(f"\n## {nome}",flush=True)
        for f in fontes:
            bruto = {}
            fechados = {k for k,(_,m) in cobertos.items() if m=="livro" or m.startswith(f"{INFO[k][2]}/")}
            if f[0]=="lista":
                d = ler_lista(PL+f[2])
                if d:
                    lancar(bruto,d.get("entries",[]),f[1],f[2],fechados)
            else:
                for p in do_canal(f[2],f[3]):
                    s=achar(p["title"])[0]
                    if not s or s in fechados or s in bruto: continue
                    d=ler_lista(PL+p["id"])
                    if d: lancar(bruto,d.get("entries",[]),f[1],p["id"],fechados,p["title"],f[4] if len(f)>4 else None)
                    time.sleep(1)
            for s,itens in bruto.items():
                vids,modo=consolidar(itens,INFO[s][2],MEDIANA.get(s,0))
                if s in cobertos and modo!="livro" and sum(i["dur"] for i in vids)<=sum(i["dur"] for i in cobertos[s][0]): continue
                cobertos[s]=(vids,modo); fonte_de[s]=f[1]
            print(f"  {f[1]}: acumulado {len(cobertos)} livros",flush=True)
            time.sleep(2)
        canon=[l[0] for l in LIVROS if catolica or l[0] not in DEUTERO]
        extras=[s for s in cobertos if s not in canon]
        for s in extras: cobertos.pop(s)
        faltam=[s for s in canon if s not in cobertos]
        incompletos=[f"{s} {m}" for s,(_,m) in cobertos.items() if m!="livro" and not m.startswith(f"{INFO[s][2]}/")]
        horas=sum(i["dur"] for v,_ in cobertos.values() for i in v)/3600
        resumo.append({"versao":slug,"nome":nome,"lingua":lang,"livros":len(cobertos),"canon":len(canon),"horas":round(horas,1),"faltam":faltam,"incompletos":incompletos,"fontes":sorted(set(fonte_de.values()))})
        print(f"  => {len(cobertos)}/{len(canon)} livros, {horas:.1f}h; faltam {faltam}; incompletos {incompletos}",flush=True)
        for s in canon:
            if s not in cobertos: continue
            vids,modo=cobertos[s]
            aulas.append({"id":prox,"tag":f"[BIB-{prox:04d}]","lingua":lang,"versao":slug,"versao_nome":nome,"livro":s,"livro_nome":INFO[s][1],"ordem":ORDEM[s],
                          "titulo":f"{INFO[s][1]} — {nome.split(' — ')[0]}","modulo":f"{lang}/{slug}","modo":modo,"canal":fonte_de[s],"videos":vids,
                          "duration_seconds":sum(i["dur"] for i in vids)})
            prox+=1
    (BASE/"varredura.json").write_text(json.dumps({"aulas":aulas,"resumo":resumo},ensure_ascii=False,indent=1),encoding="utf-8")
    print("\nTOTAL",len(aulas),"livros-versão,",round(sum(a["duration_seconds"] for a in aulas)/3600,1),"h,",sum(len(a["videos"]) for a in aulas),"vídeos")

if __name__=="__main__":
    main()
