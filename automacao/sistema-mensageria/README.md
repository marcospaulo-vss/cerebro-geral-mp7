---
tipo: sistema
atualizado: 2026-11-26
status: no ar (Seminário da Dra. Elaine, 07/12/2026); modelo para os próximos projetos
---

# Sistema de mensageria

O sistema que o Marcos Paulo usa para ver e decidir a mensageria de um evento numa tela só: o que saiu, o que está agendado, o que falta, quem recebeu, quanto custou e o que precisa de aprovação. Nasceu do pedido de 18/11/2026 ("meu maior gargalo é saber o que está acontecendo e o que não está") e entrou no ar em 24/11/2026 para o Seminário de Estruturação Patrimonial da Família (Dra. Elaine Montenegro, tag `sem-07-2026-12`).

- **Endereço (único em uso desde 15/12):** `https://mensageria.grupoparticipa.app.br` (criado na Hostinger em 15/12; falta o registro no Cloudflare: `A mensageria → 147.93.34.90`, sem proxy, como o holdingos). Até lá, `https://ideal-orangered-meerkat-89.hostingersite.com/`. A página pública do n8n (`/webhook/painel-seminario`) foi desligada em 15/12; os dados e ações continuam nos webhooks do n8n. **Abre sem login** (ordem do Marcos; ver [[versoes]] v16). Mudou a tela? `site/publicar.py --enviar` (lê a tela do fluxo do n8n pela API e publica nos dois endereços).
- **Onde roda:** tudo no n8n da casa (sem Vercel, Supabase ou servidor novo). A página é um HTML único servido por um webhook. Os dados vêm de outro webhook que junta tabelas do n8n.
- **Código:** `projetos/grupo-participa/elaine/sem-07-2026-12/painel/` (o projeto do Seminário é o primeiro; projeto novo copia essa pasta, ver [[novo-projeto]]).
- **O painel não dispara peça.** Ele lê, aprova, organiza e grava na planilha; envio de disparo só por ordem do Marcos Paulo, fora do painel. **Atenção:** o administrador consegue, por chave no painel, ligar e desligar o onboarding (API e e-mail) e as automações do AC e trocar a descrição do grupo: ligar o onboarding faz sair mensagem paga. Ver [[plano-melhorias]] item 1.

## Documentos desta pasta

| Arquivo | O que tem |
|---|---|
| [[arquitetura]] | As peças (n8n, tabelas, planilha, Infobip, AC, SendFlow, Switchy), o caminho do dado e o frescor de cada um |
| [[telas]] | Cada aba do painel, o que mostra, de onde vem e o gosto do Marcos Paulo em cada uma |
| [[dados]] | Chaves da tabela do painel, tabelas auxiliares e colunas da planilha que o sistema lê |
| [[operacao]] | Como subir uma mudança, como testar, regras de segurança e de carga, o que nunca fazer |
| [[novo-projeto]] | Passo a passo para ligar um evento novo |
| [[plano-melhorias]] | Revisão pelos cursos de sistema (26/11): 23 melhorias em 3 ondas, com fonte |
| [[versoes]] | O que entrou em cada versão (v1 a v10) e por quê |
| [[historico]] | A spec original de 18/11 (ondas) |
| [[estrutura-planilhas]] | Proposta de 23/11 de base em planilhas ligadas |
| [[inteligencia]] | Quadro "O que fazer agora": onde cada inscrito parou, por quê e o disparo sugerido, com custo e estimativa |
| `site/` | Painel publicado na Hostinger do Marcos Paulo (site estático, login e dados no n8n): `publicar.py` e `.htaccess` |
| `ferramentas/` | `usuario_teste.py` (cria e apaga um admin de teste) e `foto_painel.py` (fotos da tela no computador e no celular) |
| `modelo/` | Gerador do modelo de planilha de mensageria (`gerar_modelo.py`, `calcular.js`) |

## Regras que não mudam

1. **Privacidade:** do lead só aparece o nome (duas palavras) e horas. Telefone e e-mail nunca chegam à tela nem ao repositório; o cruzamento é por um resumo (sha256) do fim do número.
2. **Credenciais** só em `~/.config/...`. Nenhum arquivo desta pasta ou do código guarda chave.
3. **SendFlow:** nunca consultar em laço (bloqueio de 24 h em 16/11). O painel lê no máximo a cada 3 min, por fila.
4. **Aprovação:** peça só sai com 2 aprovações (Marcos Paulo e Ana Vieira) ou ordem dele no chat (evento `LIBERADO`).
5. **Planilha de mensageria é a fonte de verdade** do que foi planejado e enviado; o painel lê e grava nela.
