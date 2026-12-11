"""tipo: script · atualizado: 2026-12-08
Mensagens do grupo exclusivo "Holding em 2027" (Meteórico da base, Onda 3 HT34), texto do artefato do Arthur, "aula" trocada por "vídeo".
Sai pelo 6247 (criador e admin). Uso: python3 -I grupo_met_exclusivo.py --peca 1815|qua0730 --teste | --enviar [--quando ISO]"""
import json, os, sys, time, urllib.request, urllib.error
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip(); LOG = os.path.expanduser('~/.local/share/ht34/grupo_met_exclusivo.jsonl')
REL, CONTA, GID = 'm6HQ3OAKjLpb76KUYgwV', 'vVoude95IiyDikOvb9fI', '120363433512505253'
TXT = {'1815': """Meus amigos, sejam bem-vindos.

Este grupo é só para quem foi meu aluno: Time Holding Brasil e Método Perfeito. Ninguém de fora recebeu o link.

Eu abri ele por um motivo. Desde agosto, quando levei ao encontro presencial do Time Holding Brasil, em São Paulo, as mudanças no modelo de três células, eu venho reforçando esse assunto. E agora, com o ano acabando, não dá para começar 2027 atuando com holding sem entender o que está acontecendo.

Como vai funcionar:

1. Separei três cortes da palestra que eu dei naquele encontro. O primeiro vídeo já está no ar: "A nova era da holding familiar". Nele eu mostro que a holding entrou na boca do povo, que quem disputa o cliente com você agora é o improvisador, e que mudaram as demandas, os modelos e o comportamento do fisco. Assista aqui: https://r.timeholdingbrasil.com.br/tres-celulas-2027-bv
2. Quarta, às 7h30, entra o vídeo 2: "O fisco mudou de comportamento".
3. Quinta, às 7h30, o vídeo 3: "Será que todo bilionário já doou as cotas?".
4. Sexta, às 9h, eu explico em vídeo o que mudou no modelo de três células. Logo depois, abro um convite que eu preparei só para quem está neste grupo.

Os três vídeos ficam juntos na página da descrição do grupo.

A porta fecha sexta às 8h30. Se algum colega seu do time ainda não entrou, avisa ele.

Holding Familiar é método, não é improviso.

Forte abraço,
Prof. Marcio""",
 'qua0730': """Meus amigos, bom dia. Segundo vídeo.

Ontem, no primeiro, eu mostrei que a holding entrou na boca do povo e que o profissional que disputa o seu cliente agora é o improvisador.

Hoje é a consequência disso: o fisco mudou de comportamento. E a mira dele é a holding feita no improviso.

No Rio Grande do Sul, foram cerca de 200 autuações. Só 6 eram de clientes de membros do Time Holding Brasil, e essas estão em fase de explicação. E não é só o estado: prefeituras estão caçando a operação "casa separa".

No vídeo eu conto o que a gente viu de perto, ainda em agosto.

Assista aqui: https://r.timeholdingbrasil.com.br/tres-celulas-2027-p1

Amanhã, às 7h30, o terceiro vídeo começa com uma pergunta: será que todo bilionário já doou as cotas?

Holding Familiar é método, não é improviso."""}
def post(body):
    r = urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(body).encode(), {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'})
    return json.loads(urllib.request.urlopen(r, timeout=90).read())
if __name__ == '__main__':
    a = sys.argv; p = a[a.index('--peca') + 1]; quando = a[a.index('--quando') + 1] if '--quando' in a else None
    ms = [{'type': 'extendedTextMessage', 'message': {'text': TXT[p]}}]
    if '--teste' in a: print(post({'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': ['x8YpV5WExo5QmCjwsxut'], 'to': {'type': 'groups', 'ids': ['120363409772085182']}, 'data': {'messages': ms}}))
    if '--enviar' in a:
        if os.path.exists(LOG) and any(json.loads(l)['peca'] == p for l in open(LOG)): print('já feito', p); sys.exit()
        open(LOG, 'a').write(json.dumps({'peca': p, 'estado': 'iniciado'}) + '\n')
        b = {'releaseId': REL, 'accountsFrom': 'accounts', 'accounts': [CONTA], 'to': {'type': 'groups', 'ids': [GID]}, 'data': {'messages': ms}}
        if quando: b['scheduledTo'] = quando
        r = post(b); open(LOG, 'a').write(json.dumps({'peca': p, 'acao': r.get('id'), 'agendado': quando, 'quando': time.strftime('%d/%m %H:%M:%S')}) + '\n'); print(r)
