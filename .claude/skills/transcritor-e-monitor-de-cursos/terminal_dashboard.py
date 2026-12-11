#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
====================================================================================================
MOTOR DE DASHBOARD UNIVERSAL NO TERMINAL — TRANSCRIÇÕES & PROCESSAMENTO DE CURSOS
Compatível com: Telegram, YouTube, Áreas de Membros e Diretórios Locais
Atualização: 2s (Tela Interativa) | Checkpoints: 12s (Modo Log / Histórico)
====================================================================================================
"""

import os
import sys
import json
import time
import re
import argparse
import subprocess
from datetime import datetime, timedelta
from pathlib import Path

# Ajustar saída para UTF-8 em qualquer sistema operacional
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

# Cores e Estilos ANSI para Terminal
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
CYAN = "\033[1;36m"
BLUE = "\033[1;34m"
GREEN = "\033[1;32m"
YELLOW = "\033[1;33m"
MAGENTA = "\033[1;35m"
RED = "\033[1;31m"
WHITE = "\033[1;37m"
GRAY = "\033[90m"
BG_BLUE = "\033[44m"
BG_DARK = "\033[40m"

SPARK_CHARS = [" ", " ", "▂", "▃", "▄", "▅", "▆", "▇", "█"]

def bar_str(pct, length=24, char="█", empty="░"):
    """Gera barra de progresso em texto puro com precisão de caracteres."""
    pct = max(0.0, min(100.0, pct))
    filled = int(round((pct / 100.0) * length))
    return char * filled + empty * (length - filled)

def format_seconds(seconds):
    """Converte segundos em string legível hh:mm:ss ou mm:ss."""
    sec = int(max(0, seconds))
    h = sec // 3600
    m = (sec % 3600) // 60
    s = sec % 60
    if h > 0:
        return f"{h}h {m:02d}m {s:02d}s"
    elif m > 0:
        return f"{m}m {s:02d}s"
    else:
        return f"{s}s"

def format_hours_minutes(hours_decimal):
    """Converte horas decimais em hh:mm."""
    total_minutes = int(hours_decimal * 60)
    h = total_minutes // 60
    m = total_minutes % 60
    return f"{h}h {m:02d}m"

def render_sparkline(values, max_len=16):
    """Renderiza uma sparkline Unicode para sequência de valores."""
    if not values:
        return ""
    vals = values[-max_len:]
    min_v = min(vals)
    max_v = max(vals)
    span = max_v - min_v
    if span <= 0.001:
        return SPARK_CHARS[4] * len(vals)
    line = []
    for v in vals:
        idx = int(((v - min_v) / span) * (len(SPARK_CHARS) - 1))
        idx = max(0, min(len(SPARK_CHARS) - 1, idx))
        line.append(SPARK_CHARS[idx])
    return "".join(line)

def get_git_recent_commits(base_dir, max_count=8, tag_filter=None):
    """Recupera últimos commits git relacionados a transcrições com timing."""
    commits = []
    try:
        cmd = ["git", "log", "-n", "40", "--format=%H|%ad|%s", "--date=format:%Y-%m-%d %H:%M:%S"]
        res = subprocess.run(cmd, cwd=base_dir, capture_output=True, text=True, timeout=3)
        if res.returncode == 0:
            lines = res.stdout.strip().splitlines()
            for line in lines:
                parts = line.split("|", 2)
                if len(parts) >= 3:
                    chash, cdate, cmsg = parts[0][:7], parts[1], parts[2]
                    if "transcreve" in cmsg.lower() or "feat(" in cmsg.lower():
                        # Extrai tag e número se houver
                        m_tag = re.search(r"#[A-Za-z0-9]+", cmsg)
                        m_num = re.search(r"\((\d+)/(\d+)\)", cmsg)
                        tag = m_tag.group(0) if m_tag else ""
                        num = int(m_num.group(1)) if m_num else None
                        tot = int(m_num.group(2)) if m_num else None
                        
                        # Limpa mensagem
                        clean_msg = cmsg
                        if " - " in clean_msg:
                            clean_msg = clean_msg.split(" - ", 1)[1]
                        if "(" in clean_msg:
                            clean_msg = clean_msg.split(" (")[0]
                        clean_msg = clean_msg.strip()

                        commits.append({
                            "hash": chash,
                            "date": cdate,
                            "time": cdate.split()[1] if " " in cdate else cdate,
                            "tag": tag,
                            "num": num,
                            "total": tot,
                            "msg": clean_msg
                        })
    except Exception:
        pass
    return commits[:max_count]

def get_commit_timing_map(base_dir, start_time_global):
    """Mapeia o tempo de execução individual de cada aula com base nos commits."""
    timings = {}
    try:
        cmd = ["git", "log", "--format=%ad | %s", "--date=format:%Y-%m-%d %H:%M:%S", "--reverse"]
        res = subprocess.run(cmd, cwd=base_dir, capture_output=True, text=True, timeout=5)
        if res.returncode == 0:
            lines = res.stdout.strip().splitlines()
            prev_time = start_time_global
            for line in lines:
                if "transcreve" in line.lower() or "feat(" in line.lower():
                    parts = line.split(" | ", 1)
                    if len(parts) == 2:
                        dt_str, msg = parts[0], parts[1]
                        m_tag = re.search(r"#[A-Za-z0-9]+", msg)
                        m_num = re.search(r"\((\d+)/(\d+)\)", msg)
                        tag = m_tag.group(0) if m_tag else ""
                        num = int(m_num.group(1)) if m_num else 0
                        try:
                            end_time = datetime.strptime(dt_str, "%Y-%m-%d %H:%M:%S")
                            dur_sec = max(1, int((end_time - prev_time).total_seconds()))
                            # Se for mais que 2 horas provavelmente foi uma pausa
                            if dur_sec > 7200:
                                dur_sec = 240
                            timings[tag] = {
                                "num": num,
                                "tag": tag,
                                "dur_sec": dur_sec,
                                "dur_min": round(dur_sec / 60.0, 1),
                                "termino": end_time.strftime("%H:%M:%S")
                            }
                            prev_time = end_time
                        except Exception:
                            pass
    except Exception:
        pass
    return timings

def check_worker_process(pattern="processar_"):
    """Checa se o worker de download/transcrição está ativo via ps aux."""
    try:
        res = subprocess.run(["ps", "aux"], capture_output=True, text=True, timeout=2)
        if res.returncode == 0:
            for line in res.stdout.splitlines():
                if pattern in line and "grep" not in line and "monitor" not in line and "dashboard" not in line:
                    parts = line.split()
                    pid = parts[1] if len(parts) > 1 else "?"
                    cpu = parts[2] if len(parts) > 2 else "?"
                    return True, pid, cpu
    except Exception:
        pass
    return False, None, None

def load_data(base_dir, curso_nome=None):
    """Carrega dados do curso (suporta Telegram, YouTube ou pasta local)."""
    base_path = Path(base_dir)
    
    # 1. Tentar detectar curso ativo
    cursos_dir = base_path / "cursos"
    explicit_dir = (cursos_dir / curso_nome) if curso_nome else None
    if explicit_dir and explicit_dir.exists():
        target_dir = explicit_dir
    else:
        candidatos = []
        if explicit_dir:
            candidatos.append(explicit_dir)

        # Detecta automaticamente
        if cursos_dir.exists():
            for d in cursos_dir.iterdir():
                if d.is_dir() and (d / "progresso.json").exists():
                    candidatos.append(d)

        if not candidatos:
            # Fallback para a raiz
            candidatos.append(base_path)

        # Prioriza o curso que estiver em execução ativa
        target_dir = candidatos[0]
        for c in candidatos:
            prog_file = c / "progresso.json"
            if prog_file.exists():
                try:
                    data = json.loads(prog_file.read_text(encoding="utf-8"))
                    if data.get("em_andamento") and data.get("em_andamento").get("etapa") != "⏸️ Pausado pelo Usuário":
                        target_dir = c
                        break
                except Exception:
                    pass

    prog_file = target_dir / "progresso.json"
    progresso = {"concluidos": [], "em_andamento": None}
    if prog_file.exists():
        try:
            progresso = json.loads(prog_file.read_text(encoding="utf-8"))
        except Exception:
            pass

    # Procurar varredura
    scan = {"aulas": []}
    scan_candidatos = [
        target_dir / "varredura.json",
        base_path / "varredura_promovaweb.json",
        base_path / "varredura_bracaioli.json",
        base_path / "scan_youtube.json",
        base_path / "youtube_links.json"
    ]
    for sc in scan_candidatos:
        if sc.exists():
            try:
                scan = json.loads(sc.read_text(encoding="utf-8"))
                if scan.get("aulas"):
                    break
            except Exception:
                pass

    return target_dir, progresso, scan

def render_dashboard(base_dir, curso_slug=None, clear_screen=True):
    """Renderiza a visualização rica do dashboard no terminal."""
    target_dir, progresso, scan = load_data(base_dir, curso_slug)
    
    aulas = scan.get("aulas", [])
    concluidos = progresso.get("concluidos", [])
    total_aulas = len(aulas) or progresso.get("total_aulas", 462)
    num_concluidos = len(concluidos)
    pct_global = (num_concluidos / total_aulas) * 100.0 if total_aulas > 0 else 0.0

    # Determinar horário de início
    # Tenta obter do progresso ou usa default
    inicio_str = progresso.get("inicio_coleta", "2026-10-19 12:45:05")
    try:
        start_time = datetime.strptime(inicio_str, "%Y-%m-%d %H:%M:%S")
    except Exception:
        start_time = datetime.now() - timedelta(hours=1)

    now = datetime.now()
    decorrido_sec = max(1, int((now - start_time).total_seconds()))
    decorrido_str = format_seconds(decorrido_sec)

    # Timings de commits e ritmo
    timings = get_commit_timing_map(base_dir, start_time)
    duracoes = [t["dur_sec"] for t in timings.values()]
    media_sec = (sum(duracoes) / len(duracoes)) if duracoes else (decorrido_sec / num_concluidos if num_concluidos > 0 else 240)
    # Se média for irreal (> 20 min) limita a valor médio razoável
    if media_sec > 900:
        media_sec = 240

    aulas_por_hora = (3600.0 / media_sec) if media_sec > 0 else 0.0
    aulas_restantes = max(0, total_aulas - num_concluidos)
    tempo_restante_sec = int(aulas_restantes * media_sec)
    previsao_dt = now + timedelta(seconds=tempo_restante_sec)
    previsao_str = previsao_dt.strftime("%d/%m às %H:%M")
    restante_str = format_seconds(tempo_restante_sec)

    # Volumetria e Carga Horária
    total_gb = progresso.get("total_gb", scan.get("total_tamanho_gb", 49.57))
    total_horas = progresso.get("total_horas", scan.get("duracao_total_horas", 91.42))
    
    # Calcular volumetria concluída a partir das aulas
    bytes_done = 0
    bytes_total = 0
    duration_done_sec = 0
    duration_total_sec = 0
    
    modules = {}
    for a in aulas:
        sz = a.get("size_bytes", 0) or int(a.get("size_mb", 0) * 1024 * 1024)
        bytes_total += sz
        dur = a.get("duration_seconds", 0)
        duration_total_sec += dur
        
        m_nome = a.get("modulo", "Geral") or "Geral"
        if m_nome not in modules:
            modules[m_nome] = {"total": 0, "done": 0, "bytes_done": 0, "bytes_total": 0, "dur_sec": 0}
        modules[m_nome]["total"] += 1
        modules[m_nome]["bytes_total"] += sz
        modules[m_nome]["dur_sec"] += dur

        mid = a.get("msg_id", a.get("id"))
        if mid in concluidos:
            bytes_done += sz
            duration_done_sec += dur
            modules[m_nome]["done"] += 1
            modules[m_nome]["bytes_done"] += sz

    # Se não tiver soma direta por bytes, usa proporcional
    if bytes_total > 0:
        gb_done = bytes_done / (1024**3)
        gb_total_calc = bytes_total / (1024**3)
    else:
        gb_done = (pct_global / 100.0) * total_gb
        gb_total_calc = total_gb

    pct_vol = (gb_done / gb_total_calc) * 100.0 if gb_total_calc > 0 else pct_global

    # Carga Horária
    if duration_total_sec > 0:
        horas_done_str = format_seconds(duration_done_sec)
        horas_tot_str = format_seconds(duration_total_sec)
    else:
        horas_done_num = (pct_global / 100.0) * total_horas
        horas_done_str = format_hours_minutes(horas_done_num)
        horas_tot_str = format_hours_minutes(total_horas)

    # Checar worker
    is_worker_alive, worker_pid, worker_cpu = check_worker_process("processar_")
    if num_concluidos >= total_aulas and total_aulas > 0:
        status_tag = f"{GREEN}🏁 CONCLUÍDO 100%{RESET}"
    elif is_worker_alive:
        status_tag = f"{GREEN}🟢 ATIVO (PID: {worker_pid} | CPU: {worker_cpu}%){RESET}"
    else:
        status_tag = f"{YELLOW}⏸️ AGUARDANDO / PAUSADO{RESET}"

    # Metadados do Curso e Fonte
    curso_titulo = progresso.get("curso", "Formação - Promova Web")
    especialista = progresso.get("especialista", "Luiz Eduardo Fonseca")
    canal_id = progresso.get("canal_id", scan.get("canal_id", ""))
    fonte_desc = f"📱 Telegram (Canal ID: {canal_id})" if canal_id else "🔴 YouTube / Acervo Digital"

    # Atividade Atual
    em_andamento = progresso.get("em_andamento")
    
    # Git Commits
    recent_commits = get_git_recent_commits(base_dir, max_count=6)

    # Últimas durações para gráfico de ritmo
    ultimas_aulas = list(timings.values())[-8:] if timings else []
    spark_vals = [t["dur_min"] for t in list(timings.values())[-16:]] if timings else []

    # RENDERIZAÇÃO
    output = []
    width = 96
    sep = "=" * width
    thin_sep = "─" * width

    output.append(f"{CYAN}{sep}{RESET}")
    output.append(f"  {BOLD}🎙️ MONITOR & DASHBOARD EM TEMPO REAL — {curso_titulo.upper()}{RESET}")
    output.append(f"  {DIM}Especialista:{RESET} {WHITE}{especialista}{RESET} | {DIM}Fonte:{RESET} {fonte_desc} | {DIM}Motor:{RESET} {WHITE}Whisper Large-v3-Turbo (Metal M1){RESET}")
    output.append(f"{CYAN}{sep}{RESET}")

    # Painel 1: Cronometria e Ritmo
    output.append(f"\n{BOLD}[ ⏱️ CRONOMETRIA & RITMO DE PRODUÇÃO ]{RESET}")
    output.append(f"  {DIM}🚀 Início da Coleta   :{RESET} {WHITE}{start_time.strftime('%d/%m/%Y às %H:%M:%S')}{RESET}    {DIM}⚡ Ritmo Médio        :{RESET} {CYAN}{media_sec/60:.1f} min/aula{RESET} ({aulas_por_hora:.1f} aulas/h)")
    output.append(f"  {DIM}⏳ Tempo Decorrido    :{RESET} {YELLOW}{decorrido_str}{RESET}                {DIM}🏁 Previsão de Término:{RESET} {GREEN}~{previsao_str}{RESET} (Restam ~{restante_str})")
    output.append(f"  {DIM}⚙️ Worker de Fundo    :{RESET} {status_tag}     {DIM}🌐 Painel Web Local   :{RESET} {BLUE}http://localhost:8879{RESET}")

    # Painel 2: Progresso Global e Volumetria
    output.append(f"\n{BOLD}[ 🎯 PROGRESSO GLOBAL & VOLUMETRIA ]{RESET}")
    b_glob = bar_str(pct_global, 26)
    b_vol = bar_str(pct_vol, 26)
    output.append(f"  {DIM}📚 Aulas Transcritas  :{RESET} [{GREEN}{b_glob}{RESET}] {BOLD}{pct_global:5.1f}%{RESET} ({num_concluidos}/{total_aulas} aulas | {aulas_restantes} na fila)")
    output.append(f"  {DIM}📦 Volume de Dados    :{RESET} [{CYAN}{b_vol}{RESET}] {BOLD}{pct_vol:5.1f}%{RESET} ({gb_done:.2f} GB / {gb_total_calc:.2f} GB processados)")
    output.append(f"  {DIM}⏱️ Carga Horária      :{RESET} [{MAGENTA}{b_glob}{RESET}] {BOLD}{pct_global:5.1f}%{RESET} ({horas_done_str} / {horas_tot_str} transcritas)")
    output.append(f"  {DIM}💸 Custo de IA        :{RESET} {GREEN}R$ 0,00{RESET} {DIM}(0 tokens gastos — Execução 100% local com aceleração de hardware Metal){RESET}")

    # Painel 3: Atividade Atual em Tempo Real
    output.append(f"\n{BOLD}[ ⚡ ATIVIDADE ATUAL EM TEMPO REAL ]{RESET}")
    if em_andamento:
        tag_act = em_andamento.get("tag", "---")
        tit_act = em_andamento.get("titulo", "---")
        mod_act = em_andamento.get("modulo", "---")
        sub_act = em_andamento.get("submodulo", "").replace("=", "").strip()
        sub_txt = f" > {sub_act}" if sub_act else ""
        etapa_act = em_andamento.get("etapa", "Em Execução")
        sz_act = em_andamento.get("size_mb", 0)
        
        # Cor da etapa
        if "Baixando" in etapa_act:
            etapa_color = CYAN
            icon = "📥"
        elif "Áudio" in etapa_act:
            etapa_color = YELLOW
            icon = "🎵"
        elif "Whisper" in etapa_act or "Transcrevendo" in etapa_act:
            etapa_color = MAGENTA
            icon = "✍️"
        elif "Pausado" in etapa_act:
            etapa_color = RED
            icon = "⏸️"
        else:
            etapa_color = GREEN
            icon = "🔄"

        output.append(f"  {DIM}▶️ Aula Ativa         :{RESET} {BOLD}{WHITE}{tag_act} - {tit_act}{RESET}")
        output.append(f"  {DIM}📁 Módulo / Trilha    :{RESET} {WHITE}{mod_act}{sub_txt}{RESET}")
        output.append(f"  {DIM}📦 Tamanho Original   :{RESET} {WHITE}{sz_act} MB{RESET}")
        output.append(f"  {DIM}⚙️ Etapa em Execução  :{RESET} {icon} {etapa_color}{BOLD}{etapa_act}{RESET}")
    else:
        output.append(f"  {DIM}Aguardando início de nova aula na fila...{RESET}")

    # Painel 4: Gráfico de Ritmo de Execução
    if ultimas_aulas:
        output.append(f"\n{BOLD}[ 📊 GRÁFICO DE RITMO DAS ÚLTIMAS AULAS (MINUTOS POR AULA) ]{RESET}")
        max_dur = max(t["dur_min"] for t in ultimas_aulas) if ultimas_aulas else 5.0
        max_dur = max(max_dur, 4.0)
        for t in ultimas_aulas:
            p_bar = (t["dur_min"] / max_dur) * 100.0
            r_bar = bar_str(p_bar, 18, char="■", empty=" ")
            output.append(f"  {DIM}{t['tag']:<7}{RESET} [{CYAN}{r_bar}{RESET}] {t['dur_min']:4.1f} min {DIM}(finalizada às {t['termino']}){RESET}")
        if spark_vals:
            spark = render_sparkline(spark_vals, 24)
            output.append(f"  {DIM}Tendência recente:{RESET} {CYAN}{spark}{RESET} {DIM}(Ritmo médio sustentado ~{media_sec/60:.1f}m por aula){RESET}")

    # Painel 5: Progresso Gráfico por Módulo
    output.append(f"\n{BOLD}[ 📁 PROGRESSO GRÁFICO POR MÓDULO ]{RESET}")
    for mod_name, m_info in modules.items():
        m_pct = (m_info["done"] / m_info["total"]) * 100.0 if m_info["total"] > 0 else 0.0
        m_bar = bar_str(m_pct, 16)
        if m_pct >= 100.0:
            status_icon = f"{GREEN}✅{RESET}"
            bar_color = GREEN
        elif m_pct > 0.0:
            status_icon = f"{YELLOW}🔄{RESET}"
            bar_color = YELLOW
        else:
            status_icon = f"{GRAY}⏳{RESET}"
            bar_color = GRAY
        
        mod_gb = (m_info["bytes_total"] / (1024**3)) if m_info["bytes_total"] > 0 else 0.0
        clean_mod = mod_name[:36]
        output.append(f"  {status_icon} {clean_mod:<36} [{bar_color}{m_bar}{RESET}] {m_pct:3.0f}% ({m_info['done']:3d}/{m_info['total']:3d}) | {mod_gb:4.1f} GB")

    # Painel 6: Cronograma Detalhado — Últimas Transcrições Sincronizadas
    if recent_commits:
        output.append(f"\n{BOLD}[ 📝 CRONOGRAMA DETALHADO — ÚLTIMAS TRANSCRIÇÕES SINCRONIZADAS NO GIT ]{RESET}")
        for c in recent_commits:
            tag_str = f"{CYAN}{c['tag']}{RESET}" if c['tag'] else ""
            num_str = f"({c['num']}/{c['total']})" if c['num'] else ""
            output.append(f"  {DIM}• {c['time']}{RESET} {tag_str} {WHITE}{c['msg'][:48]:<48}{RESET} {DIM}{num_str}{RESET} {GRAY}[{c['hash']}]{RESET}")

    output.append(f"\n{CYAN}{sep}{RESET}")
    output.append(f"  {DIM}⚡ Atualizando a cada 2s [Checkpoints de Log a cada 12s] | Pressione Ctrl+C para sair (o processo continua){RESET}")
    output.append(f"{CYAN}{sep}{RESET}")

    rendered_text = "\n".join(output)
    
    if clear_screen:
        # Usa escape ANSI para limpar a tela sem flickering brusco
        sys.stdout.write("\033[2J\033[H")
    sys.stdout.write(rendered_text + "\n")
    sys.stdout.flush()

    return {
        "pct_global": pct_global,
        "concluidos": num_concluidos,
        "total": total_aulas,
        "decorrido_str": decorrido_str,
        "previsao_str": previsao_str,
        "media_sec": media_sec
    }

def main():
    parser = argparse.ArgumentParser(description="Dashboard Universal de Transcrição no Terminal")
    parser.add_argument("--curso", help="Slug do curso específico (ex: formacao-promova-web)")
    parser.add_argument("--base-dir", default=os.getcwd(), help="Diretório base do repositório")
    parser.add_argument("--interval", type=float, default=2.0, help="Intervalo de atualização em segundos (padrão: 2s)")
    parser.add_argument("--log-interval", type=float, default=12.0, help="Intervalo para checkpoint textual resumido em log (padrão: 12s)")
    parser.add_argument("--once", action="store_true", help="Renderiza uma única vez e sai")
    parser.add_argument("--no-clear", action="store_true", help="Não limpa a tela entre atualizações (modo log)")
    args = parser.parse_args()

    if args.once:
        render_dashboard(args.base_dir, args.curso, clear_screen=not args.no_clear)
        return

    last_log_time = time.time()
    try:
        while True:
            t0 = time.time()
            data = render_dashboard(args.base_dir, args.curso, clear_screen=not args.no_clear)
            
            # Checkpoint a cada 12 segundos (se estiver em modo no-clear/log)
            if args.no_clear and (t0 - last_log_time) >= args.log_interval:
                print(f"[CHECKPOINT 12s] Progresso: {data['pct_global']:.1f}% ({data['concluidos']}/{data['total']}) | ETA: {data['previsao_str']}")
                last_log_time = t0

            time.sleep(args.interval)
    except KeyboardInterrupt:
        print(f"\n{YELLOW}Dashboard finalizado no terminal. O worker de download/transcrição continua rodando em segundo plano.{RESET}")

if __name__ == "__main__":
    main()
