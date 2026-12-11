"""MCP manychat-mp7: API do ManyChat (conta "Marcio Carvalho de Sá | Holding Familiar").
Chave fora do repo: ~/.config/manychat/api_key. Só urllib, sem dependência além do pacote mcp.
"""
import json, os, urllib.parse, urllib.request
from mcp.server.mcpserver import MCPServer

BASE = "https://api.manychat.com/fb/"

def _req(caminho, params=None, corpo=None):
    chave = open(os.path.expanduser("~/.config/manychat/api_key")).read().strip()
    url = BASE + caminho + ("?" + urllib.parse.urlencode(params) if params else "")
    dados = json.dumps(corpo).encode() if corpo is not None else None
    req = urllib.request.Request(url, data=dados, method="POST" if dados else "GET", headers={
        "Authorization": f"Bearer {chave}", "Content-Type": "application/json", "Accept": "application/json",
        "User-Agent": "manychat-mp7/1.0"})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code}: {e.read().decode()[:600]}")
    if r.get("status") != "success":
        raise RuntimeError(json.dumps(r, ensure_ascii=False)[:600])
    return r.get("data", r)

srv = MCPServer("manychat-mp7", instructions=(
    "API do ManyChat da conta do Prof. Marcio (Instagram/Holding Familiar). Leituras são livres. "
    "Ferramentas que ENVIAM mensagem ou fluxo (manychat_enviar_fluxo, manychat_enviar_texto) só com ordem explícita, "
    "mostrando antes o texto/fluxo e o destinatário. Nunca gravar dado de lead (nome, telefone, e-mail, conversa) em arquivo do repo."))

# ---- conta ----
@srv.tool()
def manychat_conta() -> dict:
    """Dados da conta conectada (nome, plano Pro, fuso)."""
    return _req("page/getInfo")

@srv.tool()
def manychat_tags() -> list:
    """Lista as tags da conta."""
    return _req("page/getTags")

@srv.tool()
def manychat_criar_tag(nome: str) -> dict:
    """Cria uma tag."""
    return _req("page/createTag", corpo={"name": nome})

@srv.tool()
def manychat_campos() -> list:
    """Lista os campos personalizados (custom fields)."""
    return _req("page/getCustomFields")

@srv.tool()
def manychat_campos_bot() -> list:
    """Lista os campos de bot (bot fields) e seus valores."""
    return _req("page/getBotFields")

@srv.tool()
def manychat_fluxos() -> dict:
    """Lista os fluxos (flows) com o flow_ns de cada um e as pastas."""
    return _req("page/getFlows")

@srv.tool()
def manychat_growth_tools() -> list:
    """Lista as ferramentas de captação (growth tools / gatilhos de comentário, links ref)."""
    return _req("page/getGrowthTools")

# ---- contatos ----
@srv.tool()
def manychat_contato(subscriber_id: str) -> dict:
    """Dados de um contato pelo subscriber_id (tags, campos, último contato)."""
    return _req("subscriber/getInfo", {"subscriber_id": subscriber_id})

@srv.tool()
def manychat_buscar_nome(nome: str) -> list:
    """Busca contatos pelo nome completo."""
    return _req("subscriber/findByName", {"name": nome})

@srv.tool()
def manychat_buscar_email_ou_telefone(email: str = "", telefone: str = "") -> dict:
    """Busca um contato pelo e-mail ou telefone (formato +55...). Informe só um."""
    return _req("subscriber/findBySystemField", {"email": email} if email else {"phone": telefone})

@srv.tool()
def manychat_buscar_por_campo(field_id: int, valor: str) -> list:
    """Busca contatos pelo valor de um campo personalizado (field_id de manychat_campos)."""
    return _req("subscriber/findByCustomField", {"field_id": field_id, "field_value": valor})

@srv.tool()
def manychat_tag_adicionar(subscriber_id: str, tag: str) -> dict:
    """Adiciona uma tag (pelo nome) a um contato."""
    return _req("subscriber/addTagByName", corpo={"subscriber_id": subscriber_id, "tag_name": tag})

@srv.tool()
def manychat_tag_remover(subscriber_id: str, tag: str) -> dict:
    """Remove uma tag (pelo nome) de um contato."""
    return _req("subscriber/removeTagByName", corpo={"subscriber_id": subscriber_id, "tag_name": tag})

@srv.tool()
def manychat_campo_gravar(subscriber_id: str, campo: str, valor: str) -> dict:
    """Grava o valor de um campo personalizado (pelo nome do campo) num contato."""
    return _req("subscriber/setCustomFieldByName", corpo={"subscriber_id": subscriber_id, "field_name": campo, "field_value": valor})

# ---- envio (só com ordem explícita) ----
@srv.tool()
def manychat_enviar_fluxo(subscriber_id: str, flow_ns: str) -> dict:
    """ENVIA um fluxo a um contato. Só com ordem explícita do Marcos Paulo, depois de mostrar o fluxo e o destinatário."""
    return _req("sending/sendFlow", corpo={"subscriber_id": subscriber_id, "flow_ns": flow_ns})

@srv.tool()
def manychat_enviar_texto(subscriber_id: str, texto: str) -> dict:
    """ENVIA uma mensagem de texto livre (só dentro da janela de 24h do Instagram/Messenger). Só com ordem explícita."""
    corpo = {"subscriber_id": subscriber_id, "data": {"version": "v2", "content": {"messages": [{"type": "text", "text": texto}]}}}
    return _req("sending/sendContent", corpo=corpo)

if __name__ == "__main__":
    srv.run()
