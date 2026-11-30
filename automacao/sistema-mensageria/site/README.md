---
tipo: sistema
atualizado: 2026-11-30
status: no ar desde 30/11/2026
---

# Painel de mensageria na Hostinger

**Endereço:** https://ideal-orangered-meerkat-89.hostingersite.com/ (login com o mesmo e-mail e senha do painel).

O painel sai do endereço do n8n e passa a ter endereço próprio, na Hostinger da empresa (plano Cloud, conta u542688653), num **site novo e isolado** com o endereço grátis da Hostinger. Decisão de 30/11: a Cloudflare da empresa é sensível e não entra; os domínios da casa têm DNS na Cloudflare, então um endereço bonito (ex.: mensageria.grupoparticipa.app.br) depende do Júnior e pode ser ligado depois como domínio estacionado.

## Como funciona

- **A página** é a mesma que o n8n serve hoje (`painel-seminario`). O `publicar.py` baixa a versão no ar, confere, faz um zip e publica pela API da Hostinger (upload + deploy), e só termina quando o site estiver igual à página do n8n. Vira um site estático: um `index.html` e um `.htaccess`.
- **O login e os dados continuam no n8n.** Os webhooks `-acesso`, `-dados` e `-acoes` aceitam chamada de outro domínio (conferido em 30/11: `access-control-allow-origin: *`). Nenhuma chave vai para a página.
- **O `.htaccess`** força HTTPS, desliga cache e indexação no Google e impede abrir o painel dentro de outro site.
- **O link do n8n continua funcionando** como reserva.

## Antes de enviar, o script para se

- a página veio incompleta ou o endereço do n8n mudou;
- sobrou marcador sem preencher (`%%...%%`);
- aparece chave, telefone ou e-mail de fora da casa no HTML.

## Acesso (só no Mac, nunca no repositório)

Chave da API da Hostinger em `~/.config/hostinger/api_token`. Ela abre a conta inteira da empresa (67 sites): o script só mexe no site do painel. **O deploy apaga o site antes de extrair**: nunca trocar `SITE` por outro domínio.

## Uso

```
python3 -I automacao/sistema-mensageria/site/publicar.py --gerar    # monta e confere, não envia
python3 -I automacao/sistema-mensageria/site/publicar.py --enviar   # publica
```

Toda vez que o painel mudar no n8n (`sobe_painel.py`), rode `--enviar` para a Hostinger ficar igual. Nunca publique perto de um horário de disparo.
