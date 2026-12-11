"""tipo: script · atualizado: 2026-12-07
Templates de Utilidade da recuperação e do pós-compra do HT34 no 7946 (ordem do Marcos Paulo, 02/12: "coloque as apis para aprovar").
Copy: ../copy/api-recuperacao.md. Remetente lido de ~/.config/infobip (nunca no repositório).
Uso: python3 -I cria_tpl_recuperacao.py          (submete os que ainda não existem e mostra o status)
     python3 -I cria_tpl_recuperacao.py --status (só mostra o status)"""
import json, os, sys, urllib.request, urllib.error
D = os.path.expanduser('~/.config/infobip/')
IB, IK = 'https://8k6q23.api-us.infobip.com', open(D + 'api_key').read().strip()
FROM = open(D + 'remetente_7946').read().strip()
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
CHECKOUT = 'https://pay.hotmart.com/G56454430C?checkoutMode=10&off=jqigl9li&sck='
EQUIPE = 'https://hm.nivelouro.com.br/contato01'
ABRE = 'Olá, {{1}}. Aqui é o Prof. Marcio Carvalho de Sá.\n\n'

# código, template, texto, botão do checkout (None = sem checkout)
TPL = [
    ('api-rec-01', 'ht34_rec_carrinho_u1', ABRE + 'Aviso: a sua inscrição no Holding Total foi iniciada e ainda não foi concluída. O evento acontece nos dias 18, 19 e 20 de dezembro, das 10h às 18h, ao vivo.\n\n'
     'Para concluir, toque em *Concluir inscrição*. Se travou em algum passo, toque em *Falar com a equipe*.', 'Concluir inscrição'),
    ('api-rec-02', 'ht34_rec_aguardando_u1', ABRE + 'Aviso: o seu pedido do Holding Total foi gerado, com pagamento por boleto ou Pix. A inscrição é confirmada quando o pagamento compensar: no Pix, na hora; no boleto, de 1 a 3 dias úteis.\n\n'
     'O boleto e o código Pix foram enviados pela Hotmart para o seu e-mail. Se preferir pagar de outra forma, toque em *Gerar novo pedido*.', 'Gerar novo pedido'),
    ('api-rec-03', 'ht34_rec_pix_expirado_u1', ABRE + 'Aviso: o código Pix do seu pedido do Holding Total venceu antes do pagamento, e a inscrição não foi concluída. As inscrições vão até 10 de dezembro.\n\n'
     'Para gerar um novo código, toque em *Concluir inscrição*.', 'Concluir inscrição'),
    ('api-rec-04', 'ht34_rec_cartao_u1', ABRE + 'Aviso: o pagamento no cartão do seu pedido do Holding Total não foi aprovado pela operadora, e a inscrição não foi concluída.\n\n'
     'Você pode tentar com outro cartão ou pagar por Pix. Toque em *Concluir inscrição*.', 'Concluir inscrição'),
    ('api-rec-05', 'ht34_rec_cancelada_u1', ABRE + 'Aviso: o seu pedido do Holding Total foi cancelado, e a inscrição não foi concluída. As inscrições vão até 10 de dezembro.\n\n'
     'Se quiser fazer um novo pedido, toque em *Concluir inscrição*. Se o cancelamento não foi pedido por você, toque em *Falar com a equipe*.', 'Concluir inscrição'),
    ('api-pos-01', 'ht34_pos_checkin_u1', ABRE + 'Aviso: se você ainda não fez o check-in na área de membros do Holding Total, faça agora. Sem ele, você não entra no evento.\n\n'
     '1. Toque em *Área de membros*, abaixo.\n2. Entre com o e-mail da sua compra.\n3. No primeiro acesso, a senha é *12345678*.\n4. Crie a sua senha e aceite o acordo de participante.\n\n'
     'Travou em algum passo? Toque em *Falar com a equipe*.', None),
    # 04/12: carrinho, pix e cancelada u1 voltaram MARKETING (datas do evento e "inscrições até 10/12"). u2 só com o aviso do pedido.
    ('api-rec-01', 'ht34_rec_carrinho_u2', ABRE + 'Aviso do seu pedido do Holding Total: a inscrição foi iniciada e ainda não foi concluída.\n\n'
     'Para concluir, toque em *Concluir inscrição*. Se travou em algum passo, toque em *Falar com a equipe*.', 'Concluir inscrição'),
    ('api-rec-03', 'ht34_rec_pix_expirado_u2', ABRE + 'Aviso do seu pedido do Holding Total: o código Pix venceu antes do pagamento, e o pedido não foi concluído.\n\n'
     'Para gerar um novo código, toque em *Concluir inscrição*.', 'Concluir inscrição'),
    ('api-rec-05', 'ht34_rec_cancelada_u2', ABRE + 'Aviso do seu pedido do Holding Total: o pedido foi cancelado.\n\n'
     'Se quiser fazer um novo pedido, toque em *Concluir inscrição*. Se o cancelamento não foi pedido por você, toque em *Falar com a equipe*.', 'Concluir inscrição'),
    # 07/12: carrinho_u2 também voltou MARKETING ("iniciada e não concluída" lê como lembrete de carrinho). u3 no formato "Aviso da sua inscrição", que passa.
    ('api-rec-01', 'ht34_rec_carrinho_u3', ABRE + 'Aviso da sua inscrição no Holding Total: o seu cadastro está com o pagamento pendente.\n\n'
     'Para finalizar, toque em *Finalizar pagamento*. Se precisar de ajuda, toque em *Falar com a equipe*.', 'Finalizar pagamento'),
]

