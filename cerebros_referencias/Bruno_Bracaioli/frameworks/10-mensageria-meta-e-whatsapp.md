---
tipo: nota
curso: claude-code-architect
tema: WhatsApp e Meta no curso, limite de Marketing, Utilidade x Marketing, reclassificação, só API oficial, etiqueta sem webhook, CRM como fonte única, teste de carga, Tech Provider, MCP da Meta sem WhatsApp
fonte: gravações F04, F05, F16, F18, F19, F24, F29 (relatórios lidos em 2026-10-20)
atualizado: 2026-10-20
---

# 10. Mensageria: Meta e WhatsApp

O curso não tem aula de mensageria, mas o assunto aparece nas lives e na Imersão: o Bruno opera um produto próprio de WhatsApp com API oficial (Ultron Chat) e é Meta Tech Provider. Aqui fica o que ele disse sobre WhatsApp e Meta, conferido com as regras que o cérebro já tem. Onde está o resto:

- Regras da casa para template (fonte principal, vale mais que a fala dele): [[mensageria/template-utility]] e a skill whatsapp-template-utility.
- Mapa da frente de Mensageria: [[mensageria/CONTEXT]].
- Preço, limite por usuário e API não oficial com fonte oficial: [[mensageria/dossie-whatsapp-meta-unnichat]].
- Qualidade, tier e aquecimento de número: [[mensageria/saude-do-numero-e-custo]].
- Agente que prepara e humano que aprova antes de qualquer envio: [[cerebros_referencias/Bruno_Bracaioli/frameworks/11-operacao-autonoma-e-gate-humano]].
- API não oficial e disparo em massa entre os conselhos a não adotar: [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites]].

## O que é

- **Limite de Marketing por pessoa (F05).** Segundo ele, no máximo 2 mensagens de Marketing por número de destino por dia; a terceira volta como "falha" por saúde do ecossistema, e o certo é reenviar no dia seguinte, sem tratar como erro técnico. A Meta não publica número fixo: o dossiê da casa registra que o "~2 por dia" não tem confirmação oficial e que o limite é dinâmico, por pessoa e somando todas as empresas (seção 1.6 do dossiê). Use o "2" como teto, nunca como meta.
- **Utilidade x Marketing (F05, F24).** Utilidade é aviso operacional, "sem floreio e ligado a uma ação anterior do usuário" (exemplo dele: "aqui está o link da live que você se inscreveu para participar"). Divulgação é Marketing, mais caro. "A Meta não é burra": aprovar divulgação como Utilidade gera punição e bloqueio.
- **Reclassificação depois de aprovado (F05, F24).** A Meta pode reclassificar o template depois da aprovação, inclusive de forma retroativa. "Aprovado" não garante a categoria; conferir antes de cada disparo.
- **Só API oficial (F05, F18, F24).** API não oficial (Evolution, Z-API, conexão por QR Code, RapidAPI) leva a bloqueio e banimento; o cerco está fechando por rastreio de IP e padrão de velocidade. Casos contados por alunos: 500 mensagens num dia por ferramenta não oficial e número bloqueado no dia seguinte; 60 anúncios em minutos e conta bloqueada (F18, F24).
- **Saúde e tier do número (F24).** Ele acompanha a qualidade do número e o tier de envio; os números que dá para subir de tier (enviar 5 mil em 7 dias para passar de 10 mil para 100 mil) são da fala dele (duvidoso). A regra da casa está em [[mensageria/saude-do-numero-e-custo]].
- **Etiqueta do app não dispara webhook (F29).** "Quando você marca uma etiqueta no WhatsApp, aquilo não emite nenhum webhook." Qualificação, etapa e venda têm de ser marcadas no CRM, que é a fonte única para automação, régua e relatório.
- **Teste de carga antes do disparo em massa (F16).** Um disparo simultâneo de template no produto dele derrubou o próprio servidor ("eu mesmo me dei um ataque DDoS"). Faltou teste de carga e escala automática. Em F25 ele soma retry com backoff exponencial como padrão mínimo de integração.
- **Meta Tech Provider (F04, F18, F29).** Para operar WhatsApp, Instagram ou Ads em nome de terceiros é preciso app na Meta com acesso Advanced aprovado: inscrever o app nas APIs, pedir acesso por permissão com justificativa, gravar vídeo da função e criar usuário de teste para o avaliador. O nível Standard só serve para a própria conta.
- **Cada canal da Meta é uma API com permissões próprias (F19, F24).** WhatsApp, Instagram Graph, Messenger e Ads são pedidos à parte. Ele está "99% certo" de que o MCP oficial da Meta não expõe o WhatsApp (segundo ele; conferir na documentação da Meta antes de contar com isso).
- **Modelo para bot de WhatsApp (F12, F18).** "Não faz sentido usar Opus para responder WhatsApp": ele usa modelo barato (Haiku, ou GPT pelo roteador entre fornecedores). Batch API não serve para resposta reativa.

## Quando usar

