"""Prévias das peças da 3ª noite (09/12): grupo, enquete e API, no molde do previas.py, para os docs.
Uso: <python com playwright> noite3/previa_noite.py <saída>  →  <ID>.jpg e previas.json"""
import os, sys
sys.dont_write_bytecode=True; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/..',D]
import previas as V, importlib.util as u
s=u.spec_from_file_location('noite3_pecas',D+'/pecas.py'); N=u.module_from_spec(s); s.loader.exec_module(N)
V.P.clear()
for i,v in N.GRUPO_TODOS.items(): V.P[i]=('grupo',{'corpo':V.wpp(N.texto_grupo(i)),'img':N.url(i),'hora':v[0]})
for i,v in N.ENQ.items(): V.P[i]=('grupo',{'corpo':V.wpp(N.texto_grupo(i)),'hora':v[0]})
for i,v in N.API.items(): V.P[i]=('api',{'corpo':V.wpp(N.texto_api(i,'Maria')),'img':N.url(i),'bot':[('Abrir no YouTube','url')],'hora':v[0]})
if __name__=='__main__': V.main(os.path.abspath(sys.argv[1]))
