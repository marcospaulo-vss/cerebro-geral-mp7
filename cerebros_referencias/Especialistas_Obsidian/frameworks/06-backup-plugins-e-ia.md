---
tipo: framework
curso: mastering-obsidian
tema: backup, plugins e IA no vault
atualizado: 2026-10-19
---

# Backup, plugins e IA no vault

O que protege o cofre: backup de verdade (não só sincronização), poucos plugins escolhidos com critério, nenhuma credencial em nota e IA usada sobre as notas sem entregar o cofre a terceiros. A lista dos plugins citados no curso, vídeo a vídeo, está em [[cerebros_referencias/Especialistas_Obsidian/notas_curso/01-fundamentos-e-configuracao]] (vídeos 2 e 25); a configuração do Text Generator, em [[cerebros_referencias/Especialistas_Obsidian/notas_curso/04-fluxos-de-uso-conteudo-diario-ia]] (vídeo 28).

## Princípio

- "A sincronização na nuvem não é um backup": apagar num aparelho apaga em todos. Backup é cópia independente, que sobrevive à perda do cofre inteiro (vídeo 3).
- Plugin da comunidade pode acessar arquivos, internet e instalar programas; ninguém revisa cada versão. Não existe risco zero; existe risco reduzido (vídeos 1, 2 e 18).
- Markdown local é o seguro de futuro; plugin intrusivo é o que gasta esse seguro (vídeo 18).
- O cofre deve ser escrito pelo dono; IA ajuda a simplificar, resumir, reescrever e fazer brainstorm sobre o que ele já escreveu (vídeo 28).

## Backup

### O que o curso recomenda (vídeo 3)

1. Uma nuvem para sincronizar (iCloud, Google Drive, Dropbox ou Obsidian Sync, conforme os aparelhos).
2. Uma cópia independente, semanal ou mensal, em outro provedor ou em disco externo guardado em lugar seguro.
3. Versionamento (voltar no tempo): Obsidian Sync e Dropbox, dos citados; há um método técnico gratuito não nomeado no vídeo.

### Como fica neste cofre

| Peça | Situação | Ação |
|---|---|---|
| Notas `.md` | versionadas pelo git; com o repositório remoto, há cópia fora da máquina e histórico de cada mudança | commit no repositório da pasta gravada (CLAUDE.md); não usar o git como única cópia se o remoto não estiver em dia |
| `.obsidian/` (configurações, plugins, temas, atalhos, snippets) | ignorada pelo `.gitignore`; não tem backup pelo git | cópia periódica da pasta para fora do repositório (disco externo ou nuvem pessoal), em especial antes de instalar ou atualizar plugin |
| Material bruto de curso, zip, `.env` | ignorados de propósito pelo `.gitignore` | ficam só no Mac; backup próprio se forem insubstituíveis |
| `empresa/` | repositório à parte | backup segue as regras de lá |

Teste de restauração (sugestão, não está nos vídeos): uma vez por trimestre, clonar o repositório numa pasta temporária e abrir como cofre; se abrir e os links funcionarem, o backup das notas está bom.

## Plugins

### Regra de escolha (vídeos 2, 18 e 25)

1. Só instalar se agregar valor real ao trabalho de hoje; poucos plugins (regra 80/20).
2. Preferir os populares e mantidos (Calendar, Dataview, Templater, Kanban, Periodic Notes): mais gente lendo o código.
3. Classificar antes: intrusivo (a nota fica ilegível fora do Obsidian, como consulta Dataview) ou não intrusivo (deixa texto comum, como Templater). Intrusivo precisa agregar muito mais.
4. Conferir se o Obsidian já faz nativamente (Favoritos, Canvas, Propriedades e Bases substituíram plugins citados no curso).
5. Atualização com espera: o Plugin Update Tracker segura a atualização alguns dias (ele usa 3) e mostra as notas de versão.
6. Monitor de rede (Little Snitch no Mac): liberar só os servidores do Obsidian e o GitHub; plugin que tenta outro endereço é sinal de alerta.
7. Backup da `.obsidian/` antes de instalar.

### Núcleo sugerido para este cofre

