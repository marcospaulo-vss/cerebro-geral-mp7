---
tipo: sistema
atualizado: 2026-11-30
status: montado; falta o acesso FTP da Hostinger para publicar
---

# Painel de mensageria na Hostinger

O painel sai do endereço do n8n e passa a ter endereço próprio, na Hostinger do Marcos Paulo (decisão de 30/11: a Cloudflare da empresa é sensível e não entra).

## Como funciona

- **A página** é a mesma que o n8n serve hoje (`painel-seminario`). O `publicar.py` baixa a versão no ar, confere e envia por FTP com TLS. Vira um site estático: um `index.html` e um `.htaccess`.
- **O login e os dados continuam no n8n.** Os webhooks `-acesso`, `-dados` e `-acoes` aceitam chamada de outro domínio (conferido em 30/11: `access-control-allow-origin: *`). Nenhuma chave vai para a página.
- **O `.htaccess`** força HTTPS, desliga cache e indexação no Google e impede abrir o painel dentro de outro site.
- **O link do n8n continua funcionando** como reserva.

## Antes de enviar, o script para se

- a página veio incompleta ou o endereço do n8n mudou;
- sobrou marcador sem preencher (`%%...%%`);
- aparece chave, telefone ou e-mail de fora da casa no HTML.

## Acesso (só no Mac, nunca no repositório)

Em `~/.config/hostinger/`, um valor por arquivo: `ftp_host`, `ftp_usuario`, `ftp_senha`, `ftp_pasta` (a pasta do subdomínio, ex.: `domains/<dominio>/public_html/painel`). Use uma conta FTP só para a pasta do painel.

## Uso

```
python3 -I automacao/sistema-mensageria/site/publicar.py --gerar    # monta e confere, não envia
python3 -I automacao/sistema-mensageria/site/publicar.py --enviar   # publica
```

Toda vez que o painel mudar no n8n (`sobe_painel.py`), rode `--enviar` para a Hostinger ficar igual. Nunca publique perto de um horário de disparo.
