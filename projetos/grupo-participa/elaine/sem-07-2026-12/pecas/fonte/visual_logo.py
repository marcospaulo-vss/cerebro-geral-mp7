"""Visual dos e-mails só com a logo oficial, sem foto (Marcos Paulo, 25/11 17h). visual.py fica para a live 1 de 25/11, já agendada com capa."""
import visual as _V
from visual import *
def pagina(tit, pre, miolo, seminario=True, cod=None):
    h=_V.pagina(tit,pre,miolo,seminario,None); a=f'<img src="{_V.LOGO}" width="150" alt="Seminário de Estruturação Patrimonial" style="display:block;width:150px;height:auto;border:0;">'; assert a in h
    return h.replace(a,f'<img src="{_V.GIST}sem_07_logo_oficial.png" width="210" alt="Seminário de Estruturação Patrimonial" style="display:block;width:210px;height:auto;border:0;">')
