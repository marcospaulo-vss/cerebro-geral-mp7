import json,urllib.request,os
K=open(os.path.expanduser('~/.config/activecampaign/api_key')).read().strip()
U=open(os.path.expanduser('~/.config/activecampaign/base_url')).read().strip().rstrip('/')
tot=0;st=[]
for camp in [3814,3815,3816,3817,3818]:
    c=json.load(urllib.request.urlopen(urllib.request.Request(U+f'/api/3/campaigns/{camp}',headers={'Api-Token':K}),timeout=60))['campaign']
    print(camp,'status',c['status'],'send_amt',c['send_amt'],'total',c.get('total_amt'));tot+=int(c['send_amt'] or 0);st.append(c['status'])
print('TOTAL',tot)
