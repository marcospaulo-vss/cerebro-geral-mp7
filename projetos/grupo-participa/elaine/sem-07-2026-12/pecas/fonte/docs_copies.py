"""Gera um HTML por peça (ficha, tema, gancho do roteiro, cuidados e copy em branco) para virar Google Doc.
Uso, da raiz do repo: python3 -I docs_copies.py <pecas.json> <pasta de saída>   (pecas.json: linhas da planilha)"""
import sys, os, json, html, re
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/../../painel'); sys.dont_write_bytecode=True
import conteudo
R={r['id']:r for r in conteudo.monta()['rot']}; P=json.load(open(sys.argv[1])); OUT=sys.argv[2]
h=lambda s: html.escape(str(s),quote=False)
TEMA={'FALTAM 5':('Testamento, doação ou seguro livram a família do inventário?','L3'),'FALTAM 4':('A conversa antes da virada do ano','V3'),'FALTAM 3':('Conta bloqueada e imóvel parado quando um dos pais falta','V1'),'FALTAM 2':('O que muda em 2027 para quem tem imóvel','L2'),'FALTAM 1':('Papel e caneta: amanhã a família descobre o seu número','CPL 1'),'CPL 1':('A sua família precisa disso? O diagnóstico e o caso Rafael','CPL 1'),'CPL 2':('Evitar o inventário e continuar no controle: o cofre da família','CPL 2'),'CPL 3':('O nome da ferramenta e como a família começa','CPL 3')}
DUV={'FALTAM 5':'Já fiz doação, usufruto, testamento, VGBL ou seguro: resolve? (108 pessoas)','FALTAM 4':'Meu caso de família: filho único, sem filhos, segundo casamento (98 pessoas)','FALTAM 3':'Inventário: como funciona, prazo e multa (92 pessoas)','FALTAM 2':'Imposto: ITCMD, ITBI, IR, reforma (241 pessoas) e aluguel (84)','FALTAM 1':'A conta da perda no inventário foi o pico de reação do CPL 1 do PB (218 pessoas em 8 minutos)','CPL 1':'Meu patrimônio é pequeno, isso é para mim? Filho único precisa?','CPL 2':'Se eu organizar, perco o controle? E o aluguel, continua meu?','CPL 3':'Quanto custa e por onde começo? (95 pessoas)'}
ANC={'CPL 1':{'Vídeo do dia':'Três famílias','Chame quem':'Vídeo de combinados','Falta 1 hora':'O número da sua família','A sala':'Vídeo de combinados','Depois':'O que vem amanhã','começa hoje':'O que você construiu'},'CPL 2':{'Enquete':'Os medos que eu mais','Vídeo do dia':'O mesmo pai, dois finais','Chame quem':'Vídeo de combinados','Falta 1 hora':'Você continua no controle','A sala':'Vídeo de combinados','Depois':'Amanhã e despedida','quase na hora':'Duas famílias'},'CPL 3':{'Enquete':'Os três grupos','História':'Três famílias do Rio','Chame quem':'Vídeo de combinados','Falta 1 hora':'O custo de não decidir','A sala':'Vídeo de combinados','Depois':'Recapitulação e fechamento','quase na hora':'Os três grupos','Abertura da Sess':'O preço','agenda aberta':'A Sessão de Viabilidade'}}
def hm(m): t=19*60+30+round(m); return f'{t//60:02d}h{t%60:02d}'
def bloco(p):
    tema,rid=TEMA[p['etapa']]; r=R[rid]; B=r['b']
    if p['etapa'].startswith('FALTAM'): return r,([b for b in B if 'O número da sua família' in b['n']] or [B[0]])[0] if p['etapa']=='FALTAM 1' else B[0],False
    for k,v in ANC[p['etapa']].items():
        if k in p['peca']: return r,[b for b in B if v in b['n']][0],False
    m=int(p['hora'][:2])*60+int(p['hora'][3:5])-19*60-30
    if m>=0 and re.search(r'10 em 10|Ainda dá|Começou',p['peca']): return r,next(b for b in B if b['i']<=max(m,2.5)<b['f']),True
    return r,[b for b in B if b['n']=='Abertura'][0],False
