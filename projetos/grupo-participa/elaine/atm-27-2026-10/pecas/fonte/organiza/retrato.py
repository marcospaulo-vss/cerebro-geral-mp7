# Retrato da planilha para o organiza_copy.py, preservando na coluna G o link do doc de revisão antigo (lido dos MDs atuais).
import json,subprocess,glob,re,os
S=os.path.dirname(os.path.abspath(__file__)); os.chdir("/Users/admcsm/orca/cerebro-geral-mp7")
PL="automacao/planilha-local/planilha.py"; ID="1-Hiw6t2EFk1b8lU8_dtQGztFcTlTTgse3VWAqYtda9U"; C="projetos/grupo-participa/elaine/atm-27-2026-10/copy"
for t,r,cd in (("API","A1:AE57","api"),("E-MAIL","A1:Y43","email"),("GRUPO","A1:P72","grupo")):
    f=json.loads(subprocess.run(["python3",PL,"formulas",ID,f"{t}!{r}"],capture_output=True,text=True).stdout)
    v=subprocess.run(["python3",PL,"ler",ID,f"{t}!{r}"],capture_output=True,text=True).stdout
    for p in glob.glob(f"{C}/{cd}/[1-7]-*/*.md"):
        s=open(p).read(); n=int(re.search(rf"{re.escape(t)}, linha (\d+)",s).group(1))
        m=re.search(r"Doc de revisão \(antigo\) \| \[abrir\]\(([^)]+)\)",s)
        f["r"][n-1][6]=f'=HYPERLINK("{m.group(1)}";"x")' if m else ""
    json.dump(f,open(f"{S}/{t}_f.json","w"),ensure_ascii=False); open(f"{S}/{t}_v.json","w").write(v)
print("retrato ok")
