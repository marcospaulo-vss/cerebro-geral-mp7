---
tipo: perfil
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
curso: Formação Promova Web
atualizado: 2026-10-28
---

# Luiz Eduardo (Promovaweb): dossiê

Tudo o que a Formação Promova Web ensina, lido aula por aula (460 das 462 aulas transcritas) e organizado para consulta. **Não é preciso reassistir nem retranscrever:** cada nota de faixa traz o que a aula ensina, o passo a passo, as pegadinhas e o que está datado.

Mapa: [[cerebros_referencias/Luiz_Eduardo_Promovaweb/MAPA_MENTAL|mapa mental e lista de notas]] · Curso: [[cursos/formacao-promova-web/CURSO|ficha]] · Pessoa: [[pessoas/luiz-eduardo-fonseca]] · Área: [[cerebros_referencias/mapa-por-area]]

## Como usar

| Pergunta | Arquivo |
|---|---|
| "Como faço X (servidor, n8n, WhatsApp, Mautic)?" | [[cerebros_referencias/Luiz_Eduardo_Promovaweb/CONSULTA_RAPIDA\|Consulta rápida]] |
| "O que dá para aplicar na mensageria e nos eventos?" | [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp\|Dossiê de automações]], seções 4 e 5 |
| "Qual a regra dele sobre esse tema?" | os frameworks abaixo |
| "O que a aula diz exatamente?" | nota da faixa, pelo [[cerebros_referencias/Luiz_Eduardo_Promovaweb/MAPA_MENTAL\|mapa]] |

## Quem é e como ensina

Fundador da Promovaweb e de uma hospedagem de Mautic e n8n. Ensina infraestrutura e automação open source para quem quer prestar o serviço: monta tudo ao vivo, em Docker Swarm, e repete as mesmas regras de operação em todo módulo. As aulas de VPS, setup e n8n são gravadas e curtas (2024); as de Mautic são lives longas da "Universidade de Mautic" (2022), com muita conversa com alunos. Vende a tese de trocar SaaS por stack própria, mas avisa que isso só compensa quando o cliente paga pela manutenção.

## A tese em 10 regras

1. **Separe banco e aplicação desde o primeiro cliente,** com backup diário e snapshot antes de mexer.
2. **Tudo fechado no firewall,** só 80 e 443 abertas; porta de banco só para IP conhecido.
3. **Versão fixa, stack versionado fora do servidor e chave de criptografia guardada.** Perder a chave é perder a aplicação.
4. **Atualizar só por motivo, testado e nunca na véspera de lançamento.**
5. **Normalize na entrada e falhe de propósito** quando o dado está errado.
6. **O que não precisa de resposta na hora vai para a fila,** apagada só no sucesso.
7. **Uma tarefa por fluxo,** escala olhando métrica e alarme para toda falha.
8. **Toda ação vira marca no contato** (tag, ativo, ponto) e alimenta a próxima régua.
9. **Clique vale mais que abertura e reputação vale mais que lead.**
10. **Capture rápido, organize toda semana, destile com as suas palavras e tenha hora para parar.**

## Frameworks

- [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/01-infraestrutura-vps-e-docker-swarm|01. VPS e Docker Swarm]] (módulo 01 e início do 02; notas 11 e 12)
- [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/02-stack-martech-open-source|02. A stack MarTech e como operá-la]] (módulo 02; notas 01, 02 e 12)
- [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/03-arquitetura-n8n-queues-redis-rabbitmq|03. n8n que não perde dado]] (módulo 03; notas 03 a 07)
- [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/04-whatsapp-evolution-typebot-chatwoot|04. WhatsApp com Evolution e Chatwoot]] (módulo 04; notas 08 e 09)
- [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/05-mautic-automacao-de-marketing|05. Mautic e automação de e-mail]] (módulo 05; notas 13 a 17), com a ponte para o ActiveCampaign
- [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/06-segundo-cerebro-produtividade-e-pkm|06. Segundo Cérebro e time blocking]] (módulo 06; nota 18)
- [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/07-metodo-integrado-n8n-whatsapp|07. O método integrado]] (entrada, fila, destino; caminhos A e B)

## Cobertura

| Faixa | Situação |
|---|---|
| F001–F460 | lidas por inteiro (notas 01 a 18) |
| F461–F462 (empreendedorismo) | **não transcritas**: posicionamento e preço do serviço ficam sem fonte |
| Aulas repetidas | F418 = F415 e F420 = F416. F409/F410, F428/F429, F431/F432 e F433/F434 têm o mesmo título, mas são uma aula partida em dois arquivos |
| `#Doc001` (stacks e instalador) | citado no curso, não lido nesta leitura; nomes de variáveis e labels estão marcados "a conferir" nas notas |

## Cuidados com o material

- **Datado:** Mautic gravado nas versões 3 e 4 (2022); versões de imagens e preços de VPS de 2024; n8n 1.29. Conferir no Mautic 5, no n8n atual e nos preços de hoje.
- **Anti-ban é experiência da comunidade, não regra da Meta**; números de volume por chip são duvidosos.
- **Segurança do módulo 01 é fraca de propósito** (root com senha, sem chave SSH): completar antes de produção.
- **Transcrição incerta** marcada nas notas (nomes de flags, labels do Traefik, alguns números do Evernote).
- **Nada do curso foi executado.** Stacks, scripts e comandos só foram lidos (regra da casa).
- Nomes de alunos, domínios, e-mails e senhas que apareceram nas aulas ficaram fora das notas.
