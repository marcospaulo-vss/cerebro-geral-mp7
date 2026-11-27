---
tipo: referencia
atualizado: 2026-11-27
---
# MCP do YouTube (youtube-mp7)

Comentários do canal pela YouTube Data API v3: ler, filtrar, responder, editar, apagar e moderar.

- Código fora do repo: `~/.local/share/mcp-youtube/` (`server.py`, `yt_auth.py`, `login.py`), roda no venv `~/.local/share/mcp-planilhas-venv`. Registrado no escopo do usuário (`claude mcp add --scope user youtube-mp7`).
- Credenciais em `~/.config/youtube/` (700): `client_secret.json` (OAuth do Google Cloud, tipo "App para computador") e `token.json` (refresh token, 600). Escopo `youtube.force-ssl`.
- Login: `~/.local/share/mcp-planilhas-venv/bin/python -I ~/.local/share/mcp-youtube/login.py` (abre o navegador; escolher a conta e o canal). O canal é o do login.
- App OAuth em "Em produção", não "Teste": em teste o refresh token vence em 7 dias. Sem verificação do Google aparece "app não verificado" (Avançado → continuar).
- Ferramentas: youtube_canal, youtube_videos, youtube_comentarios (vídeo ou canal todo; termo, retidos/spam, sem resposta do canal), youtube_respostas, youtube_responder, youtube_responder_lote, youtube_editar_resposta, youtube_apagar_resposta, youtube_moderar (aprovar, reter, esconder, banir).
- Envio e moderação só com ordem dele, mostrando antes. Comentário e nome de quem comentou nunca vão para o repo.
- Cota padrão 10.000/dia: ler 1 unidade, responder/moderar 50 (cerca de 200 respostas por dia). Curtir, coração e fixar não existem na API.

**Estado em 27/11 15h40: pausado por ele ("esquece isso").** Projeto Google `crucial-chalice-516018-r2` (My First Project), cliente "claude" tipo Aplicativo da Web com redirect `http://127.0.0.1:8765` (login.py usa essa porta fixa), app em "Testando". O login parou em "sem autorização": falta pôr o e-mail da conta do canal em Público-alvo → Usuários de teste. Sem token ainda.
