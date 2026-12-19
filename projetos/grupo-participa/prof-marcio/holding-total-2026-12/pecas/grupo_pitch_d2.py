"""tipo: script · atualizado: 2026-12-19
PITCH do Dia 2 nos grupos: Implementação Assistida (ordem do Marcos 19/12 ~10h35: "montar as copies de API, os GIFs e as cópias dos grupos;
mandar no contingência os testes; você só dispara pitch quando eu mando"). 7 GIFs sem preço na arte; copy por grupo: HT34 #2 com o valor cheio,
Turma Método Perfeito com o valor de aluno. Ofertas e sck: Arthur, Slack #imersao-holding-total 18/12 18h07. Conteúdo: página da
Implementação e roteiro D2-17. NÃO EXISTE agendamento aqui: só --previa (Contingência) e --enviar, que exige a ordem dele escrita.
Uso: --texto | --links | --midia | --previa | --enviar g-pit-01 --ordem "<frase dele>" """
import sys; A = sys.argv[1:]; sys.argv = ['x']; import os, json, time, urllib.request, urllib.error; from urllib.parse import quote
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import grupo_extra_d2 as G
G.MIDJ = G.X + 'pitch_d2_midia.json'; REG = G.X + 'grupo_pitch_d2.json'
PAY = 'https://pay.hotmart.com/L97981750T?off={}&checkoutMode=10&sck='
OF = {'HT34 #2': ('tg8wu6gx', 'CHEIO', 15000), 'Método Perfeito': ('jbwhn85q', 'CHEIO', 10003)}
def destino(nome, origem): o, t, v = OF[nome]; return PAY.format(o) + quote(f'IMP|HT34|{origem}|{t}|{v}', safe='')
SUP = 'https://hm.nivelouro.com.br/secretaria-g'
PRECO = {'HT34 #2': 'A primeira metade é de *R$ 15.000 à vista* ou *12x de R$ 1.588,10* no cartão.',
         'Método Perfeito': 'Para você, que é da Turma do Método Perfeito, a primeira metade sai de R$ 15.000 por *R$ 10.003 à vista* ou *12x de R$ 1.059,05* no cartão.'}
P = [  # (cod, horário sugerido, slug, texto)
 ('g-pit-01', '18:03', 'ht34-parceria-aberta', 'Acabei de abrir a *Implementação Assistida*, e faço questão de te contar por aqui também.\n\nNão é curso, é uma parceria: nós vamos fazer a sua primeira Holding Familiar juntos, da captação do cliente ao contrato assinado, com acompanhamento por 1 ano.\n\n{PRECO} A segunda metade só existe depois que você faturar R$ 150 mil.\n\n👉 Entre na parceria: {L}'),
 ('g-pit-02', '18:12', 'ht34-o-que-fazemos-juntos', 'O que nós vamos fazer juntos, na prática:\n\n1. Captar o seu primeiro cliente\n2. Atender esse cliente\n3. Fechar o contrato\n4. Montar o croqui e a precificação\n5. Fazer a holding\n6. Implementar o membership, a sua receita recorrente\n\nVocê aprende fazendo, com a minha equipe ao seu lado em cada etapa.\n\n👉 Entre na parceria: {L}'),
 ('g-pit-03', '18:21', 'ht34-o-risco-e-meu', 'Por que eu chamo de parceria? Porque eu também corro o risco.\n\nA primeira metade coloca a implementação para rodar. A segunda, de R$ 15.000, você só paga depois que faturar R$ 150 mil. Se isso não acontecer em 1 ano, a segunda metade deixa de existir.\n\n👉 Veja como funciona e entre: {L}'),
 ('g-pit-04', '18:30', 'ht34-voce-e-o-seu-socio', 'O seu sócio entra junto com você, com acesso próprio e sem custo a mais.\n\nVocês dois recebem também o Holding Masters completo: formação em vídeo, mentorias ao vivo, documentos prontos para adaptar, ferramentas de IA e a comunidade do Time Holding Brasil.\n\n👉 Entre na parceria: {L}'),
 ('g-pit-05', '18:39', 'ht34-e-se-nao-der-certo', '"Professor, e se não der certo para mim?"\n\nSe você cumprir todo o checklist do método e, em 1 ano, não recuperar o que investiu na primeira metade, eu devolvo o que faltar. E você ainda tem 7 dias para desistir, como manda o Código de Defesa do Consumidor.\n\nA única condição é seguir o método.\n\n👉 Entre na parceria: {L}'),
 ('g-pit-06', '19:09', None, 'Ficou com alguma dúvida sobre a Implementação Assistida? Pergunte antes de decidir.\n\nA minha equipe responde você no WhatsApp: forma de pagamento, entrada do sócio, como começa a captação e o que for importante para você.\n\n👉 Fale com a equipe: ' + SUP),
 ('g-pit-07', '20:33', 'ht34-vamos-fazer-juntos', 'Antes de o dia terminar, quero deixar um convite.\n\nVocê viu hoje como a holding é feita. O passo que falta é fazer a primeira, e você não precisa fazer sozinho: eu faço com você.\n\n👉 Entre na parceria: {L}'),
]
def slug(p, nome): return p[2] and p[2] + ('-mp' if nome == 'Método Perfeito' else '') + '-g'
def texto(p, nome): return p[3].replace('{PRECO}', PRECO[nome]).replace('{L}', 'https://o.holdingtotal.com.br/' + (slug(p, nome) or '')) + '\n\nProf. Marcio'
def msg(p, nome, pre=''): return {'type': 'videoMessage', 'message': {'video': {'url': G.sobe(p[0])}, 'caption': pre + texto(p, nome), 'gifPlayback': True, 'mimetype': 'video/mp4'}}
def cria_link(s, url, titulo, canal):
    SK = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
    b = {'link': {'domain': 'o.holdingtotal.com.br', 'id': s, 'url': url, 'title': titulo, 'tags': ['holding-total-2026-12', 'pitch', canal]}}
    q = urllib.request.Request('https://api.switchy.io/v1/links/create', data=json.dumps(b).encode(), headers={'Api-Authorization': SK, 'Content-Type': 'application/json', 'User-Agent': 'ht34-mensageria'}, method='POST')
    try: urllib.request.urlopen(q, timeout=60); print('link ok', s)
    except urllib.error.HTTPError as e: print('link', s, e.code, e.read()[:80])
    time.sleep(.5)
