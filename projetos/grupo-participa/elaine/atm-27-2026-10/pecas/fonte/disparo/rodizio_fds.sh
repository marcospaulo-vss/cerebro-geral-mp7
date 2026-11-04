#!/bin/zsh
# E1 agora; E2 a partir de sáb 9h; E3 a partir de dom 17h (cada um só começa depois do anterior)
ate(){ while [[ "$(date '+%Y-%m-%d %H:%M')" < "$1" ]]; do sleep 30; done; }
cd "$(dirname $0)"
python3 -I rodizio2.py E1 copy/email/html/e1.html "Terça, 27/10, às 19h30, eu faço uma reunião fechada. Antes, quero te lembrar de uma história." "Lembra do Rafael?" "%FIRSTNAME%, lembra de mim?" "A história que eu conto no Seminário"
ate "2026-10-24 09:00"
python3 -I rodizio2.py E2 copy/email/html/e2.html "E não é privilégio de quem tem muito." "O que eu não contei no Seminário" "%FIRSTNAME%, isso não é sorte" "Por que os bilionários não fazem inventário"
ate "2026-10-25 17:00"
python3 -I rodizio2.py E3 copy/email/html/e3.html "Terça, às 19h30, eu mostro o que dá para fazer agora." "O relógio que começou a correr" "%FIRSTNAME%, a regra mudou" "A briga desperta. O imposto marca a hora."
