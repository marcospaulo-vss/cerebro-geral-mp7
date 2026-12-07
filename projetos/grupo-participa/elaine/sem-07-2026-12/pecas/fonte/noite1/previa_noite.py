"""Prévias das peças da 1ª noite (07/12): grupo G017–G030 e API A032–A035, no molde do previas.py, para os docs.
Uso: <python com playwright> noite1/previa_noite.py <saída>  →  <ID>.jpg (ou <ID>-1, -2...) e previas.json"""
import os, sys
sys.dont_write_bytecode=True; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/..',D]
import previas as V, importlib.util as u
s=u.spec_from_file_location('noite1_pecas',D+'/pecas.py'); N=u.module_from_spec(s); s.loader.exec_module(N)
V.P.clear()
for i,v in N.GRUPO.items(): V.P[i]=('grupo',{'corpo':V.wpp(N.texto_grupo(i)),'img':V.GI+N.img(i),'hora':v[0]})
for i,v in N.API.items(): V.P[i]=('api',{'corpo':V.wpp(N.texto_api(i,'Maria')),'img':V.GI+N.img(i),'bot':[('Acessar','url')],'hora':v[0]})
if __name__=='__main__': V.main(os.path.abspath(sys.argv[1]))
