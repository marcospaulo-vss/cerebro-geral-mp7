#!/bin/zsh
cd "$(dirname "$0")"
export INFOBIP_BASE_URL=https://8k6q23.api-us.infobip.com INFOBIP_API_KEY=$(cat ~/.config/infobip/api_key)
TPL=""
while [[ -z "$TPL" ]]; do
  TPL=$(curl -s "$INFOBIP_BASE_URL/whatsapp/2/senders/5521987717946/templates" -H "Authorization: App $INFOBIP_API_KEY" | python3 -c "
import json,sys
ok=[t['name'] for t in json.load(sys.stdin)['templates'] if t['name'] in ('mp_live_0911_aovivo_url_u1','mp_live_0911_aovivo_url_u2') and t['status']=='APPROVED' and t['category']=='UTILITY']
print(sorted(ok)[0] if ok else '')")
  [[ -n "$TPL" ]] && break
  if [[ $(date +%H%M) -ge 1920 ]]; then echo "$(date +%T) sem aprovacao Utilidade ate 19h20: nada enviado"; touch AOVIVO.SEMAPROVACAO; exit 0; fi
  sleep 20
done
echo "$(date +%T) aprovado $TPL"
until [[ $(date +%H%M) -ge 1855 ]]; do sleep 10; done
python3 - "$TPL" <<'PY'
import json,os,sys,urllib.request
K=os.environ["INFOBIP_API_KEY"];IMG="https://gist.githubusercontent.com/marcospaulo-vss/a40ab2e911c81b85947e8f3d81164196/raw/93970794fac07cc49815e1f7fc9d2feffb88086e/mp_live_0911_seg_19h.jpg"
b={"messages":[{"from":"5521987717946","to":"5521967011203","content":{"templateName":sys.argv[1],"language":"pt_BR","templateData":{"body":{"placeholders":[]},"header":{"type":"IMAGE","mediaUrl":IMG},"buttons":[{"type":"QUICK_REPLY","parameter":"MP0911_SAIR"}]}},"callbackData":"mp-live-0911-teste"}]}
r=urllib.request.urlopen(urllib.request.Request(os.environ["INFOBIP_BASE_URL"]+"/whatsapp/1/message/template",data=json.dumps(b).encode(),headers={"Authorization":"App "+K,"Content-Type":"application/json"}))
print("teste 1203",json.load(r)["messages"][0]["status"]["name"],flush=True)
PY
until [[ $(date +%H%M) -ge 1900 ]]; do sleep 5; done
echo "$(date +%T) inicio AOVIVO"
for L in L1 L3 L4 L5 L6 L2; do python3 -I dispara_aovivo.py $L tudo $TPL; done
echo "$(date +%T) fim AOVIVO"; touch SEG19.FIM