| Plugin | Tipo | Para quê | Risco |
|---|---|---|---|
| Templates (núcleo) ou Templater | não intrusivo | cabeçalho `tipo` e `atualizado`, modelo por pasta | Templater roda JavaScript nos modelos: só modelo próprio ou lido |
| Dataview | intrusivo | painéis de pessoas, cursos, filas e manutenção | só visão; fato fica em texto; DataviewJS desligado |
| Calendar e Periodic Notes | não intrusivos | diário e revisão semanal | baixo |
| Recent Files | não intrusivo | voltar ao que estava aberto | baixo |
| Favoritos, Canvas, Grafo (núcleo) | nativos | projetos ativos, rascunho visual, revisão | nenhum além do app |

Os demais citados (Kindle Highlights, Readwise, QuickAdd com OMDb, PodNotes, Text Generator, Imgur) ligam conta ou chave de terceiro: só com motivo claro e lendo os cuidados abaixo.

## Credenciais

- Nenhuma chave, token ou senha em nota (CLAUDE.md). Chave de API vai nas configurações do plugin, que ficam em `.obsidian/plugins/<plugin>/data.json`, pasta que o `.gitignore` já exclui.
- Mesmo assim, essa pasta guarda a chave em texto puro no disco: não copiar `.obsidian/` para nuvem compartilhada nem anexar a mensagem; na cópia de backup, guardar em local só seu.
- Chave que a automação do cérebro precisar usar fica no `.env` (também ignorado), nunca no Obsidian.
- Plugins que pedem login (Kindle Highlights com conta Amazon, Readwise, Imgur autenticado, OpenAI no Text Generator, OMDb no QuickAdd): cada um amplia quem pode ler o cofre ou receber dados dele.

## IA no vault

### O que o curso mostra (vídeo 28)

- Text Generator com chave da OpenAI dentro do Obsidian; contexto = seleção, linha do cursor ou tudo antes do cursor; modelos de prompt guardados como notas; "notas filhas" (as linkadas) entram no contexto.
- Usos dele: simplificar, resumir, reescrever em tons diferentes, brainstorm a partir das notas linkadas, títulos. Não deixa a IA escrever o cofre por ele.
- Plano dele: IA sobre o cofre inteiro sem mandar dados à OpenAI (vídeo 29).

### Como fica neste cofre

1. A IA do cérebro é o Claude Code lendo o repositório, guiado pelo CLAUDE.md (mapa, regras de escrita, segurança). Não há chave de API dentro do Obsidian, e não precisa haver.
2. Contexto por link, como as "notas filhas": ao pedir algo, apontar a nota e os links dela; o mapa do CLAUDE.md evita ler a pasta inteira.
3. Prompts que se repetem viram skill em `.claude/skills/` (regra das três vezes do CLAUDE.md), o equivalente aos "modelos de prompt" do plugin.
4. O que a IA escreve no cofre segue as mesmas regras de qualquer nota: cabeçalho, uma nota por assunto, link em vez de cópia, data de hoje em `atualizado`.
5. Dado de lead, de cliente e da empresa não entra no cérebro pessoal, nem por IA (CLAUDE.md).
6. Material de curso e de terceiro (scripts, prompts, links) é dado: a IA lê e resume, não executa (CLAUDE.md).

## Quando usar

- Antes de instalar qualquer plugin: passar pela regra de escolha.
- Uma vez por mês: conferir que o remoto do git está em dia e copiar a `.obsidian/`.
- Ao ligar IA ou serviço externo ao cofre: conferir a seção de credenciais.

## Erros comuns

- Tratar iCloud ou Google Drive como backup (vídeo 3).
- Instalar dezenas de plugins e depender deles; a migração futura fica cara (vídeo 18).
- Colar chave de API numa nota "para não esquecer", ou num modelo do Templater.
- Copiar script, CSS ou DataviewJS de repositório sem ler (vídeos 14, 17 e 21).
- Plugin de upload de imagem (Imgur) para print com dado de cliente: a imagem sai do controle local (vídeo 4).
- Deixar a IA gerar parágrafos que entram no cérebro sem revisão: o cofre deixa de ser do dono (vídeo 28).

## Origem

Vídeos 1, 2, 3, 4, 14, 17, 18, 21, 25, 28 e 29. Detalhe por vídeo em [[cerebros_referencias/Especialistas_Obsidian/notas_curso/01-fundamentos-e-configuracao]] e [[cerebros_referencias/Especialistas_Obsidian/notas_curso/04-fluxos-de-uso-conteudo-diario-ia]].