if __name__ == '__main__':
    N = list(OF)
    if '--texto' in A: print('\n\n----\n\n'.join(texto(p, n) for p in P for n in (N if '{PRECO}' in p[3] else N[:1])))
    if '--links' in A: [cria_link(slug(p, n), destino(n, 'GRUPO-SENDFLOW'), f'HT34 pitch grupo · {p[0]} · {n}', 'grupo') for p in P if p[2] for n in N]
    if '--midia' in A: [print(p[0], G.sobe(p[0])[-40:]) for p in P]
    if '--previa' in A:
        ms = [{'type': 'extendedTextMessage', 'message': {'text': '*PRÉVIA · PITCH DO DIA 2 (19/12)* · Implementação Assistida\n\n7 peças. Nada está agendado: só sai com a ordem do Marcos Paulo.\nA peça 1 vem em duas versões, uma para cada grupo. As outras têm o mesmo texto e mudam só o link.'}}]
        for p in P:
            for n in (N if '{PRECO}' in p[3] else N[:1]): ms.append(msg(p, n, f'[TESTE · {p[0]} · sugestão {p[1]} · {n if "{PRECO}" in p[3] else "os 2 grupos"}]\n\n'))
        print('prévia', G.envia(G.CONT_REL, G.CONT_GID, ms))
    if '--enviar' in A:
        ordem = A[A.index('--ordem') + 1] if '--ordem' in A else ''
        if len(ordem) < 8: sys.exit('PITCH só sai com a ordem dele: passe --ordem "<frase do Marcos>"')
        p = next(x for x in P if x[0] == A[A.index('--enviar') + 1]); R = json.load(open(REG)) if os.path.exists(REG) else {}
        for rel, gid, n in G.ALVOS:
            k = p[0] + '|' + n
            if k in R: print('já saiu', k); continue
            x = G.envia(rel, gid, [msg(p, n)]); i = x.get('id') or x.get('actionId')
            if not i: sys.exit(f'PAROU em {k}: {x}')
            R[k] = {'id': i, 'ordem': ordem, 'hora': time.strftime('%d/%m %H:%M:%S')}; json.dump(R, open(REG, 'w'), indent=1, ensure_ascii=False); print(k, i); time.sleep(15)