- Antes de escrever ou submeter template: aplicar a regra Utilidade x Marketing e assumir que a Meta pode reclassificar.
- Antes de qualquer disparo em lote: conferir categoria, teto de Marketing por pessoa, DDI da lista, qualidade do número e capacidade do sistema que envia.
- Quando alguém propuser ferramenta não oficial, QR Code ou "vários números para dividir o volume": usar este framework como argumento contra.
- Quando um fluxo depender de marcação feita no WhatsApp: mover a marcação para o CRM.

## Passo a passo: checagem antes de um disparo

1. **Categoria.** O template é aviso ligado a uma ação do lead (inscrição, compra, pedido)? Utilidade, sem floreio. É convite ou divulgação? Marketing. Escrever pela skill whatsapp-template-utility.
2. **Status atual.** Conferir na véspera e no dia se o template continua aprovado e na categoria pedida (reclassificação, F24). Se virou Marketing sem ordem, não dispara (regra de [[mensageria/template-utility]]).
3. **Frequência.** Quantos Marketing a mesma pessoa já recebeu hoje? Teto de 2 (F05), menos se a régua permitir; falha por frequência se reenvia no dia seguinte.
4. **Lista.** DDI e formato conferidos (um lote dele falhou com números fora do 55, F24); só quem tem opt-in; nada de lista no repositório.
5. **Capacidade.** O sistema aguenta o lote? Teste com lote pequeno antes do grande e envio escalonado (F16); falha se trata com retry com backoff, nunca com reenvio em massa (F25).
6. **Aprovação humana.** Prévia das imagens e copies do dia para o Marcos, e só então subir (fluxo de revisão antes da Infobip). Detalhe do padrão em [[cerebros_referencias/Bruno_Bracaioli/frameworks/11-operacao-autonoma-e-gate-humano]].
7. **Registro.** Depois do envio, registrar enviados, entregues, falhas e custo (skill registro-disparo-api), separando a falha por frequência das falhas técnicas.

## Erros comuns

- Pedir Utilidade para texto de divulgação "porque é mais barato" (F24).
- Achar que template aprovado fica aprovado na mesma categoria para sempre (F05, F24).
- Tratar a falha da terceira mensagem de Marketing como erro técnico e reenviar no mesmo dia (F05).
- Marcar lead no app do WhatsApp e esperar que a automação reaja (F29).
- Disparar o lote inteiro de uma vez, sem teste de carga nem escalonamento (F16).
- Contar com o MCP de anúncios da Meta para ler ou enviar WhatsApp (F19).

## Uso no cérebro do Marcos / Comercial

- **Já existe:** a skill whatsapp-template-utility e a nota [[mensageria/template-utility]] com a regra Utilidade x Marketing e o "não dispara se reclassificou"; o dossiê com o limite por usuário; o fluxo de revisão antes da Infobip; o registro de disparo; o MCP `comercial` com envio de uma mensagem por vez e confirmação.
- **Propostas (não aplicadas):**
  - Acrescentar à skill whatsapp-template-utility a leitura da falha por frequência (reenviar no dia seguinte) e a conferência do DDI antes do lote.
  - Separar, no registro de disparo, "falha por frequência" de "falha técnica".
  - Registrar em [[arquivo/comercial/aprendizados]] que etiqueta do WhatsApp não vale como qualificação: tag, etapa e campos do negócio no CRM.
  - Lote pequeno de teste antes de régua grande, sempre.

## Não adotar

- **Template de "pendência" para abrir a janela de 24 h e depois fazer marketing** (sugerido por aluno, F05): é enganoso, leva a bloqueio e reclassificação e não combina com a marca de um grupo jurídico.
- **API não oficial (Evolution, Z-API, QR Code) e rotação de IP para driblar detecção** (F05, F18, F24).
- **Vários números para dividir o volume e contornar limite** (caso Astros, F04): risco de banimento e de LGPD.
- **Puxar conversas de WhatsApp de clientes para a IA ou montar público por WID** sem base legal (F29). Conversa de lead fica no CRM.
- **Bot de IA em grupo de WhatsApp e MCP de terceiro ligado ao número de envio da empresa** (F19, F21, F25).
- **Números de venda e de escala do produto dele** (R$ 79 por mês, 4 mil mensagens, tier de 100 mil): (duvidoso).

## Origem por aula

- F04 (Tech Provider, Astros e disparo multinúmero): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]]
- F05 (2 Marketing por dia, Utilidade ligada a ação do usuário, reclassificação, API não oficial, template de pendência): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]]
- F16 (disparo em massa derrubou o servidor): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/08-imersao-aquecimento-mcp-e-ads]]
- F18, F19, F24 (Tech Provider, API clandestina, canais com permissões próprias, MCP da Meta sem WhatsApp, Utilidade x Marketing, tier): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/09-imersao-agencia-partes-1-a-3]]
- F29 (etiqueta sem webhook, acesso Advanced, público por WID): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/10-desafio-mvp15]]
