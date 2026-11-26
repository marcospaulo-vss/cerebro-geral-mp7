---
tipo: procedimento
atualizado: 2026-11-26
---

# Ligar um projeto novo

1. **Planilha de mensageria** no modelo (`modelo/gerar_modelo.py`; regras em [[mensageria/setup-de-evento]]), com a tag do evento em todo template, lista e automação.
2. **Copiar a pasta** `projetos/grupo-participa/elaine/sem-07-2026-12/painel/` para `projetos/<cliente>/<professor>/<projeto>/painel/`.
3. **Trocar em `sobe_painel.py`:** tag e nomes dos fluxos, ID da planilha (`MENS`), remetente da Infobip, IDs das tabelas (`TAB`: criar tabelas novas no n8n), caminhos dos webhooks (`painel-seminario` → nome do projeto) e as automações do AC.
4. **Trocar em `coleta_ac.js`:** ID da campanha de confirmação e o prefixo das campanhas; em `monta_fluxo.py`, o mapa de e-mails (`no_ar`) e a jornada.
5. **Marca:** logos e fonte do projeto em `painel/marca/`; cores no `:root` de `tela.html`.
6. **Chaves:** nova chave de leitura em `~/.config/painel/<projeto>` e caminho de releitura (`kr`).
7. **Tela inicial:** linha `proj:<id>` na tabela de acesso (nome, datas, cor, logo, link, status).
8. **Subir e testar** ([[operacao]]). Só então convidar a equipe (Pessoas).
9. Registrar o projeto novo no README desta pasta.

## Desde 26/11: projeto novo na mesma tela (modelo: HT34)

A tela é uma só (`tela.html` do Seminário). Projeto novo não copia a tela: ganha uma entrada em `PJS` (datas, fases, logo, cores, sufixo do fluxo de dados), uma tabela própria no n8n e um fluxo de dados próprio que roda o mesmo `agrega.js` sobre ela. Passo a passo e scripts em `projetos/grupo-participa/prof-marcio/holding-total-2026-12/painel/` (`plano.py`, `sobe_ht34.py`, `patch_tela.py`, `patch_tela2.py`, `cores_ht.py`). Depois de mexer na tela, rode `sobe_painel.py` do Seminário (ele sobe a tela única).