LIM={'API':'Template de Utilidade, até 1.024 caracteres. Aviso de inscrição, sem tom de venda','E-MAIL':'Assunto até 50 caracteres, prévia até 90. Fundo branco, um botão','GRUPO':'Texto curto para ler no celular, uma ação só','LIGAÇÃO':'Áudio de 25 a 40 segundos, com motivo emocional','SMS':'Até 160 caracteres, sem acento, com o link'}
ACAO={'Enquete':'Votar na enquete','Nome':'Nenhuma, é troca de nome','Vídeo':'Assistir ao vídeo','Chame':'Chamar quem decide junto','Depois':'Voltar no próximo encontro','Abertura da Sess':'Tocar no link da Sessão','História':'Entrar hoje às 19h30'}
def acao(p): return next((v for k,v in ACAO.items() if k in p['peca']),'Entrar no encontro' if p['etapa'].startswith('CPL') else 'Guardar a data e ficar no grupo')
def campos(p):
    pc,c=p['peca'],p['canal']; br='[escrever aqui]'
    if c=='E-MAIL': L=['Assunto','Prévia','Texto','Botão']
    elif c=='API': L=['Nome do template','Corpo','Botões']
    elif c=='LIGAÇÃO': L=['Roteiro do áudio']
    elif c=='SMS': L=['Texto']
    elif 'Enquete' in pc: L=['Pergunta','Opções']
    elif 'Nome' in pc: L=['Nome do grupo']+(['Descrição'] if 'escri' in pc else [])
    else: L=['Mensagem']
    o=''.join(f'<h3>{x}</h3><p>{br}</p>' for x in L)
    if c=='GRUPO' and p['ant']!='NÃO VAI': o+='<h3>Grupos antigos</h3><p>Mesma mensagem, com o link. [escrever aqui só o que mudar]</p>'
    return o
CU=['Primeira pessoa, na voz da Dra. Elaine.','Sem aula, professor, aluno, replay, empresa e blindagem.','Sem travessão, sem promessa de economia e sem "eu garanto".']
IDX=[]
for p in P:
    r,b,vivo=bloco(p); tema=TEMA[p['etapa']][0]; cn=p['canal'].capitalize() if p['canal'] not in('API','SMS') else p['canal']; tit=f"{p['etapa']} · {cn} · {p['hora'].replace(':','h')} · {p['peca']}"
    fi=[('Código',p['cod']),('Dia e hora',f"{p['data']} às {p['hora'].replace(':','h')}"),('Público',p['pub'] or {'API':'Inscritos','E-MAIL':'Inscritos (lista da página)','GRUPO':'Grupos do Seminário','LIGAÇÃO':'Inscritos','SMS':'Inscritos'}[p['canal']]),('Ação única',acao(p)),('Limite',LIM[p['canal']]),('Link',p['link'] or 'a definir')]
    cu=list(CU)+(['"Holding" só depois das 19h38, quando a Dra. Elaine diz o nome.'] if p['etapa']=='CPL 3' else ['Sem a palavra holding: o nome só aparece no CPL 3.'])
    if 'só com ordem' in p['peca']: cu.append('Só sai com ordem explícita do Marcos Paulo. Sem "de/por" e sem "só hoje".')
    if p['etapa']=='CPL 3' and b['i']>=39 and 'só com ordem' not in p['peca']: cu.append('Este momento do encontro é de oferta: preço e link da Sessão só com ordem do Marcos Paulo.')
    tr=[x for x in b['p'] if not x.startswith(('(','['))][:4]
    H='<html><head><meta charset="utf-8"></head><body>'+f'<h1>{h(tit)}</h1><p>Seminário de Estruturação Patrimonial da Família · 07, 08 e 09/12, 19h30</p>'
    H+='<h2>Ficha</h2><table border="1">'+''.join(f'<tr><td><b>{h(a)}</b></td><td>{h(v)}</td></tr>' for a,v in fi)+'</table>'
    H+=f'<h2>Tema</h2><p>{h(tema)}</p><p><b>O que o público pergunta:</b> {h(DUV[p["etapa"]])}</p>'
    H+=f'<h2>Gancho do roteiro</h2><p><b>{h(r["id"])} · {h(b["n"])}</b>'+(f' · no ar das {hm(b["i"])} às {hm(b["f"])}' if vivo else '')+'</p><p>Trecho da fala, só para referência:</p><ul>'+''.join(f'<li>{h(x)}</li>' for x in tr)+'</ul>'
    H+='<h2>Modelo de setembro</h2><p>'+(f'<a href="{h(p["ref"])}">Abrir o modelo</a>' if p['ref'] else 'Sem modelo direto desta peça.')+'</p>'
    H+='<h2>Cuidados</h2><ul>'+''.join(f'<li>{h(x)}</li>' for x in cu)+'</ul>'
    H+='<h2>Copy</h2>'+campos(p)+'<h2>Arte</h2><p>[link da arte]</p><h2>Observações da revisão</h2><p>[anotar aqui]</p></body></html>'
    f=f"{OUT}/{p['cod']}.html"; open(f,'w',encoding='utf8').write(H); IDX.append({'cod':p['cod'],'canal':p['canal'],'linha':p['linha'],'fase':'FALTAM 5 A 1' if p['etapa'].startswith('FALTAM') else p['etapa'],'titulo':tit+f" ({p['cod']})",'arquivo':f,'bloco':b['n']})
json.dump(IDX,open(OUT+'/indice.json','w'),ensure_ascii=False,indent=0); print(len(IDX))
