---
tipo: framework
cerebro: luiz-eduardo-promovaweb
dominio: infraestrutura
atualizado: 2026-10-28
---

# Framework 01: VPS e Docker Swarm do jeito do Luiz

Volta para o [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|dossiê]]. Passo a passo aula por aula: [[cursos/formacao-promova-web/notas/11-configuracao-vps|Notas 11 (VPS, #F001–#F039)]] e [[cursos/formacao-promova-web/notas/12-docker-swarm-traefik-wordpress-mautic|Notas 12 (Swarm, #F040–#F082)]].

> **Em uma frase:** duas máquinas desde o primeiro cliente, tudo fechado no firewall do provedor, backup diário, snapshot antes de mexer, stack versionado no seu computador e versão fixa em toda imagem.

## 1. A arquitetura padrão

| Peça | O que roda | Regra |
|---|---|---|
| `manager01` | Traefik, Portainer e as aplicações (n8n, Chatwoot, Mautic, Typebot, Evolution) | IP alocado antes (IP tem histórico; o seu fica limpo e é reaproveitado) |
| `bancodedados01` (worker do Swarm) | Postgres, MySQL (Percona), Mongo, Redis | mesma região e rede privada; backup com prioridade máxima |
| Rede | uma overlay só, `network_swarm_public` (a antiga era `network_public`) | toda aplicação e todo banco nela |
| DNS | todo subdomínio web aponta para o manager, onde está o Traefik | proxy do Cloudflare desligado no começo; nome neutro, sem o nome do sistema |

Provedores do curso: Hetzner e DigitalOcean, Debian 12 x86, região nos EUA (na época não havia São Paulo), IPv4 só.

## 2. Regras da máquina

1. **Backup diário, nunca semanal**, e repassado no preço ao cliente.
2. **Snapshot antes de toda atualização**; deu certo, apague (cobra por GB).
3. **Desligue só pelo Shutdown / Turn off.** Power off, Reset e Power cycle corrompem banco.
4. **Upgrade só de CPU e RAM** (reversível), desligado e em horário marcado. Aumentar disco não tem volta.
5. **Nomes com papel e dois dígitos** (`manager01`), senhas num gerenciador, acessos no Termius.

## 3. Firewall: tudo fechado, no painel do provedor

O curso usa o firewall de borda do provedor, não o UFW.

| Porta | Quem acessa |
|---|---|
| 80 e 443 | todo mundo |
| 22 (SSH) | os IPs das VPS e o seu IP |
| 2377, 2376, 7946 (TCP e UDP), 4789/UDP (Swarm) | só as VPS |
| 3306, 5432, 5672, 6379, 27017 (bancos e fila) | as VPS e, se precisar, o seu IP |
| 9001 e 9443 (Portainer) | só as VPS |

**Ponto fraco que ele mesmo adia para o "nível 2":** acesso como root com senha, sem chave SSH, sem fail2ban. Para produção real, isso é fraco: complete com chave SSH e login por senha desligado.

## 4. Anatomia de um stack (vale para qualquer app)

- Hierarquia: stack → serviço → container. **Um serviço por stack** (exceção: o Portainer com o agent).
- `image` com **versão fixa**: nos bancos, trave a principal (`postgres:16-alpine`, `percona:8`, `mongo:7`); nas aplicações, a versão exata, homologada antes.
- `volumes` externos; `networks` sempre a overlay externa; `deploy.placement` manda apps para o manager e bancos para o nó de banco.
- `deploy.resources` com **limite** (não reserva): começar em 1 CPU e 1 GB e ajustar pelo Stats do Portainer; a soma dos limites abaixo de uns 80% da máquina.
- `labels` do Traefik dão domínio e SSL ao serviço (nomes exatos dos labels: conferir no stack baixado).
- **Porta publicada é brecha:** só com firewall por IP e um CNAME `db.` no lugar do IP. Painel web de banco não vai para a internet.

## 5. A ordem de subir qualquer aplicação

1. Criar o banco antes (Postgres ou MySQL; o Redis é um por aplicação).
2. Lançar o DNS e **esperar propagar** (MXToolbox). O Let's Encrypt pune falha com 15 minutos e, depois de várias seguidas, com 24 horas.
3. Colar no Portainer a cópia do stack que mora no seu computador, versionado.
4. Seguir o log até "pronto" e só então abrir a tela; criar o admin na hora (a tela de cadastro fica aberta na internet).
5. Backup diário ligado e Stats acompanhando.

## 6. Como isso conversa com o Marcos Paulo

Hoje a mensageria roda em SaaS (Infobip, SendFlow, ActiveCampaign) e no n8n do Grupo. Este framework só vira prática se ele decidir ter **um n8n ou uma stack própria** (caminho B do [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/07-metodo-integrado-n8n-whatsapp|framework 07]]). Nada do curso foi executado: stacks e instalador só foram lidos.

**Datado:** preços de 2024, versões de 2024 (Mongo 8, RabbitMQ 4 e Mautic 5 já são estáveis), nomes de menu dos provedores.
