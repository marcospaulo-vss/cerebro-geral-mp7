"""MCP planilhas-mp7: Google Sheets e Drive pela conta do Marcos Paulo, via a ponte Apps Script ("Ponte planilhas").
Config fora do repo: ~/.config/planilha/ponte (URL e chave) e ~/.config/planilha/ponte.bak (deploy com DriveApp).
"""
import json, os, urllib.request
from mcp.server.mcpserver import MCPServer

def _cfg(nome):
    return open(os.path.expanduser(f"~/.config/planilha/{nome}")).read().split()[:2]

def _ponte(payload, drive=False):
    url, chave = _cfg("ponte.bak" if drive else "ponte")
    p = {"chave": chave, **payload}
    req = urllib.request.Request(url, data=json.dumps(p).encode(), headers={"Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(req, timeout=300))
    if not r.get("ok"):
        raise RuntimeError(json.dumps(r, ensure_ascii=False)[:800])
    return r.get("r", r)

srv = MCPServer("planilhas-mp7", instructions="Google Sheets e Drive pela conta do Marcos Paulo (ponte Apps Script). Fórmulas em pt-BR: ponto e vírgula e vírgula decimal. Antes de regravar uma aba, faça backup com planilha_ler.")

@srv.tool()
def planilha_abas(planilha_id: str) -> list:
    """Lista as abas da planilha (nome, linhas, colunas)."""
    return _ponte({"op": "abas", "id": planilha_id})

@srv.tool()
def planilha_ler(planilha_id: str, intervalo: str) -> list:
    """Lê valores de um intervalo, ex.: "'Aba'!A1:D20"."""
    return _ponte({"op": "ler", "id": planilha_id, "intervalo": intervalo})

@srv.tool()
def planilha_formulas(planilha_id: str, intervalo: str) -> list:
    """Lê as fórmulas de um intervalo (células sem fórmula voltam vazias)."""
    return _ponte({"op": "formulas", "id": planilha_id, "intervalo": intervalo})

@srv.tool()
def planilha_gravar(planilha_id: str, intervalo: str, valores: list) -> dict:
    """Grava uma matriz de valores (lista de linhas) no intervalo. Aceita fórmulas em pt-BR."""
    return {"ok": True, "r": _ponte({"op": "gravar", "id": planilha_id, "intervalo": intervalo, "valores": valores})}

@srv.tool()
def planilha_anexar(planilha_id: str, aba: str, valores: list) -> dict:
    """Acrescenta linhas no fim da aba."""
    return {"ok": True, "r": _ponte({"op": "anexar", "id": planilha_id, "aba": aba, "valores": valores})}

@srv.tool()
def planilha_limpar(planilha_id: str, intervalo: str) -> dict:
    """Apaga os valores de um intervalo (mantém formato e validação)."""
    return {"ok": True, "r": _ponte({"op": "limpar", "id": planilha_id, "intervalo": intervalo})}

@srv.tool()
def planilha_formatar(planilha_id: str, aba: str, formato: dict) -> dict:
    """Formata a aba: {"regras":[{r,fundo,cor,negrito,tam,mesclar,quebra,v,h,borda}],"alturas","larguras","congelar","zerar"}."""
    return {"ok": True, "r": _ponte({"op": "formatar", "id": planilha_id, "aba": aba, **formato})}

@srv.tool()
def planilha_copiar_aba(planilha_id: str, origem_id: str, aba: str, nome_novo: str) -> dict:
    """Copia a aba de outra planilha para esta, com um nome novo."""
    return {"ok": True, "r": _ponte({"op": "copiar_aba", "id": planilha_id, "origem": origem_id, "aba": aba, "nome": nome_novo})}

@srv.tool()
def planilha_renomear_aba(planilha_id: str, aba: str, nome_novo: str) -> dict:
    """Renomeia uma aba."""
    return {"ok": True, "r": _ponte({"op": "renomear_aba", "id": planilha_id, "aba": aba, "nome": nome_novo})}

@srv.tool()
def drive_pasta(pasta_pai_id: str, nome: str) -> dict:
    """Cria (ou acha) uma pasta no Drive dentro da pasta pai."""
    return {"ok": True, "r": _ponte({"op": "pasta", "id": pasta_pai_id, "pai": pasta_pai_id, "nome": nome}, drive=True)}

@srv.tool()
def drive_subir_url(pasta_id: str, nome: str, url: str) -> dict:
    """Sobe para a pasta do Drive o arquivo de um link público (imagem, PDF...)."""
    return {"ok": True, "r": _ponte({"op": "subir_url", "id": pasta_id, "pasta": pasta_id, "nome": nome, "url": url}, drive=True)}

@srv.tool()
def drive_doc_html(pasta_id: str, nome: str, html: str, substituir: bool = False) -> dict:
    """Cria um Google Doc na pasta a partir de HTML."""
    return {"ok": True, "r": _ponte({"op": "doc_html", "id": pasta_id, "pasta": pasta_id, "nome": nome, "html": html, "substituir": substituir}, drive=True)}

if __name__ == "__main__":
    srv.run()
