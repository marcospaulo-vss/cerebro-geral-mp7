#!/bin/zsh
# Sobe as artes de cada fase para o Drive (pasta ARTES dentro da fase em 01.4.1 - MENSAGERIA), pela ponte local.
# Precisa da ponte com as operações pasta e subir_url (automacao/planilha-local/ponte.gs, 26/10/2026).
P="python3 -I /Users/admcsm/orca/cerebro-geral-mp7/automacao/planilha-local/planilha.py"
G=https://gist.githubusercontent.com/marcospaulo-vss/f22793ba25f3bd9b0c353f39130e44ac/raw
sobe(){ local fase=$1; shift; local a=$($P pasta $fase "ARTES" | python3 -c "import json,sys;print(json.load(sys.stdin)['r'])"); for f in "$@"; do $P subir_url $a "$f" "$G/$f"; done; }
sobe 1rUfe0x3DFkdzqlY0AKkXmU9-ri12Ok2B sem_atm_27_insc.jpg sem_atm_27_grupo.jpg sem_atm_27_email_avatar.jpg            # 01 onboarding
sobe 1yx0A9UBHI_KSDViUXnht71AXbf3xadjH sem_atm_27_m1.jpg sem_atm_27_r1.jpg sem_atm_27_r2.jpg sem_atm_27_r3.jpg sem_atm_27_r4.jpg  # 02 reativação
sobe 1CZtKjULBHAi6uLOmyv_F19AArTQIp-CU sem_atm_27_m5.jpg sem_atm_27_insc.jpg sem_atm_27_grupo.jpg                       # 03 véspera
sobe 17O-s1THlcK29nUHq9Z5ufDerQiS0XOM2 sem_atm_27_m6.jpg sem_atm_27_n6.jpg sem_atm_27_grupo.jpg                         # 04 dia do evento
