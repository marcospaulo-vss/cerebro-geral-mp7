---
tipo: framework
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
tema: infraestrutura-vps-docker-swarm
atualizado: 2026-10-19
---

# Framework 01: Infraestrutura Resiliente em VPS e Orquestração Docker Swarm

> **Origem:** Módulo 01 (Configuração da VPS - 39 aulas) e Módulo 02 (Setup das Aplicações - Stacks Swarm).  
> **Objetivo:** Estabelecer uma infraestrutura de computação em nuvem privada, segura, de baixo custo fixo e alta disponibilidade para sustentar aplicações corporativas de marketing e automação.

---

## 1. Escolha do Provedor de VPS: Hetzner vs DigitalOcean

| Critério | Hetzner Cloud (Recomendado na Europa/EUA) | DigitalOcean (Alternativa Global) |
| :--- | :--- | :--- |
| **Custo-Benefício** | Imbatível (instâncias CPX com alto vCPU e RAM por fração do custo de AWS/Google Cloud). | Bom, porém ligeiramente mais caro por GB de RAM. |
| **Tráfego de Rede** | Geralmente 20 TB inclusos por mês, com rede de altíssima velocidade. | 1 TB a 5 TB inclusos dependendo da droplet. |
| **Recursos de Snapshot & Backup** | Snapshots instantâneos e rotina automática de 20% do valor da instância. | Backups semanais nativos e snapshots sob demanda. |
| **Volumes Adicionais** | Block storage barato e de montagem rápida (`/mnt/HC_Volume_...`). | Block Storage integrado nativo. |
| **Casos de Uso** | Banco de dados central, workers pesados de n8n, RabbitMQ e servidores de mídia. | Servidores de redundância ou ambientes de borda. |

---

## 2. Protocolo de Hardening do Servidor Debian (Linux)

1. **Atualização Inicial e Pacotes Essenciais:**
   ```bash
   apt update && apt upgrade -y
   apt install -y curl wget git ufw htop net-tools fail2ban unzip
   ```

2. **Políticas de Firewall Restritivo (UFW):**
   - **Regra Fundamental:** Fechar tudo por padrão e liberar estritamente o tráfego HTTP, HTTPS e SSH customizado:
   ```bash
   ufw default deny incoming
   ufw default allow outgoing
   ufw allow 22/tcp       # Porta SSH (ou porta alterada recomendada)
   ufw allow 80/tcp       # HTTP (Traefik / Let's Encrypt)
   ufw allow 443/tcp      # HTTPS (Traefik SSL)
   ufw enable
   ```
   - **Atenção Crítica:** Jamais liberar portas internas de banco (`5432`, `3306`, `27017`, `6379`, `5672`). Elas devem rodar na rede virtual overlay do Docker Swarm.

3. **Acesso SSH Seguro (Termius & Chaves Criptográficas):**
   - Desabilitar autenticação por senha no `/etc/ssh/sshd_config`:
     ```
     PasswordAuthentication no
     PermitRootLogin prohibit-password
     PubkeyAuthentication yes
     ```
   - Utilização de chaves Ed25519 ou RSA 4096-bit no Termius com backup seguro do cofre de chaves.

---

## 3. Arquitetura Docker Swarm

Diferente do Kubernetes (complexo e pesado para times enxutos) e do Docker Compose simples (sem orquestração de falhas), o **Docker Swarm** oferece o equilíbrio perfeito:
- **Zero Overhead:** O Swarm já vem embutido nativamente no daemon do Docker.
- **Auto-Healing:** Se um contêiner do n8n ou Mautic travar por consumo excessivo de memória, o Swarm o reinicia automaticamente em segundos.
- **Rede Overlay Criptografada:** Comunicação direta entre contêineres por nome de serviço DNS sem expor portas na máquina host.

### Inicialização do Cluster Swarm:
```bash
docker swarm init --advertise-addr <IP_PUBLICO_DA_VPS>
docker network create --driver=overlay --attachable rede_publica
docker network create --driver=overlay --attachable rede_interna
```
