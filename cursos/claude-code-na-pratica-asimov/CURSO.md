---
tipo: curso
nome: Claude Code na prática, evoluindo um projeto com IA (Asimov Academy)
origem: Claude_Code_na_pratica_Asimov_Academy-001.zip.001, em ~/Downloads
recebido: 2026-10-16
estado: extraido
atualizado: 2026-10-16
---

# Claude Code na prática (Asimov Academy)

## Em uma frase

Um curso em vídeo de 2h42 da Asimov Academy sobre Claude Code, que evolui um projeto de exemplo (um BFF) aula a aula: instalação, contexto, comandos, skills e hooks.

## O que veio e o que não veio

**Este zip não tem o conteúdo das aulas.** Veio só o esqueleto do curso.

| Veio | Não veio |
|---|---|
| A lista das 13 pastas de aulas e o nome de cada uma | **Os 12 vídeos**, que são o conteúdo real |
| A duração de cada vídeo (pelo arquivo `files-manifest.json`) | Legendas ou transcrição (o manifesto mostra a lista de legendas vazia em todas as aulas) |
| Em cada aula, um atalho com **o mesmo link do Google Drive** para o material, e um link para o GitHub da escola | O material em si: os arquivos do projeto de exemplo |
| Um player offline (HTML e JavaScript), com notas e cronômetro Pomodoro, sem texto de aula | Qualquer apostila, slide ou PDF |

Só o volume `.001` estava em `Downloads`, e é o arquivo inteiro (1 MB). O relatório de conteúdo lista 52 arquivos, incluindo 12 vídeos `.mp4` que foram retirados do pacote.

## Mapa

| # | Aula | Duração | O que o título indica |
|---|---|---|---|
| 001 | Continuar | 21,9 min | Abertura e contexto do projeto (título genérico) |
| 002 | Introdução | 1,5 min | Apresentação |
| 003 | Instalação do Claude Code | 6,1 min | Instalar e entrar na conta |
| 004 | Claude Code no terminal e repositório Git local | 11,9 min | Usar no terminal e versionar o projeto |
| 005 | O que é um BFF | 5,5 min | Backend for Frontend, o padrão do projeto de exemplo |
| 006 | Contexto com Claude.md | 9,2 min | O arquivo de memória do projeto |
| 007 | Gerenciando o tamanho do contexto | 13,3 min | Janela de contexto e como não estourar |
| 008 | Comandos personalizados | 8,3 min | Slash commands próprios |
| 009 | Gerando testes unitários com slash | 25,1 min | Um comando próprio aplicado a testes |
| 010 | Claude Code Skill | 10,3 min | Skills, parte 1 |
| 011 | Claude Code Skill | 29,1 min | Skills, parte 2 (4 partes de vídeo) |
| 012 | Claude Code Hooks | 20,1 min | Hooks |
| 013 | "Esse curso ainda está em produção" | sem vídeo | O curso estava incompleto quando foi copiado |

Total: **2h42** (162 minutos).

Os títulos acima são a única informação do curso. O que cada aula ensina de verdade **não está neste material**. Leitura provável, a partir do nome e do que o Claude Code oferece (não é do curso, confirmar na documentação oficial):

- **CLAUDE.md (006)** é o arquivo que o Claude lê no início de toda sessão com as regras do projeto. O meu cérebro já usa.
- **Contexto (007)** trata de janela de contexto: limpar, resumir e escolher o que carregar.
- **Comandos (008 e 009)** são atalhos `/nome` guardados em arquivos Markdown dentro de `.claude/`.
- **Skills (010 e 011)** são instruções com gatilho que o Claude carrega só quando o contexto bate.
- **Hooks (012)** são scripts que rodam automaticamente em eventos, e podem barrar uma ação. É o tema das travas do plano do outro curso, que ficou adiado.

## O que levar para o meu caso

