#!/usr/bin/env python3
"""Painel web em http://localhost:8879, atualiza a cada 2 s. Só lê arquivos; só escuta no próprio Mac."""
import datetime, json, os, subprocess, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE = Path(__file__).resolve().parent
PORTA = int(sys.argv[1]) if len(sys.argv) > 1 else 8879
GH = "https://github.com/marcospaulo-vss/cerebro-geral-mp7/blob/marcospaulo-vss/barreleye-modelo-e-conta/"
FATOR_WHISPER = 0.15   # segundos de processamento por segundo de áudio até haver medida real
ultimo = {}


def ler(n, p):
    try:
        ultimo[n] = json.loads((BASE / n).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        pass
    return ultimo.get(n, p)


def hm(s):
    s = int(max(s, 0))
    d, h, m = s // 86400, s % 86400 // 3600, s % 3600 // 60
    return (f"{d}d " if d else "") + f"{h}h {m:02d}min"


def estado():
    scan, prog = ler("varredura.json", {"aulas": [], "resumo": []}), ler("progresso.json", {})
    aulas = scan["aulas"]
    feitos, sem, ind = set(prog.get("concluidos", [])), prog.get("sem_legenda", {}), prog.get("indisponiveis", {})
    hist = prog.get("historico", [])
    agora = datetime.datetime.now()
    try:
        ini = datetime.datetime.strptime(prog["inicio_coleta"], "%Y-%m-%d %H:%M:%S")
    except (KeyError, ValueError):
        ini = agora
    rest = [a for a in aulas if a["id"] not in feitos and a["id"] not in ind]
    rest_leg = [a for a in rest if a["id"] not in sem]
    rest_w = [a for a in rest if a["id"] in sem]
    rec = [h for h in hist[-40:] if "Whisper" not in h["origem"]]
    por_video = (sum(h["segundos"] + 4 for h in rec) / len(rec)) if rec else 20
    fator = prog["whisper_proc_s"] / prog["whisper_audio_s"] if prog.get("whisper_audio_s") else FATOR_WHISPER
    w_audio = sum(a["duration_seconds"] for a in rest_w)
    eta_leg = len(rest_leg) * por_video
    # parte dos que ainda vão tentar legenda também cai no Whisper: usa a taxa vista até agora
    tentados = len(feitos) + len(sem)
    taxa_sem = len(sem) / tentados if tentados else 0.3
    w_futuro = sum(a["duration_seconds"] for a in rest_leg) * taxa_sem
    eta_w = (w_audio + w_futuro) * (fator + 0.02)
    eta = eta_leg + eta_w
    try:
        pid = int(prog.get("pid") or 0)
        vivo = pid > 0 and os.kill(pid, 0) is None
    except OSError:
        vivo = False
    cpu = ""
    if vivo:
        cpu = subprocess.run(["ps", "-o", "%cpu=", "-p", str(pid)], capture_output=True, text=True).stdout.strip()
    obras = []
    and_id = (prog.get("em_andamento") or {}).get("msg_id")
    for r in scan["resumo"]:
        al = [a for a in aulas if a["obra"] == r["obra"]]
        obras.append({"nome": r["nome"], "lingua": r["lingua"], "canal": r["canal"], "total": len(al),
                      "feitos": sum(a["id"] in feitos for a in al), "whisper": sum(a["id"] in sem for a in al),
                      "ind": sum(a["id"] in ind for a in al), "horas": r["horas"], "ativo": any(a["id"] == and_id for a in al)})
    seg_tot = sum(a["duration_seconds"] for a in aulas)
    seg_ok = sum(a["duration_seconds"] for a in aulas if a["id"] in feitos)
    ritmo = [round(h["segundos"], 1) for h in hist[-40:]]
    pausado = (prog.get("pausa") or {}).get("motivo") == "Pausado pelo usuário"
    return {"gerado": agora.strftime("%d/%m %H:%M:%S"), "inicio": ini.strftime("%d/%m/%Y às %H:%M:%S"), "decorrido": hm((agora - ini).total_seconds()),
            "total": len(aulas), "feitos": len(feitos), "sem": len(sem), "ind": len(ind), "fila": len(rest_leg),
            "seg_tot": seg_tot, "seg_ok": seg_ok, "h_tot": seg_tot / 3600, "h_ok": seg_ok / 3600, "palavras": sum(h["palavras"] for h in hist),
            "eta": hm(eta), "eta_leg": hm(eta_leg), "eta_w": hm(eta_w), "w_h": (w_audio + w_futuro) / 3600, "fator_medido": bool(prog.get("whisper_audio_s")),
            "termino": (agora + datetime.timedelta(seconds=eta)).strftime("%d/%m às %H:%M"), "por_video": round(por_video),
            "vivo": vivo, "pid": prog.get("pid"), "cpu": cpu, "pausado": pausado, "fim": prog.get("fim"),
            "and": prog.get("em_andamento"), "pausa": prog.get("pausa"), "obras": obras, "ritmo": ritmo,
            "ultimas": [{"fim": h["fim"][11:19], "tag": h["tag"], "t": h["titulo"], "p": h["palavras"],
                         "o": "Whisper" if "Whisper" in h["origem"] else "legenda", "c": h.get("commit", ""), "a": GH + h["arquivo"]}
                        for h in reversed(hist[-12:])],
            "indice": GH + "cursos/comentarios-biblicos-audio/transcricoes/INDICE.md"}


PAGINA = r"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Comentários em áudio</title><style>
:root{--bg:#f6f5f1;--card:#fff;--tx:#23231f;--mut:#6f6e66;--line:#e2e0d8;--ok:#2f7d5b;--w:#b07a1f;--bar:#ebe9e1;--bad:#b3413a}
@media(prefers-color-scheme:dark){:root{--bg:#171715;--card:#21211e;--tx:#ecebe5;--mut:#9d9b92;--line:#34332e;--ok:#58b38a;--w:#d9a443;--bar:#2e2d29;--bad:#e0736b}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--tx);font:15px/1.45 -apple-system,system-ui,sans-serif;padding:20px 16px}
main{max-width:1100px;margin:auto}h1{font-size:22px;margin:0 0 4px}.mut{color:var(--mut)}.g{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));margin:16px 0}
.c{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px}.n{font-size:26px;font-weight:650;font-variant-numeric:tabular-nums}
.bar{height:8px;background:var(--bar);border-radius:4px;overflow:hidden;display:flex}.bar i{display:block;height:100%}.ok{background:var(--ok)}.wv{background:var(--w)}
table{width:100%;border-collapse:collapse;font-size:14px}td,th{padding:6px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:middle}th{color:var(--mut);font-weight:500}
td.r,th.r{text-align:right;font-variant-numeric:tabular-nums}.tag{font-family:ui-monospace,monospace;font-size:12px;color:var(--mut)}
.st{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:6px}a{color:inherit}.at{background:color-mix(in srgb,var(--ok) 10%,transparent)}
.sc{overflow-x:auto}svg{display:block;width:100%;height:60px}h2{font-size:16px;margin:22px 0 8px}
</style></head><body><main>
<h1>Comentários bíblicos em áudio</h1><div class="mut" id="sub"></div>
<div class="g" id="cards"></div>
<div class="c" id="agora"></div>
<h2>Ritmo das últimas 40 transcrições (segundos por vídeo)</h2><div class="c"><svg id="sp" viewBox="0 0 400 60" preserveAspectRatio="none"></svg></div>
<h2>Por obra</h2><div class="c sc"><table id="obras"></table></div>
<h2>Últimas no Git</h2><div class="c sc"><table id="ult"></table></div>
<p class="mut" id="rod"></p></main><script>
const f=n=>n.toLocaleString('pt-BR'),pc=(a,b)=>b?(100*a/b):0,esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
async function tick(){let d;try{d=await (await fetch('/estado')).json()}catch(e){document.getElementById('rod').textContent='Sem conexão com o painel local';return}
const st=d.fim?['var(--ok)','Concluído']:d.pausado?['var(--w)','Pausado']:d.vivo?['var(--ok)','Ativo · PID '+d.pid+' · CPU '+d.cpu+'%']:['var(--bad)','Parado'];
document.getElementById('sub').innerHTML=`<span class="st" style="background:${st[0]}"></span>${st[1]} · início ${d.inicio} · ${d.decorrido} decorridos · atualizado ${d.gerado}`;
const card=(t,n,s,b)=>`<div class="c"><div class="mut">${t}</div><div class="n">${n}</div><div class="mut">${s}</div>${b||''}</div>`;
const bar=(a,w,t)=>`<div class="bar" style="margin-top:8px"><i class="ok" style="width:${pc(a,t)}%"></i><i class="wv" style="width:${pc(w,t)}%"></i></div>`;
document.getElementById('cards').innerHTML=
 card('Vídeos transcritos',`${f(d.feitos)} / ${f(d.total)}`,`${pc(d.feitos,d.total).toFixed(1)}% · ${f(d.fila)} na fila da legenda`,bar(d.feitos,d.sem,d.total))+
 card('Horas transcritas',`${d.h_ok.toFixed(0)} / ${d.h_tot.toFixed(0)} h`,`${pc(d.seg_ok,d.seg_tot).toFixed(1)}% da carga`,bar(d.seg_ok,0,d.seg_tot))+
 card('Esperando o Whisper',f(d.sem),`sem legenda no YouTube · ${d.ind} indisponíveis`)+
 card('Previsão de término',d.termino,`faltam ~${d.eta} · legendas ${d.eta_leg} + Whisper ${d.eta_w}${d.fator_medido?'':' (estimado)'}`)+
 card('Palavras',f(d.palavras),`custo R$ 0,00 · ${d.por_video}s por vídeo com legenda`);
const a=d.and;document.getElementById('agora').innerHTML=a?`<div class="mut">Agora</div><div style="font-size:17px;margin:4px 0"><span class="tag">${a.tag}</span> ${esc(a.titulo)}</div><div class="mut">${esc(a.modulo)} · ${esc(a.submodulo)} · <b>${esc(a.etapa)}</b> desde ${a.inicio.slice(11)}</div>${d.pausa&&d.pausa.ate?`<div style="color:var(--w);margin-top:6px">${esc(d.pausa.motivo)} até ${d.pausa.ate}</div>`:''}`:`<div class="mut">Nada em andamento</div>`;
const r=d.ritmo,mx=Math.max(...r,1);document.getElementById('sp').innerHTML=r.map((v,i)=>`<rect x="${i*10}" y="${60-56*v/mx}" width="8" height="${56*v/mx}" fill="var(--ok)" rx="1"><title>${v}s</title></rect>`).join('');
document.getElementById('obras').innerHTML='<tr><th>Obra</th><th>Idioma</th><th class="r">Prontos</th><th class="r">Whisper</th><th class="r">Horas</th><th style="width:28%">Progresso</th></tr>'+
 d.obras.map(o=>`<tr class="${o.ativo?'at':''}"><td>${o.feitos==o.total?'✅':o.ativo?'🔄':'⏳'} ${esc(o.nome)}<div class="mut" style="font-size:12px">${esc(o.canal)}</div></td><td>${o.lingua}</td><td class="r">${o.feitos}/${o.total}</td><td class="r">${o.whisper||''}</td><td class="r">${o.horas.toFixed(1)}</td><td>${bar(o.feitos,o.whisper,o.total)}</td></tr>`).join('');
document.getElementById('ult').innerHTML='<tr><th>Hora</th><th>Vídeo</th><th class="r">Palavras</th><th>Origem</th><th>Commit</th></tr>'+
 d.ultimas.map(u=>`<tr><td class="tag">${u.fim}</td><td><span class="tag">${u.tag}</span> <a href="${u.a}" target="_blank">${esc(u.t)}</a></td><td class="r">${f(u.p)}</td><td>${u.o}</td><td class="tag">${u.c}</td></tr>`).join('');
document.getElementById('rod').innerHTML=`Verde: transcrito · amarelo: esperando o Whisper. <a href="${d.indice}" target="_blank">Índice no GitHub</a>`}
tick();setInterval(tick,2000);
</script></body></html>"""


class H(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/estado"):
            corpo, tipo = json.dumps(estado(), ensure_ascii=False).encode(), "application/json"
        else:
            corpo, tipo = PAGINA.encode(), "text/html; charset=utf-8"
        self.send_response(200)
        self.send_header("Content-Type", tipo)
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(corpo)

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", PORTA), H).serve_forever()
