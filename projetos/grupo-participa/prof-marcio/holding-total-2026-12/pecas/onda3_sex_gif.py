"""tipo: script · atualizado: 2026-12-11
Sexta 11/12 do Meteórico HT34 com GIF em toda peça de grupo (pedido do Marcos 11/12 00h4x: "precisa ser enviado com GIF").
Troca as ações de texto do onda3_sex.py (canceladas) por GIF (MP4 com gifPlayback) + o mesmo texto na legenda, e agenda as peças que
faltavam por falta de imagem: exclusivo 07h33, 18h57 e 23h03; antigos 12h06 e 16h12 (textos do artefato do Arthur, palavra por palavra).
GIFs: fonte/met/gif-sex.js -> artes/gif-sex/*.mp4; URLs do SendFlow em ~/.local/share/ht34/gif_sex_urls.json.
Fora daqui: 11h03, 13h03, 20h03, 22h03 (exc) e 13h42, 19h36, 22h36 (antigos) = vídeos de depoimento; 12h03 e 15h33 (exc) = [N] da Hotmart;
grupo do Método Perfeito (09h33 e variantes) até ele dizer se BF26 é o MP.
Uso: --teste (prévia no Contingência pelo 0541) | --agendar     Registro ~/.local/share/ht34/onda3_sex_gif.json"""
import json, os, sys, time
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv, _a = sys.argv[:1], sys.argv
import onda3_sex as S
sys.argv = _a; Q, T, GA, FIM = S.Q, S.T, S.GA, S.FIM
U = json.load(open(os.path.expanduser('~/.local/share/ht34/gif_sex_urls.json')))
X = {h: S.EXC[h][0]['message']['text'] for h in S.EXC if h != '1706'}
X['0733'] = "Meus amigos, bom dia. *Às 9h* eu respondo à pergunta da terceira aula: o que está passando despercebido?\n\nAté lá, se você já entregou uma holding de três células, quero que você olhe para ela com cinco perguntas que eu vou responder às 9h.\n\n1. Cada célula tem uma função que dá para explicar ao cliente em uma frase?\n2. A célula que guarda o patrimônio está separada da que corre risco de atividade?\n3. A constituição e a institucionalização foram feitas em atos separados, com critério?\n4. A estrutura depende de doação de quotas? Em que momento e com quais cláusulas?\n5. Se a fiscalização do estado olhasse esse desenho hoje, ele estaria longe da linha que o fisco considera abusiva, ou encostado nela?\n\n*Às 9h* eu mostro o que muda nas respostas.\n\n" + FIM
X['0733'] = X['0733'].replace('da terceira aula', 'do terceiro vídeo')
X['1857'] = f"Meus amigos, como muita gente daqui só consegue resolver isso à noite, depois do escritório ou da conversa em casa, *eu decidi estender o prazo*: o lugar no *Grupo de Orientação 2027* vale para quem se inscrever *até hoje às 23h59*. Depois disso, *aí sim, ele sai da página*.\n\n{T('18:57')}"
X['2303'] = f"Meus amigos, *esta é a última hora*. *Às 23h59* o lugar no *Grupo de Orientação 2027* sai da página e, *desta vez, não volta*, nem no webinário de terça. Quem ainda está decidindo, o link é este: {T('23:03')}"
A = {h: (todos, t) for h, (todos, t) in S.ANT.items()}
A['1206'] = (False, f"Meus amigos, hoje de manhã eu expliquei no grupo dos alunos o que mudou no modelo de três células desde agosto. Nem todo mundo daqui entrou antes de a porta fechar, então eu trago para cá o principal.\n\nDo encontro de agosto, em São Paulo, saíram duas alterações no método, *o modelo de três células refinado* e *a variante sem doação de quotas*. É com esse desenho que eu vou ensinar no *Holding Total*, a imersão no método de holding familiar, ao vivo pelo Zoom e de câmera aberta, *de 18 a 20 de dezembro*, das 10h às 18h. Lá dentro eu passo o método inteiro, da captação do cliente até a holding finalizada e entregue.\n\nO investimento é de *R$ 297 à vista ou 12x de R$ 32*. Você assiste aos três dias inteiros e, se achar que não valeu, pede o reembolso em até 2 dias úteis depois do evento, além do direito de arrependimento do art. 49 do CDC.\n\nA inscrição é por aqui: {GA('12:06')}\n\n{FIM}\n\nForte abraço,\nProf. Marcio")
A['1612'] = (False, f"Meus amigos, se você já entregou uma holding de três células, quero que você olhe para ela com *cinco perguntas*.\n\n1. Cada célula tem uma função que dá para explicar ao cliente em uma frase?\n2. A célula que guarda o patrimônio está separada da que corre risco de atividade?\n3. A constituição e a institucionalização foram feitas em atos separados, com critério?\n4. A estrutura depende de doação de quotas? Em que momento e com quais cláusulas?\n5. Se a fiscalização do estado olhasse esse desenho hoje, ele estaria longe da linha que o fisco considera abusiva, ou encostado nela?\n\nFoi olhando para perguntas como essas que saíram, em agosto, as duas alterações no método. *De 18 a 20 de dezembro*, no *Holding Total*, eu passo as duas junto com o método inteiro, e todo inscrito leva também o *Acesso VIP*, com sessões extras de perguntas e respostas comigo e 6 vídeos bônus.\n\nA inscrição é por aqui: {GA('16:12')}\n\n{FIM}")
for h in A: assert 'aula' not in A[h][1].lower().replace('6 vídeos bônus', ''), h
for h in X: assert 'aula' not in X[h].lower(), h
gif = lambda gid, t: {'type': 'videoMessage', 'message': {'video': {'url': U[gid]}, 'gifPlayback': True, 'caption': t}}
PECAS = sorted([(h, 'exc', 'e' + h, X[h], True) for h in X] + [(h, 'ant', 'a' + h, t, todos) for h, (todos, t) in A.items()])
REG = os.path.expanduser('~/.local/share/ht34/onda3_sex_gif.json'); R = json.load(open(REG)) if os.path.exists(REG) else {}
def salva(): json.dump(R, open(REG, 'w'), indent=1)
a = sys.argv
if '--teste' in a:
    ms = [{'type': 'extendedTextMessage', 'message': {'text': '*PRÉVIA · HT34 · SEXTA 11/12 · COM GIF*\nOrdem de horário. 🟠 GRUPO ATUAL = exclusivo "Holding em 2027" (pelo 1410). ⚪ GRUPO ANTIGO = grupos antigos do Marcio (pelo 5975 e 1410). A primeira linha de cada legenda é só desta prévia.'}}]
    for h, onde, g, t, todos in PECAS:
        rot = '🟠 GRUPO ATUAL (exclusivo)' if onde == 'exc' else '⚪ GRUPO ANTIGO' + ('' if todos else ' (sem os 3 BF26)')
        ms.append(gif(g, f'[PRÉVIA · {h[:2]}h{h[2:]} · {rot}]\n\n{t}'))
        if h == '1703': ms += [{'type': 'extendedTextMessage', 'message': {'text': '[PRÉVIA · 17h06 · 🟠 GRUPO ATUAL (exclusivo) · áudio do trio, abaixo]'}}, S.EXC['1706'][0]]
    print('teste', Q.post({'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': ['KQXPt5wwslHavxEWlJJ7'], 'to': {'type': 'groups', 'ids': ['120363409772085182']}, 'data': {'messages': ms},
                           'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 8, 'max': 15}}}))
if '--agendar' in a:
    for h, onde, g, t, todos in PECAS:
        if onde == 'exc':
            p = 'exc-' + h
            if p in R: continue
            r = Q.post({'releaseId': Q.REL_EXC, 'accountsFrom': 'accounts', 'accounts': [Q.C1410], 'to': {'type': 'groups', 'ids': Q.GIDS_EXC}, 'data': {'messages': [gif(g, t)]}, 'scheduledTo': S.iso(h),
                        'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 70}}})
            R[p] = r.get('id') or str(r); salva(); print(p, R[p], flush=True); time.sleep(5); continue
        for conta, alvos in ((Q.C5975, Q.A5975), (Q.C1410, Q.A1410)):
            for rid, (nome, gids) in alvos.items():
                p = f'ant-{h}-{rid}'
                if p in R or (not todos and rid in S.BF26): continue
                r = Q.post({'releaseId': rid, 'accountsFrom': 'accounts', 'accounts': [conta], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': [gif(g, t)]}, 'options': Q.OPT, 'scheduledTo': S.iso(h)})
                R[p] = r.get('id') or str(r); salva(); print(p, nome, len(gids), R[p], flush=True); time.sleep(8)
