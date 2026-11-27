"""tipo: script · atualizado: 2026-11-27
Teste do template de onboarding (vídeo + check-in) no 1203, e só no 1203 (ordem do Marcos Paulo, 27/11). Só envia se o template estiver APROVADO como Utilidade.
Uso: python3 -I envia_teste_onboarding.py   -> imprime o messageId e o status"""
import json, os, sys, urllib.request, urllib.error
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cria_tpl_onboarding as T
TO = open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip()
s, d = T.req('GET', f'/whatsapp/2/senders/{T.FROM}/templates')
t = next((x for x in d.get('templates', []) if x['name'] == T.NOME), {})
if t.get('status') != 'APPROVED' or t.get('category') != 'UTILITY': sys.exit(f"não enviado: template {t.get('status')} {t.get('category')}")
msg = {'from': T.FROM, 'to': TO, 'callbackData': 'holding-total-2026-12|teste|onb_video_u1', 'content': {'templateName': T.NOME, 'language': 'pt_BR', 'templateData': {
    'body': {'placeholders': ['Marcos Paulo']}, 'header': {'type': 'VIDEO', 'mediaUrl': T.VIDEO}, 'buttons': [{'type': 'QUICK_REPLY', 'parameter': 'ht34_onb_ja_fiz'}]}}}
print(T.req('POST', '/whatsapp/1/message/template', {'messages': [msg]}))
