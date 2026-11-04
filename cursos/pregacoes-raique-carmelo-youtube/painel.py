#!/usr/bin/env python3
"""Painel em http://localhost:8787, a página se atualiza sozinha de 2 em 2 minutos. Só lê; só escuta no próprio Mac."""
import datetime, json, os, subprocess, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE = Path(__file__).resolve().parent
REPO = BASE.parents[1]
PORTA = int(sys.argv[1]) if len(sys.argv) > 1 else 8787
ultimo = {}


def ler(nome, padrao):
    try:
        ultimo[nome] = json.loads((BASE / nome).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        pass
    return ultimo.get(nome, padrao)


def vivo(pid):
    try:
        os.kill(int(pid), 0)
        return True
    except (OSError, TypeError, ValueError):
        return False


def estado():
    scan, prog, cand = ler("varredura.json", {"aulas": []}), ler("progresso.json", {}), ler("candidatos.json", {})
    aulas, feitos = scan.get("aulas", []), set(prog.get("concluidos", []))
    conhecidos = {a["video_id"] for a in aulas}
    extras = [a for a in cand.get("novos", []) if a["video_id"] not in conhecidos]
    hist = prog.get("historico", [])
    agora = datetime.datetime.now()
    try:
        inicio = datetime.datetime.strptime(prog["inicio_coleta"], "%Y-%m-%d %H:%M:%S")
        decorrido = (agora - inicio).total_seconds()
    except (KeyError, ValueError):
        inicio, decorrido = None, 0
    total = len(aulas) + len(extras)
    faltam = total - len(feitos)
    amostra = [h["segundos"] for h in hist[-20:]]
    ritmo = sum(amostra) / len(amostra) + 3 if amostra else None
    eta = faltam * ritmo if ritmo and faltam else None
    seg_total = sum(a["duration_seconds"] for a in aulas) + sum(a["duration_seconds"] for a in extras)
    seg_feito = sum(a["duration_seconds"] for a in aulas if a["id"] in feitos)
    andamento = prog.get("em_andamento") or {}
    falhas = prog.get("falhas", {})
    anos = {}
    for a in aulas + extras:
        ano = anos.setdefault(a["modulo"], {"ano": a["modulo"], "feitas": 0, "total": 0, "ativo": False})
        ano["total"] += 1
        ano["feitas"] += a.get("id") in feitos
        ano["ativo"] = ano["ativo"] or a.get("id") == andamento.get("msg_id")
    por_id = {h["id"]: h for h in hist}
    branch = subprocess.run(["git", "branch", "--show-current"], cwd=REPO, capture_output=True, text=True).stdout.strip()
    gh = f"https://github.com/marcospaulo-vss/cerebro-geral-mp7"

    def status(a):
        if a["id"] in feitos:
            return "feita"
        if a["id"] == andamento.get("msg_id"):
            return "agora"
        return "falhou" if str(a["id"]) in falhas else "fila"

    lista = []
    for a in sorted(aulas, key=lambda x: x["data"], reverse=True):
        h = por_id.get(a["id"], {})
        lista.append({"tag": a["tag"], "titulo": a["titulo"], "data": a["data"], "dur": a["duration_seconds"], "status": status(a),
                      "achado": a["achado_por"], "video": a["url"],
                      "arquivo": f"{gh}/blob/{branch}/{h['arquivo']}" if h.get("arquivo") else "", "palavras": h.get("palavras", 0)})
    return {
        "gerado": agora.strftime("%d/%m/%Y %H:%M:%S"), "inicio": inicio.strftime("%d/%m/%Y às %H:%M:%S") if inicio else "",
        "decorrido": decorrido, "total": total, "feitas": len(feitos), "fila": faltam, "seg_total": seg_total, "seg_feito": seg_feito,
        "ritmo": ritmo, "eta": eta, "termino": (agora + datetime.timedelta(seconds=eta)).strftime("%d/%m %H:%M") if eta else "",
        "worker": {"vivo": vivo(prog.get("pid")), "pid": prog.get("pid"), "fim": prog.get("fim")},
        "andamento": andamento or None, "pausa": prog.get("pausa"),
        "descoberta": {"checados": cand.get("checados", 0), "total": cand.get("total", 0), "terminou": cand.get("terminou", False),
                       "novos": len(cand.get("novos", [])), "erros": len(cand.get("erros", [])), "fora": len(scan.get("descartadas", [])) + cand.get("ignorados", 0)},
        "anos": sorted(anos.values(), key=lambda x: x["ano"], reverse=True),
        "ritmos": [h["segundos"] for h in hist[-40:]],
        "ultimas": [{"fim": h["fim"][11:], "tag": h["tag"], "titulo": h["titulo"], "palavras": h["palavras"], "commit": h.get("commit", ""),
                     "link": f"{gh}/commit/{h['commit']}" if h.get("commit") else ""} for h in reversed(hist[-8:])],
        "falhas": list(falhas.values()), "revisar": prog.get("revisar", []), "indisponiveis": scan.get("indisponiveis", []),
        "palavras": sum(h["palavras"] for h in hist), "mb_texto": sum(h["bytes_texto"] for h in hist) / 1e6,
        "gb_audio": sum(h["bytes_audio"] for h in hist) / 1e9, "whisper": sum("Whisper" in h["origem"] for h in hist),
        "indice": f"{gh}/blob/{branch}/cursos/pregacoes-raique-carmelo-youtube/transcricoes/INDICE.md", "branch": branch, "lista": lista,
    }


PAGINA = r"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Pregações Raique Carmelo</title><style>
:root{--bg:#f6f5f1;--card:#fff;--tx:#23231f;--mut:#6f6e66;--line:#e2e0d8;--ok:#2f7d5b;--now:#b3651b;--bad:#b23b3b;--bar:#ebe9e1}
@media(prefers-color-scheme:dark){:root{--bg:#171714;--card:#212120;--tx:#ecebe5;--mut:#a3a29a;--line:#35352f;--ok:#55b58b;--now:#e39a4d;--bad:#e27474;--bar:#33332e}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--tx);font:15px/1.5 -apple-system,system-ui,sans-serif}
main{max-width:1080px;margin:auto;padding:24px 16px 60px}h1{font-size:24px;margin:0;letter-spacing:-.01em}h2{font-size:13px;margin:0 0 12px;color:var(--mut);font-weight:600}
a{color:inherit}.sub{color:var(--mut);font-size:13px}.top{display:flex;gap:16px;justify-content:space-between;flex-wrap:wrap;align-items:flex-start;margin-bottom:18px}
.grid{display:grid;gap:12px;grid-template-columns:repeat(4,1fr);margin-bottom:12px}.two{display:grid;gap:12px;grid-template-columns:1fr 1fr;margin-bottom:12px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px;min-width:0}.big{font-size:26px;font-weight:650;font-variant-numeric:tabular-nums;line-height:1.2}
.bar{height:7px;background:var(--bar);border-radius:4px;overflow:hidden;margin-top:8px}.bar i{display:block;height:100%;background:var(--ok)}
.ano{display:grid;grid-template-columns:62px 1fr 62px;gap:10px;align-items:center;margin:7px 0;font-size:13px;font-variant-numeric:tabular-nums}.ano .bar{margin:0}
table{width:100%;border-collapse:collapse;font-size:13px}td,th{padding:7px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}th{color:var(--mut);font-weight:600}
.scroll{overflow-x:auto}.tag{font-size:11px;padding:1px 7px;border-radius:9px;border:1px solid currentColor;white-space:nowrap}.feita{color:var(--ok)}.agora{color:var(--now)}.falhou{color:var(--bad)}.fila{color:var(--mut)}
input{width:100%;max-width:320px;padding:7px 10px;border:1px solid var(--line);border-radius:7px;background:var(--bg);color:var(--tx);font:inherit;margin-bottom:10px}
svg{display:block;width:100%;height:70px}.aviso{border-color:var(--bad)}.num{font-variant-numeric:tabular-nums;white-space:nowrap}
@media(max-width:760px){.grid{grid-template-columns:1fr 1fr}.two{grid-template-columns:1fr}}
</style></head><body><main>
<div class="top"><div><h1>Pregações do Pr. Raique Carmelo</h1><div class="sub">Canal Get Church TV · legenda do YouTube, Whisper local se faltar · custo R$ 0,00 · <a id="indice" target="_blank">índice no GitHub</a></div></div>
<div class="sub" style="text-align:right"><div id="geral"></div><div>Atualizado às <b id="gerado"></b></div><div>Próxima em <b id="conta" class="num"></b> · <a href="#" id="ja">agora</a></div></div></div>
<div class="grid" id="kpis"></div>
<div class="two"><section class="card"><h2>Agora</h2><div id="agora"></div></section><section class="card"><h2>Busca de pregações sem o nome no título</h2><div id="desc"></div></section></div>
<div class="two"><section class="card"><h2>Por ano</h2><div id="anos"></div></section><section class="card"><h2>Ritmo: segundos por pregação (últimas 40)</h2><div id="ritmo"></div></section></div>
<section class="card aviso" id="atencao" hidden style="margin-bottom:12px"><h2>Precisa de atenção</h2><div id="aten"></div></section>
<section class="card" style="margin-bottom:12px"><h2>Últimas sincronizadas no GitHub</h2><div class="scroll"><table id="ult"></table></div></section>
<section class="card"><h2>Todas as pregações</h2><input id="q" placeholder="Buscar por título" aria-label="Buscar por título"><div class="scroll"><table id="lista"></table></div></section>
</main><script>
const INT=120;let falta=INT;const $=i=>document.getElementById(i);
const el=(t,p={},...k)=>{const e=document.createElement(t);for(const[a,v]of Object.entries(p))a in e?e[a]=v:e.setAttribute(a,v);e.append(...k.filter(x=>x!=null));return e};
const dur=s=>{if(s==null)return"–";s=Math.round(s);const h=Math.floor(s/3600),m=Math.floor(s%3600/60);return h?`${h}h ${String(m).padStart(2,"0")}min`:m?`${m}min ${String(s%60).padStart(2,"0")}s`:`${s}s`};
const hm=s=>`${Math.floor(s/3600)}:${String(Math.floor(s%3600/60)).padStart(2,"0")}`;
const bar=p=>{const b=el("div",{className:"bar"}),i=el("i");i.style.width=Math.min(100,p)+"%";b.append(i);return b};
const pct=(a,b)=>b?a/b*100:0;const dt=d=>d&&d.length==8?`${d.slice(6)}/${d.slice(4,6)}/${d.slice(0,4)}`:"";
const NOME={feita:"feita",agora:"agora",falhou:"falhou",fila:"na fila"};let D=null;
function kpi(t,v,s,p){return el("section",{className:"card"},el("h2",{},t),el("div",{className:"big"},v),el("div",{className:"sub"},s),p==null?null:bar(p))}
function linha(c,head){const r=el("tr");c.forEach(x=>r.append(el(head?"th":"td",{},x)));return r}
function link(t,h){return h?el("a",{href:h,target:"_blank",rel:"noopener"},t):t}
function lista(){const q=$("q").value.toLowerCase(),t=$("lista");t.replaceChildren(linha(["Data","Pregação","Duração","Palavras","Status","Vídeo"],true));
for(const a of D.lista){if(q&&!a.titulo.toLowerCase().includes(q))continue;
const nome=el("span",{},link(a.titulo,a.arquivo),a.achado=="descricao"?" 🔎":"");
t.append(linha([el("span",{className:"num"},dt(a.data)),nome,el("span",{className:"num"},hm(a.dur)),a.palavras?a.palavras.toLocaleString("pt-BR"):"–",el("span",{className:"tag "+a.status},NOME[a.status]),link("abrir",a.video)]))}}
function pinta(d){D=d;$("gerado").textContent=d.gerado;$("indice").href=d.indice;
const w=d.worker;$("geral").textContent=d.fila==0&&w.fim?`✅ Concluído em ${w.fim}`:d.pausa?`⏸️ ${d.pausa.motivo} (até ${d.pausa.ate})`:w.vivo?`🟢 Coletor ativo (PID ${w.pid})`:d.total?"🔴 Coletor parado":"";
$("kpis").replaceChildren(kpi("Pregações",`${d.feitas} / ${d.total}`,`${pct(d.feitas,d.total).toFixed(1)}% · ${d.fila} na fila`,pct(d.feitas,d.total)),
kpi("Carga horária",`${hm(d.seg_feito)} / ${hm(d.seg_total)}`,`${pct(d.seg_feito,d.seg_total).toFixed(1)}% · ${d.palavras.toLocaleString("pt-BR")} palavras`,pct(d.seg_feito,d.seg_total)),
kpi("Previsão de término",d.termino||(d.fila?"calculando":"–"),d.eta?`faltam ${dur(d.eta)} · ${dur(d.ritmo)} por pregação`:"",null),
kpi("Tempo de coleta",dur(d.decorrido),`início ${d.inicio}`,null));
const a=d.andamento;$("agora").replaceChildren(...(a?[el("b",{},`${a.tag} ${a.titulo}`),el("div",{className:"sub"},`${a.modulo} · desde ${(a.inicio||"").slice(11)}`),el("div",{style:"margin-top:8px"},a.etapa)]:[el("span",{className:"sub"},d.fila?"Entre uma pregação e a próxima.":"Nada em andamento.")]),
el("div",{className:"sub",style:"margin-top:10px"},`Volume: ${d.mb_texto.toFixed(1)} MB de texto · ${d.gb_audio.toFixed(2)} GB de áudio no Whisper (${d.whisper} pregações). Legenda não baixa vídeo.`));
const c=d.descoberta;$("desc").replaceChildren(el("div",{},c.terminou?`Concluída: ${c.checados} descrições conferidas.`:c.total?`Conferindo descrições: ${c.checados} de ${c.total}.`:"Aguardando início."),bar(pct(c.checados,c.total)),el("div",{className:"sub",style:"margin-top:8px"},`${c.novos} pregações a mais achadas (🔎) · ${c.fora} vídeos fora por serem louvor ou podcast${c.erros?` · ${c.erros} vídeos não abriram`:""}. O total pode subir até esta busca acabar.`));
$("anos").replaceChildren(...d.anos.map(y=>el("div",{className:"ano"},el("span",{},(y.ativo?"🔄 ":y.feitas==y.total?"✅ ":"⏳ ")+y.ano),bar(pct(y.feitas,y.total)),el("span",{style:"text-align:right"},`${y.feitas} / ${y.total}`))));
const R=d.ritmos,box=$("ritmo");if(R.length){const m=Math.max(...R,1),ns="http://www.w3.org/2000/svg",s=document.createElementNS(ns,"svg");s.setAttribute("viewBox","0 0 400 70");s.setAttribute("preserveAspectRatio","none");
R.forEach((v,i)=>{const r=document.createElementNS(ns,"rect"),w=400/40,h=Math.max(2,v/m*66);r.setAttribute("x",i*w);r.setAttribute("y",70-h);r.setAttribute("width",w-2);r.setAttribute("height",h);r.setAttribute("fill","var(--ok)");r.appendChild(document.createElementNS(ns,"title")).textContent=dur(v);s.append(r)});
box.replaceChildren(s,el("div",{className:"sub"},`Maior: ${dur(m)} · última: ${dur(R[R.length-1])}`))}else box.replaceChildren(el("span",{className:"sub"},"Sem dados ainda."));
const av=[...d.falhas.map(f=>[f.tag,f.titulo,`falhou (${f.tentativas} de 3 tentativas)`,f.url]),...d.revisar.map(f=>[f.tag,f.titulo,f.motivo,f.url]),...d.indisponiveis.map(f=>["",f.titulo,"indisponível no YouTube",`https://www.youtube.com/watch?v=${f.video_id}`])];
$("atencao").hidden=!av.length;$("aten").replaceChildren(...av.map(x=>el("div",{},`${x[0]} `,link(x[1],x[3]),el("span",{className:"sub"},` · ${x[2]}`))));
$("ult").replaceChildren(linha(["Hora","Pregação","Palavras","Commit"],true),...d.ultimas.map(u=>linha([u.fim,`${u.tag} ${u.titulo}`,u.palavras.toLocaleString("pt-BR"),link(u.commit||"…",u.link)])));lista()}
async function puxa(){falta=INT;try{pinta(await(await fetch("estado.json",{cache:"no-store"})).json())}catch(e){$("geral").textContent="⚠️ Painel sem resposta; tentando de novo."}}
setInterval(()=>{falta--;if(falta<=0)puxa();$("conta").textContent=`${Math.floor(falta/60)}:${String(falta%60).padStart(2,"0")}`},1000);
$("ja").onclick=e=>{e.preventDefault();puxa()};$("q").oninput=lista;puxa();
</script></body></html>"""


class Servidor(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.split("?")[0] == "/estado.json":
            corpo, tipo = json.dumps(estado(), ensure_ascii=False).encode(), "application/json; charset=utf-8"
        elif self.path.split("?")[0] == "/":
            corpo, tipo = PAGINA.encode(), "text/html; charset=utf-8"
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", tipo)
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(corpo)

    def log_message(self, *_):
        pass


ThreadingHTTPServer(("127.0.0.1", PORTA), Servidor).serve_forever()
