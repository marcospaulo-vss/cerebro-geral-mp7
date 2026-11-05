#!/usr/bin/env python3
"""Painel em http://localhost:8788; atualiza de 2 em 2 minutos. Só lê; só escuta no próprio Mac."""
import datetime, json, os, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE = Path(__file__).resolve().parent
PORTA = int(sys.argv[1]) if len(sys.argv) > 1 else 8788
GH = "https://github.com/marcospaulo-vss/cerebro-geral-mp7/blob/marcospaulo-vss/barreleye-modelo-e-conta/"
ultimo = {}


def ler(n, p):
    try:
        ultimo[n] = json.loads((BASE / n).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        pass
    return ultimo.get(n, p)


def estado():
    scan, prog = ler("varredura.json", {"aulas": [], "resumo": []}), ler("progresso.json", {})
    aulas, feitos = scan["aulas"], set(prog.get("concluidos", []))
    hist = prog.get("historico", [])
    agora = datetime.datetime.now()
    try:
        ini = datetime.datetime.strptime(prog["inicio_coleta"], "%Y-%m-%d %H:%M:%S")
        dec = (agora - ini).total_seconds()
    except (KeyError, ValueError):
        ini, dec = None, 0
    sem = prog.get("sem_legenda", {})
    vid_rest = [v for a in aulas if a["id"] not in feitos for v in a["videos"]]
    w_s = sum(v["dur"] for v in vid_rest if v["id"] in sem)
    leg_n = sum(1 for v in vid_rest if v["id"] not in sem)
    h = [x for x in hist[-30:] if "Whisper" not in x["origem"]]
    por_video = (sum(x["segundos"] + 8 for x in h) / max(sum(x.get("videos", 1) for x in h), 1)) if h else 12
    fator = prog.get("whisper_proc_s", 0) / prog["whisper_audio_s"] if prog.get("whisper_audio_s") else 0.2
    eta_leg, eta_w = leg_n * por_video, w_s * (fator + 0.02)
    eta = eta_leg + eta_w
    try:
        vivo = bool(prog.get("pid")) and os.kill(int(prog["pid"]), 0) is None
    except OSError:
        vivo = False
    versoes = []
    and_id = (prog.get("em_andamento") or {}).get("msg_id")
    for r in scan["resumo"]:
        al = [a for a in aulas if a["versao"] == r["versao"]]
        hs = [a["duration_seconds"] for a in al]
        versoes.append({"nome": r["nome"], "lingua": r["lingua"], "feitos": sum(a["id"] in feitos for a in al), "total": r["canon"], "horas": sum(hs) / 3600,
                        "whisper": sum(1 for a in al for v in a["videos"] if v["id"] in sem), "faltam": r["faltam"], "ativo": any(a["id"] == and_id for a in al)})
    return {"gerado": agora.strftime("%d/%m/%Y %H:%M:%S"), "inicio": ini.strftime("%d/%m/%Y às %H:%M:%S") if ini else "", "decorrido": dec,
            "total": len(aulas), "feitos": len(feitos), "seg_total": sum(a["duration_seconds"] for a in aulas), "seg_feito": sum(a["duration_seconds"] for a in aulas if a["id"] in feitos),
            "palavras": sum(x["palavras"] for x in hist), "videos_rest": len(vid_rest), "w_h": w_s / 3600, "eta": eta, "eta_w": eta_w, "termino": (agora + datetime.timedelta(seconds=eta)).strftime("%d/%m %H:%M") if eta else "",
            "vivo": vivo, "pid": prog.get("pid"), "fim": prog.get("fim"), "and": prog.get("em_andamento"), "pausa": prog.get("pausa"), "versoes": versoes,
            "ultimas": [{"fim": x["fim"][5:16], "t": x["titulo"], "p": x["palavras"], "o": "Whisper" if "Whisper" in x["origem"] else "legenda", "c": x.get("commit", ""), "a": GH + x["arquivo"]} for x in reversed(hist[-10:])],
            "indisp": len(prog.get("indisponiveis", {})), "revisar": len(prog.get("revisar", [])), "indice": GH + "cursos/biblia-youtube/transcricoes/INDICE.md"}


PAGINA = r"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Bíblia em transcrição</title><style>
:root{--bg:#f6f5f1;--card:#fff;--tx:#23231f;--mut:#6f6e66;--line:#e2e0d8;--ok:#2f7d5b;--bar:#ebe9e1}
@media(prefers-color-scheme:dark){:root{--bg:#171714;--card:#212120;--tx:#ecebe5;--mut:#a3a29a;--line:#35352f;--ok:#55b58b;--bar:#33332e}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--tx);font:15px/1.5 -apple-system,system-ui,sans-serif}main{max-width:1080px;margin:auto;padding:24px 16px 60px}
h1{font-size:24px;margin:0}h2{font-size:13px;margin:0 0 10px;color:var(--mut);font-weight:600}a{color:inherit}.sub{color:var(--mut);font-size:13px}.top{display:flex;gap:16px;justify-content:space-between;flex-wrap:wrap;margin-bottom:16px}
.grid{display:grid;gap:12px;grid-template-columns:repeat(4,1fr);margin-bottom:12px}.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px;margin-bottom:12px;min-width:0}.grid .card{margin:0}
.big{font-size:25px;font-weight:650;font-variant-numeric:tabular-nums}.bar{height:7px;background:var(--bar);border-radius:4px;overflow:hidden;margin-top:6px;min-width:60px}.bar i{display:block;height:100%;background:var(--ok)}
table{width:100%;border-collapse:collapse;font-size:13px}td,th{padding:7px 8px;border-bottom:1px solid var(--line);text-align:left}th{color:var(--mut);font-weight:600}.scroll{overflow-x:auto}.n{font-variant-numeric:tabular-nums;white-space:nowrap}
@media(max-width:760px){.grid{grid-template-columns:1fr 1fr}}</style></head><body><main>
<div class="top"><div><h1>Bíblia em transcrição</h1><div class="sub">YouTube · legenda original, Whisper local no que faltar · custo R$ 0,00 · <a id="ind" target="_blank">índice no GitHub</a></div></div><div class="sub" style="text-align:right"><div id="geral"></div><div>Atualizado às <b id="ger"></b> · próxima em <b id="conta" class="n"></b></div></div></div>
<div class="grid" id="k"></div><section class="card"><h2>Agora</h2><div id="ag"></div></section><section class="card"><h2>Por versão</h2><div class="scroll"><table id="v"></table></div></section><section class="card"><h2>Últimos livros no GitHub</h2><div class="scroll"><table id="u"></table></div></section></main><script>
const I=120;let f=I;const $=i=>document.getElementById(i);const el=(t,p={},...k)=>{const e=document.createElement(t);Object.assign(e,p);e.append(...k.filter(x=>x!=null));return e};
const dur=s=>{s=Math.round(s||0);const d=Math.floor(s/86400),h=Math.floor(s%86400/3600),m=Math.floor(s%3600/60);return d?`${d}d ${h}h`:h?`${h}h ${m}min`:`${m}min`};const hm=s=>`${Math.floor(s/3600)}:${String(Math.floor(s%3600/60)).padStart(2,"0")}`;
const bar=p=>{const b=el("div",{className:"bar"}),i=el("i");i.style.width=Math.min(100,p)+"%";b.append(i);return b};const pc=(a,b)=>b?a/b*100:0;const K=(t,v,s,p)=>el("section",{className:"card"},el("h2",{},t),el("div",{className:"big"},v),el("div",{className:"sub"},s),p==null?null:bar(p));
const L=(c,h)=>{const r=el("tr");c.forEach(x=>r.append(el(h?"th":"td",{},x)));return r};const N=n=>n.toLocaleString("pt-BR");
function pinta(d){$("ger").textContent=d.gerado;$("ind").href=d.indice;$("geral").textContent=d.fim?`✅ Concluído em ${d.fim}`:d.pausa?`⏸️ ${d.pausa.motivo} (até ${d.pausa.ate})`:d.vivo?`🟢 Coletor ativo (PID ${d.pid})`:"🔴 Coletor parado";
$("k").replaceChildren(K("Livros",`${N(d.feitos)} / ${N(d.total)}`,`${pc(d.feitos,d.total).toFixed(1)}% · ${N(d.videos_rest)} vídeos a processar`,pc(d.feitos,d.total)),K("Carga horária",`${hm(d.seg_feito)} / ${hm(d.seg_total)}`,`${N(d.palavras)} palavras`,pc(d.seg_feito,d.seg_total)),K("Previsão de término",d.termino||"–",`faltam ${dur(d.eta)}, sendo ${dur(d.eta_w)} de Whisper (${d.w_h.toFixed(0)} h de áudio sem legenda até agora)`),K("Tempo de coleta",dur(d.decorrido),`início ${d.inicio}`));
const a=d.and;$("ag").replaceChildren(...(a?[el("b",{},`${a.tag} ${a.titulo}`),el("div",{className:"sub"},`${a.submodulo} · desde ${(a.inicio||"").slice(11)}`),el("div",{},a.etapa)]:[el("span",{className:"sub"},"Entre um livro e o próximo.")]),el("div",{className:"sub"},`${d.indisp} vídeos indisponíveis · ${d.revisar} livros com capítulo faltando`));
$("v").replaceChildren(L(["Versão","Idioma","Livros","","Horas","Sem legenda","Faltam na fonte"],true),...d.versoes.map(v=>L([(v.ativo?"🔄 ":v.feitos==v.total?"✅ ":"⏳ ")+v.nome,v.lingua,`${v.feitos} / ${v.total}`,bar(pc(v.feitos,v.total)),v.horas.toFixed(1),v.whisper?`${v.whisper} vídeos`:"–",v.faltam.length?v.faltam.length+" livros":"nada"])));
$("u").replaceChildren(L(["Fim","Livro","Palavras","Origem","Commit"],true),...d.ultimas.map(u=>L([u.fim,el("a",{href:u.a,target:"_blank"},u.t),N(u.p),u.o,u.c])))}
async function p(){f=I;try{pinta(await(await fetch("estado.json",{cache:"no-store"})).json())}catch(e){$("geral").textContent="⚠️ Painel sem resposta"}}
setInterval(()=>{f--;if(f<=0)p();$("conta").textContent=`${Math.floor(f/60)}:${String(f%60).padStart(2,"0")}`},1000);p();</script></body></html>"""


class S(BaseHTTPRequestHandler):
    def do_GET(self):
        p = self.path.split("?")[0]
        if p == "/estado.json":
            c, t = json.dumps(estado(), ensure_ascii=False).encode(), "application/json; charset=utf-8"
        elif p == "/":
            c, t = PAGINA.encode(), "text/html; charset=utf-8"
        else:
            return self.send_error(404)
        self.send_response(200); self.send_header("Content-Type", t); self.send_header("Cache-Control", "no-store"); self.end_headers(); self.wfile.write(c)

    def log_message(self, *_):
        pass


ThreadingHTTPServer(("127.0.0.1", PORTA), S).serve_forever()
