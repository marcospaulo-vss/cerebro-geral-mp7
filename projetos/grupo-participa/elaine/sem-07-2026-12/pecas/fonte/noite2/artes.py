"""Artes de API da 2ª noite (08/12), uma por base (pedido do Marcos: imagem diferente para quem assistiu e quem não assistiu). Molde aprovado de noite1/artes3.py.
Uso: ~/mp7-engine/.venv/bin/python noite2/artes.py <pasta>"""
import importlib.util, os, sys
H = os.path.dirname(os.path.abspath(__file__)); o = sys.argv[1]; sys.argv = [sys.argv[0], o]
spec = importlib.util.spec_from_file_location('a3', H + '/../noite1/artes3.py'); A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
API = {
 'presentes': (A.texto, dict(cor='azul', linhas=['Ontem você viu', '<span class="o">quanto o inventário leva.</span>', 'Hoje, a parte do <b>como evitar.</b>'], p='2ª noite · hoje, <b>19h30</b>, ao vivo no YouTube. Assista com a sua família.')),
 'ausentes': (A.foto, dict(f='elaine_estudio_sorriso_2', y=18, fr='Hoje ainda dá.', g='2ª noite: como evitar o inventário. 19h30.', cta='Toque em <i>Abrir no YouTube</i>')),
 'convite': (A.texto, dict(cor='laranja', linhas=['<b>Hoje, 19h30.</b>', 'Como evitar', 'o inventário.'], p='2ª noite do Seminário · ao vivo no YouTube · acesso gratuito.')),
}
with A.sync_playwright() as p:
    b = p.chromium.launch(executable_path=A.CH)
    for i, (fn, d) in API.items():
        pg = b.new_page(viewport={'width': 1080, 'height': 1080}); pg.set_content(A.doc(fn, d, 'q1')); pg.wait_for_timeout(1500)
        pg.evaluate("()=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=3500});window.quadro(9e9)}")
        pg.screenshot(path=f'{o}/sem_07_n2_{i}_api.jpg', type='jpeg', quality=90); pg.close(); print(i)
    b.close()
