#!/bin/zsh
cd "$(dirname "$0")"
export INFOBIP_BASE_URL=https://8k6q23.api-us.infobip.com INFOBIP_API_KEY=$(cat ~/.config/infobip/api_key)
espera(){ until [[ $(date +%H%M) -ge $1 ]]; do sleep 20; done; }
for MO in 18 19; do
  espera $(( (MO-1)*100+50 )); echo "$(date +%T) teste SEG$MO no 1203"; python3 -I teste_seg.py SEG$MO
  espera $(( MO*100 )); echo "$(date +%T) inicio SEG$MO"
  for L in L1 L3 L4 L5 L6 L2; do python3 -I dispara_seg1819.py $L tudo $MO; done
  echo "$(date +%T) fim SEG$MO"; touch SEG$MO.FIM
done