# 07/12: pedido dele ("preciso que elas tenham imagens"). Versões _img1 = mesmo texto da versão aprovada em Utilidade + imagem no cabeçalho
# (artes/ht34_rec_*.jpg, geradas por fonte/rec/gera.py; links em fonte/rec/urls.txt). Só trocam no fluxo se a Meta aprovar em Utilidade.
URLS = dict(l.split() for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonte', 'rec', 'urls.txt')) if l.strip())
BASE_IMG = {'ht34_rec_carrinho_u3': 'carrinho', 'ht34_rec_aguardando_u1': 'aguardando', 'ht34_rec_pix_expirado_u2': 'pix',
            'ht34_rec_cartao_u1': 'cartao', 'ht34_rec_cancelada_u2': 'cancelada', 'ht34_pos_checkin_u1': 'checkin'}
IMG = {}
for cod, nome, txt, rot in list(TPL):
    if nome in BASE_IMG and BASE_IMG[nome] in URLS:
        novo = nome.rsplit('_', 1)[0] + '_img1'; IMG[novo] = URLS[BASE_IMG[nome]]; TPL.append((cod, novo, txt, rot))
        # _img2 (07/12): igual à _img1, mas o botão passa pelo Switchy (o.holdingtotal.com.br/<slug>) para medir clique
        novo2 = nome.rsplit('_', 1)[0] + '_img2'; IMG[novo2] = URLS[BASE_IMG[nome]]; TPL.append((cod, novo2, txt, rot or 'Área de membros'))
# 07/12 16h: carrinho_img2 voltou MARKETING (as outras _img2 passaram). _img3: mesmo texto, botão "Ver meu pedido", link medido.
for cod, nome, txt, rot in list(TPL):
    if nome == 'ht34_rec_carrinho_u3': IMG['ht34_rec_carrinho_img3'] = URLS['carrinho']; TPL.append((cod, 'ht34_rec_carrinho_img3', txt.replace('*Finalizar pagamento*', '*Ver meu pedido*'), 'Ver meu pedido'))
SW = 'https://o.holdingtotal.com.br/'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
from links_recuperacao import LINKS
SLUG = {v[0]: v[1] for v in LINKS.values()}

def botoes2(cod, rotulo):
    return [{'type': 'URL', 'text': rotulo, 'url': SW + '{{1}}', 'example': SW + SLUG[cod]},
            {'type': 'URL', 'text': 'Falar com a equipe', 'url': EQUIPE}, {'type': 'QUICK_REPLY', 'text': 'Sair'}]

def botoes(cod, rotulo):
    b = [{'type': 'URL', 'text': rotulo, 'url': CHECKOUT + '{{1}}', 'example': CHECKOUT + cod}] if rotulo else \
        [{'type': 'URL', 'text': 'Área de membros', 'url': 'https://holdingtotal.obv.io/login'}]
    return b + [{'type': 'URL', 'text': 'Falar com a equipe', 'url': EQUIPE}, {'type': 'QUICK_REPLY', 'text': 'Sair'}]

def req(url, b=None):
    r = urllib.request.Request(url, data=json.dumps(b).encode() if b else None, method='POST' if b else 'GET', headers=H)
    return json.loads(urllib.request.urlopen(r, timeout=60).read())

def existentes():
    return {t['name']: t for t in req(f'{IB}/whatsapp/2/senders/{FROM}/templates')['templates']}

if __name__ == '__main__':
    ja = existentes()
    for cod, nome, txt, rot in TPL:
        if nome not in ja and '--status' not in sys.argv:
            corpo = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY',
                     'structure': {'body': {'text': txt, 'examples': ['Maria']}, 'buttons': (botoes2 if nome.endswith(('_img2', '_img3')) else botoes)(cod, rot), 'type': 'TEXT'}}
            if nome in IMG: corpo['structure'].update(header={'format': 'IMAGE', 'example': IMG[nome]}, type='MEDIA')
            try: d = req(f'{IB}/whatsapp/2/senders/{FROM}/templates', corpo); print(cod, nome, 'enviado:', d.get('status'), d.get('category'))
            except urllib.error.HTTPError as e: print(cod, nome, 'ERRO', e.code, e.read().decode()[:400])
    ja = existentes()
    for cod, nome, _, _ in TPL:
        t = ja.get(nome, {}); print(f'{cod}  {nome:28} {t.get("status", "-"):10} {t.get("category", "-")}')