Nada novo por enquanto, porque o conteúdo não veio. Os temas das aulas 006 a 012 (CLAUDE.md, contexto, comandos, skills e hooks) já estão cobertos no outro curso: [[cursos/formacao-agentic-builder/CURSO]] e as notas dele, em especial [[cursos/formacao-agentic-builder/notas/03-claude-code-primeiros-passos]].

## O que fica de fora, e por quê

- **O player offline e a página HTML de um site de cursos** que vieram no zip: não abri, não executei e não gravei na pasta `material/`. Não há necessidade, e arquivos de origem desconhecida não devem ser abertos no navegador.

## Cuidados

- Os arquivos têm marcas de um site de distribuição de cursos (um portal de downloads e uma assinatura de quem empacotou). A **origem não é a da escola**. Se o curso é pago, o conteúdo é do autor; o meu uso aqui é pessoal e a pasta `material/` não vai para o GitHub.
- O link do Google Drive que aparece em todas as aulas é **o mesmo** e a origem dele não está verificada. Não abri.
- O repositório público da escola (`github.com/asimov-academy`) tem 50 repositórios e **nenhum é deste curso**. Não achei lá o projeto de exemplo.

## O GitHub da escola (github.com/asimov-academy)

Lido em 16/10/2026, só os repositórios públicos, sem clonar nem executar nada. São 50 repositórios, 1.269 seguidores na organização. **Nenhum é deste curso**, e o repositório `Apostilas` (121 estrelas) tem só um README apontando para a plataforma, sem apostila nenhuma.

| Repositório | O que é | Valor para mim |
|---|---|---|
| `asimov-agentes-setup` | Instalador de uma plataforma de agentes de atendimento por WhatsApp (oficial e WAHA) e Chatwoot, em VPS própria, com Claude Code ou Codex como copiloto | Só referência. Conflita com a regra de aprovação humana, o WAHA não é oficial e duplicaria o CRM |
| `Obsidian_enhanced_V2` | Resume vídeos do YouTube (Whisper, LangChain, GPT-4o-mini) e salva notas no Obsidian | Médio: o Whisper resolveria a transcrição dos vídeos de curso |
| `n8n-ia-faq-whatsapp`, `n8n-ia-agendamento-google-calendar`, `n8n-funil-captacao-elevenlabs`, `n8n-assistente-financeiro`, `n8n-queue-mode-docker-infra` | Fluxos de n8n com prompt e JSON de exemplo | Para o João Pedro, que monta as automações da casa, não para os meus agentes |
| `samuel-n8n-workflows-collection` | Coleção de 2.053 fluxos de n8n de terceiro, com aviso de DMCA no README | Baixo |
| `ia-projects-example`, `rag-in-practice`, `docstoteles-ai-assistant` | Apps de LLM com agentes e RAG | Baixo por enquanto |
| Os demais (Streamlit, dashboards, jogos, nutricionista...) | Projetos de ensino em Python | Nenhum |

Ao ler código dali: instaladores em shell e projetos em Docker só se executam depois de ler o script.

## Lacunas

- Todo o conteúdo em vídeo.
- O projeto de exemplo (o BFF) e os arquivos de apoio.
- A aula 013, que não existe.

## Como conseguir o conteúdo de verdade

1. **Os vídeos.** Se você tiver os `.mp4`, ou as legendas, posso transcrever e ler. Para transcrever eu precisaria instalar uma ferramenta de voz no Mac, e só faço isso com o seu ok.
2. **O material do Drive.** Se você baixar o arquivo e colocar em `Downloads`, eu leio como dado não confiável, sem executar nada.
3. **A plataforma oficial da escola**, se você tiver acesso, tem as aulas e os arquivos do projeto.

## Onde estão os arquivos

- Zip original: `~/Downloads/Claude_Code_na_pratica_Asimov_Academy-001.zip.001`
- Em `material/` (só no Mac, fora do git): `relatorio-conteudo.txt` e `files-manifest.json`, que são dados inertes.
- Notas: não há. Tudo o que o zip tinha está nesta ficha.
