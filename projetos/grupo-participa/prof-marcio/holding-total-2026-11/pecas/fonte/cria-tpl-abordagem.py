"""HT33, abordagem da véspera (qui 19/11, pedido dele): "MENSAGENS PRONTAS DE ABORDAGEM · HT33" da equipe viram templates no 7946,
texto palavra por palavra; {seu nome} = {{1}} e {produto} = {{2}} (Método Perfeito ou Acelera Holding). Só texto, Utilidade, sem rodapé.
Uso: python3 -I cria-tpl-abordagem.py [--criar] [--status]"""
import json, os, sys, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
IB = 'https://' + IB.replace('https://', '')
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json'}
PASSOS = ('1️⃣ Entre no grupo oficial do evento no WhatsApp:\nhttps://sndflw.com/i/ht-nov-26\n\n'
          '2️⃣ Acesse a plataforma do evento e faça o seu check-in:\nhttps://holdingtotal.obv.io/\n'
          'No primeiro acesso, entre com a senha 12345678 e, em seguida, defina a sua própria senha.')
FIM = '\n\nMe avisa aqui quando concluir que eu confirmo do meu lado. 🙌'
OI = 'Oi! Tudo bem? Aqui é o {{1}}, da equipe do Prof. Marcio.\n\n'
TPL = {
 'ht33_abord_comprador_u': (OI + 'O HT já começa amanhã e quero garantir que está tudo pronto pra você. São dois passos rápidos:\n\n' + PASSOS + FIM, ['Lucas']),
 'ht33_abord_socio_u': (OI + 'Você foi incluído(a) como sócio(a) no HT, que já começa amanhã. Pra garantir seu acesso, são dois passos:\n\n' + PASSOS + FIM, ['Lucas']),
 'ht33_abord_aluno_u': (OI + 'Como você é aluno(a) do {{2}}, você está convidado(a) para o Holding Total, que já começa amanhã. Pra garantir sua vaga, são dois passos:\n\n' + PASSOS + FIM, ['Lucas', 'Método Perfeito']),
 'ht33_abord_socio_aluno_u': (OI + 'Como sócio(a) no {{2}}, você também está convidado(a) para o Holding Total, que já começa amanhã. Pra garantir sua vaga, são dois passos:\n\n' + PASSOS + FIM, ['Lucas', 'Método Perfeito']),
 'ht33_abord_liguei_u': ('Oi! Tentei te ligar agora há pouco, aqui é o {{1}}, da equipe do Prof. Marcio. É rapidinho, só pra garantir seu acesso ao evento, que já começa amanhã:\n\n' + PASSOS + '\n\nSe preferir, me diz um horário bom que eu te ligo.', ['Lucas']),
 'ht33_abord_lembrete_u': ('Passando pra lembrar: o Holding Total já começa amanhã. Se ainda não fez, falta só isso:\n\n' + PASSOS + '\n\nQualquer dificuldade, me chama aqui que eu te ajudo.', []),
}
if '--criar' in sys.argv:
    for nome, (txt, ex) in TPL.items():
        body = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'body': {'text': txt, **({'examples': ex} if ex else {})}, 'type': 'TEXT'}}
        r = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers={**H, 'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(r, timeout=60) as x: d = json.loads(x.read()); print(nome, x.status, d.get('status'), d.get('category'))
        except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:400])
if '--status' in sys.argv:
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=60))
    for t in sorted(d['templates'], key=lambda t: t['name']):
        if t['name'].startswith('ht33_abord'): print(t['name'], t['status'], t['category'])
