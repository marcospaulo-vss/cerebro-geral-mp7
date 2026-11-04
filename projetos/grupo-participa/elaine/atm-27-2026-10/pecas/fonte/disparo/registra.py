# Registra um disparo de API na planilha de mensageria assim que ele sai (pela ponte local,
# automacao/planilha-local). Uso direto: registra.py <template> <bulkId> <aceitos> <rejeitados>
# O envia.py chama sozinho depois de todo envio que não é teste. Falha aqui nunca derruba o envio.
import json, os, subprocess, sys, time
PLANILHA = "1-Hiw6t2EFk1b8lU8_dtQGztFcTlTTgse3VWAqYtda9U"  # ATM 2 Elaine · MENSAGERIA
PONTE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../../../../automacao/planilha-local/planilha.py")
PRECO = 0.05  # Utilidade, Infobip

def ponte(*a):
    r = subprocess.run(["python3", "-I", os.path.normpath(PONTE), *a], capture_output=True, text=True, timeout=180)
    return json.loads(r.stdout or '{"ok": false}')

def registra(tpl, bulk, aceitos, rej):
    hoje, hora = time.strftime("%d/%m/%Y"), time.strftime("%H:%M")
    curto = tpl.replace("sem_atm_27_2026_10_", "")
    custo = f"R$ {aceitos * PRECO:.2f}".replace(".", ",")
    feito = []
    # aba API: a linha AGENDADA desse template vira ENVIADA, com as métricas puxando da aba PAINEL
    api = ponte("ler", PLANILHA, "API!A1:W150").get("r", [])
    for n, row in enumerate(api, 1):
        if len(row) > 22 and curto in row[22] and row[9] in ("AGENDADA", "PENDENTE", "APROVADA", "PLANEJADO"):
            v = lambda c: f'=IFERROR(VALUE(VLOOKUP("{bulk}";PAINEL!A:F;{c};0));"")'
            ponte("gravar", PLANILHA, f"API!H{n}", json.dumps([[hora]]))
            ponte("gravar", PLANILHA, f"API!J{n}", json.dumps([["ENVIADA"]]))
            ponte("gravar", PLANILHA, f"API!K{n}:M{n}", json.dumps([[f'=IFERROR(VALUE(VLOOKUP("{bulk}";PAINEL!A:F;3;0));{aceitos})', v(4), f'=IFERROR(L{n}/K{n};"")']]))
            ponte("gravar", PLANILHA, f"API!R{n}:V{n}", json.dumps([[v(6), f'=IFERROR(R{n}/K{n};"")', "DISPARO", 0, f"=K{n}"]]))
            ponte("gravar", PLANILHA, f"API!X{n}", json.dumps([[f"=K{n}*0,05"]]))
            feito.append(f"API linha {n}")
            break
    # aba AGENDA: a linha do template vira FEITO
    ag = ponte("ler", PLANILHA, "AGENDA!A1:G80").get("r", [])
    for n, row in enumerate(ag, 1):
        if len(row) > 3 and curto in row[2] and row[3] not in ("FEITO", "CANCELADO"):
            ponte("gravar", PLANILHA, f"AGENDA!D{n}", json.dumps([["FEITO"]]))
            ponte("gravar", PLANILHA, f"AGENDA!G{n}", json.dumps([[f"{aceitos} aceitos às {hora}, {rej} rejeitados, ~{custo} (bulkId {bulk})"]]))
            feito.append(f"AGENDA linha {n}")
            break
    # aba NOTAS: sempre
    ponte("anexar", PLANILHA, "NOTAS", json.dumps([[hoje, hora, "API", f"{bulk} enviado ({curto})",
          f"{aceitos} aceitos, {rej} rejeitados, ~{custo}. Entregues e falhas sobem sozinhos na aba API pela aba PAINEL",
          "FEITO", "ALTA", "script", "registro automático"]]))
    feito.append("NOTAS")
    return feito

if __name__ == "__main__":
    t, b, a, r = sys.argv[1:5]
    print(json.dumps({"registrado": registra(t, b, int(a), int(r))}, ensure_ascii=False))
