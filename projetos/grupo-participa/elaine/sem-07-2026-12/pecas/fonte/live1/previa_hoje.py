"""Prévias das peças CPL 1 · É hoje (G016, A031, E013) no molde do previas.py, para os docs. Uso: <python com playwright> live1/previa_hoje.py <saída>"""
import os, sys, json
sys.dont_write_bytecode=True; D=os.path.dirname(os.path.abspath(__file__))+'/..'; sys.path[:0]=[D]
import previas as V, disparos_email as X
GI=V.GI
G=("*É hoje, às 19h30.*\nHoje à noite eu respondo à pergunta que quase nenhuma família faz a tempo: *será que a sua família precisa de estruturação patrimonial?*\n\n"
   "👉 Link da 1ª noite: https://o.guardioesdolegado.com.br/sua-familia-precisa-g\n\nVou te contar de três famílias que achavam que estava tudo certo e fazer com você um diagnóstico de quatro perguntas.\n\n"
   "Separe papel e caneta e chame quem decide com você: você vai sair com um número anotado, o da sua família.\n\nToque no link agora e ative o lembrete do YouTube para não perder o começo. 🔔")
A=("Olá, Maria. Aqui é a Dra. Elaine Montenegro.\n\nAviso da sua inscrição: hoje, às 19h30 (horário de Brasília), é a 1ª noite do Seminário de Estruturação Patrimonial da Família, ao vivo no YouTube.\n\nO link de acesso está no botão abaixo.")
V.P.clear()
V.P['G016']=('grupo',{'corpo':V.wpp(G),'img':GI+'sem_07_cpl1_hoje_grupo.jpg','hora':'11:30'})
V.P['A031']=('api',{'corpo':V.wpp(A),'img':GI+'sem_07_cpl1_hoje_api.jpg','bot':[('Acessar','url')],'hora':'12:00'})
v=X.P['E013']; V.P['E013']=('mail',{'html':X.corpo('E013'),'ass':v[4],'pre':v[5],'hora':v[2]})
V.main(os.path.abspath(sys.argv[1]))
