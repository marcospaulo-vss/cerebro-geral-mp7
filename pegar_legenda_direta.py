import urllib.request
import re
import json
import xml.etree.ElementTree as ET

url = 'https://www.youtube.com/watch?v=37IWoKFC6t4'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7'
}
req = urllib.request.Request(url, headers=headers)
try:
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode('utf-8')
        idx = html.find('"captionTracks":[')
        if idx != -1:
            end_idx = html.find(']', idx) + 1
            json_str = html[idx + len('"captionTracks":'):end_idx]
            captions = json.loads(json_str)
            print(f"ENCONTRADAS {len(captions)} FAIXAS DE LEGENDA!")
            pt_track = None
            for c in captions:
                print("-", c.get("languageCode"), c.get("name", {}).get("simpleText"))
                if c.get("languageCode") in ["pt", "pt-BR"]:
                    pt_track = c
            
            if not pt_track and captions:
                pt_track = captions[0]
                
            if pt_track:
                sub_url = pt_track.get("baseUrl")
                print("\nBaixando XML da legenda oficial...")
                sub_req = urllib.request.Request(sub_url, headers=headers)
                with urllib.request.urlopen(sub_req) as sub_resp:
                    xml_data = sub_resp.read().decode('utf-8')
                    root = ET.fromstring(xml_data)
                    linhas = []
                    texto_corrido = []
                    for text_node in root.findall('text'):
                        start = float(text_node.attrib.get('start', 0))
                        m = int(start // 60)
                        s = int(start % 60)
                        fala = (text_node.text or '').replace('\n', ' ').strip()
                        if fala:
                            linhas.append(f"[{m:02d}:{s:02d}] {fala}")
                            texto_corrido.append(fala)
                            
                    print(f"🔥 SUCESSO ABSOLUTO! Total de falas extraídas: {len(linhas)}")
                    
                    output_file = r"C:\Users\marco\OneDrive\Desktop\Ia\cerebro-geral-mp7\Maestro\transcritor-universal\transcricoes_youtube\Pablo_Marcal_Palestra_Instantanea.md"
                    conteudo = f"""# Palestra Completa - Pablo Marçal

- **URL:** {url}
- **Origem:** Legenda Oficial do YouTube (Extração Direta em Segundos)
- **Total de Falas:** {len(linhas)}

---

## ⏱️ Transcrição com Marcadores de Tempo

{chr(10).join(linhas)}

---

## 📄 Texto Corrido Completo

{' '.join(texto_corrido)}
"""
                    with open(output_file, "w", encoding="utf-8") as f:
                        f.write(conteudo)
                    print(f"Salvo em: {output_file}")
        else:
            print("Não encontrou captionTracks no HTML.")
except Exception as e:
    print("Erro:", e)
